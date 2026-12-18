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


def one(stem, jbin, outdir):
    pdf = os.path.join(CORPUS, stem + ".pdf")
    cached = os.path.join(CACHE, stem + ".docx")
    if not os.path.exists(pdf):
        return stem, None, "no source pdf in %s" % CORPUS
    if not os.path.exists(cached):
        return stem, None, "no .docx in the cache"
    d = tempfile.mkdtemp(prefix="cvb-", dir=outdir)
    try:
        r = subprocess.run([jbin, "-cp", CP, "ConvertOne", pdf, d],
                           cwd=EV, capture_output=True, text=True, timeout=600)
        built = os.path.join(d, stem + ".docx")
        if not os.path.exists(built):
            return stem, None, "convert failed: %s" % (r.stderr.strip().splitlines() or ["?"])[-1][:120]
        a, b = docxml(cached), docxml(built)
        return stem, (a, b, paras(cached), paras(built)), None
    finally:
        shutil.rmtree(d, ignore_errors=True)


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
        with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, a.jobs)) as ex:
            for stem, res, why in ex.map(lambda s: one(s, jbin, outdir), stems):
                if why:
                    failed.append((stem, why))
                    print("  ?? %-45s %s" % (stem, why))
                    continue
                was, now, pw, pn = res
                if was == now:
                    same += 1
                else:
                    moved.append((stem, was, now, pw, pn))
                    print("  MOVED %-42s cache %s (%s p)  build %s (%s p)"
                          % (stem, was[:12], pw, now[:12], pn))
    finally:
        shutil.rmtree(outdir, ignore_errors=True)

    print("\n%d of %d rebuild to the bytes in the cache; %d do not; %d could not be built"
          % (same, len(stems), len(moved), len(failed)))
    if moved:
        print("\nA row whose engine stamp matches but whose bytes do not is NOT current:")
        print("the store measured a document this tree does not produce. Re-measure it, and say so")
        print("in the report - do not read the old verdict as a fact about the tree.")
    return 1 if moved else 0


if __name__ == "__main__":
    sys.exit(main())
