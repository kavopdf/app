#!/usr/bin/env python3
"""Say the clean count only when it changes.

    python3 tools/p2w-bench/truth-watch.py          # prints a report ONLY if something moved
    python3 tools/p2w-bench/truth-watch.py --force  # print even when nothing moved

This is the cron's mouth. It runs truth.py, compares the answer against the last one it reported, and
prints nothing at all when nothing changed - so an hourly schedule does not send the same line every
hour and train the reader to ignore it.

WHAT COUNTS AS A CHANGE. The clean count, the scored count, the failing count, the engine, and the
refusal reason. A change in any of them is worth a line. A change in the measurement window alone is
not: the window moves every time gverify re-measures, and reporting that would defeat the point.

A REFUSAL IS REPORTED ONCE, NOT EVERY HOUR. When the store is mid-write, truth.py refuses. That is
correct and it is not news the second time. It is printed when the reason changes, or when the store
goes from refused back to answerable - which IS news, because it means a measurement finished.

State lives in tools/p2w-bench/TRUTH-LAST.json. Delete that file to make the next run speak.
"""

import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STATE = os.path.join(HERE, "TRUTH-LAST.json")
TRUTH = os.path.join(HERE, "truth.py")


def run_truth():
    """truth.py's answer as a dict, plus its exit code."""
    p = subprocess.run([sys.executable, TRUTH, "--json"],
                       capture_output=True, text=True, timeout=240)
    try:
        d = json.loads(p.stdout or "{}")
    except Exception:
        d = {"ok": False, "refused": "truth.py printed something that is not JSON: %s"
             % (p.stdout or p.stderr or "")[:200]}
    return d, p.returncode


def fingerprint(d):
    """What makes two answers different enough to speak about."""
    if not d.get("ok"):
        return {"refused": d.get("refused") or d.get("why") or "refused"}
    return {
        "clean": d.get("clean"),
        "scored": d.get("scored"),
        "failing": d.get("failing"),
        "engine": d.get("engine"),
        "records": d.get("records"),
    }


def describe(now, before):
    """One line per thing that moved, and nothing about what did not."""
    if not now.get("ok"):
        return ["TRUTH: no number right now.", "  %s" % now.get("refused", "")]

    L = []
    if not before or not before.get("ok"):
        L.append("TRUTH: %d clean of %d scored" % (now["clean"], now["scored"]))
    else:
        delta = now["clean"] - before["clean"]
        if delta:
            L.append("TRUTH: %d clean of %d scored  (%s%d)"
                     % (now["clean"], now["scored"], "+" if delta > 0 else "", delta))
        else:
            L.append("TRUTH: %d clean of %d scored  (clean unchanged)" % (now["clean"], now["scored"]))
    L.append("  measured %s (%s min ago)"
             % (now.get("measured_newest", "?"),
                ("%.0f" % now["age_minutes"]) if now.get("age_minutes") is not None else "?"))
    L.append("  failing %d | refused %d | engine %s"
             % (now["failing"], now["refused_page_count"], now.get("engine", "")))
    if now.get("engine_matches_tree") is False:
        L.append("  WARNING: the tree builds %s - this store is from an older engine"
                 % now.get("tree_engine", ""))
    top = now.get("top_failing_checks") or []
    if top:
        L.append("  worst: %s" % ", ".join("%s %d" % (c, n) for c, n in top[:3]))
    return L


def main(argv):
    now, rc = run_truth()
    fp_now = fingerprint(now)

    before = None
    if os.path.exists(STATE):
        try:
            before = json.load(open(STATE, encoding="utf-8"))
        except Exception:
            before = None
    fp_before = fingerprint(before) if before else None

    changed = (fp_now != fp_before)
    if not changed and "--force" not in argv:
        return 0                      # silence: the cron sends nothing

    for line in describe(now, before):
        print(line)

    try:
        json.dump({"ok": now.get("ok"), **fp_now,
                   "measured_newest": now.get("measured_newest"),
                   "at": now.get("measured_newest")},
                  open(STATE, "w", encoding="utf-8"), indent=1)
    except Exception:
        pass
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
