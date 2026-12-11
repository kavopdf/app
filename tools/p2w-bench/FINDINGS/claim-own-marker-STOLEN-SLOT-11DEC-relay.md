# THE RELAY STOLE A LIVE SLOT - THE "IS THIS CLAIM MINE?" TEST READ A FILE BOTH SANDBOXES SHARE

11 Dec 2026, relay run (:10), claimed 18:13 IST. Fixed in this run, with a test that fails on the
old code.

## What happened, measured

    :50 fixer   claimed 17:59  (fixer_started 1796992175.30), pushed "claim: fixer takes the slot"
    :50 fixer   beat    18:03  (fixer_last_beat 1796992409.29) "corpus-slice: 16 of 16 converted"
    :10 relay   --claim-fixer at 18:13 printed:
                  fixer claimed at 18:13 (on origin)

Ten minutes inside a 45-minute stale window, and the relay was handed a slot a live run was holding.
Had it gone on to work, two sandboxes would have edited one tree - the 17 Nov and 29 Nov failure
(`cf2f9c6` reverting a 218-line engine fix; two runs' beats and attempts mixed into one TIMELINE).

This run stood down instead: it restored the :50 run's claim stamps and did no document work.

## The mechanism

`round.claim()` has to answer one question: *is the stamp I just read back out of origin the one I
put there, or a rival's?* A run re-entering its own claim (retry in the same slot, second call after
its own push landed) must not stand down from the slot it holds.

It answered that from `RUN.json`'s `started_ts`:

    _own = bool(_run_started) and abs(_run_started - float(_local_claim)) < 120.0

But `claim()` resets `RUN.json` with `started_ts = time.time()` and **pushes it with the claim**. So
origin's `RUN.json` permanently carries the *previous* run's claim stamp. A fresh sandbox does
`git checkout -- tools/p2w-bench/` first (the brief requires it), which brings that file into the
working copy, so on the fresh sandbox:

    origin ROUND.json fixer_started == 1796992175.30
    origin RUN.json  started_ts     == 1796992175.30   <- same run wrote both
    => _own is True => s["fixer_started"] = 0 => age 1e9 => "the slot is free"

Every claim that pushed its `RUN.json` sets this trap for the next run. It is not specific to
relays; any fresh sandbox reading a claim that a previous run pushed can free it.

## The fix

The witness is now a file in **this sandbox**, written by `claim()` when it wins the slot:

    OWN_CLAIM_DIR = os.environ.get("P2W_OWN_CLAIM_DIR", "/tmp")
    /tmp/p2w-own-claim-<slot>.json   {"stamp": <the stamp we claimed with>, "at": "HH:MM"}

    _own = _own_claim_stamp(name) and abs(_own_claim_stamp(name) - _local_claim) < 1.0

A re-entry in the same sandbox finds the marker and proceeds. A different sandbox has no marker,
whatever origin's `RUN.json` says, and stands down. `P2W_OWN_CLAIM_DIR` exists so the test can drive
it in a temp directory.

The `RUN.json` read is gone from `claim()`. Nothing else in the tree reads `started_ts` for this
question (`grep started_ts tools/p2w-bench/*.py` - `report.py`, `attempt.py` and `pending.py` read it
as the run's own window, which is what it is).

## The test was not testing

`test_claim_remote.py` was 3 of 5 FAILING before this change, on an unmodified tree:

    FAIL no claim on origin, our own fresh claim locally      got 1 want 0
    FAIL stale rival claim on origin, 6 h old                 got 1 want 0
    FAIL origin equals the claim we just wrote                got 1 want 0

Two reasons, both in the harness: it read the **real** `RUN.json` out of the repo (so its verdict
depended on whatever the last run had written), and its `Fake.sh` left `remote` frozen after a
successful `git push`, so the read-back after a landed claim still saw the rival's value and every
case that should have claimed printed "LOCAL ONLY". A guard with three red cases is not a guard.

The harness now: seeds the own-claim marker in a temp dir (`own=`), copies `local` into `remote` on a
successful push, and takes a `here=` temp directory holding a `RUN.json` whose `started_ts` equals the
rival's claim.

    new test vs new code : 6 of 6 PASS
    new test vs HEAD code: FAIL case 4 (got 1 want 0) and FAIL case 6 (got 0 want 1 - the stolen slot)

Case 6 is this run's failure, written down so it cannot come back:

    fresh sandbox, live rival 10 min old, rival RUN.json   got 0 want 1   <- old code claims it

## What would overturn this

If a *single* sandbox can legitimately hold the slot across two different sandboxes' processes (it
cannot: each cron runs in its own pod, and /tmp is not shared), the marker would wrongly refuse a
re-entry. The evidence it does not: case 4 - origin equals the claim we wrote, marker present -
claims, which is the re-entry path.
