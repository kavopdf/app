#!/usr/bin/env python3
"""realworld.py - keep REALWORLD-RANKING.csv a live subset of RANKING.csv.

WHY THIS EXISTS. REALWORLD-RANKING.csv was a hand-written 9-row table. Measured 06 Dec: no tool
wrote it and no tool read it - `grep -rl REALWORLD tools/p2w-bench/*.py benchmarks/*.py` found one
mention and it was a comment. So it sat at whatever day it was made, which makes it worse than not
existing: a file with a name that promises a ranking and numbers nobody has checked since.

The nine documents are real-world ones and all nine are already scored in RANKING.csv, so the table
does not need its own measurement - it needs to be copied from the measurement that exists. That is
what this does, and it takes a second, so it runs on every pass.

    python3 tools/p2w-bench/realworld.py            # rewrite from RANKING.csv
    python3 tools/p2w-bench/realworld.py --check    # exit 1 if it has drifted, write nothing
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(HERE))
RANKING = os.path.join(REPO, "benchmarks", "RANKING.csv")
OUT = os.path.join(REPO, "benchmarks", "REALWORLD-RANKING.csv")

# The columns REALWORLD carries, and where each comes from in RANKING.csv. `rank` and `problem` are
# RANKING's own, `invent5` is RANKING's `share5` on the invented-ink axis if it has one, else blank -
# a column that cannot be filled honestly is left empty rather than copied from the wrong axis.
COLS = ["rank", "document", "problem", "share5", "invent5", "max_pt", "text_recall", "pages"]


def _read(path):
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def build():
    """The nine rows, rebuilt from RANKING.csv. Returns (header, rows)."""
    try:
        want = [r["document"] for r in _read(OUT)]
    except OSError:
        want = []
    if not want:
        return None, []
    try:
        rank = {r["document"]: r for r in _read(RANKING)}
    except OSError:
        return None, []
    rows = []
    for i, doc in enumerate(want, 1):
        src = rank.get(doc)
        if not src:
            continue
        rows.append({
            "rank": str(i),
            "document": doc,
            "problem": src.get("problem") or "",
            "share5": src.get("share5") or "",
            "invent5": src.get("invent5") or "",
            "max_pt": src.get("max_pt") or "",
            "text_recall": src.get("text_recall") or "",
            "pages": src.get("pages") or "",
        })
    return COLS, rows


def main(argv):
    check = "--check" in argv
    cols, rows = build()
    if cols is None:
        print("REALWORLD-RANKING.csv has no rows to key on, or RANKING.csv is missing - nothing to do")
        return 2
    if not rows:
        print("none of the realworld documents are in RANKING.csv - nothing to write")
        return 2

    old = ""
    try:
        old = open(OUT, encoding="utf-8").read()
    except OSError:
        pass
    new_lines = [",".join(cols)]
    for r in rows:
        new_lines.append(",".join(str(r[c]) for c in cols))
    new = "\n".join(new_lines) + "\n"

    if check:
        if old.strip() != new.strip():
            print("REALWORLD-RANKING.csv has drifted from RANKING.csv - run realworld.py")
            return 1
        print("REALWORLD-RANKING.csv matches RANKING.csv")
        return 0

    if old.strip() == new.strip():
        print("REALWORLD-RANKING.csv already matches RANKING.csv (%d rows)" % len(rows))
        return 0
    with open(OUT, "w", encoding="utf-8") as f:
        f.write(new)
    print("REALWORLD-RANKING.csv rewritten from RANKING.csv (%d rows)" % len(rows))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
