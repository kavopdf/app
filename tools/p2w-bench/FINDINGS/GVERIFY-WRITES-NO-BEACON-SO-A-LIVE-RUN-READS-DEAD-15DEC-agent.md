> **CORRECTED 15 Dec, 11:56 IST - the central claim below is wrong and is kept here as the record.**
> The run that looked silent was not silent: `TIMELINE.jsonl` shows it beating at 11:29:29, 11:33:06
> and 11:36:29 IST, and `round.py` refused all three with "heartbeat from a run that does not hold
> fixer" because its sandbox-local claim marker was gone. The beacon froze at 11:09 and the relay
> reaped it at 45.9 minutes. The real finding, with the evidence table, is
> `FINDINGS/A-RESTART-DISOWNS-THE-RUNS-OWN-CLAIM-AND-EVERY-BEAT-AFTER-IT-IS-DISCARDED-15DEC-agent.md`.
> The recommendation below - a beat per batch in `gverify.py` - is still worth doing, and it would
> NOT have saved this run.

# `gverify.py` writes no beacon, so a run measuring Google reads dead for forty minutes

15 Dec 2026, relay run (claimed 11:56 IST). Written because this run reaped a live slot on the rule.

## What happened, in order

| UTC | event |
|:--|:--|
| 05:30:00 | fixer claims the slot (`claim: fixer takes the slot`, c0822dcaf) |
| 05:37:33 | beacon beat - `corpus-slice: 1 of 1 converted` |
| 05:39:09 | beacon beat - same doing |
| 05:59:20 | **commit** `gverify: 60 of 244 measured through Google on engine 514ec5c6` |
| 06:02:57 | **commit** 120 of 244 |
| 06:06:21 | **commit** 180 of 244 |
| 06:10:01 | **commit** 244 of 244, `matrix: 231 of 244`, capability table regenerated |
| 06:26:16 | relay force-releases the slot at 45.9 min since the last beat |

The run was working the whole time. Its last beat is 05:39 because `corpus-slice.py` beats and
`gverify.py` does not: `grep -n "beat(\|heartbeat" tools/p2w-bench/gverify.py` returns nothing.
`score-slice.py` beats (`score-slice: scoring, N s in`), `corpus-slice.py` beats, `attempt.py` beats,
`lastmessage.py` beats - the one tool that spends forty minutes in Drive does not.

## Why the beacon matters more than the commit

The claim path reads the newest of `<slot>_started`, `<slot>_last_beat` and `<slot>_doing_since`,
then the beacon branch, and reaps at 45 minutes. A Google re-measure of 244 documents takes ~40
minutes and commits four times; the commits move `origin/main`, but nothing in the claim path reads
a commit. So the measurement is invisible to the only reader that decides whether the run is alive,
and 40 > 45 - epsilon means the next cron reaps it every time.

## The fix, and how to know it worked

Call `beat()` (the `corpus-slice.py` pattern: `round.py --heartbeat --slot <owned slot> --doing ...`)
once per batch in `gverify.py`, and once per document in the `--collect` path. Prove it by watching
a run that measures Google and checking that `git log origin/beacon-fixer` advances while it works;
a run measuring 244 documents must produce at least four beats inside the window.

Do NOT widen `CLAIM_STALE_MIN["fixer"]`. The window is 45 because a dead run costs one slot and a
live one of 45 minutes is never doubled; the defect is the missing beat, not the window.
