# THE BEACON NEVER LEFT THE SANDBOX, AND THAT IS WHY 43 PERCENT OF CLAIMS LOOK ABANDONED

Measured 12 Dec 2026 by the fixer, on its own slot.

## What happened

This run claimed the fixer slot at 05:55 IST. It then measured the whole corpus through Google
Drive - 244 documents, 244 renders, three `run_program` calls at concurrency 10 - which commits
nothing while it runs. It called `round.py --heartbeat` at 06:07 and again at 06:19.

At 06:32 the `:50` relay wrote:

    tools/p2w-bench/BLOCKERS.md, commit d39a42e69
    "the :50 fixer claim was dead 36.8 min with zero beats; the live baseline is the .txt leg,
     not a rival"

and force-released the fixer slot at commit `3286589c5`, while the run was working.

## Why, exactly

`round.py`'s `claim()` decides staleness from `<slot>_last_beat` in `ROUND.json` **on origin**
(`_remote_json()` -> `git show origin/main:...`). `--heartbeat` writes that field to the LOCAL
`ROUND.json` (`save(s2)`) and never pushed it. The state files reach origin only when the run makes
a real commit and pushes, and a run measuring 244 documents commits nothing for forty minutes.

So the beat existed and origin could not see it. The 45-minute window was never the problem: the
beats were 12 minutes apart. The propagation was.

That is the same shape as the 43 percent of claims the ledger calls abandoned - a run that is
working, cannot prove it, and gets reaped. `FINDINGS/FORTY-THREE-PERCENT-OF-CLAIMS-DIE-WITHOUT-
RELEASING-11DEC-agent.md` named the symptom. This is the mechanism for the part of it that is
"the run was alive and the slot went away".

## The fix, and why a separate branch

    _push_beacon(slot)    --heartbeat now commits the seven state files and pushes them
    _beacon_remote(slot)  claim() reads the beacon before reaping a slot that looks stale

Pushing to `main` cannot work: a mid-work run holds uncommitted engine edits, `git pull --rebase`
refuses on a dirty tree, and a push that only succeeds on a clean tree is a beacon that never
fires. `refs/heads/beacon-<slot>` is written by the slot holder only, so it never needs a rebase.
The beacon commit also lands on the local branch, so when the run makes its real commit and push,
the beacon rides along and nothing is lost.

A `git pull --rebase` mid-run orphans that ref, so the push falls back to `--force-with-lease`.
Only the slot holder writes the ref, so moving it is safe.

## What was verified, and what would overturn it

* `test_claim_remote.py` - 9 cases, all pass. Two are new and they are the point:
  * `stale claim on origin, rival beacon 2 min old` -> **1 (busy)**. This is the 12 Dec reaping.
  * `stale claim on origin, rival beacon also stale` -> **0 (claimable)**. A dead run's beacon must
    not hold the slot for ever, and it does not.
* `test_heartbeat_owns_slot.py` - all cases still agree.
* End to end on the real repository: `--heartbeat` printed `beacon pushed to refs/heads/beacon-fixer`,
  `git ls-remote` showed the ref at a new sha, and the pushed `ROUND.json` read
  `fixer_last_beat` 0.1 min old with the right `fixer_doing` string.

**The first version of this was wrong and the test caught it.** It read the beacon through
`subprocess` instead of the module's `sh()`, so `test_claim_remote.py`'s fake could not intercept it,
the real repository's live beacon was read into a test that has no beacon at all, and
`stale rival claim on origin, 6 h old` failed `got 1 want 0`. A reader that cannot be faked is a
reader no test can hold. It now goes through `sh()`.

**What would overturn it:** a slot that a live, beating run loses anyway - i.e. a reap where the
beacon branch carries a beat inside the window. That would mean the reader is not being reached on
the path that reaps, and the next thing to look at is the force-release branch of `release()`,
which does not consult `claim()`'s age at all.
