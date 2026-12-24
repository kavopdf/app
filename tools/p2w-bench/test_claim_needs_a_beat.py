#!/usr/bin/env python3
"""test_claim_needs_a_beat.py - a claim that never beat is not evidence the slot is alive.

THE BUG THIS PINS

  `round.py --claim-fixer` decides "is a previous run still working?" from the newest of
  {<slot>_started, <slot>_last_beat, <slot>_doing_since}. The claim stamp is written BY THE CLAIM,
  so a run that claims and then dies before its first heartbeat is measured against its own claim
  and looks alive for the whole CLAIM_STALE_MIN window - 45 minutes - with nothing running.

  Measured 15 Dec 2026, before the fix, on origin/main:

      fixer_started    1797319796.6   07:29:56Z
      fixer_last_beat  1797316209.3   06:30:09Z   (82 minutes older than the claim)
      refs/heads/beacon-fixer        last commit 06:30:09Z
      TIMELINE.jsonl                 last line 06:56:09Z
      origin/main                    last commit = the claim itself, 07:29:56Z

  Twenty-three minutes after that claim, `--claim-fixer` answered "fixer busy - last activity 22
  min ago". The relay had to `--release-fixer --force` to get the slot, which is the manual
  workaround for a rule that should not need one. The claim produced 0 beats, 0 commits, 0
  attempts: it is the "43 percent of claims die without releasing" shape, and it held a slot.

WHAT IS ASSERTED (claim() returns 1 = stand down, 0 = the slot is yours)

  1. claim 22 min old, no beat since it, last real beat 82 min old   -> NOT busy (reaped)
  2. claim 5 min old, no beat since it                                -> busy (start-up grace)
  3. claim 22 min old, beat 3 min old (at/after the claim)             -> busy (a live run)
  4. claim 60 min old, beat 40 min old (at/after the claim)            -> busy (live, long run)
  5. claim 60 min old, beat 60 min old (no beat since the claim)       -> NOT busy (reaped)
  6. no claim at all                                                   -> NOT busy (free)

Run: python3 tools/p2w-bench/test_claim_needs_a_beat.py
"""
import contextlib
import importlib.util
import io
import os
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def load_round():
    spec = importlib.util.spec_from_file_location("round_under_test",
                                                 os.path.join(HERE, "round.py"))
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def busy_for(claim_age_min, beat_age_min, name="fixer"):
    """Run claim() against a synthetic ROUND.json. True when it stands down.

    Every side effect outside the decision is stubbed: this test is about the verdict, and a test
    that commits to a real repository is a test nobody can run twice.
    """
    mod = load_round()
    now = time.time()
    state = {"round": 1, "rounds_total": 3, "phase": "fix", "started": now, "history": []}
    for n in ("fixer", "baseline", "classifier", "gverify"):
        state["%s_started" % n] = 0
        state["%s_last_beat" % n] = 0
    if claim_age_min is not None:
        state["%s_started" % name] = now - claim_age_min * 60
    if beat_age_min is not None:
        state["%s_last_beat" % name] = now - beat_age_min * 60

    mod.load = lambda: dict(state)
    mod._own_claim_stamp = lambda _n: 0
    # A TEST THAT CALLS claim() MUST NOT WRITE THIS SANDBOX'S OWN CLAIM MARKER.
    #
    # Measured 24 Dec 2026, in a live fixer run: selfcheck.py runs every .py in this directory with
    # --help, this file ignores argv, and its claim() call ended in round._write_own_claim(), which
    # writes /tmp/p2w-own-claim-fixer.json - the ONE witness owned_slot() reads to decide whether
    # this sandbox holds the fixer slot. The marker was restamped with the test's own time.time()
    # while ROUND.json still carried the run's real fixer_started, so abs(own - claimed) > 1 and
    # round.py --heartbeat answered "no fixer claim held by this sandbox - beacon written, slot
    # untouched" for the rest of the run: the beacon stopped landing and a live run read as dead
    # to the next one. The docstring above says every side effect outside the decision is stubbed;
    # this one was not, and it is the one that destroys the claim.
    mod._own_claim_first = lambda _n: 0.0
    mod._remote_json = lambda: {}
    mod._beacon_remote = lambda _n: 0
    mod.sh = lambda *a, **k: ""
    for stub in ("save", "_write", "_commit", "commit", "push", "_push", "_write_own_claim"):
        if hasattr(mod, stub):
            setattr(mod, stub, lambda *a, **k: None)

    out = io.StringIO()
    try:
        with contextlib.redirect_stdout(out):
            rc = mod.claim(name)
    except SystemExit as e:                      # a refusal path that exits is still a refusal
        rc = e.code if isinstance(e.code, int) else 1
    except Exception as e:                       # anything after the verdict is not the verdict
        print("       (claim() raised after the verdict: %s: %s)" % (type(e).__name__, e))
        rc = 0
    said = out.getvalue().strip().replace("\n", " | ")[:110]
    return rc == 1, said


def case(label, claim_age, beat_age, want_busy):
    busy, said = busy_for(claim_age, beat_age)
    good = busy == want_busy
    print("  %-4s %-56s %s" % ("PASS" if good else "FAIL", label,
                               "busy" if busy else "free"))
    if not good:
        print("       want %s, said: %s" % ("busy" if want_busy else "free", said))
    return good


def main():
    print("a claim that never beat must not hold the slot:")
    ok = True
    # 1. THE 15 DEC CASE. Claimed 22 minutes ago, never beat, last beat 82 minutes old.
    ok &= case("claim 22 min old, no beat since it, last beat 82 min", 22, 82, False)
    # 2. the start-up grace - a run that claimed five minutes ago has not had time to beat.
    ok &= case("claim 5 min old, no beat since it", 5, 200, True)
    # 3. a live run: it claimed 22 minutes ago and beat 3 minutes ago.
    ok &= case("claim 22 min old, beat 3 min ago", 22, 3, True)
    # 4. a live run longer than the stale window, still beating.
    ok &= case("claim 60 min old, beat 40 min ago", 60, 40, True)
    # 5. a run that claimed an hour ago and stopped beating at the claim: dead, and reclaimable.
    ok &= case("claim 60 min old, beat 60 min ago (none since)", 60, 60, False)
    # 6. no claim at all: the slot is free.
    ok &= case("no claim", None, None, False)
    # 7. THE 16 DEC CASE - THE HOLE THE FIRST FIX LEFT. Claimed 25 minutes ago and never beat, but the
    # PREVIOUS run's last beat was only 39 minutes old. The first fix measured the beat-less claim
    # from the last real beat but still compared that age against CLAIM_STALE_MIN, so the dead claim
    # was reaped only once the OLD beat crossed 45 minutes: it held the slot for 31 minutes after a
    # claim that produced nothing. Measured on origin this run: claim 22:23:29Z, zero beats, zero
    # beacons, "busy - last activity 39 min ago (stale after 45 min)" at 22:48, slot taken at 22:54.
    ok &= case("claim 25 min old, no beat since it, last beat 39 min", 25, 39, False)
    # 8. and the grace still protects a run that has just claimed and is still starting up.
    ok &= case("claim 14 min old, no beat since it, last beat 39 min", 14, 39, True)
    print("\n  %s" % ("all cases agree" if ok
                     else "FAILURES ABOVE - a dead claim can still hold the slot"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
