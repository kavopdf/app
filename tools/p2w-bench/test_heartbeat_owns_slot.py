#!/usr/bin/env python3
"""test_heartbeat_owns_slot.py - a beacon may only be written by the sandbox that holds the slot.

THE BUG THIS PINS
  `round.py --heartbeat` decided it had a claim to refresh from `s2.get("<slot>_started")`. ROUND.json
  is committed and pushed, and the documented setup order for every run is

      round.py --heartbeat --doing "relay: cloned, checking the slot"
      git checkout -- tools/p2w-bench/
      git pull --rebase origin main

  so the file a fresh sandbox reads is ANOTHER RUN'S claim, and the test "is there a claim in this
  file" is true for a sandbox that holds nothing at all. The mandated first command therefore
  refreshed the fixer's beacon from a run that had not claimed anything.

  Measured 11 Dec 23:14 IST: this relay's own first command printed "fixer claim refreshed" for a
  fixer whose last real beat was 17:37:17Z, from a sandbox holding no claim. The consequence is not
  cosmetic: the relay then stands down ("the :50 run is alive"), and the beacon it wrote makes the
  NEXT relay stand down too. A dead pipeline reports itself healthy for ever.

  The second half of the same fault: `corpus-slice._beat_slot()` returned "the newest claim in
  ROUND.json", so a conversion run in a clone that held nothing stamped a DEAD baseline's beacon
  (claim 17:37:57Z, never beaten) 244 times, because that claim was newer than the live fixer's.

WHAT IS ASSERTED
  1. fresh sandbox, rival fixer claim in ROUND.json, no marker  -> fixer_last_beat UNCHANGED
  2. sandbox holds the fixer (marker == claim)                  -> fixer_last_beat refreshed
  3. sandbox holds only the baseline, no --slot                 -> baseline refreshed, fixer NOT
  4. sandbox holds the baseline, asks --slot fixer explicitly   -> fixer NOT refreshed
  5. corpus-slice._beat_slot() with no owned claim              -> "unclaimed"
  6. corpus-slice._beat_slot() with fixer owned, newer dead     -> "fixer", not the dead slot
     baseline claim in the file
  7. sandbox holds the baseline, --slot baseline explicitly     -> baseline refreshed

Run: python3 tools/p2w-bench/test_heartbeat_owns_slot.py
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
SLOTS = ("fixer", "baseline", "classifier", "gverify")


def sandbox(claims, markers, doing="test beat"):
    """A throwaway directory that is a clone as far as round.py can tell: round.py + ROUND.json.

    claims  - {slot: stamp} written into ROUND.json (what origin carried)
    markers - {slot: stamp} written into P2W_OWN_CLAIM_DIR (what THIS sandbox claimed)
    """
    root = tempfile.mkdtemp(prefix="p2w-beat-")
    # round.py imports its siblings (gvrecord, beacon, ...), so the sandbox carries every module and
    # only ROUND.json is the throwaway one. Copying is cheaper than reasoning about which imports are
    # pure, and it keeps the real tools directory out of a test that writes state files.
    for f in os.listdir(HERE):
        if f.endswith(".py"):
            shutil.copy(os.path.join(HERE, f), os.path.join(root, f))
    state = {"round": 1, "rounds_total": 3, "phase": "fix", "started": time.time(),
             "history": []}
    for n in SLOTS:
        state["%s_started" % n] = 0
    for n, ts in claims.items():
        state["%s_started" % n] = ts
        state["%s_last_beat" % n] = 0
    with open(os.path.join(root, "ROUND.json"), "w", encoding="utf-8") as f:
        json.dump(state, f)
    own = tempfile.mkdtemp(prefix="p2w-beat-own-")
    for n, ts in markers.items():
        with open(os.path.join(own, "p2w-own-claim-%s.json" % n), "w", encoding="utf-8") as f:
            json.dump({"stamp": ts}, f)
    return root, own


def beat(root, own, extra=()):
    env = dict(os.environ, P2W_OWN_CLAIM_DIR=own)
    p = subprocess.run([sys.executable, os.path.join(root, "round.py"),
                        "--heartbeat", "--doing", "test beat"] + list(extra),
                       capture_output=True, text=True, env=env, timeout=120)
    with open(os.path.join(root, "ROUND.json"), encoding="utf-8") as f:
        return json.load(f), p.stdout.strip(), p.returncode


def case(label, claims, markers, want_beaten, want_untouched, extra=()):
    root, own = sandbox(claims, markers)
    try:
        after, out, rc = beat(root, own, extra)
    finally:
        shutil.rmtree(root, ignore_errors=True)
        shutil.rmtree(own, ignore_errors=True)
    bad = []
    if rc != 0:
        bad.append("exit %d" % rc)
    for n in want_beaten:
        if not after.get("%s_last_beat" % n):
            bad.append("%s NOT beaten" % n)
    for n in want_untouched:
        if after.get("%s_last_beat" % n):
            bad.append("%s beaten by a sandbox that does not hold it" % n)
    print("  %-4s %-58s %s" % ("PASS" if not bad else "FAIL", label,
                               "" if not bad else "; ".join(bad)))
    if bad:
        print("       said: %s" % out.replace("\n", " | ")[:140])
    return not bad


def slice_slot(claims, markers):
    """corpus-slice._beat_slot() in a sandbox built the same way."""
    root, own = sandbox(claims, markers)
    try:
        env = dict(os.environ, P2W_OWN_CLAIM_DIR=own, PYTHONPATH=root)
        code = ("import importlib.util,sys;"
                "s=importlib.util.spec_from_file_location('cs',%r);"
                "m=importlib.util.module_from_spec(s);s.loader.exec_module(m);"
                "print(m._beat_slot())" % os.path.join(root, "corpus-slice.py"))
        p = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True,
                           env=env, timeout=120)
        return (p.stdout.strip().splitlines() or [""])[-1]
    finally:
        shutil.rmtree(root, ignore_errors=True)
        shutil.rmtree(own, ignore_errors=True)


def main():
    now = time.time()
    live_fixer = now - 600          # the live :50 run's claim, 10 minutes old
    dead_base = now - 60            # a baseline that claimed a minute ago and never beat
    ok = True
    print("a beacon may only be written by the sandbox that holds the slot:")

    # 1. THE 11 DEC BUG. A fresh clone: the rival's claim is in ROUND.json, this sandbox has no marker.
    ok &= case("fresh sandbox, rival fixer claim, no marker",
               {"fixer": live_fixer}, {}, [], ["fixer"])

    # 2. the run that holds the fixer
    ok &= case("sandbox holds the fixer (marker == claim)",
               {"fixer": live_fixer}, {"fixer": live_fixer}, ["fixer"], [])

    # 3. a baseline run that never passes --slot (score-slice.py does exactly this)
    ok &= case("sandbox holds only the baseline, no --slot",
               {"fixer": live_fixer, "baseline": dead_base},
               {"baseline": dead_base}, ["baseline"], ["fixer"])

    # 4. an explicit ask for a slot this sandbox does not hold
    ok &= case("sandbox holds the baseline, asks --slot fixer",
               {"fixer": live_fixer, "baseline": dead_base},
               {"baseline": dead_base}, [], ["fixer"], extra=("--slot", "fixer"))

    # 5. a conversion in a clone that holds nothing - pod-prep.sh inside install-gate.sh
    got = slice_slot({"fixer": live_fixer, "baseline": dead_base}, {})
    good = got == "unclaimed"
    ok &= good
    print("  %-4s %-58s got %r want 'unclaimed'" % ("PASS" if good else "FAIL",
                                                   "corpus-slice: no owned claim", got))

    # 6. THE OTHER HALF. The dead baseline's claim is NEWER than the live fixer's.
    got = slice_slot({"fixer": live_fixer, "baseline": dead_base},
                     {"fixer": live_fixer})
    good = got == "fixer"
    ok &= good
    print("  %-4s %-58s got %r want 'fixer'" % ("PASS" if good else "FAIL",
                                                "corpus-slice: fixer owned, dead baseline newer", got))

    # 7. and the baseline run's own conversion still beats the baseline
    ok &= case("sandbox holds the baseline, asks --slot baseline",
               {"fixer": live_fixer, "baseline": dead_base},
               {"baseline": dead_base}, ["baseline"], ["fixer"], extra=("--slot", "baseline"))

    print("\n  %s" % ("all cases agree" if ok else "FAILURES ABOVE - a beacon can still lie"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
