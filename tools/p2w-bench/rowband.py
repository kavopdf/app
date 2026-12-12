#!/usr/bin/env python3
"""rowband.py - static detector: does a document's column-band row overflow its own sheet?

Runs the engine with -Dp2w.debugRow=1, one document per invocation, and reports every band row's
top, height and the sheet height taken from the source PDF. A row whose top+height exceeds the
sheet cannot fit on its page in ANY renderer, which is a page-count refusal with no upload spent.
"""
import os, re, subprocess, sys, shutil
import fitz

WORK = "/scratch/work/CS/tools/engine-verify"
CP = "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"
PDF_DIR = "/scratch/work/p2w/corpus"
JAVA = "/scratch/work/.p2w-jdk/jdk/bin/java"
OUT = "/scratch/work/rowband-out"
props = [p for p in os.environ.get("P2W_PROPS", "").split() if p]

docs = sys.argv[1:] or sorted(f[:-4] for f in os.listdir(PDF_DIR) if f.endswith(".pdf"))
os.makedirs(OUT, exist_ok=True)
shard = "/scratch/work/.rowband-shard"
shutil.rmtree(shard, ignore_errors=True); os.makedirs(shard)

print("%-42s %6s %7s %7s %7s %s" % ("document", "sheet", "rows", "worstTop", "worstBot", "over"))
bad = []
for d in docs:
    src = os.path.join(PDF_DIR, d + ".pdf")
    if not os.path.exists(src):
        print("%-42s MISSING" % d); continue
    pdf = fitz.open(src); h = pdf[0].rect.height; pdf.close()
    shutil.rmtree(shard, ignore_errors=True); os.makedirs(shard)
    os.symlink(src, os.path.join(shard, d + ".pdf"))
    r = subprocess.run([JAVA] + props + ["-Dp2w.debugRow=1", "-cp", CP, "ConvertAll", shard, OUT],
                       cwd=WORK, capture_output=True, text=True, timeout=290)
    tops = [float(x) for x in re.findall(r"rowTop=([\d.]+)", r.stderr)]
    tws = [float(x) for x in re.findall(r"rowTw=(\d+)", r.stderr)]
    if not tops:
        print("%-42s %6.0f %7s %7s %7s %s" % (d, h, "0", "-", "-", "no band row"))
        continue
    bots = [t + w / 20.0 for t, w in zip(tops, tws)]
    worst = max(bots); i = bots.index(worst)
    over = worst - h
    flag = "OVER %+.1f" % over if over > 0 else "fits %+.1f" % over
    if over > 0:
        bad.append((d, h, len(tops), tops[i], worst, over))
    print("%-42s %6.0f %7d %7.1f %7.1f %s" % (d, h, len(tops), tops[i], worst, flag))

print("\n%d of %d documents have a band row taller than their sheet" % (len(bad), len(docs)))
for b in sorted(bad, key=lambda x: -x[5]):
    print("  %-42s over by %6.1f pt (top %.1f + row %.1f = %.1f on %.0f)"
          % (b[0], b[5], b[3], b[4] - b[3], b[4], b[1]))
