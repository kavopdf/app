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
    # THE .txt HALF IS PART OF THE ANSWER, so it is part of the fingerprint. Without this a run that
    # moved .txt and nothing else printed nothing, and the change was invisible - which is exactly
    # the silence the user asked this cron not to keep.
    t = d.get("txt") or {}
    return {
        "clean": d.get("clean"),
        "scored": d.get("scored"),
        "failing": d.get("failing"),
        "engine": d.get("engine"),
        "records": d.get("records"),
        # THE SAVED STATE IS FLAT AND THE LIVE ANSWER IS NESTED, so read both shapes. The state file
        # stores these as top-level keys (txt_clean, ...); truth.py --json nests them under "txt".
        # Reading only the nested form made t == {} for every saved state, so all four came back
        # None, the fingerprint never matched, and the cron spoke on every run - the exact spam this
        # script exists to prevent. Found 04 Dec by running it three times and watching run 2 speak.
        "txt_clean": t.get("clean") if t else d.get("txt_clean"),
        "txt_failing": t.get("failing") if t else d.get("txt_failing"),
        "txt_measured": t.get("measured") if t else d.get("txt_measured"),
        "txt_unavailable": bool(t.get("unavailable")) if t else bool(d.get("txt_unavailable")),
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
            L.append("TRUTH: %d clean of %d scored" % (now["clean"], now["scored"]))
    # ONE SHORT LINE PER FACT, BECAUSE THIS IS READ ON A PHONE.
    #
    # The old form packed three facts into one pipe-separated line with the full 16-character engine
    # hash: "failing 168 | refused 8 | engine ffc0602ac3221d26". On a phone that wraps mid-token and
    # the reader loses which number belongs to which label. Measured 04 Dec: the user reported the
    # layout as broken. So each fact gets its own line, the hash is shortened to the 8 characters the
    # reports already use, and there are no separators to wrap against.
    _when = now.get("measured_newest", "?")
    # "2026-12-04 09:18 UTC" -> "09:18 UTC", because the date is in the age beside it
    if " " in _when:
        _when = _when.split(" ", 1)[1]
    _age = ("%.0f" % now["age_minutes"]) if now.get("age_minutes") is not None else "?"
    L.append("")
    L.append("Clean     %d of %d" % (now["clean"], now["scored"]))
    L.append("Failing   %d" % now["failing"])
    L.append("Refused   %d" % now["refused_page_count"])
    L.append("Engine    %s" % (now.get("engine", "") or "?")[:8])
    # A NUMBER THE READER CANNOT RECONCILE IS A NUMBER THEY HAVE TO TRUST. `scored` counts only the
    # documents on the engine named above; the rest are set aside and were, for one revision of this
    # format, not printed at all - so the line said "232 scored" against a store that holds 236, and
    # nothing on the page explained the four. Measured 04 Dec: set_aside_other_engine = 4.
    if now.get("set_aside_other_engine"):
        L.append("Set aside %d on another engine" % now["set_aside_other_engine"])
    L.append("Measured  %s (%s min ago)" % (_when, _age))
    if now.get("engine_matches_tree") is False:
        # THE WARNING MUST NOT SAY MORE THAN WAS CHECKED.
        #
        # Measured 02 Jan 2027: this report printed "WARNING the tree builds 8eaed717 / this store
        # is from an older engine" beside "TRUTH: 48 clean of 244 scored" while truthnow.py and
        # gverify.py read the SAME store as current on the engine in the tree. The stamp on the
        # records is the majority engine; what decides whether the documents are the ones this
        # tree emits is the word/document.xml byte proof, and it can only run on a pod that holds
        # a built .docx. Three cases, three sentences - never one sentence for all three.
        _bt = now.get("byte_current_total") or 0
        _bc = now.get("byte_current") or 0
        L.append("")
        if _bt and _bc == _bt:
            L.append("Tree      %s - all %d records match by word/document.xml byte proof"
                     % ((now.get("tree_engine") or "?")[:8], _bt))
        elif _bt:
            L.append("WARNING   the tree builds %s" % (now.get("tree_engine", "") or "?")[:8])
            L.append("          %d of %d records are current by word/document.xml byte proof; the "
                     "rest carry an older engine stamp" % (_bc, _bt))
        else:
            L.append("Tree      %s - the engine stamp on these records is %s"
                     % ((now.get("tree_engine") or "?")[:8], (now.get("engine") or "?")[:8]))
            L.append("          the byte proof could not run on this pod (no built .docx here), so")
            L.append("          this report cannot say whether the bytes moved - truthnow.py "
                     "derives the current count")
    t = now.get("txt") or {}
    if t.get("unavailable"):
        L.append("  txt: no answer - %s" % t["unavailable"])
    elif t.get("clean") is not None:
        _tdelta = ""
        if before and before.get("ok") and before.get("txt_clean") is not None:
            _d = t["clean"] - before["txt_clean"]
            if _d:
                _tdelta = "  (%s%d)" % ("+" if _d > 0 else "", _d)
        L.append("")
        L.append("TXT")
        L.append("Clean     %d of %d measured%s" % (t["clean"], t["measured"], _tdelta))
        if t.get("failing") is not None:
            L.append("Failing   %d" % t["failing"])
    top = now.get("top_failing_checks") or []
    if top:
        L.append("")
        L.append("Worst checks")
        for _c, _n in top[:3]:
            L.append("  %s  %d" % (_c, _n))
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

    # THE REPORT FILE IS WRITTEN ON EVERY RUN, INCLUDING THE SILENT ONES.
    #
    # Silence is right for the chat: the user asked for this cron to speak only on change. But
    # silence left the fixer with no truth report at all - measured 19 Dec, `allreports.py` named
    # nine crons and this one had no `LAST-MESSAGE-truth.md` to read, only `TRUTH-LAST.json`. A
    # cron that is working and a cron that is dead looked identical from the fixer's side, which
    # is the failure mode allreports.py exists to close.
    #
    # So: the chat stays quiet, the repo gets a line with the time it was measured. The file is
    # data, not instruction - the fixer weighs it like every other report.
    try:
        _lines = list(describe(now, before))
        with open(os.path.join(HERE, "LAST-MESSAGE-truth.md"), "w", encoding="utf-8") as _f:
            _f.write("# P2W truth - clean count\n\n")
            _f.write("Measured %s. %s\n\n" % (
                now.get("measured_newest") or "never",
                "The numbers changed since the last run." if changed
                else "No change since the last run - the chat stayed silent, this file did not."))
            for _l in _lines:
                _f.write("%s\n" % _l)
    except Exception:
        pass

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
