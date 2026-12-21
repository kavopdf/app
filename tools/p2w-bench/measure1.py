#!/usr/bin/env python3
"""measure1.py - measure ONE document on the engine that is in the tree right now.

WHY THIS EXISTS
  p2w.py measures the corpus and skips every document that already has a result for the bytes on
  disk, so it cannot re-measure one document after an engine change without --force (the whole
  corpus). A bisect over the engine history needs the opposite: convert one PDF with the tree as it
  stands, score it against its source, print the number, and stop. That is this script.

  It deletes nothing, writes only under /scratch/work/measure1, and does not touch RANKING.csv or
  DIST.

USAGE
  python3 tools/p2w-bench/measure1.py 41_coloured_headings_white_bg
  python3 tools/p2w-bench/measure1.py <doc> [<doc> ...] [--keep-docx DIR]
"""
import os
import shlex
import shutil
import subprocess
import sys
import importlib.util

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
ENG = os.path.join(ROOT, "tools", "engine-verify")
CP = "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"
JAVA = "/scratch/work/.p2w-jdk/jdk/bin/java"
CORPUS = "/scratch/work/p2w/corpus"
WORK = "/scratch/work/measure1"
# An arm is a system property (ENGINE-FLAGS.md), and this tool could not pass one: a run that
# wanted to measure a flag had to convert by hand. P2W_JAVA_OPTS="-Dp2w.pitchbox=1.15" and this
# tool converts with that arm; unset, it measures the tree as it stands.
JAVA_OPTS = shlex.split(os.environ.get("P2W_JAVA_OPTS", ""))


def load_p2w():
    spec = importlib.util.spec_from_file_location(
        "p2w", os.path.join(ROOT, "benchmarks", "p2w.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def convert(pdf, outdir):
    """PDF -> .docx with the engine as built. One document, its own input dir."""
    d = os.path.join(WORK, "in", os.path.basename(pdf)[:-4])
    shutil.rmtree(d, ignore_errors=True)
    os.makedirs(d, exist_ok=True)
    os.symlink(pdf, os.path.join(d, os.path.basename(pdf)))
    # THE OCR SIDECAR HAS TO COME TOO, OR EVERY BISECT OF AN OCR-RELATED COMMIT IS A FALSE NEGATIVE.
    # ConvertAll.sidecarHook() looks for `<name>.ocr.json` in the PDF's parent directory, and the real
    # pipeline (corpus-convert.py:convert_shard) symlinks it in beside the PDF. This tool symlinked
    # only the PDF, so the eight image-only scans converted with NO text layer and the engine's
    # transcript path never ran. Measured 20 Dec 2026, two builds of the same engine on the four scans
    # 6179d975b moved: this tool printed 14.23 / 1.39 / 0.90 / 0.23 on BOTH builds - "no difference,
    # commit innocent" - while the pipeline's own conversion showed 13.88 / 1.06 / 0.84 / 0.17 on the
    # parent and 14.23 / 1.39 / 0.90 / 0.23 on the commit. The answer was in the sidecar.
    _side = os.path.splitext(pdf)[0] + ".ocr.json"
    if os.path.exists(_side):
        os.symlink(_side, os.path.join(d, os.path.basename(_side)))
    r = subprocess.run([JAVA, "-cp", CP] + JAVA_OPTS + ["ConvertAll", d, outdir],
                       cwd=ENG, capture_output=True, text=True, timeout=280)
    dx = os.path.join(outdir, os.path.basename(pdf)[:-4] + ".docx")
    if not os.path.exists(dx):
        print("CONVERT FAILED rc=%s %s %s" % (r.returncode, r.stdout[-300:], r.stderr[-300:]))
        return None
    # THE THREE POST-PASSES, OR THIS TOOL CONVERTS A DOCUMENT THE PIPELINE NEVER MAKES.
    #
    # corpus-convert.py runs these three immediately after ConvertAll returns, at :485-487
    # (convert_one) and again at :989-991 (convert_shard), and _page_fit's own comment at :518
    # says "CALLED FROM EVERY CONVERSION PATH". This tool is a conversion path and called none of
    # them, so it measured a document the pipeline does not produce.
    #
    # MEASURED 21 DEC on 322_mutual_fund_factsheet, one engine:
    #   raw ConvertAll output      word/document.xml 65580dffb2d741e2...   share5  0.00
    #   + _merge_carriers (6)      -> 48c802cb3e627779...
    #   + _merge_baselines (1)     -> 9cff75fae04cc348...
    #   + _page_fit (0)            -> 9cff75fae04cc348...
    #   the pipeline's cache       word/document.xml 9cff75fae04cc348...   share5  7.04
    # Two post-passes turn this tool's document into the pipeline's byte for byte, and 0.00 into
    # 7.04. Surveyed across the corpus: 42 of the 228 documents that have a cached pipeline .docx
    # (18.4%) differ, and 186 are byte-identical either way.
    #
    # This matters because measure1.py is what the pipeline bisects the engine with - its header
    # says so. A bisect conclusion drawn on any of those 42 documents was drawn on the wrong
    # document. The import is by path because corpus-convert.py has a hyphen in its name and its
    # main() is guarded, so importing it runs no conversion.
    try:
        _spec = importlib.util.spec_from_file_location(
            "corpus_convert", os.path.join(HERE, "corpus-convert.py"))
        _cc = importlib.util.module_from_spec(_spec)
        _spec.loader.exec_module(_cc)
        _cc._merge_carriers(dx)
        _cc._merge_baselines(dx)
        _cc._page_fit(dx)
        # THE FOURTH PASS, DORMANT UNLESS P2W_ROWGAP=1 - the same call corpus-convert.py makes
        # at all three of its conversion paths. A tool that runs three of four post-passes
        # measures a document the pipeline does not make, which is the defect this file's
        # post-pass block was written to close.
        _moved = _cc._rowgap(dx)
        if _moved:
            print("ROWGAP %d table(s) rewritten" % _moved)
        # THE FIFTH PASS, DORMANT UNLESS P2W_LINEBOX=1. Same reason as the fourth: a bisect must
        # measure the document the pipeline makes, not the engine's raw output.
        _nbox = _cc._linebox(dx, pdf)
        if _nbox:
            print("LINEBOX %d paragraph(s) rewritten" % _nbox)
    except Exception as e:
        # A SILENT CATCH HERE WOULD HIDE THE VERY BUG THIS FIXES - say so and fail loudly, because
        # a document without its post-passes is a different document and the score is not this
        # engine's.
        print("POST-PASS FAILED %s: %s" % (type(e).__name__, e))
        return None
    return dx


def main(argv):
    keep = None
    if "--keep-docx" in argv:
        i = argv.index("--keep-docx")
        keep = argv[i + 1]
        del argv[i:i + 2]
        os.makedirs(keep, exist_ok=True)
    outdir = keep or os.path.join(WORK, "out")
    os.makedirs(outdir, exist_ok=True)
    p2w = load_p2w()
    rc = 0
    for doc in argv:
        pdf = os.path.join(CORPUS, doc + ".pdf")
        if not os.path.exists(pdf):
            print("%-40s NO PDF" % doc)
            rc = 2
            continue
        dx = convert(pdf, outdir)
        if not dx:
            rc = 2
            continue
        m = p2w.measure_doc(pdf, dx)
        if "error" in m:
            print("%-40s ERROR %s" % (doc, m["error"]))
            rc = 2
            continue
        print("%-42s share5 %7.2f  share10 %7.2f  median %6.2f  max %7.2f  %s/%s  recall %.2f"
              % (doc, m["share5"], m["share10"], m["median_pt"], m["max_pt"],
                 m["signature"], m["problem"], m.get("text_recall", 0)), flush=True)
    return rc


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
