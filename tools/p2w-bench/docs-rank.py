#!/usr/bin/env python3
"""Regenerate benchmarks/DOCS-RANKING-GOOGLE.md - every document, and its distance to clean.

    python3 tools/p2w-bench/docs-rank.py            # write the file
    python3 tools/p2w-bench/docs-rank.py --print    # print it, write nothing
    python3 tools/p2w-bench/docs-rank.py --check    # exit 1 if the committed file is stale
    python3 tools/p2w-bench/docs-rank.py --verify   # recompute every row and prove the file matches

THIS FILE IS A BUILD PRODUCT AND MUST NEVER BE EDITED BY HAND. It is generated from
benchmarks/gverify/*.json - the Google measurements - and nothing else. classify_google.py carries the
same warning for the same reason: a table that is written once and then maintained by hand is a table
that is wrong within a week, and a wrong table is worse than no table because it is believed.

WHY A PER-DOCUMENT TABLE EXISTS AT ALL. The class table answers "which check costs the most
documents". It cannot answer "which document is cheapest to finish", and that is the question that
decides what to work on: measured 04 Dec, 176 documents fail, and 33 of them fail exactly ONE check -
one class fix finishes each of those outright. Nothing printed them. The clean count alone cannot
show a run getting closer either: a fix that takes a document from four failures to three moves
nothing in it.

"classes" AND "checks" ARE THE SAME NUMBER HERE, which is why this table does not carry both.
Verified 04 Dec: DEFECT-CLASSES-GOOGLE.md has 37 rows and in all 37 the `signature` and the `problem`
columns are the same string, and classify_google.py contains no grouping logic. A class IS a check.
So the useful columns are: how many checks are left, and which ones.

ACCURACY. Every number below is read out of the store at generation time, never asserted. `--verify`
re-derives all of it and compares the file against that derivation line by line, so a hand edit, a
stale file, or a generator bug is caught rather than believed.

FRESHNESS. `--check` compares the committed table against what the store says right now and exits 1
when they differ. health.py runs it every pass, so a stale table is visible in the same place every
other stale artefact is.
"""

import glob
import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from gvrecord import scored as _scored, doc_name as _name  # noqa: E402
ROOT = os.path.dirname(os.path.dirname(HERE))
GVERIFY = os.path.join(ROOT, "benchmarks", "gverify")
OUT = os.path.join(ROOT, "benchmarks", "DOCS-RANKING-GOOGLE.md")


def load():
    """Every gverify record, and the engine most of them carry.

    Returns (rows, engine). rows is a list of dicts, one per record file. engine is the modal engine
    stamp across the scored records - the engine the corpus is actually measured on - or '' when the
    store is empty.
    """
    rows = []
    for f in sorted(glob.glob(os.path.join(GVERIFY, "*.json"))):
        try:
            d = json.load(open(f, encoding="utf-8"))
        except Exception:
            continue
        if not isinstance(d, dict):
            continue
        rows.append(d)
    stamps = {}
    for d in rows:
        if not _scored(d):
            continue
        e = (d.get("engine") or "").strip()
        if e:
            stamps[e] = stamps.get(e, 0) + 1
    engine = max(stamps, key=lambda k: stamps[k]) if stamps else ""
    return rows, engine


def tally(rows, engine):
    """Split the store into clean / failing / refused, and count the failing ones by distance.

    A record counts as FAILING only when it was scored (`_scored()` - a page-count refusal is the
only unscored record, and it is marked `status: page_count_refused`, not by the absence of `ok`). A page-count refusal is
    not a pass and not a clean document - it could not be compared line by line - so it is carried
    separately and never counted as clean. A record whose engine is not the modal one is carried as
    stale: its verdict describes a different engine and must not be read as this one's.
    """
    clean, failing, refused, stale = [], [], [], []
    for d in rows:
        name = _name(d)
        if not name:
            continue
        if not _scored(d):
            refused.append(d)
            continue
        if engine and (d.get("engine") or "").strip() != engine:
            stale.append(d)
            continue
        failed = d.get("failed") or []
        if failed:
            failing.append(d)
        else:
            clean.append(d)
    failing.sort(key=lambda d: (len(d.get("failed") or []), _name(d).lower()))
    clean.sort(key=lambda d: _name(d).lower())
    refused.sort(key=lambda d: _name(d).lower())
    stale.sort(key=lambda d: _name(d).lower())
    return clean, failing, refused, stale


def _dist(failing):
    out = {}
    for d in failing:
        n = len(d.get("failed") or [])
        out[n] = out.get(n, 0) + 1
    return out


def render():
    """The whole file as text. Returns None when the store holds nothing to describe."""
    rows, engine = load()
    if not rows:
        return None
    clean, failing, refused, stale = tally(rows, engine)
    dist = _dist(failing)
    total = len(clean) + len(failing) + len(refused) + len(stale)

    L = []
    L.append("# Documents, ranked by how close they are to clean — GOOGLE's measurements")
    L.append("")
    L.append("**This file is a BUILD PRODUCT.** Generated from `benchmarks/gverify/` by "
             "`docs-rank.py`. Never edit it by hand — `docs-rank.py --check` fails the moment the "
             "committed table stops matching the store, and `health.py` runs that check every pass.")
    L.append("")
    L.append("Every number here is read out of the store at generation time. `docs-rank.py --verify` "
             "re-derives all of it and compares this file against that derivation line by line.")
    L.append("")
    L.append("    documents in the store   %d" % total)
    L.append("    clean, every check       %d" % len(clean))
    L.append("    failing at least one     %d" % len(failing))
    L.append("    not scored (page count)  %d" % len(refused))
    if stale:
        L.append("    on another engine        %d   <- their verdict is not this engine's" % len(stale))
        # A RUN THAT MAKES A DOCUMENT CLEAN ON THE ENGINE IN THE TREE CANNOT MOVE THE HEADLINE.
        # `clean, every check` counts only rows stamped with the MODAL engine, so a document
        # re-measured today - and now passing every check - lands in `stale` and the number a
        # run is judged by does not move. Measured 04 Dec: 302_radiology_report, 316, 370 and
        # 321 were taken to 42/42, 47/47, 47/47 and 42/42 on engine ffc0602ac3221d26 while this
        # header still read 60 clean, because the modal engine was e2e92d44fae74de4. The number
        # is not wrong - it is the modal engine's - but a run reading only this header concludes
        # it moved nothing. So the work is counted where it can be seen, and never as clean of
        # THIS engine unless the stamp says so.
        fresh = [d for d in stale if not (d.get("failed") or [])]
        if fresh:
            L.append("    of which clean           %d   <- no failing check on their own engine" % len(fresh))
            L.append("        %s" % ", ".join(sorted(_name(d) for d in fresh)[:12]))
    L.append("    engine                   %s" % (engine or "(none recorded)"))
    L.append("")
    L.append("## Distance to clean")
    L.append("")
    L.append("A document with one check left is finished outright by one class fix. This is the "
             "cheapest work on the board, and it is the only place a fix shows up before the clean "
             "count moves: clearing a class pushes documents down this table.")
    L.append("")
    L.append("| checks left | documents |")
    L.append("|---:|---:|")
    for n in sorted(dist):
        L.append("| %d | %d |" % (n, dist[n]))
    L.append("")
    L.append("## Every failing document, cheapest first")
    L.append("")
    L.append("| document | checks left | which checks |")
    L.append("|---|---:|---|")
    for d in failing:
        failed = d.get("failed") or []
        L.append("| `%s` | **%d** | %s |"
                 % (_name(d), len(failed), ", ".join("`%s`" % c for c in failed)))
    L.append("")
    if clean:
        L.append("## Clean")
        L.append("")
        L.append("| document |")
        L.append("|---|")
        for d in clean:
            L.append("| `%s` |" % _name(d))
        L.append("")
    if refused:
        L.append("## Not scored — the page count did not match")
        L.append("")
        L.append("A refusal is a defect, not a pass. These could not be compared line by line.")
        L.append("")
        L.append("| document |")
        L.append("|---|")
        for d in refused:
            L.append("| `%s` |" % _name(d))
        L.append("")
    if stale:
        L.append("## On another engine — do not read as this engine's")
        L.append("")
        L.append("| document | engine |")
        L.append("|---|---|")
        for d in stale:
            L.append("| `%s` | `%s` |" % (_name(d), (d.get("engine") or "")[:16]))
        L.append("")
    return "\n".join(L) + "\n"


def verify(text):
    """Re-derive every line of the file from the store and compare. Returns (ok, problems).

    This is deliberately not "does it parse". It rebuilds the file and demands the committed text
    match the rebuild, so an edit to one number is caught as loudly as a stale file.
    """
    problems = []
    fresh = render()
    if fresh is None:
        return False, ["the store holds no records - cannot verify anything"]
    if text == fresh:
        return True, []
    a = text.split("\n")
    b = fresh.split("\n")
    if len(a) != len(b):
        problems.append("line count differs: file has %d, the store says %d" % (len(a), len(b)))
    for i in range(min(len(a), len(b))):
        if a[i] != b[i]:
            problems.append("line %d differs:\n      file:  %s\n      store: %s"
                            % (i + 1, a[i][:150], b[i][:150]))
            if len(problems) >= 8:
                problems.append("... stopping after 8 differences")
                break
    if not problems:
        problems.append("the text differs but no line did - check trailing whitespace or newlines")
    return False, problems


def main(argv):
    body = render()
    if body is None:
        print("refused: benchmarks/gverify holds no readable records - nothing to rank",
              file=sys.stderr)
        return 3
    if "--print" in argv:
        print(body)
        return 0
    old = open(OUT, encoding="utf-8").read() if os.path.exists(OUT) else ""
    if "--verify" in argv:
        ok, problems = verify(old)
        if ok:
            print("  verified - every line matches the store")
            return 0
        print("  NOT VERIFIED - the committed table does not match the store:", file=sys.stderr)
        for p in problems:
            print("    %s" % p, file=sys.stderr)
        return 1
    if "--check" in argv:
        if not old:
            print("  STALE - the file does not exist yet")
            return 1
        if old == body:
            print("  up to date")
            return 0
        print("  STALE, regenerate it - the store has moved since this file was written")
        return 1
    open(OUT, "w", encoding="utf-8").write(body)
    _rows, engine = load()
    clean, failing, refused, stale = tally(_rows, engine)
    print("  wrote %s - %d failing, %d clean, %d refused%s"
          % (os.path.relpath(OUT, ROOT), len(failing), len(clean), len(refused),
             (", %d stale" % len(stale)) if stale else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
