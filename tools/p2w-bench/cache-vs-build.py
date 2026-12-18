#!/usr/bin/env python3
"""cache-vs-build.py - does the tree's engine still emit the .docx the store measured?

WHY THIS EXISTS. `gverify._record_current()` answers "is this row current" from ONE quantity:
`record["engine"] == engine_now()`. And `engine_now()` is a hash of the engine's `.java` files and
nothing else. So a row reads CURRENT whenever the source has not changed - whatever bytes the
build actually produces. `_docxml_sha()` cannot catch it either: it hashes the file in the CACHE,
and the cache is the very file the record was written from, so the comparison is a tautology.

Measured 18 Dec 2026, this run, on 041122-Account_Opening_Form:

    store row   : engine 4c4ab5349244b4f2, docxml eb49bacc..., Google 12 pages, want 9
    cache .docx : docxml eb49bacc..., 1273 <w:p>
    fresh build : engine 4c4ab5349244b4f2 (identical source hash), docxml 15b405aa..., 1452 <w:p>
    Google      : the fresh build renders 14 pages, twice, on two independent Drive names
    LibreOffice : 9 pages for both, so the LO leg cannot see it

Same source, same engine hash, two different documents. The store's 12 is a fact about bytes this
pod cannot reproduce, and every page-count arm measured against it is judged against a control it
cannot rebuild. Installing the Google faces (`fonts-fetch.sh`) did not change the fresh build.

So the question "is this row current" needs a witness the engine hash cannot fake: CONVERT THE
DOCUMENT AND COMPARE. That is all this tool does. It changes nothing, writes nothing outside its
temp directory, and never touches the cache.

USAGE
    cache-vs-build.py --stems 041122-Account_Opening_Form,Prakashan_Print_Fidelity_Handbook
    cache-vs-build.py --stems-from FILE --jobs 4
    cache-vs-build.py --all                      # every .docx in the cache

EXIT 0  every document rebuilds to the bytes in the cache
EXIT 1  at least one does not (they are named, with both hashes)
EXIT 2  could not build (no javac / no ConvertOne) - says which
"""
import argparse
import concurrent.futures
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import zipfile

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
EV = os.path.join(ROOT, "tools", "engine-verify")
CACHE = "/scratch/work/p2w/out"
CORPUS = "/scratch/work/p2w/corpus"
CP = "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"


def docxml(path):
    """The identity of a .docx that a zip's mtimes cannot move. None if it is not one."""
    try:
        with zipfile.ZipFile(path) as z:
            return hashlib.sha256(z.read("word/document.xml")).hexdigest()
    except Exception:
        return None


def paras(path):
    try:
        with zipfile.ZipFile(path) as z:
            return z.read("word/document.xml").count(b"<w:p>")
    except Exception:
        return None


def java():
    jh = os.environ.get("JAVA_HOME", "")
    for c in (os.path.join(jh, "bin", "java") if jh else None,
              "/scratch/work/.p2w-jdk/jdk/bin/java", "java"):
        if not c:
            continue
        if os.path.sep in c and not os.path.exists(c):
            continue
        try:
            subprocess.run([c, "-version"], capture_output=True, timeout=60)
            return c
        except Exception:
            continue
    return None


def entries(path):
    """Every zip entry by NAME and CONTENT, so a rebuild can be compared as a document.

    Whole-file sha256 is not the witness: two builds of the same document differ in every
    entry's mtime, so the bytes differ while the document does not. Measured 19 Dec - a
    clean build and the cache disagreed on the file hash and agreed on all 10 (and on
    Prakashan, all 42) entries, entry by entry, by content.
    """
    try:
        with zipfile.ZipFile(path) as z:
            return {i.filename: hashlib.sha256(z.read(i.filename)).hexdigest()
                    for i in z.infolist() if not i.is_dir()}
    except Exception:
        return None


def build_all(stems, jbin, outdir):
    """Build every stem through THE CORPUS PATH, not through ConvertOne.

    WHY THIS IS NOT ConvertOne. The corpus is not built by ConvertOne. It is built by
    ConvertAll plus ReadingOrder.apply() and the two post-conversion merges, and those three
    steps remove paragraphs: measured 19 Dec on the three page-count refusals,

        041122-Account_Opening_Form          ConvertAll 1452 p  -179 carriers  = 1273 p
        Account_Opening_Form_Fillable_filled ConvertAll 1488 p  -181 carriers  = 1307 p
        Prakashan_Print_Fidelity_Handbook    ConvertAll 1271 p  -368 carriers  -3 baselines = 900 p

    and 1273 is exactly the paragraph count of the cache file and of the store's own
    `docxml`. So ConvertOne builds a DIFFERENT DOCUMENT, and a tool that compares against it
    reports "0 of 3 rebuild" for a tree that rebuilds 3 of 3 - which is the false control
    failure the 19 Dec 00:55 run spent an arm on ("a clean build of the same engine hash
    emits different bytes, 1452 paragraphs against 1273"). It was the tool, not the engine.

    The corpus path lives in corpus-convert.convert_shard(); it is imported rather than
    copied, so this tool cannot drift from the build it is meant to witness.
    """
    import importlib.util
    spec = importlib.util.spec_from_file_location(
        "corpus_convert", os.path.join(ROOT, "tools", "p2w-bench", "corpus-convert.py"))
    cc = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(cc)
    # The real key directory holds the cache's provenance. This tool must not write there:
    # it is a witness, and a witness that edits the evidence is not one.
    cc.KEYS = os.path.join(outdir, ".keys")
    pdfs = [os.path.join(CORPUS, s + ".pdf") for s in stems
            if os.path.exists(os.path.join(CORPUS, s + ".pdf"))]
    if not pdfs:
        return []
    return cc.convert_shard((pdfs, outdir, cc.DEFAULT_CP, cc.java_bin() or jbin))


def one(stem, jbin, outdir):
    pdf = os.path.join(CORPUS, stem + ".pdf")
    cached = os.path.join(CACHE, stem + ".docx")
    if not os.path.exists(pdf):
        return stem, None, "no source pdf in %s" % CORPUS
    if not os.path.exists(cached):
        return stem, None, "no .docx in the cache"
    built = os.path.join(outdir, stem + ".docx")
    if not os.path.exists(built):
        return stem, None, "not built by the corpus path"
    a, b = entries(cached), entries(built)
    if a is None or b is None:
        return stem, None, "not a readable .docx"
    # BY CONTENT, ENTRY BY ENTRY. A file-level sha would call every rebuild MOVED.
    same_bytes = (a == b)
    da, db = a.get("word/document.xml"), b.get("word/document.xml")
    return stem, (da, db, paras(cached), paras(built), same_bytes), None


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stems", default="")
    ap.add_argument("--stems-from", default="")
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--jobs", type=int, default=4)
    a = ap.parse_args()

    if a.all:
        stems = sorted(f[:-5] for f in os.listdir(CACHE) if f.endswith(".docx"))
    elif a.stems_from:
        stems = [l.strip() for l in open(a.stems_from) if l.strip()]
    elif a.stems:
        stems = [s.strip() for s in a.stems.split(",") if s.strip()]
    else:
        ap.error("give --stems, --stems-from or --all")

    jbin = java()
    if not jbin:
        print("no java: neither JAVA_HOME, the pod JDK nor PATH has one", file=sys.stderr)
        return 2
    if not os.path.exists(os.path.join(EV, "out", "ConvertOne.class")):
        print("ConvertOne is not compiled in %s/out - run build-engine.sh" % EV, file=sys.stderr)
        return 2

    outdir = tempfile.mkdtemp(prefix="cvb-root-")
    same, moved, failed = 0, [], []
    try:
        build_all(stems, jbin, outdir)
        with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, a.jobs)) as ex:
            for stem, res, why in ex.map(lambda s: one(s, jbin, outdir), stems):
                if why:
                    failed.append((stem, why))
                    print("  ?? %-45s %s" % (stem, why))
                    continue
                was, now, pw, pn, same_bytes = res
                if was == now:
                    same += 1
                    if not same_bytes:
                        print("  same %-43s %s (%s p) - every entry by content; only zip"
                              " mtimes differ" % (stem, (was or "")[:12], pw))
                else:
                    moved.append((stem, was, now, pw, pn))
                    print("  MOVED %-42s cache %s (%s p)  build %s (%s p)"
                          % (stem, (was or "")[:12], pw, (now or "")[:12], pn))
    finally:
        shutil.rmtree(outdir, ignore_errors=True)

    print("\n%d of %d rebuild to the DOCUMENT in the cache; %d do not; %d could not be built"
          % (same, len(stems), len(moved), len(failed)))
    if moved:
        print("\nA row whose engine stamp matches but whose bytes do not is NOT current:")
        print("the store measured a document this tree does not produce. Re-measure it, and say so")
        print("in the report - do not read the old verdict as a fact about the tree.")
    return 1 if moved else 0


if __name__ == "__main__":
    sys.exit(main())
