#!/usr/bin/env python3
"""test_run_window.py - a run's clock starts at ITS OWN CLAIM, and a dead claim is recovered.

THE TWO BUGS THIS PINS
  1. RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md
     claim() stamped `fixer_started` from `_own_stamp`, which every re-entry overwrote, and then
     `_run_record("start", ts=s.get(key))` wrote that same stamp into RUN.json. Measured 11 Dec:
     the run claimed at 21:17:22 and RUN.json said started 22:55 - 98 minutes of a real run
     missing from its own duration, which is the field report.py and status.py read the length off.

  2. FORTY-THREE-PERCENT-OF-CLAIMS-DIE-WITHOUT-RELEASING-11DEC-agent.md
     A run that died left ROUND.json holding its claim and RUN.json holding an open record. The
     next claim recovered the slot silently: it archived the dead record to RUN-HISTORY.json and
     wrote NOTHING to TIMELINE.jsonl, so a dead claim and a live one looked identical to gaps.py,
     report.py and every later run.

WHAT IS ASSERTED
  A. a re-claim 98 minutes into a run does not move that run's start (it was T0, it stays T0)
  B. the same claim does not archive a live record as "killed", and does not reset its ledger
  C. a dead claim from another sandbox is recovered: the NEW run's start is its own claim, never
     the inherited stamp - the dead run's 98 minutes do not become this run's clock
  D. the recovery is VISIBLE: a `killed` line on TIMELINE.jsonl naming the slot, and the dead
     record closed with an end time, an ended_source and a duration
  E. a beat older than the dead record's own start is not used as its end (no negative duration)
  F. --heartbeat does not drag the window forward, and repairs a previous run's record to the
     window's start rather than to `now`

Run: python3 tools/p2w-bench/test_run_window.py [path/to/round.py]
     (the second form is how the before/after transcript is taken: point it at origin/main's copy)
"""
import importlib.util
import io
import json
import os
import shutil
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
TARGET = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "round.py")
_spec = importlib.util.spec_from_file_location("round_under_test", TARGET)
round_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(round_mod)

print("round.py under test: %s" % TARGET)


class Git:
    """Stands in for sh(): origin/main and the beacon branch, with no repository anywhere."""

    def __init__(self, remote=None, beacon=None):
        self.remote = dict(remote or {})
        self.beacon = beacon
        self.calls = []

    def __call__(self, cmd, timeout=290):
        self.calls.append(cmd)
        if "git show origin/main" in cmd:
            return 0, json.dumps(self.remote)
        if "git show refs/remotes/origin/beacon-" in cmd:
            if self.beacon is None:
                return 1, "fatal: path does not exist in the beacon branch"
            return 0, json.dumps(self.beacon)
        if "git fetch" in cmd:
            return 0, ""
        if "git push" in cmd:
            # a push that lands puts our ROUND.json on origin
            try:
                with io.open(os.path.join(round_mod.HERE, "ROUND.json"), encoding="utf-8") as f:
                    self.remote = json.load(f)
            except Exception:
                pass
            return 0, ""
        if "git diff --cached --quiet" in cmd:
            return 0, ""          # nothing staged: the beacon push is a no-op
        if "git log -1 --format=%h" in cmd:
            return 0, "abc1234"
        return 0, ""


def sandbox(round_files, run_record=None, marker=None, remote=None, beacon=None, hist=None):
    """A throwaway HERE + OWN_CLAIM_DIR, and the real round.py writing real files into it."""
    here = tempfile.mkdtemp(prefix="p2w-window-")
    own = tempfile.mkdtemp(prefix="p2w-own-")
    io.open(os.path.join(here, "TIMELINE.jsonl"), "w", encoding="utf-8").close()
    io.open(os.path.join(here, "RUN-LOG.md"), "w", encoding="utf-8").close()
    with io.open(os.path.join(here, "ROUND.json"), "w", encoding="utf-8") as f:
        json.dump(round_files, f, indent=2)
    if run_record is not None:
        with io.open(os.path.join(here, "RUN.json"), "w", encoding="utf-8") as f:
            json.dump(run_record, f, indent=2)
    if hist is not None:
        with io.open(os.path.join(here, "RUN-HISTORY.json"), "w", encoding="utf-8") as f:
            json.dump(hist, f, indent=2)
    if marker is not None:
        with io.open(os.path.join(own, "p2w-own-claim-fixer.json"), "w", encoding="utf-8") as f:
            json.dump(marker, f)
    git = Git(remote if remote is not None else round_files, beacon=beacon)
    saved = (round_mod.sh, round_mod.HERE, round_mod.STATE, round_mod.ATTEMPTS,
             round_mod.OWN_CLAIM_DIR, round_mod.note, round_mod._handoff)
    round_mod.sh = git
    round_mod.HERE = here
    round_mod.STATE = os.path.join(here, "ROUND.json")
    round_mod.ATTEMPTS = os.path.join(here, "ATTEMPTS.json")
    round_mod.OWN_CLAIM_DIR = own
    round_mod.note = lambda *a, **k: None
    round_mod._handoff = lambda *a, **k: None
    return here, own, saved


def restore(saved):
    (round_mod.sh, round_mod.HERE, round_mod.STATE, round_mod.ATTEMPTS,
     round_mod.OWN_CLAIM_DIR, round_mod.note, round_mod._handoff) = saved


def jread(here, name, default=None):
    try:
        with io.open(os.path.join(here, name), encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return default


def timeline(here):
    out = []
    for line in io.open(os.path.join(here, "TIMELINE.jsonl"), encoding="utf-8"):
        line = line.strip()
        if line:
            try:
                out.append(json.loads(line))
            except Exception:
                pass
    return out


def say(name, ok, detail):
    print("  %-4s %-56s %s" % ("PASS" if ok else "FAIL", name, detail))
    return ok


def capture(fn):
    """Run fn() and return (its return value, everything it printed)."""
    buf = io.StringIO()
    old = sys.stdout
    sys.stdout = buf
    try:
        rc = fn()
    finally:
        sys.stdout = old
    return rc, buf.getvalue()


def main():
    now = time.time()
    T0 = now - 98 * 60          # the run claimed 98 minutes ago
    ok = True

    # ---------------------------------------------------------------- A + B
    # A RE-CLAIM 98 MINUTES INTO THE RUN. This sandbox holds the marker it claimed with, but a
    # `git pull --rebase` has brought origin's RELEASED ROUND.json into the tree, so the local
    # claim reads 0 and neither the marker-vs-claim test nor a fresh beacon can speak. The open
    # RUN.json this sandbox started is the witness. This is the 11 Dec record, exactly.
    here, own, saved = sandbox(
        {"fixer_started": 0, "fixer_last_beat": 0},
        run_record={"started_ts": T0, "started": "21:17", "ended_ts": None, "ended": None,
                    "attempts": 2, "agents": ["a", "b"]},
        marker={"stamp": T0, "first": T0},
        remote={"fixer_started": 0})
    try:
        rc, out = capture(lambda: round_mod.claim("fixer"))
        run = jread(here, "RUN.json", {})
        rnd = jread(here, "ROUND.json", {})
        hist = jread(here, "RUN-HISTORY.json", [])
        ok &= say("re-claim at 98 min keeps the run's own start",
                  rc == 0 and abs(float(run.get("started_ts") or 0) - T0) < 2,
                  "RUN.json started_ts %.0f vs claim %.0f (drift %.0fs)"
                  % (float(run.get("started_ts") or 0), T0,
                     float(run.get("started_ts") or 0) - T0))
        ok &= say("  ... and ROUND.json's claim is that same start",
                  abs(float(rnd.get("fixer_started") or 0) - T0) < 2,
                  "fixer_started %.0f" % float(rnd.get("fixer_started") or 0))
        ok &= say("  ... a live record is not archived as killed",
                  not hist and run.get("attempts") == 2,
                  "RUN-HISTORY %d entries, attempts kept %s" % (len(hist), run.get("attempts")))
        ok &= say("  ... no window reset printed", "run window reset" not in out, "output clean")
    finally:
        restore(saved)
        shutil.rmtree(here, ignore_errors=True)
        shutil.rmtree(own, ignore_errors=True)

    # ---------------------------------------------------------------- C + D
    # A DEAD CLAIM FROM ANOTHER SANDBOX. No marker here: a fresh sandbox. ROUND.json on origin
    # holds a claim 98 minutes old whose last beat was 50 minutes ago, so the slot is stale and
    # this run may take it. The dead run's 98 minutes must not become this run's clock, and the
    # kill must be on the record.
    beat = T0 + 48 * 60          # the dead run's last sign of life: 50 minutes ago
    here, own, saved = sandbox(
        {"fixer_started": T0, "fixer_last_beat": beat},
        run_record={"started_ts": T0, "started": "21:17", "ended_ts": None, "ended": None,
                    "attempts": 3, "kept": 1, "agents": ["x"]},
        remote={"fixer_started": T0, "fixer_last_beat": beat})
    try:
        rc, out = capture(lambda: round_mod.claim("fixer"))
        run = jread(here, "RUN.json", {})
        hist = jread(here, "RUN-HISTORY.json", []) or []
        kills = [e for e in timeline(here) if e.get("ev") == "killed"]
        ok &= say("dead claim recovered, new run starts at its own claim",
                  rc == 0 and abs(float(run.get("started_ts") or 0) - now) < 5,
                  "new started_ts is now (%.0f), not the dead run's %.0f"
                  % (float(run.get("started_ts") or 0), T0))
        ok &= say("  ... the dead run is archived, not overwritten",
                  len(hist) == 1 and hist[0].get("attempts") == 3,
                  "RUN-HISTORY holds %d record(s), attempts %s"
                  % (len(hist), hist[0].get("attempts") if hist else None))
        ok &= say("  ... its end is its LAST BEAT, with a duration",
                  bool(hist) and abs(float(hist[0].get("ended_ts") or 0) - beat) < 2
                  and hist[0].get("ended_source") == "last heartbeat"
                  and abs(float(hist[0].get("duration_min") or 0) - 48.0) < 0.2,
                  "ended_ts %.0f (beat %.0f), source %s, duration %s min"
                  % (float(hist[0].get("ended_ts") or 0) if hist else 0, beat,
                     hist[0].get("ended_source") if hist else None,
                     hist[0].get("duration_min") if hist else None))
        ok &= say("  ... the kill is on TIMELINE.jsonl, named",
                  len(kills) == 1 and "fixer:" in (kills[0].get("d") or "")
                  and "ran 48 min" in (kills[0].get("d") or ""),
                  kills[0].get("d") if kills else "NO killed LINE")
        ok &= say("  ... and the run is told", "recovered a dead fixer claim" in out,
                  "printed by the claim")
    finally:
        restore(saved)
        shutil.rmtree(here, ignore_errors=True)
        shutil.rmtree(own, ignore_errors=True)

    # ---------------------------------------------------------------- E
    # A BEAT FROM THE PREVIOUS OCCUPANCY IS NOT THIS RUN'S END. fixer_last_beat is a fossil here:
    # it predates the dead record's own start, and reading it would give the run a negative life.
    here, own, saved = sandbox(
        {"fixer_started": T0, "fixer_last_beat": T0 - 4000},
        run_record={"started_ts": T0, "started": "21:17", "ended_ts": None, "ended": None},
        remote={"fixer_started": T0, "fixer_last_beat": T0 - 4000})
    try:
        rc, out = capture(lambda: round_mod.claim("fixer"))
        hist = jread(here, "RUN-HISTORY.json", []) or []
        ok &= say("a beat before the record's start is not its end",
                  bool(hist) and hist[0].get("ended_source") == "found dead, no beat"
                  and float(hist[0].get("duration_min") or -1) >= 0,
                  "source %s, duration %s min"
                  % (hist[0].get("ended_source") if hist else None,
                     hist[0].get("duration_min") if hist else None))
    finally:
        restore(saved)
        shutil.rmtree(here, ignore_errors=True)
        shutil.rmtree(own, ignore_errors=True)

    # ---------------------------------------------------------------- F
    # --heartbeat MUST NOT DRAG THE WINDOW FORWARD, AND MUST REPAIR A PREVIOUS RUN'S RECORD TO THE
    # WINDOW'S START. Both cases run through main(), which is what a run actually calls.
    here, own, saved = sandbox(
        {"fixer_started": T0, "fixer_last_beat": now - 60},
        run_record={"started_ts": T0, "started": "21:17", "ended_ts": None, "ended": None},
        marker={"stamp": T0, "first": T0},
        remote={"fixer_started": T0, "fixer_last_beat": now - 60})
    try:
        rc, out = capture(lambda: round_mod.main(["--heartbeat", "--doing", "test"]))
        run = jread(here, "RUN.json", {})
        ok &= say("heartbeat leaves this run's start alone",
                  abs(float(run.get("started_ts") or 0) - T0) < 2
                  and "run window reset" not in out,
                  "started_ts %.0f (claim %.0f)" % (float(run.get("started_ts") or 0), T0))
    finally:
        restore(saved)
        shutil.rmtree(here, ignore_errors=True)
        shutil.rmtree(own, ignore_errors=True)

    here, own, saved = sandbox(
        {"fixer_started": T0, "fixer_last_beat": now - 60},
        run_record={"started_ts": T0 - 7200, "started": "19:17",
                    "ended_ts": T0 - 7000, "ended": "19:40", "attempts": 4},
        marker={"stamp": T0, "first": T0},
        remote={"fixer_started": T0, "fixer_last_beat": now - 60})
    try:
        rc, out = capture(lambda: round_mod.main(["--heartbeat", "--doing", "test"]))
        run = jread(here, "RUN.json", {})
        ok &= say("heartbeat repairs a previous run's record to the WINDOW",
                  abs(float(run.get("started_ts") or 0) - T0) < 2 and "run window reset" in out,
                  "started_ts %.0f (window %.0f, not now %.0f)"
                  % (float(run.get("started_ts") or 0), T0, now))
    finally:
        restore(saved)
        shutil.rmtree(here, ignore_errors=True)
        shutil.rmtree(own, ignore_errors=True)

    # ---------------------------------------------------------------- G
    # A FORCE RELEASE OF A DEAD CLAIM IS AN AUTOPSY. It must close the dead record at the dead
    # run's last beat, say how long it ran, and put the kill on the timeline named - and the
    # `_run_record("end")` that follows must not stamp `now` back over that end.
    here, own, saved = sandbox(
        {"fixer_started": T0, "fixer_last_beat": beat, "phase": "measure"},
        run_record={"started_ts": T0, "started": "21:17", "ended_ts": None, "ended": None,
                    "attempts": 3},
        remote={"fixer_started": T0, "fixer_last_beat": beat})
    try:
        rc, out = capture(lambda: round_mod.release("fixer", force=True))
        run = jread(here, "RUN.json", {})
        hist = jread(here, "RUN-HISTORY.json", []) or []
        kills = [e for e in timeline(here) if e.get("ev") == "killed"]
        ok &= say("force release closes the dead record at its beat",
                  rc == 0 and bool(hist)
                  and abs(float(hist[0].get("ended_ts") or 0) - beat) < 2
                  and abs(float(run.get("ended_ts") or 0) - beat) < 2,
                  "archived ended_ts %s, RUN.json ended_ts %s (beat %.0f)"
                  % (hist[0].get("ended_ts") if hist else None, run.get("ended_ts"), beat))
        ok &= say("  ... with a duration, and a named kill on the timeline",
                  bool(hist) and abs(float(hist[0].get("duration_min") or 0) - 48.0) < 0.2
                  and len(kills) == 1 and "fixer:" in (kills[0].get("d") or ""),
                  "duration %s min, killed line %r"
                  % (hist[0].get("duration_min") if hist else None,
                     kills[0].get("d") if kills else None))
    finally:
        restore(saved)
        shutil.rmtree(here, ignore_errors=True)
        shutil.rmtree(own, ignore_errors=True)

    print("\n  %s" % ("all cases agree" if ok else "FAILURES ABOVE - the run window is not fixed"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
