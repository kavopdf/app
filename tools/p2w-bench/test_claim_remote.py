#!/usr/bin/env python3
"""test_claim_remote.py - the claim must read the REMOTE, never its own working file.

THE BUG THIS PINS
  round.py --claim-fixer commits ROUND.json and pushes it. When the push is refused it used to
  `git pull -q --rebase` and then `load()` - its own working file. On a working run that file is
  DIRTY (every tool in the directory writes ROUND.json/RUN.json), so the pull fails, `load()`
  returns the file this very call just wrote, `other` is the claim from seconds ago, its age is 0,
  and the run stands down from a slot nobody holds.

  Measured 24 Nov 18:59 IST, in a real fixer run: --claim-fixer printed
      "fixer busy - another run claimed and pushed first (no detail). Standing down."
  while `git show origin/main:tools/p2w-bench/ROUND.json` said `"fixer_started": 0`. The slot was
  free. The run only continued because a human-shaped reader disbelieved the tool.

  A second, quieter half: the old code printed "claimed at HH:MM" after a REJECTED push, so a run
  believed it held a slot the other fixer could not see. Two runs then edit the engine at once.

THE SECOND BUG THIS PINS - 11 DEC, THE OTHER DIRECTION
  "Is this stamp mine?" was answered from RUN.json's `started_ts`. RUN.json is committed and pushed
  with the claim, so a FRESH sandbox reads the PREVIOUS run's RUN.json, whose `started_ts` equals
  the claim on origin by construction, and concludes "that is my own claim" - freeing a slot a live
  run holds. Measured 11 Dec 18:13 IST: the :50 run claimed at 17:59 and beat at 18:03
  ("corpus-slice: 16 of 16 converted"), 10 minutes inside the 45-minute window, and the :10 relay's
  --claim-fixer printed "fixer claimed at 18:13 (on origin)". It took a live slot.

  The witness is now a marker file in THIS sandbox (round._own_claim_stamp), written by claim() when
  it wins the slot, and P2W_OWN_CLAIM_DIR lets this test drive it in a temp directory.

WHAT IS ASSERTED
  1. a rival claim on origin, recent            -> stands down (return 1)
  2. no claim on origin, our own fresh claim    -> claims (return 0), and the claim is re-pushed
     in this sandbox's own file (the 24 Nov bug)
  3. a rival claim on origin that is stale      -> claims (return 0)
  4. origin equals the claim we just wrote      -> claims (return 0); it is ours, not a rival's
  5. the claim never reaches origin             -> stands down (return 1), never "claimed at"
  6. fresh sandbox, live rival, RUN.json whose  -> stands down (return 1). The 11 Dec bug: the
     started_ts equals the rival's claim           previous run's RUN.json is on origin and proves
                                                   nothing about who is home.

Run: python3 tools/p2w-bench/test_claim_remote.py
"""
import importlib.util
import json
import os
import shutil
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))
_spec = importlib.util.spec_from_file_location("round", os.path.join(HERE, "round.py"))
round_mod = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(round_mod)


class Fake:
    """Stands in for sh(), load() and save() so the claim can be driven without a repository."""

    def __init__(self, local, remote, push_ok=True, beacon=None):
        self.local = local
        self.remote = remote
        self.push_ok = push_ok
        # THE BEACON BRANCH, WHICH IS A DIFFERENT THING FROM origin/main.
        # A run that is measuring the corpus commits nothing for forty minutes, so origin/main's
        # `fixer_last_beat` is still its claim and every other slot reads it as dead. --heartbeat
        # now pushes the beat to refs/heads/beacon-<slot> and claim() reads that before reaping.
        self.beacon = beacon
        self.calls = []

    def sh(self, cmd, timeout=290):
        self.calls.append(cmd)
        if cmd.startswith("git show origin/main"):
            return 0, json.dumps(self.remote)
        if cmd.startswith("git show refs/remotes/origin/beacon-"):
            if self.beacon is None:
                return 1, "fatal: path does not exist in the beacon branch"
            return 0, json.dumps(self.beacon)
        if cmd.startswith("git fetch"):
            return 0, ""
        if "git push" in cmd:
            if not self.push_ok:
                return 1, "! [rejected] main -> main (fetch first)"
            # A PUSH THAT LANDS PUTS OUR ROUND.json ON ORIGIN. The old fake left `remote` frozen, so
            # the read-back after a successful push still saw the rival's value and every case that
            # should have claimed reported "LOCAL ONLY".
            self.remote = dict(self.local)
            return 0, ""
        if "git pull" in cmd:
            return 0, ""
        return 0, ""

    def load(self):
        return dict(self.local)

    def save(self, s):
        self.local.update(s)


def run_case(name, local, remote, push_ok, want, note="", own=None, here=None, beacon=None):
    """own: the stamp THIS sandbox claimed with (None = this sandbox never claimed)."""
    tmp = tempfile.mkdtemp(prefix="p2w-claim-")
    f = Fake(local, remote, push_ok, beacon=beacon)
    orig = (round_mod.sh, round_mod.load, round_mod.save, round_mod.note,
            round_mod._timeline, round_mod._run_record, round_mod._handoff,
            round_mod.OWN_CLAIM_DIR, round_mod.HERE)
    round_mod.OWN_CLAIM_DIR = tmp
    if here is not None:
        round_mod.HERE = here
    if own:
        with open(os.path.join(tmp, "p2w-own-claim-fixer.json"), "w", encoding="utf-8") as fh:
            json.dump({"stamp": own}, fh)
    round_mod.sh = f.sh
    round_mod.load = f.load
    round_mod.save = f.save
    round_mod.note = lambda *a, **k: None
    round_mod._timeline = lambda *a, **k: None
    round_mod._run_record = lambda *a, **k: None
    round_mod._handoff = lambda *a, **k: None
    try:
        got = round_mod.claim("fixer")
    finally:
        (round_mod.sh, round_mod.load, round_mod.save, round_mod.note,
         round_mod._timeline, round_mod._run_record, round_mod._handoff,
         round_mod.OWN_CLAIM_DIR, round_mod.HERE) = orig
        shutil.rmtree(tmp, ignore_errors=True)
    ok = got == want
    print("  %-4s %-52s got %d want %d %s" % ("PASS" if ok else "FAIL", name, got, want, note))
    return ok


def stamp_case(name, own, beacon=None, want_own=True):
    """Claim with our own marker set and NO claim anywhere, and assert the stamp we claim with."""
    tmp = tempfile.mkdtemp(prefix="p2w-claim-")
    f = Fake({"fixer_started": 0}, {"fixer_started": 0}, True, beacon=beacon)
    orig = (round_mod.sh, round_mod.load, round_mod.save, round_mod.note,
            round_mod._timeline, round_mod._run_record, round_mod._handoff,
            round_mod.OWN_CLAIM_DIR)
    round_mod.OWN_CLAIM_DIR = tmp
    with open(os.path.join(tmp, "p2w-own-claim-fixer.json"), "w", encoding="utf-8") as fh:
        json.dump({"stamp": own}, fh)
    round_mod.sh = f.sh
    round_mod.load = f.load
    round_mod.save = f.save
    round_mod.note = lambda *a, **k: None
    round_mod._timeline = lambda *a, **k: None
    round_mod._run_record = lambda *a, **k: None
    round_mod._handoff = lambda *a, **k: None
    try:
        got = round_mod.claim("fixer")
        stamp = f.local.get("fixer_started")
    finally:
        (round_mod.sh, round_mod.load, round_mod.save, round_mod.note,
         round_mod._timeline, round_mod._run_record, round_mod._handoff,
         round_mod.OWN_CLAIM_DIR) = orig
        shutil.rmtree(tmp, ignore_errors=True)
    ok = got == 0 and stamp is not None and (
        abs(float(stamp) - float(own)) < 1.0 if want_own else abs(float(stamp) - float(own)) > 60.0)
    print("  %-4s %-52s claimed %d, stamp %s, want %s"
          % ("PASS" if ok else "FAIL", name, got, "%.0f" % stamp if stamp else stamp,
             "our own %.0f" % own if want_own else "a fresh stamp"))
    return ok


def main():
    now = time.time()
    fresh = now - 120          # 2 minutes ago
    fresh10 = now - 600        # 10 minutes ago - inside the 45-minute window
    stale = now - 60 * 60 * 6  # 6 hours ago
    ok = True
    print("claim reads origin, not its own working file:")

    # 1. a real rival, recent. Our own file holds nothing - that is what a fresh clone looks like,
    # and a rival's timestamp is a DIFFERENT float from anything this run wrote.
    ok &= run_case("rival claim on origin, 2 min old",
                   {"fixer_started": 0}, {"fixer_started": fresh}, True, 1)

    # 2. THE 24 NOV BUG. No claim on origin at all; our own fresh claim is in the local file.
    ok &= run_case("no claim on origin, our own fresh claim locally",
                   {"fixer_started": fresh}, {"fixer_started": 0}, True, 0,
                   "(the 24 Nov stand-down)", own=fresh)

    # 3. a rival that has gone stale
    ok &= run_case("stale rival claim on origin, 6 h old",
                   {"fixer_started": 0}, {"fixer_started": stale}, True, 0)

    # 3b. THE 12 DEC BUG. The committed ROUND.json says the rival's claim is six hours old, but the
    # rival's beacon branch carries a beat two minutes ago: the run is MEASURING, not dead, and it
    # has committed nothing for six hours because measuring commits nothing. This run's own slot was
    # force-released on exactly this evidence - "dead 36.8 min with zero beats" - while it was
    # beating every twelve minutes locally. It must read busy.
    ok &= run_case("stale claim on origin, rival beacon 2 min old",
                   {"fixer_started": 0}, {"fixer_started": stale}, True, 1,
                   "(the 12 Dec reaped-live-run)",
                   beacon={"fixer_started": stale, "fixer_last_beat": fresh})

    # 3c. the same, but the beacon is stale too: a dead run's beacon must not hold the slot for ever.
    ok &= run_case("stale claim on origin, rival beacon also stale",
                   {"fixer_started": 0}, {"fixer_started": stale}, True, 0,
                   "(a stale beacon is not a heartbeat)",
                   beacon={"fixer_started": stale, "fixer_last_beat": stale})

    # 4. origin already holds exactly what we wrote - it is ours
    ok &= run_case("origin equals the claim we just wrote",
                   {"fixer_started": fresh}, {"fixer_started": fresh}, True, 0,
                   "(identical value = ours)", own=fresh)

    # 4b. OUR OWN UNPUSHED CLAIM'S BEAT IS NOT THE RIVAL'S ACTIVITY - measured 25 Dec 03:5x IST.
    # This sandbox claimed at 03:55, was killed before the push landed, and re-entered. origin's
    # claim was a dead rival's (21:49Z, last beat 20:35Z, no fixer_doing_since key at all). The
    # merge kept the local fixer_doing_since (03:56) as if origin had it, so `newest` read "last
    # activity 1 min ago" and the dead claim could not be reaped: "fixer busy - last activity 1
    # min ago (stale after 45 min)" against a slot whose holder had been dead for an hour.
    dead_rival = now - 40 * 60
    ok &= run_case("dead rival on origin, our own unpushed beat locally",
                   {"fixer_started": fresh, "fixer_last_beat": now - 60,
                    "fixer_doing_since": now - 60},
                   {"fixer_started": dead_rival, "fixer_last_beat": dead_rival - 10 * 60},
                   True, 0, "(our beat is not the rival's)", own=fresh)

    # 5. the claim never lands
    ok &= run_case("push refused and no rival - must not claim",
                   {"fixer_started": fresh}, {"fixer_started": 0}, False, 1,
                   "(a claim nobody can see is not a claim)")

    # 6. THE 11 DEC BUG, the other direction. A fresh sandbox: origin holds a rival's claim ten
    # minutes old, and origin's RUN.json - the previous run's, pushed with its claim - carries
    # started_ts equal to that claim. That used to read as "my own claim" and free a live slot.
    here = tempfile.mkdtemp(prefix="p2w-here-")
    with open(os.path.join(here, "RUN.json"), "w", encoding="utf-8") as fh:
        json.dump({"started_ts": fresh10, "started": "17:59", "attempts": 0}, fh)
    live = {"fixer_started": fresh10, "fixer_last_beat": fresh10,
            "fixer_doing": "corpus-slice: 16 of 16 converted"}
    ok &= run_case("fresh sandbox, live rival 10 min old, rival RUN.json",
                   dict(live), dict(live), True, 1,
                   "(the 11 Dec stolen slot)", here=here)
    shutil.rmtree(here, ignore_errors=True)

    # 7. THE 12 DEC BUG - A REBASE MID-RUN RESETS THE RUN'S OWN WINDOW.
    # The run claimed at 03:57, pulled to refresh ROUND.json, and the remote copy said the previous
    # run had released (fixer_started = 0). The local file then carried 0, so `_own` was false and
    # the re-claim stamped time.time(): runclock.py printed "claimed 22:38, elapsed 2 min" for a run
    # 115 minutes old, and the 60-minute checkpoint never arrived because the clock kept restarting.
    # The sandbox's own marker is the witness that it already held the slot, so the window is kept.
    ok &= stamp_case("rebase mid-run: origin released, our own marker 11 min old", fresh10)

    # 8. THE 12 DEC LONG-RUN BUG - A RUN PAST THE 45-MINUTE WINDOW IS STILL THE SAME RUN.
    # A run that measures the corpus passes 45 minutes without re-claiming; the pull brings origin's
    # released ROUND.json, and the next --claim-fixer used to restamp the clock. Measured 12 Dec on
    # the fixer itself: claimed 05:55, re-claimed 06:52, and runclock.py printed "CHECKPOINT IN
    # 58 MIN" for a run 57 minutes old. The beacon this run pushes on every --heartbeat is the
    # witness: a beat at or after the marker means the sandbox has been alive and working since it
    # claimed.
    long_ago = now - 57 * 60
    ok &= stamp_case("re-claim at 57 min, our own beacon is fresh", long_ago,
                     beacon={"fixer_started": long_ago, "fixer_last_beat": now - 60})

    # 8b. AND THE PROPERTY THE WINDOW EXISTS TO PROTECT: a slot whose run really died still restamps,
    # because its beacon stopped advancing. If this ever passes the other way, a dead run holds the
    # slot for ever.
    ok &= stamp_case("re-claim at 57 min, our beacon also 57 min old", long_ago,
                     beacon={"fixer_started": long_ago, "fixer_last_beat": long_ago}, want_own=False)

    print("\n  %s" % ("all cases agree" if ok else "FAILURES ABOVE - the claim is not fixed"))
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
