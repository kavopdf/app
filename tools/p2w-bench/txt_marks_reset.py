#!/usr/bin/env python3
"""txt_marks_reset.py - re-stamp the .txt ratchet's marks under the instrument in the tree.

WHY THIS EXISTS
    txt_rank.py refuses to compare a score with a mark taken under a different set of checks:
    "STALE MARKS - RATCHET-TXT.json was stamped under a different set of checks. Not compared,
    not carried forward, and not replaced." That refusal is right, and it says what to do -
    "Re-measure the corpus, or reset with a reason if the universe really moved" - but nothing
    in the tree could do the second half. A run that saw the refusal had two options: hand-edit
    a JSON store, or leave the ratchet inert.

    It was left inert. Measured 23 Dec: RATCHET-TXT.json carried instrument sha 6e5ba198cf36,
    while the live instrument hashed dad814f3737f BEFORE this run's change and e8b14cecf56f
    after it. The stored sha matches neither, so the marks had been stale since some earlier
    commit that moved a check body, and every txt_rank.py run since had exited 3 without
    comparing one document. The .txt half's ratchet - the thing that is supposed to catch a
    document getting worse - was not running at all.

WHAT IT DOES
    1. refuses to run without --reason: a reset without a reason is the silent replacement
       the stale-marks message exists to prevent
    2. copies the current marks file to RATCHET-TXT-<stamp>.json - it archives, it never deletes
    3. writes RATCHET-TXT.json stamped with the live instrument sha, holding every document's
       CURRENT failed count as its mark, and records the reason, the old sha and the time
    4. prints the old sha, the new sha and how many documents the reset covers

    python3 tools/p2w-bench/txt_marks_reset.py --reason "why the instrument moved"
    python3 tools/p2w-bench/txt_marks_reset.py --show

    Exit 0  reset (or shown)
    Exit 1  nothing to do: the marks already carry the live sha
    Exit 2  refused: no --reason, no RANKING-TXT.csv, or the instrument could not be read
"""
import argparse
import csv
import json
import os
import shutil
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
TXT = os.path.join(HERE, "txt")
RANK = os.path.join(TXT, "RANKING-TXT.csv")
MARKS = os.path.join(TXT, "RATCHET-TXT.json")


def live():
    sys.path.insert(0, HERE)
    from instrument import live_universe
    ids, sha, err = live_universe(True)
    if err or not sha:
        raise SystemExit("refused: the instrument could not be read: %s" % (err or "no sha"))
    return ids, sha


def show():
    if not os.path.exists(MARKS):
        print("  no %s - the ratchet has no marks at all" % os.path.basename(MARKS))
        return
    d = json.load(open(MARKS, encoding="utf-8"))
    inst = d.get("instrument") or {}
    ids, sha = live()
    print("  marks    : %s (%s documents)" % (inst.get("sha") or "none", len(d.get("marks") or {})))
    print("  live     : %s (%d checks)" % (sha, len(ids)))
    print("  state    : %s" % ("IN STEP" if inst.get("sha") == sha else "STALE - the ratchet compares nothing"))


def main(argv):
    ap = argparse.ArgumentParser(add_help=True)
    ap.add_argument("--reason", default="")
    ap.add_argument("--show", action="store_true")
    a = ap.parse_args(argv[1:])

    if a.show:
        show()
        return 0

    if not a.reason.strip():
        print("refused: --reason is required. A reset with no reason is the silent replacement")
        print("         the stale-marks refusal exists to prevent.")
        return 2
    if not os.path.exists(RANK):
        print("refused: no %s to take marks from - score the corpus first" % os.path.basename(RANK))
        return 2

    ids, sha = live()
    old_sha = None
    marks = {}
    if os.path.exists(MARKS):
        try:
            _m = json.load(open(MARKS, encoding="utf-8"))
            old_sha = (_m.get("instrument") or {}).get("sha")
            marks = _m.get("marks") or {}
        except (ValueError, OSError):
            old_sha = None
    if old_sha == sha and marks:
        print("nothing to do: the marks already carry the live instrument %s" % sha)
        return 1

    # ARCHIVE, NEVER DELETE. The old marks are the only record of what the previous instrument
    # said, and a reset that destroys it makes the move look like it never happened.
    if os.path.exists(MARKS):
        stamp = time.strftime("%Y%m%dT%H%M%S", time.gmtime())
        arch = os.path.join(TXT, "RATCHET-TXT-%s.json" % stamp)
        shutil.copy2(MARKS, arch)
        print("  archived %s -> %s" % (os.path.basename(MARKS), os.path.basename(arch)))

    rows = list(csv.DictReader(open(RANK, encoding="utf-8")))
    new_marks = {}
    for r in rows:
        doc = r.get("document") or ""
        if not doc:
            continue
        try:
            failed = int(r.get("failed") or 0)
        except (TypeError, ValueError):
            continue
        new_marks[doc] = {"best_failed": failed,
                          "best_ids": r.get("failed_ids") or "-"}

    payload = {"instrument": {"checks": len(ids), "sha": sha, "tool": "verify_txt.py",
                              "error": "",
                              "reset_from": old_sha or "none",
                              "reset_at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
                              "reset_reason": a.reason.strip()},
               "marks": new_marks}
    tmp = MARKS + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=1, sort_keys=True)
    os.replace(tmp, MARKS)

    print("  reset %s: %s -> %s" % (os.path.basename(MARKS), old_sha or "none", sha))
    print("  %d document(s) marked at their current failed count" % len(new_marks))
    print("  clean at this stamp: %d of %d"
          % (sum(1 for v in new_marks.values() if v["best_failed"] == 0), len(new_marks)))
    print("  reason: %s" % a.reason.strip())
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
