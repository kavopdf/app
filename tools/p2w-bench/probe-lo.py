#!/usr/bin/env python3
"""probe-lo.py - score a NAMED SET of documents on the LibreOffice leg, without the full corpus.

WHY THIS EXISTS

`score-slice.py` is the only thing that fills RANKING.csv, and a full score is ~43 minutes of
290-second calls. That is the right price for the commit, and it is the wrong price for a
question. A change is formed as a hypothesis about ten documents ("the rewrite's cell boxes are
the mixture that costs these") and the answer arrives 43 minutes later, or - as it did on 11 Dec -
never, because the run spent its budget on the full corpus and had nothing left to compare.

`benchmarks/p2w.py --diagnose N` is not this: it takes an int and prints the N worst documents.
This takes names and prints their numbers.

It uses p2w.py's OWN measurement - `measure_doc()` and the same `conv()` render cache - so a
number here and the number in RANKING.csv are the same instrument. It publishes nothing and
writes nothing into benchmarks/. It is a probe, not a score.

    python3 tools/p2w-bench/probe-lo.py 370_offer_letter 360_restaurant_menu
    python3 tools/p2w-bench/probe-lo.py --all-refused
    python3 tools/p2w-bench/probe-lo.py --refused-delta /scratch/work/baseline.json

`--refused-delta` reads a JSON written by an earlier `--refused --json` run and prints each
document's before/after side by side, which is the comparison an attempt has to record.

Exit 0 always: a probe that cannot measure one document reports it and keeps going. A probe is
not a gate.
"""
import argparse
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0, os.path.join(ROOT, "benchmarks"))

import importlib.util  # noqa: E402


def _p2w():
    spec = importlib.util.spec_from_file_location(
        "p2w", os.path.join(ROOT, "benchmarks", "p2w.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def refused_names():
    """The documents Google refuses, read from the committed Google store.

    Read from benchmarks/gverify/ - the committed copy - because the work copy does not survive a
    sandbox and a probe that lists the wrong population is worse than one that lists none.
    """
    gd = os.path.join(ROOT, "benchmarks", "gverify")
    out = []
    if not os.path.isdir(gd):
        return out
    for f in sorted(os.listdir(gd)):
        if not f.endswith(".json"):
            continue
        try:
            d = json.load(open(os.path.join(gd, f), encoding="utf-8"))
        except Exception:
            continue
        if d.get("status") == "page_count_refused":
            out.append(f[:-5])
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("names", nargs="*")
    ap.add_argument("--all-refused", action="store_true")
    ap.add_argument("--out", default="/scratch/work/p2w/out",
                    help="where the converted .docx are (default: the corpus cache)")
    ap.add_argument("--json", default=None, help="write {name: share5} here")
    ap.add_argument("--refused-delta", default=None,
                    help="a JSON from an earlier --json run, compared side by side")
    a = ap.parse_args()

    p2w = _p2w()
    names = list(a.names)
    if a.all_refused:
        names += refused_names()
    names = [n for n in dict.fromkeys(names)]
    if not names:
        print("no documents named - pass names or --all-refused", file=sys.stderr)
        return 0

    before = {}
    if a.refused_delta:
        try:
            before = json.load(open(a.refused_delta, encoding="utf-8"))
        except Exception as e:
            print("cannot read %s: %s" % (a.refused_delta, e), file=sys.stderr)

    res = {}
    print("%-42s %8s %8s %6s" % ("document", "share5", "before", "delta"))
    for n in names:
        dx = os.path.join(a.out, n + ".docx")
        pdf = os.path.join("/scratch/work/p2w/corpus", n + ".pdf")
        if not os.path.exists(dx) or not os.path.exists(pdf):
            print("%-42s %8s" % (n, "no-input"))
            continue
        try:
            m = p2w.measure_doc(pdf, dx)
        except Exception as e:
            print("%-42s %8s  %s" % (n, "error", e))
            continue
        if m.get("error"):
            print("%-42s %8s  %s" % (n, "error", m["error"]))
            continue
        s5 = m.get("share5")
        res[n] = s5
        b = before.get(n)
        d = "" if b is None or s5 is None else "%+.2f" % (s5 - b)
        print("%-42s %8.2f %8s %6s" % (n, s5, "" if b is None else "%.2f" % b, d))

    if a.json:
        json.dump(res, open(a.json, "w", encoding="utf-8"), indent=1)
        print("wrote %s (%d documents)" % (a.json, len(res)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
