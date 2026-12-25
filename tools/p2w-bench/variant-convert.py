"""Convert a set of PDFs through several engine variants in parallel and keep each variant's .docx for comparison."""
import os, sys, shutil, subprocess, hashlib, zipfile, json
from concurrent.futures import ThreadPoolExecutor

ROOT = "/scratch/work/CS"
WORK = os.path.join(ROOT, "tools", "engine-verify")
CP = "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"
PDF_DIR = "/scratch/work/p2w/corpus"
# A FLAG IS NOT AN OUTPUT DIRECTORY, AND THIS TOOL USED TO THINK IT WAS.
#
# `OUT = sys.argv[1]` with no guard means `variant-convert.py --help` - which is how every
# self-check, every shell completion and every person asks a tool what it does - creates a
# directory named `--help` and converts the WHOLE corpus into it. Measured 23 Dec 2026: the
# repository carries `tools/engine-verify/--help/` with 488 tracked files in it (244 .docx and
# 244 .txt), and the .docx in it were rewritten again this run by a `--plan` pass. That is 67 MB
# of engine output committed as if it were source, growing on every run that asks the tool for
# help, and nothing in the pipeline reads it.
#
# So: refuse anything that starts with `-` as an output directory, and answer `--help` with the
# usage line instead of doing work. A tool that does its job when asked what it does is not
# convenient, it is expensive.
if len(sys.argv) > 1 and sys.argv[1].startswith("-"):
    sys.stderr.write("usage: variant-convert.py <output-directory>\n")
    sys.stderr.write("       converts every corpus PDF into <output-directory>; "
                     "it does not answer flags, and a flag is not a directory.\n")
    raise SystemExit(2)
OUT = sys.argv[1] if len(sys.argv) > 1 else "/scratch/work/variant/out"
JAVA = "/scratch/work/.p2w-jdk/jdk/bin/java"
# THE FLAG IS PART OF THE ARM. An arm that cannot carry its own -D flags is not an arm: the
# engine reads every construct off System.getProperty, so the props ARE the change and the
# compiled classes are identical between HEAD and the arm. Added 16 Dec by the fixer run.
PROPS = [t for t in os.environ.get("P2W_PROPS", "").split() if t.startswith("-D")]

os.makedirs(OUT, exist_ok=True)
pdfs = sorted(f for f in os.listdir(PDF_DIR) if f.endswith(".pdf"))
todo = [f for f in pdfs if not os.path.exists(os.path.join(OUT, f[:-4] + ".docx"))]
print("total", len(pdfs), "todo", len(todo), flush=True)

N = 8
shards = [[] for _ in range(N)]
for i, f in enumerate(todo):
    shards[i % N].append(f)

# THE SIDECAR, WHICH THIS TOOL NEVER LINKED INTO ITS SHARD.
#
# ConvertAll reads `<name>.ocr.json` beside the PDF for the image-only scans. corpus-convert
# symlinks it into the shard (:1049-1064); this tool did not, so the eight image-only documents
# came out of an arm build as EMPTY documents while the product carries their OCR text.
# Measured 25 Dec 2026: with the post-pass chain fixed the arm build matched the product on 236
# of 244 and the remaining 8 were exactly the hand-note-* / scan-* scans.
_spec0 = __import__("importlib.util", fromlist=["util"]).spec_from_file_location(
    "_cc0", os.path.join(ROOT, "tools/p2w-bench/corpus-convert.py"))
_cc0 = __import__("importlib.util", fromlist=["util"]).module_from_spec(_spec0)
_spec0.loader.exec_module(_cc0)
for _f in todo:
    try:
        _cc0.ensure_sidecar(os.path.join(PDF_DIR, _f), quiet=True)
    except Exception:
        pass

def run_shard(k):
    files = shards[k]
    if not files:
        return (k, 0, "empty")
    shard = "/scratch/work/.vc-shard-%d" % k
    shutil.rmtree(shard, ignore_errors=True)
    os.makedirs(shard, exist_ok=True)
    for f in files:
        os.symlink(os.path.join(PDF_DIR, f), os.path.join(shard, f))
        _side = os.path.join(PDF_DIR, os.path.splitext(f)[0] + ".ocr.json")
        if os.path.exists(_side):
            os.symlink(_side, os.path.join(shard, os.path.basename(_side)))
    try:
        r = subprocess.run([JAVA] + PROPS + ["-cp", CP, "ConvertAll", shard, OUT],
                           cwd=WORK, capture_output=True, text=True, timeout=270)
        return (k, r.returncode, (r.stdout or "")[-200:] + (r.stderr or "")[-300:])
    except subprocess.TimeoutExpired:
        return (k, 124, "timeout")

with ThreadPoolExecutor(max_workers=N) as ex:
    for res in ex.map(run_shard, range(N)):
        print("shard", res[0], "rc", res[1], res[2][:120].replace("\n", " "), flush=True)

# THE PRODUCT IS NOT THE BINARY'S RAW OUTPUT. corpus-convert.py folds the anchorShape() carrier
# paragraphs with _merge_carriers() before it keys a file, and this tool did not - so an arm built
# here differs from the corpus the gate scores on 44 of 244 documents, and a page count measured on
# it is not the product's page count. Measured 16 Dec: 041122-Account_Opening_Form is 12 Google
# pages as the pipeline ships it and 14 as raw ConvertAll writes it. Run the same pass.
import importlib.util as _ilu
_spec = _ilu.spec_from_file_location("_cc", os.path.join(ROOT, "tools/p2w-bench/corpus-convert.py"))
_cc = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_cc)
_folded = 0
_merged = 0
_fitted = 0
# ONLY THE FILES THIS RUN CONVERTED. The loop below used to walk every .docx in OUT, so a second
# run into an existing directory re-ran all five passes over documents the JVM had not just written
# - and _page_fit is NOT a fixed point when its gate has to render. Measured 25 Dec 2026, this slot:
# a re-run into a populated OUT directory (todo 0, "carriers 0, baselines 0, page_fit 0") changed
# 2 of 244 documents' word/document.xml - 041122-Account_Opening_Form and
# Account_Opening_Form_Fillable_filled, the two whose _fit_costs has to render to decide. Both went
# off the gverify store record (c96e09a7 / 81418e8f) to 4592bd80 / fe2836f0, and the tool's own
# store comparison then read "identical 242, differ 2" where the fresh build is identical 244 of 244.
# An arm measurement is only worth its output directory, so the passes are scoped to `todo` - the
# files the JVM wrote in this run, which is what corpus-convert.py does for its own shard.
_this_run = set(f[:-4] + ".docx" for f in todo)
for _f in sorted(os.listdir(OUT)):
    if _f.endswith(".docx") and _f in _this_run:
        _p = os.path.join(OUT, _f)
        _folded += _cc._merge_carriers(_p) or 0
        # AND THE BASELINE MERGE, THE SECOND POST-PASS corpus-convert RUNS AND THIS TOOL DID NOT.
        #
        # Measured 25 Dec 2026, this slot: variant-convert folded the carriers and stopped, so an
        # arm build was the product on 210 of 244 documents and a DIFFERENT document on 34 of them.
        # The 25 Dec 00:4x run measured its "HEAD build on the 44" from this path and reported
        # eq-matrix-05 as a Google page-count refusal at HEAD (2 pages for 1). It is not: the arm
        # build's document.xml is ee5b0b00, the product's is 043dbb48 (the store record of 23 Dec,
        # 1 page), and _merge_baselines on the arm build reproduces 043dbb48 byte for byte.
        # A page count measured on this path is not the product's page count.
        _merged += _cc._merge_baselines(_p) or 0
        # THE OTHER THREE OF THE FIVE. corpus-convert runs carriers, baselines, page_fit, rowgap
        # and linebox (corpus-convert.py:1081-1085). Missing page_fit left 3 more documents
        # different from the product; rowgap and linebox are dormant unless P2W_ROWGAP /
        # P2W_LINEBOX are set, and when they are set the arm must run them too.
        _fitted += _cc._page_fit(_p) or 0
        _cc._rowgap(_p)
        _cc._linebox(_p, os.path.join(PDF_DIR, _f[:-5] + ".pdf"))
print("carriers folded:", _folded, "baselines merged:", _merged,
      "page_fit shaved:", _fitted, flush=True)

have = len([f for f in os.listdir(OUT) if f.endswith(".docx")])
print("converted", have, "of", len(pdfs), flush=True)

# THE ARM BUILD WAS NEVER COMPARED WITH THE PRODUCT, AND TWO RUNS WERE SPENT ON A DIFFERENCE THAT
# WAS A STALE OUTPUT DIRECTORY.
#
# This tool skips any .docx already in OUT (see `todo` at the top), and _page_fit is a fixed point -
# run it twice and the second call returns (0,0,0). So a directory that is not new is permanent: a
# file left there by an earlier engine, or by an earlier arm, is measured as if it were this build.
# Measured 25 Dec 2026: the committed tools/engine-verify/--help/ is 55 of 244 stale against the
# gverify store, and the 09:36 measurement attempt reported "a fresh variant-convert build differs
# from the product on 1 of 244" - a difference that does not reproduce: a clean run of this tool
# with no props matches the store's docxml on 244 of 244.
#
# The product's own bytes are the committed store: benchmarks/gverify/<stem>.json `docxml`. Comparing
# against it is what makes an arm measurement mean anything, so this prints the number instead of
# leaving it to be inferred. It reads only the store - no engine, no renderer.
try:
    import json as _json
    _store = os.path.join(ROOT, "benchmarks", "gverify")
    _same = _diff = _nostore = 0
    _diffnames = []
    for _f in sorted(os.listdir(OUT)):
        if not _f.endswith(".docx"):
            continue
        _sp = os.path.join(_store, _f[:-5] + ".json")
        if not os.path.exists(_sp):
            _nostore += 1
            continue
        try:
            _want = (_json.load(open(_sp, encoding="utf-8")) or {}).get("docxml")
        except Exception:
            _want = None
        if not _want:
            _nostore += 1
            continue
        try:
            _z = zipfile.ZipFile(os.path.join(OUT, _f))
            _got = hashlib.sha256(_z.read("word/document.xml")).hexdigest()
        except Exception:
            _diff += 1
            _diffnames.append(_f[:-5])
            continue
        if _got == _want:
            _same += 1
        else:
            _diff += 1
            _diffnames.append(_f[:-5])
    print("store docxml: identical %d, differ %d, no store record %d" % (_same, _diff, _nostore),
          flush=True)
    if _diff:
        print("  differ from the product:", ", ".join(_diffnames[:10]),
              ("... and %d more" % (len(_diffnames) - 10)) if len(_diffnames) > 10 else "",
              flush=True)
except Exception as _e:
    print("store comparison skipped: %s: %s" % (type(_e).__name__, _e), flush=True)
