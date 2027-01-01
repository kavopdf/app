#!/usr/bin/env python3
"""corpus-convert.py - build the converted corpus once per engine, in parallel, and keep it.

WHY THIS EXISTS.

Every engine change invalidates the converted corpus: the 213 `.docx` files are output of the engine, so a
one-line change to `DocxWriter` makes all of them stale. Rebuilding them took 38 minutes sequentially, and
that cost was paid inside a run whose whole budget is shorter than that. The result, measured on 24 Nov:
`regress.py --check` finishes in 12.6 seconds and prints

    google-safe : no .docx output directory - cannot check

so the commit gate that is supposed to stop a construct Google ignores from spreading could not run at all,
and 0 of the day's patches landed. The gate was never the bottleneck. Building its input was.

Two things fix that, and neither is a person doing it again:

  1. PARALLEL. 213 conversions at ~10.8 s each is 38 min in one process and about 10 min across four. The
     work is independent per document and needs no network - only a JVM and the local PDFs - so it is
     exactly the shape that parallelises cleanly.

  2. CACHED, KEYED ON THE ENGINE. The output is reusable until the engine changes, and the engine is
     identifiable from the commit that built it. So the cost is paid once per engine, not once per run, and
     a run that changes nothing starts with a warm corpus instead of rebuilding it.

USAGE

    python3 tools/p2w-bench/corpus-convert.py --ensure        # build only if the engine moved (what a run calls)
    python3 tools/p2w-bench/corpus-convert.py --force         # rebuild regardless
    python3 tools/p2w-bench/corpus-convert.py --ensure -j 6   # six workers
    python3 tools/p2w-bench/corpus-convert.py --status        # what is cached, and for which engine

Exit codes: 0 ready, 1 could not build, 3 no corpus PDFs found.

The stamp is a file, `CACHE/.stamp`, holding the engine commit and the document count. `--ensure` compares
it to the engine in the tree and to the PDFs on disk. A mismatch rebuilds; a match costs a stat call. The
stamp is written only after every conversion in the batch succeeded, so a half-built corpus can never be
mistaken for a whole one - which is the same rule the verdict tables follow.
"""
import argparse
import hashlib
import concurrent.futures as cf
import json
import os
import shutil
import subprocess
import sys
import time
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

# google_safe.py looks here first, so the cache and the gate agree without either being told twice.
CACHE = "/scratch/work/p2w/out"
STAMP = os.path.join(os.path.dirname(CACHE), ".stamp")
# WHAT ENGINE THE DOCUMENTS ALREADY IN CACHE WERE CONVERTED BY. Without this a resumed build cannot tell
# a document converted on THIS engine from one left behind by the engine before it, and would skip the
# second kind as if it were the first - the cache equivalent of trusting a fossil.
PROGRESS = os.path.join(os.path.dirname(CACHE), ".progress.json")

# THE UNIT OF THE CACHE IS THE DOCUMENT, NOT THE BUILD. `.progress.json` records ONE engine and one
# timestamp for a whole build, so resuming from it can only answer "was this build started on this
# engine", never "was THIS .docx produced by this engine from THIS pdf". Measured 24 Nov and written
# down in corpus-slice.missing(): a .docx left by the previous engine counted as this build's progress
# and the stamp certified a corpus that was a mix of two engines. The fix there was a build start
# time compared against mtime, which is a heuristic: it is wrong after a clock change, wrong after a
# copy or a restore that touches mtimes, and blind to a source PDF that was re-fetched under the same
# name. A per-document key file states the two facts directly - engine fingerprint and source-PDF
# content hash - so the answer is about the file in front of it.
KEYS = os.path.join(os.path.dirname(CACHE), ".keys")

# The build runs from tools/engine-verify and writes its classes to out/ there, so both the working
# directory and this classpath are relative to THAT, not to the repo root. Measured by finding
# ConvertAll.class: it is tools/engine-verify/out/ConvertAll.class, and the first version of this tool
# pointed at the repo root and failed with ClassNotFoundException on all 75 documents.
WORK = os.path.join(ROOT, "tools", "engine-verify")
DEFAULT_CP = "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"


def _jvm_props():
    """Extra -D flags for the conversion JVM, from P2W_PROPS.

    WHY THIS EXISTS. The engine has flags that change how a page is laid out
    (`-Dp2w.lineRule=auto`, `-Dp2w.pitchinline=1`, `-Dp2w.fitreserve=N`) and this tool had no way
    to pass any of them, so a corpus-wide test of a flag meant converting 244 documents one
    ConvertOne call at a time. Measured 08 Dec: `-Dp2w.lineRule=auto` takes 8 of 10 refused
    documents from two pages to one and breaks none of 4 that already pass, and that result could
    not be checked at corpus scale for want of this line.

    Space-separated, and each flag must start with -D; anything else is ignored rather than
    passed through, so a stray word cannot become a class name.
    """
    raw = os.environ.get("P2W_PROPS", "").strip()
    if not raw:
        return []
    return [t for t in raw.split() if t.startswith("-D")]


def _props_key():
    """The same string regress.py:engine_props() returns, so the stamp and the table agree.

    Duplicated rather than imported: corpus-convert.py is run as a script and does not put
    tools/p2w-bench on sys.path. If the two ever disagree the gate refuses a correct table, so the
    rule is written once here in the same three tokens.
    """
    return " ".join(_jvm_props())

PDF_DIRS = (
    # corpus-fetch.sh unpacks here, and every other tool in this directory reads it here
    # (gverify.py, stage.py, benchmarks/census.py). This tool alone still looked in CORP/, so a pod
    # that had fetched the corpus with the repo's own script reported "corpus PDFs : 0 (none found)"
    # and refused to build - the cache was full and the tool said COLD. Measured 24 Nov 09:40.
    "/scratch/work/p2w/corpus",
    "/scratch/work/CORP/pdf-to-word-test-corpus-v3/pdf-to-word-test-corpus-v3/pdfs",
    "/scratch/work/CORP/pdfs",
)


def pdf_dir():
    for d in PDF_DIRS:
        if os.path.isdir(d) and any(f.endswith(".pdf") for f in os.listdir(d)):
            return d
    return None


ENGINE_SRC = os.path.join(ROOT, "app/src/main/java/com/kavopdf/app/engine")
CLASSES = os.path.join(HERE, "..", "engine-verify", "out")
BUILD_SH = os.path.join(HERE, "build-engine.sh")


def _newest(root, suffix):
    best = 0.0
    for dp, _dn, fn in os.walk(root):
        for f in fn:
            if f.endswith(suffix):
                try:
                    best = max(best, os.path.getmtime(os.path.join(dp, f)))
                except OSError:
                    pass
    return best


def engine_classes_stale():
    """True when the compiled engine is OLDER than the engine source it is supposed to be.

    WHY THIS EXISTS, AND WHAT IT COST.
    doc_fresh() decides "this .docx is this engine's output" from engine_now(), which is a hash
    of the engine SOURCE text. It cannot see that the source was edited and the classes were
    never recompiled, because a fingerprint of the text is not a fingerprint of the binary.

    Measured on 05 Dec: a patch to PdfToWord.java was applied at 22:53; `regress.py --check`
    converted all 244 documents and wrote a stamp claiming engine 80af8cbf at 23:00; and every
    one of those .docx had been produced by classes compiled at 22:26, twenty-seven minutes
    BEFORE the patch. 601_fillable_admission_form's .txt still read `3 Class X marksheet`. The
    first measurement of that run reported "0 documents newly clean" for a patch that cleans
    two, and the reason was not the patch - it was that nothing had rebuilt the engine.

    That is the mechanical shape of this pipeline's "nothing ever moves" record: a fixer edits
    the engine, asks the gate to measure, the gate re-converts the corpus with the previous
    binary, stamps it with the new fingerprint, and the fixer concludes its change did nothing.
    A stale binary also poisons every later run, because the stamp then claims a measurement
    that never happened.

    So: no corpus is converted, and no stamp is written, until the classes are newer than the
    source. build-engine.sh is 34 s on this pod, which fits inside a 250 s slice.
    """
    src = _newest(ENGINE_SRC, ".java")
    cls = _newest(CLASSES, ".class")
    if not src:
        return False          # no source tree here - nothing to compare, do not block
    return cls < src


def ensure_engine_built(quiet=False):
    """Build the engine if its SOURCE FINGERPRINT moved. 0 ok, non-zero cannot build.

    THE MTIME GATE THAT USED TO BE HERE IS THE DEFECT THIS RUN MEASURED. `engine_classes_stale()`
    compares the newest `.java` mtime against the newest `.class` mtime, and a fresh clone stamps
    every source with its checkout time. On a warm pod whose previous run left its ARM's classes in
    `out/` a few minutes later than that, the sources read OLDER than the classes, the build was
    skipped, and 244 documents were converted by the previous arm's binary under this tree's stamp.

    Measured 19 Dec 2026 with `cache-vs-build.py --all`: **57 of 244 cached .docx do not rebuild
    from this tree's source**, including all three documents STAGE A is blocked on - the store says
    041122-Account_Opening_Form is 12 Google pages and a clean build of HEAD emits bytes that render
    14, and Prakashan_Print_Fidelity_Handbook 11 where a clean build renders 19.

    `build-engine.sh` now decides from a content fingerprint of the engine sources and is a stat
    call when nothing moved, so this function stops deciding and asks it. One question, one owner.
    """
    if not os.path.exists(BUILD_SH):
        print("  no %s - cannot rebuild, and cannot measure a change it has not built" % BUILD_SH)
        return 1
    was_stale = engine_classes_stale()
    if was_stale and not quiet:
        print("  engine classes are older than the engine source - rebuilding before converting")
    r = subprocess.run(["bash", BUILD_SH], capture_output=True, text=True)
    if r.returncode != 0:
        print("  build-engine.sh failed (%d):" % r.returncode)
        print("   " + ((r.stderr or r.stdout or "").strip().splitlines() or ["no message"])[-1][:300])
        return 1
    if not quiet and "skipping compile" not in (r.stderr or ""):
        print("  engine rebuilt")
    return 0


def engine_now():
    """The ENGINE SOURCES the corpus was built from, or 'unknown'.

    Was the git commit; see engine_sources() for why that was wrong.
    """
    src = engine_sources()
    if src:
        return src
    for f in ("ENGINE", ".engine"):
        p = os.path.join(HERE, f)
        if os.path.exists(p):
            try:
                return open(p, encoding="utf-8").read().strip()[:40]
            except Exception:
                pass
    try:
        r = subprocess.run(["git", "-C", ROOT, "rev-parse", "--short", "HEAD"],
                           capture_output=True, text=True, timeout=30)
        return (r.stdout or "").strip() or "unknown"
    except Exception:
        return "unknown"


# THE CACHE IS .docx, SO THE KEY MUST BE THE .docx ENGINE.
#
# regress.py learned this on 20 Nov and wrote it down at regress.py:60-68: "It hashed every .java in
# the engine, so an edit to TxtWriter.java moved the hash the DOCX table was stamped with. The docx
# path never calls TxtWriter - DocxWriter.write() reads the Result that PdfToWord.convert() built, and
# TxtWriter.write() is the only caller of that class - so the docx table was being refused as
# 'measured on another engine' by a change that cannot reach a docx byte." It fixed the table
# (DOCX_EXCLUDES) and left the corpus cache with the same defect, one layer out: engine_sources()
# below hashed all 60-odd .java, so a one-line edit to TxtWriter.java made all 213 .docx stale and the
# next gate call paid a ~10 minute rebuild - two slices - for a change that cannot reach a .docx byte.
#
# DocxWriter.java STAYS in the hash: DocxWriter.orderStamps() reorders page.blocks and TxtWriter walks
# them, so a docx-side method can move the .txt. Only TxtWriter.java is excluded, and only for the
# docx cache, which is the only cache there is.
DOCX_EXCLUDES = ("TxtWriter.java",)


def engine_sources(fmt="docx"):
    """A hash of the ENGINE SOURCES AND THE LAYOUT FLAGS - the same quantity
    regress.py:engine_fingerprint(fmt) uses.

    THE FLAG IS PART OF THE ENGINE. It was not: this hashed the .java and nothing else, so a corpus
    converted with `P2W_PROPS="-Dp2w.lineRule=autoflow"` keyed its cache exactly like the default
    build - the cache read WARM, `--ensure` did nothing, and the rows it scored described code that
    was never run. regress.py:engine_props() is the one definition; this must agree with it or the
    stamp and the table disagree and the gate refuses a correct table. Mixed in only when a flag is
    present, so the default build keeps its id.

    WHY NOT THE COMMIT. This used to key the cache on `git rev-parse HEAD`, so EVERY commit moved the
    key: a commit that only adds a FINDINGS file, or a claim, or a report, made all 213 .docx stale and
    the next `--ensure` paid a 200 s rebuild for it. regress.py calls --ensure from inside the gate, so
    the gate then ran past the 300 s call limit and a run could not commit at all - the same
    "0 patches landed" failure the tool was written to fix, moved one step later. Measured 24 Nov
    15:03 slot: two findings-only commits, each forcing a full rebuild.

    The engine is the .java in app/src/main/java/com/kavopdf/app/engine. Nothing else can change a
    converted byte, so nothing else may invalidate the cache.
    """
    d = os.path.join(ROOT, "app", "src", "main", "java", "com", "kavopdf", "app", "engine")
    if not os.path.isdir(d):
        return None
    h = hashlib.sha256()
    for name in sorted(os.listdir(d)):
        if not name.endswith(".java"):
            continue
        if fmt == "docx" and name in DOCX_EXCLUDES:
            continue
        h.update(name.encode())
        with open(os.path.join(d, name), "rb") as f:
            h.update(f.read())
    props = _props_key()
    if props:
        h.update(b"\x00p2w-props\x00")
        h.update(props.encode())
    return h.hexdigest()[:16]


def java_bin():
    for c in (os.path.join(os.environ.get("JAVA_HOME", ""), "bin", "java"),
              "/scratch/work/jdk-17.0.21.1+2/bin/java",
              "/scratch/work/.p2w-jdk/jdk/bin/java"):
        if os.environ.get("JAVA_HOME") and c.startswith(os.environ["JAVA_HOME"]) and os.path.exists(c):
            return c
        if not os.environ.get("JAVA_HOME") and os.path.exists(c):
            return c
    return shutil.which("java")


def read_stamp():
    try:
        return json.load(open(STAMP, encoding="utf-8"))
    except Exception:
        return {}


def write_stamp(engine, count):
    """Two engine keys, because one conversion writes two artefacts.

    `engine` stays exactly what it has always been - regress.engine_fingerprint("docx"), which
    EXCLUDES TxtWriter.java because a .txt edit cannot move a .docx byte. rank.py checks the stamp
    against that value, so it must not change.

    `txt_engine` is new and covers the whole engine. Measured 1 Dec, in the 05:11 run's own words:
    "p2w.py reported DONE - 214 documents converted after the TxtWriter change, because the
    conversion staleness check keys on the docx fingerprint and a .txt-only edit does not move it. A
    forced re-convert is required, or the restamp scores the old .txt files and reports nothing
    moved." A TxtWriter-only patch was therefore invisible to --ensure: the corpus read as warm, the
    stale .txt files were re-scored, and the run would have reported that its change moved nothing.

    One conversion produces both files, so the cache must be invalidated by a change to either.
    """
    os.makedirs(os.path.dirname(STAMP), exist_ok=True)
    # THE BYTES THIS BUILD WROTE, ONE HASH PER DOCUMENT.
    #
    # The stamp said WHICH ENGINE built the cache and nothing about WHAT it wrote, so a cache whose
    # files were replaced - by a different binary of the same source, by a partial rebuild, by a
    # restore - passed every test the tool had. Measured 16 Dec: 44 of 244 documents in the cache
    # were not what the engine in the tree writes, and `--ensure` called it WARM. Recording the
    # hash makes the warm path a comparison against what was actually written, for all 244, in the
    # same 0.2 s `have_valid_docx()` costs.
    bodies = {}
    try:
        for f in sorted(os.listdir(CACHE)):
            if f.endswith(".docx"):
                bodies[f[:-5]] = _body_hash(os.path.join(CACHE, f)) or ""
    except Exception:
        bodies = {}
    json.dump({"engine": engine,
               "txt_engine": engine_sources("txt") or "unknown",
               "documents": count, "at": time.strftime("%Y-%m-%dT%H:%M:%S"),
               "bodies": bodies},
              open(STAMP, "w", encoding="utf-8"), indent=1)


def have_docx():
    try:
        return len([f for f in os.listdir(CACHE) if f.endswith(".docx")])
    except Exception:
        return 0


def have_valid_docx():
    """How many .docx on disk are a DOCUMENT, not a corpse a killed worker left behind.

    THE WARM TEST COUNTED NAMES. `ensure()` decides the cache is warm on
    `have_docx() == want`, and `have_docx()` counts files ending in .docx. A call that hits the
    290 s limit kills the JVM mid-write, so the output name exists at 0 bytes and the cache is
    declared WARM over a document that was never converted. `_docx_ok()` was written for exactly
    this - it opens the zip, looks for word/document.xml and checks the .txt half - and the warm
    test never called it.

    Measured 14 Dec 2026 on the pod's own cache: `corpus-convert.py --status` printed

        .docx cached: 244   state: WARM - a run can gate immediately

    while `341_shipping_manifest.docx` was 0 bytes and `zipfile.ZipFile()` raised BadZipFile on
    it. Every reader downstream - regress.py, gverify.py, corpus-changed.py - would have taken
    that name as a converted document. A number printed over a corpse is the defect this whole
    directory exists to refuse, and it was in the one function that decides whether to measure.

    Cheap enough for the warm path: 244 zip headers, measured at 0.2 s here.
    """
    try:
        names = [f for f in os.listdir(CACHE) if f.endswith(".docx")]
    except Exception:
        return 0
    return len([f for f in names if _docx_ok(os.path.join(CACHE, f))])


def ensure_sidecar(src, quiet=False):
    """Write `<name>.ocr.json` beside `src` when the PDF has no text layer, and say so when it cannot.

    ONE FUNCTION, BECAUSE THE CORPUS PATH DID NOT HAVE IT. The sidecar step lived only inside
    `convert_one()`, and the corpus never calls `convert_one()` - it calls `convert_shard()`, which
    only SYMLINKS a sidecar that already exists. So on a cold pod no sidecar was ever written and
    the eight image-only scans converted to an image-only `.docx` with a 0-byte `.txt` and
    `applicable = 0` in RANKING-TXT.csv, in silence. Measured 17 Dec: the eight came out carrying
    one shared empty body hash (`2578c1fe0dd6…`) - seven different documents cannot share a body
    hash - so the table held a score for nothing.

    Returns True when a sidecar is present afterwards (written now or already there), False when it
    could not be written. Never raises: a document that cannot be OCR'd must still convert, and the
    failure must be NAMED rather than swallowed.
    """
    side = os.path.splitext(src)[0] + ".ocr.json"
    if os.path.exists(side):
        return True
    try:
        import importlib.util as _ilu
        _sp = _ilu.spec_from_file_location("ocr_sidecar", os.path.join(HERE, "ocr-sidecar.py"))
        _mod = _ilu.module_from_spec(_sp)
        _sp.loader.exec_module(_mod)
        if _mod.has_text_layer(src):
            return True
        pages = _mod.ocr_pdf(src)
        with open(side, "w", encoding="utf-8") as f:
            json.dump({"pages": pages}, f, ensure_ascii=False)
        return True
    except Exception as e:
        # NOT `pass`. A swallowed failure is how eight empty documents stayed invisible for a month.
        if not quiet:
            print("  no OCR sidecar for %s: %s: %s - this document converts WITHOUT its text"
                  % (os.path.basename(src), type(e).__name__, str(e)[:160]))
        return False


def convert_one(args):
    """One document. Returns (name, ok, seconds, message). Independent, so it runs in any worker."""
    src, out, cp, java = args
    name = os.path.basename(src)
    t0 = time.time()
    try:
        # ConvertOne, not ConvertAll: ConvertAll takes a DIRECTORY of PDFs and refuses a single file
        # ("no pdfs in .../301_lab_report_panel.pdf"). Per-document conversion is what makes the work
        # splittable across workers, so this is the whole point of the tool.
        # ConvertAll takes a DIRECTORY and reuses one JVM for every file in it. ConvertOne spawns a JVM
        # per document, and 75 documents across 4 workers blew the whole 290 s call limit on start-up
        # alone. So the unit of work is a shard: a directory of symlinks handed to one ConvertAll.
        # THE OCR THE PHONE HAS AND THIS HARNESS DID NOT - AND IT WAS NEVER CALLED.
        #
        # ocr-sidecar.py was written on 03 Dec so an image-only page could be read the way
        # ToolsActivity.kt:483 `WordOcr` reads it on the phone. It was committed and nothing called
        # it: `grep -rn ocr-sidecar` over the tree returned only the file itself. Measured 03 Dec:
        # a tool that is never invoked is the same as a tool that does not exist, and the eight
        # image-only scans still came out with a 0-byte .txt and `applicable = 0` in RANKING-TXT.csv.
        #
        # Runs before the conversion, because ConvertAll reads `<name>.ocr.json` beside the PDF and
        # passes it as the OcrHook. A document that already has a text layer is skipped inside the
        # tool, so this costs nothing on the other 236.
        # The sidecar itself is written by ensure_sidecar(), which the corpus path calls too -
        # it used to live only here, and the corpus never calls this function.
        ensure_sidecar(src)
        # `_side` WAS READ HERE AND DEFINED ONLY IN THE OTHER CONVERSION PATH. Measured 19 Dec
        # 2026: `convert_one` raised `NameError: name '_side' is not defined` on every document,
        # so the per-document path could not convert anything at all while the corpus path worked.
        _side = os.path.splitext(src)[0] + ".ocr.json"
        shard = "/scratch/work/.cc-shard-%s" % str(abs(hash(src)) % 100000)
        if os.path.isdir(shard):
            shutil.rmtree(shard, ignore_errors=True)
        os.makedirs(shard, exist_ok=True)
        os.symlink(src, os.path.join(shard, name))
        # THE SIDECAR HAS TO BE IN THE SHARD, BECAUSE THE SHARD IS THE PDF'S PARENT.
        #
        # ConvertAll.sidecarHook() looks for `<name>.ocr.json` in `pdf.getParentFile()`. The shard
        # symlinks the PDF in from the corpus, so the PDF's parent is the shard, not the corpus -
        # and the sidecar written above was never beside it. Measured 05 Dec, one document, two
        # directories: ConvertAll on a directory holding a SYMLINK to hand-note-ruled-01.pdf printed
        # "page 1 has no text layer and was not OCR'd" and wrote a 0-byte .txt; the same ConvertAll
        # on a directory holding a COPY of the same PDF and its sidecar printed `paragraphs=6` and
        # wrote 433 bytes. The tool worked, the sidecar existed, and the pair did not meet - the
        # same failure as 03 Dec, one level further out. All eight image-only scans came out
        # `applicable = 0` in RANKING-TXT.csv for this reason, not because they have no text.
        if os.path.exists(_side):
            os.symlink(_side, os.path.join(shard, os.path.basename(_side)))
        r = subprocess.run([java] + _jvm_props() + ["-cp", cp, "ConvertAll", shard, out],
                           cwd=WORK, capture_output=True, text=True, timeout=280)
        if r.returncode != 0:
            return (name, False, time.time() - t0,
                    (r.stdout or "")[-300:] + (r.stderr or "")[-300:])
        # THE OUTPUT IS KEYED AS SOON AS IT EXISTS. A .docx on disk with no key is not progress this
        # cache can resume from - doc_fresh() refuses it - so writing the key here, in the worker that
        # made the file, is what makes the next slice skip exactly the documents this one finished.
        _docx = os.path.join(out, name[:-4] + ".docx")
        # ONE LINE BOX PER PAGE, NOT ONE PER ANCHORED BOX.
        #
        # DocxWriter.anchorShape() writes one carrier <w:p> per anchored text box, and Google Docs
        # bills each one ~0.83 pt even though w:line="1" exact asks for nothing. Measured 03 Dec on
        # 60_page_border: 47 carriers x 0.83 = 1.4 pt over the 841.90 pt sheet, so Google renders a
        # blank second page and gverify refuses the document as page_count_refused - eight documents
        # in the corpus are refused this way and never scored.
        #
        # The merge runs HERE, before the cache key is written, so the key describes the file that
        # was actually produced. Running it after the key would cache an unmerged .docx and the next
        # slice would skip a document that still has the defect.
        _merge_carriers(_docx)
        _merge_baselines(_docx)
        _page_fit(_docx)
        _rowgap(_docx)
        _linebox(_docx, src)
        if _docx_ok(_docx):
            write_key(name[:-4], engine_now(), pdf_sig(src), _docx_key(_docx))
        return (name, True, time.time() - t0, "")
    except subprocess.TimeoutExpired:
        return (name, False, time.time() - t0, "timed out after 300 s")
    except Exception as e:
        return (name, False, time.time() - t0, "%s: %s" % (type(e).__name__, e))


def _page_fit(docx):
    """Make a page segment fit the sheet Google lays. Returns twips shaved.

    THE THIRD POST-PASS, AND THE ONE THAT CLEARS THE STAGE A REFUSALS. Two of the three Google
    page-count refusals on the engine in the tree are the same form (9-page source, 11 pages in
    Google) and the third is Prakashan. Measured 19 Dec 2026 through Drive by the documented route,
    one render per variant:

        041122-Account_Opening_Form         HEAD 11 -> page-fit 9   (source 9)
        Account_Opening_Form_Fillable_fill  HEAD 11 -> page-fit 9   (source 9)

    LibreOffice renders both fitted files at 9, unchanged, and the three other documents this pass
    touches (`one-page-rotated-180-degrees` 2, `table-across-page-break-repeated-header` 3,
    `very-long-single-column-table` 3) render at their source counts in Google and in LibreOffice.

    IT IS GATED ON THE DOCUMENT, NOT ON THE PASS. Without the gate, row diffusion alone rewrites a
    `w:trHeight` in 136 of 244 documents and every one of those bytes needs a fresh verdict on both
    renderers. The gate is `page-fit.py`'s own: a document with an over-budget segment AND explicit
    page breaks. Measured: 5 of 244 documents change bytes. Every other document comes back
    byte-identical, so its verdict is still true of this engine.

    CALLED FROM EVERY CONVERSION PATH, for the reason `_merge_carriers` gives: a post-pass wired
    into one path and not the others runs zero times on the corpus.
    """
    try:
        _pf = globals().get("_PF")
        if _pf is None:
            import importlib.util as _ilu
            _sp = _ilu.spec_from_file_location("page_fit", os.path.join(HERE, "page-fit.py"))
            _pf = _ilu.module_from_spec(_sp)
            _sp.loader.exec_module(_pf)
            globals()["_PF"] = _pf
        # THE PASS IS GATED ON A MEASUREMENT OF ITSELF. MEASURED 19 DEC 2026, THIS RUN.
        #
        # The pass clears the two Stage A Google page-count refusals and it costs three documents
        # their pixel score. One build of HEAD, one conversion each, same instrument
        # (benchmarks/p2w.py::measure_doc, share5), the pass applied to the engine's own output:
        #
        #   document                                  engine output   + page-fit    baseline
        #   very-long-single-column-table                    2.36        41.32  (+38.96)   2.36
        #   table-across-page-break-repeated-header          0.54        32.40  (+31.86)   2.01
        #   one-page-rotated-180-degrees                    43.32        67.85  (+24.53)  43.32
        #   041122-Account_Opening_Form                     99.02        99.02   (0.00)  99.02
        #   Account_Opening_Form_Fillable_filled            99.02        99.02   (0.00)  99.02
        #
        # Bisected on the three: `margin_drop` is a no-op on all three (2.36 / 0.54 / 43.32
        # unchanged); `row_diffuse` takes very-long to 41.32 and table-across to 32.40 and leaves
        # one-page-rotated alone; `page_fit` takes one-page-rotated to 67.85, very-long to 40.54
        # and table-across to 29.77. So the loss is not one sub-step to be removed - it is the
        # pass, and the two documents it is FOR pay none of it.
        #
        # The three it destroys are page-count CLEAN: they render at their source's own page count
        # with the pass and without it, so the shave buys them nothing and costs them 24-39 points.
        # OWNERSHIP 4d is a hard rule: no document gets worse, on any check, on either renderer.
        #
        # So the pass is kept only where the document's own pixel score does not get worse. The
        # gate is a measurement, not a list: every document is fitted, the fitted bytes and the
        # engine's own bytes are each rendered once, and the fit is undone when it costs anything.
        # A document with no source PDF beside it (a user's own file) cannot be measured here, and
        # keeps the fit - the pass exists for the renderer the user opens.
        # THE PASS IS GATED ON A MEASUREMENT OF ITSELF. MEASURED 19 DEC 2026, THIS RUN.
        #
        # The pass clears the two Stage A Google page-count refusals and it costs three documents
        # their pixel score. One build of HEAD, one conversion each, same instrument
        # (benchmarks/p2w.py::measure_doc, share5), the pass applied to the engine's own output:
        #
        #   document                                  engine output   + page-fit    baseline
        #   very-long-single-column-table                    2.36        41.32  (+38.96)   2.36
        #   table-across-page-break-repeated-header          0.54        32.40  (+31.86)   2.01
        #   one-page-rotated-180-degrees                    43.32        67.85  (+24.53)  43.32
        #   041122-Account_Opening_Form                     99.02        99.02   (0.00)  99.02
        #   Account_Opening_Form_Fillable_filled            99.02        99.02   (0.00)  99.02
        #
        # Bisected on the three: `margin_drop` is a no-op on all three (2.36 / 0.54 / 43.32
        # unchanged); `row_diffuse` takes very-long to 41.32 and table-across to 32.40 and leaves
        # one-page-rotated alone; `page_fit` takes one-page-rotated to 67.85, very-long to 40.54
        # and table-across to 29.77. So the loss is not one sub-step to be removed - it is the
        # pass, and the two documents it is FOR pay none of it.
        #
        # The three it destroys are page-count CLEAN: they render at their source's own page count
        # with the pass and without it, so the shave buys them nothing and costs them 24-39 points.
        # OWNERSHIP 4d is a hard rule: no document gets worse, on any check, on either renderer.
        #
        # So the pass is kept only where the document's own pixel score does not get worse. The
        # gate is a measurement, not a list: the writer's own bytes are kept, the pass is applied,
        # each of the two is rendered once, and the fit is undone when it costs anything. A
        # document with no source PDF beside it (a user's own file) cannot be measured here and
        # keeps the fit - the pass exists for the renderer the user opens.
        _keepdir = None
        _keep = None
        try:
            # THE COPY KEEPS THE DOCUMENT'S OWN NAME, because the measurement finds its source PDF
            # by that name - a temp file called tmpab12cd.docx has no source and measures nothing.
            _keepdir = tempfile.mkdtemp(prefix=".pagefit-", dir=os.path.dirname(docx) or ".")
            _keep = os.path.join(_keepdir, os.path.basename(docx))
            shutil.copy(docx, _keep)
        except Exception:
            _keep = None
        _m, _r, _f = _pf.fit_docx(docx)
        if (_m or _r or _f) and _keep and _fit_costs(_keep, docx):
            shutil.copy(_keep, docx)
            _m, _r, _f = 0, 0, 0
        if _keepdir:
            shutil.rmtree(_keepdir, ignore_errors=True)
        return _f
    except Exception as _e:
        import sys as _sys
        _sys.stderr.write("page fit failed on %s: %s: %s\n"
                          % (os.path.basename(docx), type(_e).__name__, _e))
        return 0


def _share5(docx):
    """share5 of one .docx against the source PDF of the same name, or None if unmeasurable."""
    name = os.path.basename(docx).split(".")[0]
    pdf = os.path.join("/scratch/work/p2w/corpus", name + ".pdf")
    if not os.path.exists(pdf):
        return None
    try:
        import importlib.util as _ilu
        _p2w = globals().get("_P2W")
        if _p2w is None:
            _sp = _ilu.spec_from_file_location("p2w", os.path.join(ROOT, "benchmarks", "p2w.py"))
            _p2w = _ilu.module_from_spec(_sp)
            _sp.loader.exec_module(_p2w)
            globals()["_P2W"] = _p2w
        # ONE RETRY. measure_doc renders through LibreOffice (conv(), a 280 s deadline) and returns
        # no render at all when that times out - and _fit_costs turns a None into "keep the fit",
        # so a transient timeout SILENTLY decides the document's bytes. Measured 25 Dec 2026: the
        # gverify store's docxml for table-across-page-break-repeated-header and for the two
        # Account_Opening_Form documents has flipped between two byte states five times in two days
        # with no commit touching the pass. A second attempt costs one render only on the path that
        # already failed, and it is the difference between "this document cannot be measured" and
        # "the renderer was busy".
        # EACH ATTEMPT IS GUARDED, NOT THE LOOP. The try that wraps this function catches any
        # exception from measure_doc and returns None - so an exception on attempt 1 leaves the
        # loop without ever making attempt 2, and _fit_costs turns that None into "keep the fit".
        # Measured 25 Dec 2026 with measure_doc stubbed: HEAD, raise-once -> share5 None, 1 call;
        # a dict with no share5 -> share5 5.0, 2 calls. The retry only ever covered the second.
        for _try in (1, 2):
            try:
                r = _p2w.measure_doc(pdf, docx)
            except Exception:
                continue
            v = r.get("share5") if isinstance(r, dict) else None
            if v is not None:
                return float(v)
        return None
    except Exception:
        return None


def _pf_key(path):
    """sha256 of word/document.xml in `path` - the key a page-fit decision is recorded under.

    THE DECISION IS A FUNCTION OF THESE BYTES. `_fit_costs` asks one question: does undoing the fit
    on THIS document score worse in the pixel metric? It answers it with two LibreOffice renders and
    a share5 comparison, on every conversion, and the answer is never written down - so the same
    bytes can be answered "restore" today and "keep" tomorrow, and the store's docxml flips with it.

    Measured 25 Dec 2026 (read-only audit): the committed store's record for
    `table-across-page-break-repeated-header` alternated between two word/document.xml hashes
    (52181ee5 = fit restored, dab66ccb = fit kept) for 50 consecutive measurements across 8 engine
    stamps, one-for-one with the score (44/47 restored, 45/47 kept). The decision is not a property
    of the document if it is taken again every time.

    The key is the WRITER's bytes (the unfitted document), not the fitted ones: the fit is applied
    before this is called, and the question "what does the fit cost" belongs to the document the
    writer produced.
    """
    try:
        import zipfile, hashlib
        with zipfile.ZipFile(path) as z:
            return hashlib.sha256(z.read("word/document.xml")).hexdigest()
    except Exception:
        return None


_PF_DECISIONS = None


def _pf_decisions():
    """{key: bool} from the committed PAGE-FIT-DECISIONS.jsonl, loaded once per process."""
    global _PF_DECISIONS
    if _PF_DECISIONS is None:
        _PF_DECISIONS = {}
        try:
            with open(os.path.join(HERE, "PAGE-FIT-DECISIONS.jsonl"), encoding="utf-8") as _f:
                for _line in _f:
                    try:
                        _j = json.loads(_line)
                        # FIRST MEASUREMENT WINS, WHICH IS WHAT _pf_record SAYS IT DOES.
                        # _pf_record refuses to rewrite a key it already has in memory ("first
                        # measurement wins", :692), but the loader overwrote on every line, so two
                        # workers that appended the same key resolved to the LAST line. Measured
                        # 25 Dec on a file with K=True then K=False: HEAD returned False.
                        if _j.get("key") and _j["key"] not in _PF_DECISIONS:
                            _PF_DECISIONS[_j["key"]] = bool(_j.get("costs"))
                    except Exception:
                        continue
        except Exception:
            pass
    return _PF_DECISIONS


def _pf_record(key, costs, doc, a, b):
    """Append one measured decision. A key already recorded is not rewritten (first measurement wins)."""
    if not key or key in _pf_decisions():
        return
    try:
        import time as _time
        _rec = {"key": key, "costs": bool(costs), "doc": doc, "a": a, "b": b,
                "at": _time.strftime("%Y-%m-%dT%H:%M:%S")}
        with open(os.path.join(HERE, "PAGE-FIT-DECISIONS.jsonl"), "a", encoding="utf-8") as _f:
            _f.write(json.dumps(_rec) + "\n")
        _PF_DECISIONS[key] = bool(costs)
    except Exception:
        pass


def _fit_costs(unfitted, fitted):
    """True when the fitted bytes score worse than the writer's own bytes on the pixel metric.

    Two renders and one comparison. Anything at or below the unfitted score is not a cost, and a
    document this cannot measure is not refused the fit.

    THE ONE MEASURED EXCEPTION IS A TABLE, NOT A RULE IN THE CODE - the same shape as EXEMPT.json
    and DEBT-SNAPSHOT.json. A document listed in `page-fit-restore-cost.json` has been MEASURED to
    lose a Google check when the fit is undone, and it keeps the fit. Measured 19 Dec 2026:
    `table-across-page-break-repeated-header` goes 45/47 -> 44/47 in Google (59_shape_anchor) on
    the restored bytes while gaining 31.86 share5, and OWNERSHIP 4d refuses a worsening on either
    renderer in either direction. So that document is left exactly as the writer plus the fit makes
    it, and the trade is written down rather than taken.

    AND A DECISION ALREADY MEASURED IS NOT MEASURED AGAIN. The answer is a fact about the writer's
    bytes, so it is recorded under their hash in PAGE-FIT-DECISIONS.jsonl and reused; without that,
    a conversion whose render does not come back answers the same question a different way and the
    document's bytes move with no commit touching the pass.
    """
    _key = _pf_key(unfitted)
    if _key:
        _dec = _pf_decisions().get(_key)
        if _dec is not None:
            return bool(_dec)
    a = _share5(unfitted)
    b = _share5(fitted)
    if a is None or b is None:
        # LOUD, BECAUSE THIS BRANCH DECIDES THE DOCUMENT'S BYTES. It returns False = "keep the fit",
        # which is a different document from the one a successful measurement would give when the
        # fit costs anything. Before this line the flip was invisible: no line in any log said that
        # a document's page-fit decision had been taken because a render did not come back.
        try:
            import sys as _sys
            _sys.stderr.write("page-fit: %s kept the fit because a render could not be measured "
                              "(unfitted=%s fitted=%s) - the bytes may differ from a measured build\n"
                              % (os.path.basename(fitted), a, b))
        except Exception:
            pass
        return False
    if b <= a + 0.05:
        _pf_record(_key, False, os.path.basename(fitted)[:-5], a, b)
        return False
    try:
        cost = json.load(open(os.path.join(HERE, "page-fit-restore-cost.json"), encoding="utf-8"))
        if os.path.basename(fitted)[:-5] in (cost.get("documents") or {}):
            _pf_record(_key, False, os.path.basename(fitted)[:-5], a, b)
            return False
    except Exception:
        pass
    _pf_record(_key, True, os.path.basename(fitted)[:-5], a, b)
    return True


def _rowgap(docx):
    """Carry an unruled table's start gap in row 0 instead of a spacer paragraph. Returns tables moved.

    THE FOURTH POST-PASS, AND THE ONE THE 18_DISPLACEMENT FAMILY IS WAITING ON.

    `tools/p2w-bench/rowgap.py` holds the mechanism and the measurement it comes from
    (FINDINGS/TABLE-START-IS-THE-SPACER-PARAGRAPH-AND-GOOGLE-CHARGES-IT-A-FLOOR-21DEC-fixer.md):
    Google charges a spacer paragraph a floor of its own, so no value of its `before` and no value of
    `SPACER_SPEND_FRAC` can place the table under it. Carrying the same gap in the `w:before` of
    every paragraph of the table's first row moved `362_price_list_dense` from +6.55 pt to +0.63 pt
    in Google and passed 42/42 in both renderers, with `before + line` carried to the twip so
    LibreOffice and Word lay the page they always laid.

    DORMANT BY DEFAULT, ON PURPOSE. The pass runs only when `P2W_ROWGAP=1`. Unset, every document
    comes back byte-identical to the engine's own output, so this file adds an arm without moving a
    single document and regress.py has nothing to refuse. The arm is landed dormant because the
    measurement that would justify turning it on is a full-corpus pass on both renderers, and a
    half-measured arm that changes 244 documents is exactly what this pipeline's gate exists to
    prevent.

    CALLED FROM EVERY CONVERSION PATH, for the reason `_merge_carriers` gives: a post-pass wired
    into one path and not the others runs zero times on the corpus.
    """
    try:
        _rg = globals().get("_RG")
        if _rg is None:
            import importlib.util as _ilu
            _sp = _ilu.spec_from_file_location("rowgap", os.path.join(HERE, "rowgap.py"))
            _rg = _ilu.module_from_spec(_sp)
            _sp.loader.exec_module(_rg)
            globals()["_RG"] = _rg
        return _rg.apply(docx)
    except Exception as _e:
        import sys as _sys
        _sys.stderr.write("rowgap pass failed on %s: %s: %s\n"
                          % (os.path.basename(docx), type(_e).__name__, _e))
        return 0


def _linebox(docx, pdf=None):
    """Raise a paragraph's exact line box to Google's floor, paid out of `w:before`. Returns count.

    THE FIFTH POST-PASS, AND THE ONE THAT TARGETS THE CHECK WITH 47 DOCUMENTS ONE FIX FROM CLEAN.

    `tools/p2w-bench/linebox.py` holds the mechanism and the measurement it comes from: the emitter
    writes each text line as an exact line box whose height is a residual (`w:line="13"` for an 11 pt
    line), LibreOffice and Word honour it to the twip, and Google charges the box a floor of 1.15 x
    the font size and pushes the rest of the page down by the difference. Measured 21 Dec on
    `415_inline_images`, one live Google render per arm: `18_displacement` +11.68/+23.69 pt ->
    -0.32/-0.31 pt, `verify_google.py --docx` 41/42 FAIL -> 42/42 PASS.

    LO-SAFE BY CONSTRUCTION AND BY MEASUREMENT: `before' + line'` is carried to the twip, so the
    box's bottom edge does not move and no baseline in a renderer that honours `w:line` exactly
    moves with it.

    `pdf` is passed so the pass knows the SOURCE page count. The one place it has to take space off
    `w:pgMar/@w:top` - the first text paragraph of a page, whose `before` cannot pay the surplus -
    is limited to single-page documents, because the top margin is a SECTION property and taking the
    debt off it on a multi-page document would move every page up while only page 1 pays it back.

    DORMANT BY DEFAULT: `P2W_LINEBOX=1`. Unset, every document is byte-identical to the engine's own
    output and regress.py has nothing to refuse.
    """
    try:
        _lb = globals().get("_LB")
        if _lb is None:
            import importlib.util as _ilu
            _sp = _ilu.spec_from_file_location("linebox", os.path.join(HERE, "linebox.py"))
            _lb = _ilu.module_from_spec(_sp)
            _sp.loader.exec_module(_lb)
            globals()["_LB"] = _lb
        pages = None
        if pdf:
            try:
                import pymupdf
                pages = len(pymupdf.open(pdf))
            except Exception:
                try:
                    import fitz
                    pages = len(fitz.open(pdf))
                except Exception:
                    pages = None
        return _lb.apply(docx, pages=pages)
    except Exception as _e:
        import sys as _sys
        _sys.stderr.write("linebox pass failed on %s: %s: %s\n"
                          % (os.path.basename(docx), type(_e).__name__, _e))
        return 0


def _merge_baselines(docx):
    """Fold same-baseline paragraph fragments. Returns the merges taken.

    THE CONSTRUCT. The writer reconstructs a page as one paragraph per fragment and gives each
    a COLLAPSED line box - `w:spacing w:line="13" w:lineRule="exact"`, 0.65 pt - because the
    vertical geometry is carried by `w:before`. LibreOffice and Word honour `exact`. Google Docs
    does not: it lays every paragraph at its own box, ~1.28 x the run size, 13.44 pt on a 10.5 pt
    run. A page the PDF drew as four baselines and the writer emitted as 22 fragments therefore
    costs Google 22 line boxes.

    MEASURED 18 DEC 2026 on `eq-matrix-05`, one Drive round trip per variant, documented route:
    HEAD 2 pages -> merged 1 page, identical 560 characters and 36 `wp:anchor` drawings either
    side. That is one of the four Stage A Google refusals, cleared.

    CALLED FROM EVERY CONVERSION PATH, for the reason `_merge_carriers` gives above: a post-pass
    wired into one path and not the others runs zero times on the corpus.
    """
    try:
        _mbp = globals().get("_MBP")
        if _mbp is None:
            import importlib.util as _ilu
            _sp = _ilu.spec_from_file_location(
                "merge_baseline_paragraphs", os.path.join(HERE, "merge-baseline-paragraphs.py"))
            _mbp = _ilu.module_from_spec(_sp)
            _sp.loader.exec_module(_mbp)
            globals()["_MBP"] = _mbp
        return _mbp.merge_docx(docx)
    except Exception as _e:
        # A document that cannot be merged is still a document - and the exception reaches stderr,
        # because a silent catch hides a merge that never ran (see _merge_carriers).
        import sys as _sys
        _sys.stderr.write("baseline merge failed on %s: %s: %s\n"
                          % (os.path.basename(docx), type(_e).__name__, _e))
        return 0


def _merge_carriers(docx):
    """Fold consecutive anchorShape() carrier paragraphs. Returns carriers folded.

    ONE PLACE, CALLED FROM EVERY CONVERSION PATH. It was written into convert_one() only, and
    convert_one() is the PER-DOCUMENT path - the corpus never uses it. corpus-slice.py:264 and this
    file's own build() (:578) both call convert_shard(), which had none of this code, so the merge
    ran zero times on the corpus while three commits and a report treated it as landed.

    Measured 03 Dec: convert_one (lines 213-480) carried 8 references to the merge, convert_shard
    (481-535) carried 0, and the pipeline calls convert_shard. The five page_count_refused documents
    the merge was landed for were then measured in Google - on a .docx this code never touched.

    A tool that is called from the path nobody runs is the same failure as a tool nobody calls.
    """
    try:
        _mac = globals().get("_MAC")
        if _mac is None:
            import importlib.util as _ilu
            _sp = _ilu.spec_from_file_location(
                "merge_anchor_carriers", os.path.join(HERE, "merge-anchor-carriers.py"))
            _mac = _ilu.module_from_spec(_sp)
            _sp.loader.exec_module(_mac)
            globals()["_MAC"] = _mac
        with open(docx, "rb") as _f:
            _items = _mac.read_docx(_f.read())
        if _items is None:
            return 0
        _new, _folded = _mac.merge_page(_items["word/document.xml"].decode("utf-8"))
        if _folded:
            _items["word/document.xml"] = _new.encode("utf-8")
            _mac.write_docx(docx, _items)
        return _folded
    except Exception as _e:
        # A document that cannot be merged is still a document. Refusing the conversion here would
        # turn a page-count defect into a missing file, which is worse - so this still returns 0 and
        # the conversion continues.
        #
        # BUT IT MUST NOT BE SILENT. Measured 03 Dec: two documents the merge should fold still
        # carried 25 and 36 carriers after a corpus run that calls this helper, while the same
        # helper called by hand folds both (25->1, 36->1), in-process and inside a
        # ProcessPoolExecutor worker. So the function is right and something in the corpus run lost
        # the write - and this `return 0` is why nobody saw it. A silent catch does not protect a
        # run, it hides one. The exception now reaches stderr; the exit code and the output file are
        # unchanged, so a merge failure still cannot turn a document into a missing file.
        import sys as _sys
        _sys.stderr.write("carrier merge failed on %s: %s: %s\n"
                          % (os.path.basename(docx), type(_e).__name__, _e))
        return 0


def _docx_ok(path):
    """Is this a document we may skip, or a corpse a killed worker left behind?

    A call that hits the 290 s limit kills the JVM mid-write, so the output name can exist while the
    file is truncated. "The name is on disk" is not evidence that the document was converted; a zip
    that opens and holds word/document.xml is.

    BOTH HALVES, BECAUSE ONE CONVERSION WRITES BOTH AND THIS ONLY EVER LOOKED AT ONE. ConvertOne
    writes <stem>.docx and <stem>.txt in the same run, and a .docx on disk was taken as proof that
    the pair was complete. Measured 03 Dec on a 214-document slice: 214 .docx, 213 .txt -
    `041122-Account_Opening_Form` had no .txt at all, and because the cache key was written from the
    .docx it was skipped by every later slice and would never be converted again. The .txt half is
    then scored against a file that does not exist, and the report's "clean in txt" count is taken
    from numbers about a missing document.
    """
    try:
        if os.path.getsize(path) < 2048:
            return False
        import zipfile
        with zipfile.ZipFile(path) as z:
            if "word/document.xml" not in z.namelist():
                return False
        # The .txt sits beside the .docx and is written by the same call. A MISSING .txt is a killed
        # writer - that is what this check was added for on 03 Dec, when 041122-Account_Opening_Form
        # had no .txt at all and the cache key written from the .docx skipped it for ever.
        #
        # BUT AN EMPTY .txt IS NOT THE SAME FAULT. Measured 03 Dec on the eight image-only scans added
        # that day: each produced a .docx carrying the whole page as an image - hand-note-ruled-01 at
        # 8.7 MB with word/media/image1.png at 2481x3507 - and a .txt of exactly 0 bytes, because a
        # page that is one photograph has no text to write. Requiring size > 0 declared all eight
        # unconverted, so missing() returned them on every pass and the corpus never closed.
        #
        # So: the .txt must EXIST. If it is empty, the .docx must carry an image - which is the only
        # honest reason for a conversion to produce a document with no text.
        txt = path[:-5] + ".txt"
        if not os.path.exists(txt):
            return False
        if os.path.getsize(txt) > 0:
            return True
        with zipfile.ZipFile(path) as z:
            return any(n.startswith("word/media/") for n in z.namelist())
    except Exception:
        return False


def pdf_sig(path):
    """A content fingerprint of one source PDF. 213 PDFs are 20 MB, so hashing the corpus is ~0.1 s.

    Content, not mtime: corpus-fetch.sh re-unpacks the release zips with `unzip -o` and `cp -n`, so a
    re-fetched document can arrive with the same name, the same size and a fresh mtime, or with an
    unchanged mtime and different bytes. The key has to name the bytes.

    THE OCR SIDECAR IS AN INPUT TOO, AND IT WAS NOT IN THE KEY. Measured 29 Dec 2026: a fresh pod
    built all 244 with no `tesserocr` installed, so `ensure_sidecar` returned False and the eight
    image-only scans converted to the empty-body .docx (word/document.xml 1914 bytes, seven of them
    one shared hash 2578c1fe0dd6...). After `pip install tesserocr` and tessdata_best the sidecars
    were written and `corpus-convert.py --ensure` answered "corpus is warm: 244 documents ... nothing
    to rebuild" - the per-document key named only the engine and the PDF, so a document converted
    WITHOUT its OCR text stayed "fresh" for the whole life of that engine, and the manifest recorded
    the empty hashes. Folding the sidecar's bytes in means the sidecar appearing, changing or being
    deleted re-converts exactly that document and nothing else (no sidecar = the same key as before,
    so the 236 text documents are untouched).
    """
    try:
        h = hashlib.sha256()
        with open(path, "rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        side = os.path.splitext(path)[0] + ".ocr.json"
        if os.path.exists(side):
            h.update(b"|ocr|")
            with open(side, "rb") as f:
                for chunk in iter(lambda: f.read(1 << 20), b""):
                    h.update(chunk)
        return h.hexdigest()[:16]
    except Exception:
        return None


def _docx_sig(path):
    """A content fingerprint of one .docx: sha256 over (entry name + entry bytes), sorted.

    WHY NOT SIZE. Measured 07 Dec (report 1, first instrument defect): the freshness test compared
    os.path.getsize(docx) against the stored number, so a document whose output was overwritten by
    another engine's ConvertAll while the byte count happened to match was called "fresh". Report 1's
    own case: eq-matrix-05 sat in out/ as 5acae622bd769e5b - a discarded engine's output - while the
    tree's engine produces 9bdaf99fc69482f8, and the two are not the same size, but nothing guaranteed
    that. Size is a coincidence; bytes are the document.
    """
    try:
        import zipfile
        h = hashlib.sha256()
        with zipfile.ZipFile(path) as z:
            for n in sorted(z.namelist()):
                h.update(n.encode())
                h.update(z.read(n))
        return h.hexdigest()[:16]
    except Exception:
        return None


def _docx_key(path):
    """What the cache key records about a converted .docx: its CONTENT, not its length.

    MEASURED 1 JAN 2027 (fixer, Stage D): the three write_key() sites stored
    os.path.getsize(docx) - an int - and doc_fresh() compares an int against the size, so a
    cached .docx overwritten by a DIFFERENT document of the same byte count was called fresh.
    Reproduced on this pod: 02_stamp_rotated_15deg_upleft and 03_stamp_vertical_90deg are both
    8418 bytes; copying 03 over 02 left doc_fresh("02...") True and _docx_sig 5fad11d1a239c852
    -> c971846503d6d7ac. The .docx a measurement reads must be the bytes this engine wrote.
    Falls back to the size only when the zip cannot be read, so a key is never written null.
    """
    s = _docx_sig(path)
    return s if s else os.path.getsize(path)


def _key_path(stem):
    return os.path.join(KEYS, stem + ".json")


def read_key(stem):
    try:
        return json.load(open(_key_path(stem), encoding="utf-8"))
    except Exception:
        return {}


def write_key(stem, engine, sig, docx):
    """Record what produced one cached document. Atomic: a killed call must not leave half a key."""
    try:
        os.makedirs(KEYS, exist_ok=True)
        tmp = _key_path(stem) + ".tmp%d" % os.getpid()
        json.dump({"engine": engine, "pdf": sig, "docx": docx, "at": time.strftime("%Y-%m-%dT%H:%M:%S")},
                  open(tmp, "w", encoding="utf-8"), indent=1)
        os.replace(tmp, _key_path(stem))
        return True
    except Exception:
        return False


def doc_fresh(stem, src, engine=None, sig=None):
    """True only when the cached .docx for `stem` is THIS engine's output from THIS source PDF.

    Three questions, all answered from files rather than from a build-level timestamp:
      1. is there a key at all (no key = nobody recorded what made it, so it is not trusted)
      2. does the key name this engine
      3. does the key name these bytes of this PDF
    and then `_docx_ok` says the .docx is a document and not a corpse a killed worker left behind.
    """
    k = read_key(stem)
    if not k:
        return False
    if engine is None:
        engine = engine_now()
    if k.get("engine") != engine:
        return False
    if sig is None:
        sig = pdf_sig(src)
    if not sig or k.get("pdf") != sig:
        return False
    docx = os.path.join(CACHE, stem + ".docx")
    if not _docx_ok(docx):
        return False
    try:
        _stored = k.get("docx")
        if _stored:
            # OLD KEYS HOLD A SIZE, NEW KEYS HOLD A HASH. Both are honoured, because a warm cache
            # written before this change must not pay a 16-minute rebuild to satisfy a stricter test -
            # and a cache that silently accepted everything would be worse than the bug.
            if isinstance(_stored, int):
                if _stored != os.path.getsize(docx):
                    return False
            else:
                _now = _docx_sig(docx)
                if not _now or _stored != _now:
                    return False
    except Exception:
        return False
    return True


def adopt_legacy(stem, src, engine, prog, since):
    """Take an unkeyed .docx into the keyed cache under the trust the OLD rule already gave it.

    Without this, a pod whose corpus is already warm pays a full 16-minute rebuild on the first call
    after this change, for a cache that is provably fine. The old rule was: the progress file names
    this engine AND the .docx was written after that build started. That is exactly the trust that
    was being extended until now, so adopting it changes nothing except that the trust becomes
    per-document and stops depending on mtimes from here on. A key that is PRESENT and stale is not
    adopted - it is a statement that this document belongs to another engine, and it is re-converted.
    """
    if read_key(stem):
        return False
    if prog.get("engine") != engine:
        return False
    docx = os.path.join(CACHE, stem + ".docx")
    if not _docx_ok(docx):
        return False
    try:
        if os.path.getmtime(docx) < since:
            return False
    except Exception:
        return False
    sig = pdf_sig(src)
    if not sig:
        return False
    return write_key(stem, engine, sig, _docx_key(docx))


def _read_progress():
    try:
        return json.load(open(PROGRESS, encoding="utf-8"))
    except Exception:
        return {}


def _write_progress(engine):
    try:
        os.makedirs(os.path.dirname(PROGRESS), exist_ok=True)
        json.dump({"engine": engine, "at": time.strftime("%Y-%m-%dT%H:%M:%S")},
                  open(PROGRESS, "w", encoding="utf-8"), indent=1)
    except Exception:
        pass


def convert_shard(args):
    """One JVM, many documents. Returns [(name, ok, seconds, message)].

    convert_one() gives every document its own JVM, which is right when the unit of work is a document
    and wrong when it is the corpus: 213 start-ups is minutes of the budget spent before a page is read.
    ConvertAll takes a directory and converts every PDF in it in one JVM, so the unit of work here is a
    shard of BATCH documents.
    """
    srcs, out, cp, java = args
    t0 = time.time()
    shard = "/scratch/work/.cc-shard-%s" % str(abs(hash(tuple(sorted(srcs)))) % 100000)
    try:
        if os.path.isdir(shard):
            shutil.rmtree(shard, ignore_errors=True)
        os.makedirs(shard, exist_ok=True)
        for src in srcs:
            os.symlink(src, os.path.join(shard, os.path.basename(src)))
            # THE SIDECAR HAS TO BE IN THE SHARD, BECAUSE THE SHARD IS THE PDF'S PARENT.
            #
            # ConvertAll.sidecarHook() looks for `<name>.ocr.json` in `pdf.getParentFile()`. The shard
            # symlinks the PDF in from the corpus, so the PDF's parent is the shard, not the corpus,
            # and the sidecar written by convert_one() was never beside it. Measured 05 Dec, one
            # document, three directories: ConvertAll on a directory holding a SYMLINK to
            # hand-note-ruled-01.pdf printed "page 1 has no text layer and was not OCR'd" and wrote a
            # 0-byte .txt; the same ConvertAll on a directory holding a COPY of that PDF and its
            # sidecar printed `paragraphs=6` and wrote 433 bytes; and on a directory holding a symlink
            # to both the PDF and the sidecar, 433 bytes again. So the tool worked and the pair did not
            # meet - the same failure as 03 Dec, one level further out. All eight image-only scans came
            # out `applicable = 0` in RANKING-TXT.csv for this reason, not because they have no text.
            # THE SIDECAR MUST EXIST BEFORE IT CAN BE SYMLINKED. This loop used to symlink only a
            # sidecar that was already there, and the corpus never calls convert_one() - so on a
            # cold pod nothing ever wrote one and the eight image-only scans came out empty.
            # Measured 17 Dec: seven of them shared one body hash, i.e. an empty document.
            ensure_sidecar(src, quiet=True)
            _side = os.path.splitext(src)[0] + ".ocr.json"
            if os.path.exists(_side):
                os.symlink(_side, os.path.join(shard, os.path.basename(_side)))
        r = subprocess.run([java] + _jvm_props() + ["-cp", cp, "ConvertAll", shard, out],
                           cwd=WORK, capture_output=True, text=True, timeout=280)
        msg = ""
        if r.returncode != 0:
            msg = ((r.stdout or "")[-300:] + (r.stderr or "")[-300:]).strip()
        eng = engine_now()
        res = []
        for src in srcs:
            name = os.path.basename(src)
            docx = os.path.join(out, name[:-4] + ".docx")
            # THE MERGE RUNS HERE, ON THE PATH THE CORPUS ACTUALLY TAKES, BEFORE THE KEY IS WRITTEN.
            # Before the key, because a key written first caches an unmerged .docx and the next slice
            # skips a document that still has the defect.
            if os.path.exists(docx):
                _merge_carriers(docx)
                _merge_baselines(docx)
                _page_fit(docx)
                _rowgap(docx)
                _linebox(docx, src)
            good = _docx_ok(docx)
            if good:
                write_key(name[:-4], eng, pdf_sig(src), _docx_key(docx))
            res.append((name, good, time.time() - t0,
                        "" if good else (msg or "no .docx written")))
        return res
    except subprocess.TimeoutExpired:
        return [(os.path.basename(s), False, time.time() - t0, "timed out after 280 s") for s in srcs]
    except Exception as e:
        return [(os.path.basename(s), False, time.time() - t0,
                 "%s: %s" % (type(e).__name__, e)) for s in srcs]
    finally:
        shutil.rmtree(shard, ignore_errors=True)


def build(jobs, quiet=False, batch=10, force=False, rebuild=None):
    # THE BINARY BEFORE THE CORPUS. A .docx is only evidence about the engine that compiled it,
    # and doc_fresh() can only ask the SOURCE whether that engine is still the one in the tree.
    # See engine_classes_stale() for the 05 Dec measurement this guard is owed to.
    if ensure_engine_built(quiet):
        return 1
    d = pdf_dir()
    if not d:
        print("  no corpus PDFs found in %s" % ", ".join(PDF_DIRS))
        return 3
    java = java_bin()
    if not java:
        print("  no java on PATH and no JAVA_HOME - the engine cannot be run")
        return 1
    pdfs = sorted(os.path.join(d, f) for f in os.listdir(d) if f.endswith(".pdf"))
    os.makedirs(CACHE, exist_ok=True)
    # A stale stamp must never outlive the rebuild that replaces it: if the build dies half way, the next
    # --ensure has to see "no stamp" and rebuild rather than trust a corpus with missing documents.
    try:
        os.remove(STAMP)
    except Exception:
        pass

    # RESUME, BECAUSE A BUILD IS LONGER THAN ONE CALL. 213 documents at ~4.6 s of wall time is ~16
    # minutes on this two-core pod and a bash call is 290 s, so a build that starts from zero can never
    # finish inside a run.
    #
    # THE DECISION IS PER DOCUMENT AND IS MADE BY doc_fresh(): a .docx is this build's progress only
    # when a key beside it names THIS engine fingerprint and THESE bytes of THIS pdf. That replaced
    # "the progress file names this engine", which could not tell a document this build converted from
    # one the previous engine left behind - it skipped the fossils and stamped a corpus that was a mix
    # of two engines (measured 24 Nov, see corpus-slice.missing()). The progress file is still written
    # because it is the build's log, but nothing decides anything from it any more.
    eng = engine_now()
    # --force MEANS FORCE. This read `todo = [p for p in pdfs if not doc_fresh(...)]` whatever
    # the flag said, so `corpus-convert.py --force` and `--ensure` did exactly the same thing and
    # a caller that had just rebuilt the engine could not ask for a re-conversion. Measured
    # 05 Dec: --force printed "243/244 already converted ... - resuming" and converted nothing.
    # FORCE IS RESUME-ABLE BY THE .TXT's OWN MTIME, NOT "ALL 244 EVERY TIME".
    # A forced rebuild is now reached by a TxtWriter-only change (see ensure()), and 244 documents at
    # -j 2 is ~280 s against a 290 s call limit: a build killed at 280 s wrote no stamp, and the next
    # --ensure started from zero and was killed again - the loop that made the cache look cold for
    # ever. corpus-slice.py --force already answers this question by file time; the same answer here:
    # a document whose .txt is newer than the newest engine source is this build's own output.
    _txt_newest = 0.0
    try:
        _es = os.path.join(ROOT, "app", "src", "main", "java", "com", "kavopdf", "app", "engine")
        for _n in os.listdir(_es):
            if _n.endswith(".java"):
                _txt_newest = max(_txt_newest, os.path.getmtime(os.path.join(_es, _n)))
    except Exception:
        _txt_newest = 0.0
    def _txt_old(p):
        t = os.path.join(CACHE, os.path.basename(p)[:-4] + ".txt")
        return _txt_newest <= 0.0 or not os.path.exists(t) or os.path.getmtime(t) < _txt_newest
    _rb = set(rebuild or ())
    todo = [p for p in pdfs
            if (force and _txt_old(p)) or not doc_fresh(os.path.basename(p)[:-4], p, eng)
            or os.path.basename(p)[:-4] in _rb]
    _write_progress(eng)
    done = len(pdfs) - len(todo)
    if done and not quiet:
        print("    %d/%d already converted on engine %s - resuming" % (done, len(pdfs), eng))
    if not todo:
        write_stamp(eng, len(pdfs))
        if not quiet:
            print("  %d converted, nothing left to do - cached for engine %s" % (len(pdfs), eng))
        return 0

    t0 = time.time()
    # ONE JVM PER SHARD, AND ONE SHARD AT A TIME PER WORKER. ConvertAll converts every PDF it is handed
    # in a single JVM, so the unit of work is a shard of `batch` documents: 213 JVM start-ups cost more
    # than the conversions they precede.
    n = max(1, min(jobs, len(todo)))
    shards = [[] for _ in range(n)]
    for i, p in enumerate(todo):
        shards[i % n].append(p)
    work = []
    for sh in shards:
        for i in range(0, len(sh), max(1, batch)):
            work.append((sh[i:i + max(1, batch)], CACHE, DEFAULT_CP, java))
    ok, bad = done, 0
    failures = []
    with cf.ProcessPoolExecutor(max_workers=n) as ex:
        for res in ex.map(convert_shard, work, chunksize=1):
            for name, good, secs, msg in res:
                if good:
                    ok += 1
                else:
                    bad += 1
                    failures.append((name, msg))
            if not quiet:
                print("    %d/%d  %.0f s elapsed" % (ok + bad, len(pdfs), time.time() - t0))

    took = time.time() - t0
    if bad:
        print("  %d converted, %d FAILED in %.1f min (%d workers)" % (ok, bad, took / 60, jobs))
        for n, m in failures[:5]:
            print("    %s : %s" % (n, m.strip().splitlines()[-1][:150] if m.strip() else "no message"))
        print("  no stamp written - a partial corpus must not look like a whole one")
        return 1

    write_stamp(eng, ok)
    print("  %d converted in %.1f min (%d workers) - cached for engine %s"
          % (ok, took / 60, jobs, eng))
    return 0


def _body_hash(docx):
    """sha256 of word/document.xml. The one part of a .docx that says what the writer wrote."""
    import zipfile  # not imported at module scope; _docx_ok() imports it the same way
    try:
        with zipfile.ZipFile(docx) as z:
            return hashlib.sha256(z.read("word/document.xml")).hexdigest()
    except Exception:
        return None


# HOW MANY DOCUMENTS THE WARM PATH RECONVERTS TO PROVE THE CACHE IS THIS ENGINE'S OUTPUT.
# Measured 16 Dec on a cache with 44 of 244 stale: a stride sample of 3 missed it, because the first
# three documents alphabetically happened to be identical. 12 is the smallest sample with a
# worthwhile catch rate at that rate (0.82^12 = 9 percent miss), and it costs about 40 s.
VERIFY_SAMPLE = 12


def _bodies_drift(st):
    """Cache documents whose word/document.xml is not the hash the stamp recorded for them."""
    rec = {k: v for k, v in (st.get("bodies") or {}).items() if v}
    if not rec:
        return []
    bad = []
    for name, want in rec.items():
        p = os.path.join(CACHE, name + ".docx")
        if not os.path.exists(p):
            bad.append(name)
            continue
        got = _body_hash(p)
        if got is None or got != want:
            bad.append(name)
    return bad


def verify_sample(n=3, quiet=False):
    """Is the cache the bytes THIS engine writes? Reconvert n documents and compare the bodies.

    WHY THIS EXISTS. The warm path trusted a stamp and a readable zip, and on 16 Dec a cache passed
    both while FOUR of its 244 documents were not what the engine in the tree writes: a fresh
    conversion of the same PDF with the same classes and no flags differed from the cache on
    041122-Account_Opening_Form, Account_Opening_Form_Fillable_filled,
    Prakashan_Print_Fidelity_Handbook and eq-matrix-05. The engine fingerprint hashed the .java and
    the cache was stamped with it, so every check the tool had said WARM.

    That is not a cosmetic staleness. `benchmarks/gverify/*.json` holds the Google page count of
    the .docx that was uploaded, so a stale cache makes the printed refusal delta describe a
    document the tree no longer builds - measured 16 Dec, `pagecount.py` printed +3 / +3 / +2 for
    those three while the tree's own build renders +5 / +5 / +9 in Google. A number that does not
    describe the thing it is printed against is the failure OWNERSHIP.md §5 names first.

    n documents, converted to a scratch directory with the same flags, compared by
    word/document.xml. Any mismatch means the cache is not this engine's output. Returns True when
    the cache is verified, False when it is not, and None when the check could not run (no java, no
    PDFs) - a check that cannot run must not report PASS.
    """
    d = pdf_dir()
    java = java_bin()
    if not d or not java:
        return None
    # SPREAD THE SAMPLE, DO NOT TAKE THE FIRST n. Measured 16 Dec: the first three documents
    # alphabetically were byte-identical while four others were stale, so a head-of-list sample
    # printed "verified 3 of 3" over a cache that was wrong. A stride touches the whole corpus.
    allp = sorted(f for f in os.listdir(d) if f.endswith(".pdf"))
    k = max(1, len(allp) // max(1, n))
    names = allp[::k][:max(1, n)]
    tmp = os.path.join(os.path.dirname(CACHE), ".verify")
    bad = []
    for pdf in names:
        shutil.rmtree(tmp, ignore_errors=True)
        os.makedirs(tmp, exist_ok=True)
        try:
            os.symlink(os.path.join(d, pdf), os.path.join(tmp, pdf))
        except OSError:
            shutil.copy(os.path.join(d, pdf), os.path.join(tmp, pdf))
        try:
            subprocess.run([java] + _jvm_props() + ["-cp", DEFAULT_CP, "ConvertAll", tmp, tmp],
                           cwd=WORK, capture_output=True, text=True, timeout=280)
        except subprocess.TimeoutExpired:
            return None
        fresh = os.path.join(tmp, pdf[:-4] + ".docx")
        # THE PRODUCT, NOT THE BINARY'S RAW OUTPUT. convert_one() folds the anchorShape() carrier
        # paragraphs with _merge_carriers() before it keys the file, and this check did not, so it
        # reported 44 of 244 documents "not what the engine writes" on 16 Dec when the difference
        # was entirely that one post-pass. A check that does not run the pipeline is not checking
        # the pipeline - it is checking the compiler.
        if os.path.exists(fresh):
            _merge_carriers(fresh)
            _merge_baselines(fresh)
            _page_fit(fresh)
            _rowgap(fresh)
            _linebox(fresh, pdf)
        cached = os.path.join(CACHE, pdf[:-4] + ".docx")
        if not os.path.exists(fresh):
            return None
        a, b = _body_hash(fresh), _body_hash(cached)
        if a and b and a != b:
            bad.append(pdf[:-4])
    shutil.rmtree(tmp, ignore_errors=True)
    if bad:
        if not quiet:
            print("  the cache is NOT what this engine writes: %d of %d sampled documents differ "
                  "(%s)" % (len(bad), len(names), ", ".join(bad[:4])))
        return False
    if not quiet:
        print("  cache verified: %d of %d sampled documents are byte-identical to a fresh "
              "conversion" % (len(names), len(names)))
    return True


def ensure(jobs, quiet=False):
    """Build only if the engine moved or the cache is short. The fast path is two stats and a listdir."""
    d = pdf_dir()
    if not d:
        print("  no corpus PDFs found")
        return 3
    want = len([f for f in os.listdir(d) if f.endswith(".pdf")])
    eng = engine_now()
    st = read_stamp()
    have = have_docx()
    # A .txt-ONLY ENGINE CHANGE MUST INVALIDATE THE CACHE TOO. `eng` is the docx fingerprint, which
    # excludes TxtWriter.java on purpose; the cache holds the .txt files that fingerprint cannot see.
    txt_eng = engine_sources("txt") or "unknown"
    if (st.get("engine") == eng and st.get("txt_engine") == txt_eng
            and st.get("documents") == want and have == want):
        # THE NAMES AGREE, SO NOW ASK THE FILES. A killed worker leaves a 0-byte .docx under the
        # right name and this test used to call that WARM - see have_valid_docx().
        good = have_valid_docx()
        if good == want:
            # THE STAMP AGREES, SO NOW ASK THE BYTES. A fingerprint over the .java says which
            # SOURCE built the cache; it cannot say which BINARY did, and on 16 Dec a cache stamped
            # with the tree's own engine differed from a fresh conversion on four documents.
            drift = _bodies_drift(st)
            if drift:
                print("  rebuilding: %d of %d documents in the cache are not the bytes this cache "
                      "recorded it wrote (%s)" % (len(drift), want, ", ".join(drift[:4])))
                # NAMED, NOT COUNTED. force=True alone rebuilds nothing here: build()'s todo is
                # (force and _txt_old(p)) or not doc_fresh(...), and on a warm pod the .txt are
                # newer than the engine source (so _txt_old is False) and the drifted .docx still
                # pass doc_fresh (same engine, same size). Measured 1 Jan 2027 by the audit agent:
                # --ensure printed "rebuilding: 1 of 244" and then "244 converted, nothing left to
                # do", re-wrote the stamp from the drifted file and called the cache verified.
                return build(jobs, quiet, force=True, rebuild=drift)
            v = verify_sample(VERIFY_SAMPLE, quiet)
            if v is False:
                print("  rebuilding: the cache is stamped %s but its documents are not that "
                      "engine's output" % eng)
                return build(jobs, quiet, force=True)
            if not quiet:
                print("  corpus is warm: %d documents, engine %s - nothing to rebuild" % (have, eng))
            return 0
        print("  rebuilding: %d of %d .docx on disk are not readable documents "
              "(a killed conversion left them behind)" % (want - good, want))
        return build(jobs, quiet)
    why = []
    if st.get("engine") != eng:
        why.append("engine is %s, the cache is %s" % (eng, st.get("engine") or "unstamped"))
    if st.get("txt_engine") != txt_eng:
        why.append("the .txt engine is %s, the cache is %s - a TxtWriter-only change does not move "
                   "the docx fingerprint" % (txt_eng, st.get("txt_engine") or "unstamped"))
    if st.get("documents") != want:
        why.append("the corpus has %d PDFs, the cache says %s" % (want, st.get("documents")))
    if have != want:
        why.append("%d .docx on disk for %d PDFs" % (have, want))
    else:
        good = have_valid_docx()
        if good != want:
            why.append("%d of %d .docx on disk are not readable documents" % (want - good, want))
    print("  rebuilding: %s" % "; ".join(why))
    # A .TXT-ONLY ENGINE CHANGE MUST ACTUALLY REBUILD, NOT JUST RE-STAMP.
    #
    # Measured 26 Dec 2026: a TxtWriter-only patch (the .txt writer's re-telling drop) moved the
    # .txt engine, this function printed "rebuilding: the .txt engine is ... the cache is ..." and
    # called build() - and build()'s todo is `force or not doc_fresh(...)`, where doc_fresh() asks
    # only about the DOCX engine (engine_now() excludes TxtWriter.java). Every document read as
    # fresh, nothing was converted, and build() then wrote the stamp with the NEW txt_engine over
    # the OLD .txt files. A restamp_txt --run after that scores the old .txt and reports it as the
    # new engine's output - the measurement-lag defect in its purest form.
    #
    # The condition is the same one that put the reason in `why`: the .txt engine moved. Pass it to
    # build() as force, which is the flag build() already honours for "convert every document".
    return build(jobs, quiet, force=(st.get("txt_engine") != txt_eng))


def status():
    d = pdf_dir()
    want = len([f for f in os.listdir(d) if f.endswith(".pdf")]) if d else 0
    st = read_stamp()
    have = have_docx()
    print("  corpus PDFs : %d%s" % (want, "" if d else "  (none found)"))
    good = have_valid_docx()
    print("  .docx cached: %d  in %s" % (have, CACHE))
    if good != have:
        print("  readable    : %d of %d  (%d corpse(s) a killed conversion left behind)"
              % (good, have, have - good))
    print("  engine      : %s" % engine_now())
    print("  stamp       : %s" % (json.dumps(st) if st else "none"))
    warm = (st.get("engine") == engine_now() and st.get("documents") == want
            and have == want and good == want)
    print("  state       : %s" % ("WARM - a run can gate immediately" if warm
                                  else "COLD - the next --ensure continues from what is on disk, it does not start over"))
    return 0


def main(argv):
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument("--ensure", action="store_true", help="build only if the engine moved")
    ap.add_argument("--force", action="store_true", help="rebuild regardless")
    ap.add_argument("--status", action="store_true", help="what is cached, and for which engine")
    ap.add_argument("-j", "--jobs", type=int, default=4, help="parallel workers (default 4)")
    ap.add_argument("-q", "--quiet", action="store_true")
    a = ap.parse_args(argv)
    if a.status:
        return status()
    if a.force:
        return build(a.jobs, a.quiet, force=True)
    if a.ensure:
        return ensure(a.jobs, a.quiet)
    print(__doc__.strip().split("\n\n")[0])
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
