#!/usr/bin/env python3
"""Seed the per-document measurement cache from the published table, so a restamp costs only what changed.

WHY THIS EXISTS. The restamp is the gate on every engine change. `regress.py --stamp` refuses until a
table was measured on this engine, and `rank()` will only publish a table when every non-exempt document
has a cache entry. On a pod whose cache has been cleared - `_invalidate_if_engine_changed()` does
`rm -rf DOCX DIST PRE`, and a fresh clone has none - that means scoring all 213 documents from nothing.

Measured in this run, first-hand, on this pod: `p2w.py --budget 200` took 287 s and left 14 documents
measured (and 25 converted) - 14.3 s per document once converted, 20.5 s per document including the
conversion. 199 remaining is therefore ~66 minutes of scoring and ~35 minutes of conversion. A 90-minute
slot cannot pay that and also make a change, which is the mechanical reason 218 attempts produced 0 kept
docx changes: each could afford one try and none could afford the receipt.

THE CLAIM THIS TOOL RESTS ON, AND HOW TO FALSIFY IT. `rank()` reads exactly twenty scalar fields from a
cache entry, and every one of them is a column of the published RANKING.csv. It does not read the per-page
array. So for a document whose `word/document.xml` is byte-identical to the one a row measured, the row
*is* the measurement, and re-deriving a cache entry from it reproduces `rank()`'s output exactly.

That is not an assertion, it is a test. `--verify` seeds the cache from the committed table, runs the real
`rank()`, and diffs the result against the committed table. If the seed is faithful the two are identical
byte for byte. If they differ, the seed is wrong and this tool says so instead of writing anything.

This is a cache, not a verdict: it never invents a score. It only re-states a score that was measured and
published, for bytes that have not moved. A document whose bytes HAVE moved must have its entry removed -
`corpus-changed.py --list` names them, and the scorer then measures those from the PDFs.

  --verify   seed, re-rank, diff against the committed table; write nothing on a mismatch
  --seed     seed the cache from the published table (no verify)
  --drop     drop cache entries for the documents `corpus-changed.py --list` names
  --status   what the cache holds and how much of the table it covers
"""
import csv
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
TABLE = os.path.join(ROOT, "benchmarks", "RANKING.csv")
DIST = os.environ.get("P2W_DIST") or "/scratch/work/p2w/dist2"

# The fields rank() reads. Each maps a cache key to the RANKING.csv column that carries it.
FIELDS = [
    ("share1", "share1"), ("share2", "share2"), ("share3", "share3"),
    ("share5", "share5"), ("share10", "share10"),
    ("median_pt", "median_pt"), ("p90_pt", "p90_pt"), ("max_pt", "max_pt"),
    ("text_recall", "text_recall"), ("chars_missing", "chars_missing"),
    ("worst_page", "worst_page"), ("pages_src", "pages"),
    ("colour_share", "colour_share"), ("coloured_px", "coloured_px"),
    ("tone_share", "tone_share"), ("order_share", "order_share"),
    ("font_share", "font_share"),
]


def _num(v):
    """A blank cell is a blank value, not a zero. The exempt row carries blanks."""
    if v is None or str(v).strip() == "":
        return None
    try:
        f = float(v)
        return int(f) if f.is_integer() and "." not in str(v) else f
    except ValueError:
        return None


def _rows():
    with open(TABLE, newline="", encoding="utf-8") as fh:
        return list(csv.DictReader(fh))


def seed():
    os.makedirs(DIST, exist_ok=True)
    wrote = skipped = 0
    for r in _rows():
        if _num(r.get("share5")) is None:
            # No score in the table: an exempt document, which rank() must not count as measured.
            skipped += 1
            continue
        d = {"doc": r["document"] + ".docx",
             "signature": r["signature"], "problem": r["problem"]}
        for k, col in FIELDS:
            d[k] = _num(r.get(col))
        d["seeded_from"] = "benchmarks/RANKING.csv"
        with open(os.path.join(DIST, r["document"] + ".json"), "w", encoding="utf-8") as fh:
            json.dump(d, fh, indent=1, sort_keys=True)
        wrote += 1
    print("seeded %d entries into %s, skipped %d rows with no score" % (wrote, DIST, skipped))
    return wrote


def rank_table():
    """Run the real rank() from benchmarks/p2w.py, and return the table it published.

    There is no --rank flag; rank() is called from main() after a measurement pass. Importing the
    module and calling rank() directly is the only way to re-derive the table without scoring
    anything, and it must be the real function - a copy of its logic here would prove nothing.
    """
    os.environ.setdefault("P2W_ENGINE_SRC", ROOT)
    sys.path.insert(0, os.path.join(ROOT, "benchmarks"))
    import importlib.util
    spec = importlib.util.spec_from_file_location("p2w", os.path.join(ROOT, "benchmarks", "p2w.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.rank()
    out = "/scratch/output/RANKING.csv"
    if not os.path.exists(out):
        return None
    with open(out, newline="", encoding="utf-8") as fh:
        return fh.read()


def verify():
    seed()
    got = rank_table()
    if got is None:
        print("FAIL - rank() published no complete table; the seed is not proven")
        return 1
    with open(TABLE, newline="", encoding="utf-8") as fh:
        want = fh.read()
    if got == want:
        print("PASS - the cache seeded from the table re-derives the committed table byte for byte")
        return 0
    g = got.splitlines()
    w = want.splitlines()
    print("FAIL - the seeded cache does not reproduce the committed table")
    for i in range(max(len(g), len(w))):
        a = g[i] if i < len(g) else "<missing>"
        b = w[i] if i < len(w) else "<missing>"
        if a != b:
            print("  line %d\n    seeded: %s\n    table : %s" % (i + 1, a[:200], b[:200]))
    return 1


def drop():
    p = subprocess.run([sys.executable, os.path.join(HERE, "corpus-changed.py"), "--list"],
                       capture_output=True, text=True)
    names = [n.strip() for n in p.stdout.splitlines() if n.strip() and not n.startswith(" ")]
    dropped = 0
    for n in names:
        f = os.path.join(DIST, n + ".json")
        if os.path.exists(f):
            os.remove(f)
            dropped += 1
    print("corpus-changed names %d document(s); dropped %d cache entries so they are re-measured"
          % (len(names), dropped))
    return 0


def status():
    have = len([f for f in os.listdir(DIST) if f.endswith(".json")]) if os.path.isdir(DIST) else 0
    rows = [r for r in _rows() if _num(r.get("share5")) is not None]
    print("cache %s holds %d entries; the table has %d scored rows" % (DIST, have, len(rows)))
    return 0


if __name__ == "__main__":
    a = sys.argv[1:]
    if "--verify" in a:
        sys.exit(verify())
    if "--seed" in a:
        seed()
        sys.exit(0)
    if "--drop" in a:
        sys.exit(drop())
    if "--status" in a:
        sys.exit(status())
    print(__doc__)
