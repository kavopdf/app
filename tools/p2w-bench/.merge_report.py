"""Splice a run's diagnosis into REPORT.md at a named marker, and write the merged report.

WHY THIS FILE CHANGED. selfcheck.py listed it BROKEN - `AssertionError: (-1, -1)` - because it
carried a bare `assert i > 0 and j > i` around two hard-coded phrases from a REPORT.md that has
since been rewritten. A tool that raises on a file it cannot find the marker in is not reporting a
missing marker, it is crashing: the run that calls it cannot tell "the report changed shape" from
"this tool is broken", and selfcheck cannot either.

So the markers are now arguments with the old phrases as defaults, and every failure is a named
exit with the text it looked for printed:

    python3 tools/p2w-bench/.merge_report.py                      # defaults, REPORT.md
    python3 tools/p2w-bench/.merge_report.py --start "<text>" --end "<text>" \
            --report tools/p2w-bench/REPORT.md --diagnosis /path/to/diag.md --out /scratch/work/report.md

EXIT 0 merged | 2 a named cause (report unreadable, marker absent, diagnosis unreadable).
It edits nothing in place: the merged file is written to --out, so a missing marker can never
truncate the report it was meant to extend.
"""
import argparse
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))

START_DEFAULT = "*(not written. This run did not put its reasoning in"
END_DEFAULT = "## The txt"

DIAG_DEFAULT = """**Two arms of one hypothesis, both measured in Google, both refuted.**

`18_displacement` is worth 52.9 clean documents. Pending item 2,
`18-WHOLE-ROW-CHARGE-0CXE2G04878RY9AA-05DEC-agent.md`, shipped a diff for the 27 Nov whole-row charge
and no after-state in any renderer. This run built it and scored 15 documents in Google with
`probe-docx.sh`.

| arm | what changed | result in Google |
|:--|:--|:--|
| A | the finding's diff: the row deficit paid as a trailing empty paragraph | 74_balance_sheet_indented_subitems **41/42 -> 42/42 PASS**; 362_price_list_dense **42/42 -> 41/42 FAIL 18**; 13 unchanged |
| B | no new paragraph; skip the rule where the page placed the cell (`&& !cellPlaced`) | 74 **PASS**, 362 **FAIL 18**, bus-timetable and price-list still FAIL |

One document gained, one lost, in each arm: net zero clean and a Google regression, so no engine
change was committed and the tree is clean.

"""


def die(msg):
    sys.stderr.write("merge_report: %s\n" % msg)
    return 2


def main(argv):
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument("--report", default=os.path.join(HERE, "REPORT.md"))
    ap.add_argument("--start", default=START_DEFAULT)
    ap.add_argument("--end", default=END_DEFAULT)
    ap.add_argument("--diagnosis", default="")
    ap.add_argument("--out", default="/scratch/work/report.md")
    a = ap.parse_args(argv)

    try:
        with open(a.report, encoding="utf-8") as f:
            src = f.read()
    except Exception as e:
        return die("%s: %s" % (a.report, e))

    i = src.find(a.start)
    if i <= 0:
        return die("start marker not in %s: %r (found at %d)" % (a.report, a.start, i))
    j = src.find(a.end, i)
    if j <= i:
        return die("end marker not after the start in %s: %r (found at %d, start %d)"
                   % (a.report, a.end, j, i))

    if a.diagnosis:
        try:
            with open(a.diagnosis, encoding="utf-8") as f:
                diag = f.read()
        except Exception as e:
            return die("%s: %s" % (a.diagnosis, e))
    else:
        diag = DIAG_DEFAULT

    try:
        with open(a.out, "w", encoding="utf-8") as f:
            f.write(src[:i] + diag + src[j:])
    except Exception as e:
        return die("%s: %s" % (a.out, e))
    print("merged %s [%d:%d] -> %s (%d -> %d bytes)"
          % (a.report, i, j, a.out, len(src), len(src[:i] + diag + src[j:])))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
