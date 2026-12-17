#!/usr/bin/env python3
"""overrun-census.py - which pages the ENGINE ITSELF says are over the paper.

WHY THIS EXISTS. Every page-count arm in the engine is gated on a number that says how far a page
overruns its budget - `overTw` from `-Dp2w.debugFlow=1`. Nothing in this directory could produce
that number for the corpus, so a run that wanted to size an arm had to convert 244 documents one
`ConvertOne` call at a time with a hand-written shell loop. Measured 17 Dec: that loop took 16
minutes on this pod and its output was a text file nobody else could read.

The number it produces is the SCOPE of any rule that says "pay the page's own overrun". Measured
17 Dec on the engine in the tree (562b4558250de5d3), 240 of 244 documents carrying a FLOW line:

    documents with at least one over-budget page:  3
      041122-Account_Opening_Form                 page 7   overTw=1
      Account_Opening_Form_Fillable_filled        page 7   overTw=1
      itr-computation-with-slab-table             page 1   overTw=183

    largest overTw anywhere in the corpus: 183

So a rule scoped on `overTw > 0` reaches three pages in the whole corpus, and two of them belong to
documents Google already refuses. That is the cheapest scope any page-count arm has had, and it is
the reason this file exists: without it, the same measurement is re-derived by hand every run.

WHAT IT IS NOT. `overTw` is the WRITER'S OWN arithmetic. It is not Google. A page with
`overTw <= 0` can still be refused by Google - 4 of the 5 refusals measured 17 Dec are exactly
that - because the writer's sum and Google's layout are two different numbers. This tool answers
"does the engine believe the page fits", never "does Google".

USAGE
    python3 overrun-census.py                        # convert the corpus and report
    python3 overrun-census.py --from LOG             # parse a log already written
    python3 overrun-census.py --json OUT.json        # the parsed table
    python3 overrun-census.py --jobs 2 --resume      # continue a partial run
    python3 overrun-census.py --stems a,b,c          # only these documents

The log format is one line per document:

    DOC <name> FLOW page=1 flowTw=17019 budgetTw=16836 overTw=183 ...;FLOW page=2 ...

EXIT 0 reported | 2 bad invocation | 1 a document could not be converted (named on stderr)
"""
import argparse
import json
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
EV = os.path.join(ROOT, "tools", "engine-verify")
CORPUS = "/scratch/work/p2w/corpus"
JDK = "/scratch/work/.p2w-jdk/jdk/bin/java"

# VERBATIM from corpus-convert.py / probe-docx.sh - never the second place a classpath is written down.
CP = "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"

FLOW = re.compile(r"FLOW page=(\d+) flowTw=(-?\d+) budgetTw=(-?\d+) overTw=(-?\d+)")


def java():
    if os.path.exists(JDK):
        return JDK
    from shutil import which
    j = which("java")
    if not j:
        sys.exit("no java: neither %s nor a java on PATH (run bash tools/p2w-bench/build-engine.sh)" % JDK)
    return j


def convert_one(name, outdir):
    """One document's FLOW lines, or the reason there are none."""
    pdf = os.path.join(CORPUS, name + ".pdf")
    if not os.path.exists(pdf):
        return name, None, "no source PDF at %s" % pdf
    r = subprocess.run([java(), "-Dp2w.debugFlow=1", "-cp", CP, "ConvertOne", pdf, outdir],
                       cwd=EV, capture_output=True, text=True, timeout=180)
    pages = [{"page": int(m.group(1)), "flow": int(m.group(2)), "budget": int(m.group(3)),
              "over": int(m.group(4))} for m in FLOW.finditer(r.stderr)]
    if not pages and r.returncode != 0:
        return name, None, "ConvertOne exit %d: %s" % (r.returncode, (r.stderr or "").strip()[-160:])
    return name, pages, None


def parse_log(path):
    rows = {}
    for line in open(path, encoding="utf-8", errors="replace"):
        if not line.startswith("DOC "):
            continue
        toks = line.split()
        if len(toks) < 2:
            continue
        name = toks[1]
        rows[name] = [{"page": int(m.group(1)), "flow": int(m.group(2)),
                       "budget": int(m.group(3)), "over": int(m.group(4))}
                      for m in FLOW.finditer(line)]
    return rows


def report(rows, corpus_total):
    over_docs = sorted((n, [p for p in v if p["over"] > 0]) for n, v in rows.items())
    over_docs = [(n, p) for n, p in over_docs if p]
    print("  %d document(s) with a FLOW record of %d in the corpus" % (len(rows), corpus_total))
    print("  documents with at least one over-budget page: %d" % len(over_docs))
    for n, p in over_docs:
        print("    %-45s %s" % (n, "  ".join("page %d overTw=%d (flow %d of %d)"
                                             % (x["page"], x["over"], x["flow"], x["budget"]) for x in p)))
    mx = max((p["over"] for v in rows.values() for p in v), default=None)
    print("  largest overTw anywhere in the corpus: %s" % mx)
    print()
    print("  WHAT THIS IS NOT: the writer's own arithmetic. A page with overTw<=0 can still be")
    print("  refused by Google, because the writer's sum and Google's layout are two numbers.")


def main(argv):
    ap = argparse.ArgumentParser()
    ap.add_argument("--from", dest="src", help="parse a log already written instead of converting")
    ap.add_argument("--json")
    ap.add_argument("--jobs", type=int, default=2)
    ap.add_argument("--resume", action="store_true", help="keep documents already in the log")
    ap.add_argument("--log", default="/scratch/work/overrun-census.log")
    ap.add_argument("--outdir", default="/scratch/work/overrun-out")
    ap.add_argument("--stems", help="comma-separated document names")
    a = ap.parse_args(argv)

    if a.src:
        if not os.path.exists(a.src):
            sys.exit("no log at %s" % a.src)
        rows = parse_log(a.src)
        report(rows, len([f for f in os.listdir(CORPUS) if f.endswith(".pdf")]))
        if a.json:
            json.dump(rows, open(a.json, "w", encoding="utf-8"), indent=1, sort_keys=True)
            print("  wrote %s" % a.json)
        return 0

    if a.stems:
        names = [s.strip() for s in a.stems.split(",") if s.strip()]
    else:
        names = sorted(f[:-4] for f in os.listdir(CORPUS) if f.endswith(".pdf"))
    os.makedirs(a.outdir, exist_ok=True)

    done = {}
    if a.resume and os.path.exists(a.log):
        done = parse_log(a.log)
        names = [n for n in names if n not in done]

    bad = 0
    with open(a.log, "a", encoding="utf-8") as log:
        with ThreadPoolExecutor(max_workers=a.jobs) as ex:
            for name, pages, err in ex.map(lambda n: convert_one(n, a.outdir), names):
                if pages is None:
                    bad += 1
                    print("FAILED %s: %s" % (name, err), file=sys.stderr)
                    continue
                done[name] = pages
                log.write("DOC %s %s\n" % (name, ";".join(
                    "FLOW page=%d flowTw=%d budgetTw=%d overTw=%d"
                    % (p["page"], p["flow"], p["budget"], p["over"]) for p in pages)))
                log.flush()

    report(done, len([f for f in os.listdir(CORPUS) if f.endswith(".pdf")]))
    if a.json:
        json.dump(done, open(a.json, "w", encoding="utf-8"), indent=1, sort_keys=True)
        print("  wrote %s" % a.json)
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
