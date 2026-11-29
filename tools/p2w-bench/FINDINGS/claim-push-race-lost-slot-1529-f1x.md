# The claim's push can eat the whole call, and then the run works a slot it does not hold

Run of 29 Nov 2026, fixer slot claimed 14:48 UTC / 20:18 IST. **This run held the slot for 53
minutes and lost it without ever doing anything wrong inside its own work.** The mechanism is in
`round.py`, and it is fixed in this commit.

## What happened, in order

| time (UTC) | event |
|:--|:--|
| 13:52 | the previous fixer cron commits `claim: fixer takes the slot` (32251aa5) and then goes silent - last beat 11:12 |
| 14:22 | this run starts, clones, heartbeats |
| 14:37 | the 13:52 claim passes the 45-minute stale window |
| 14:48 | this run's `--claim-fixer` takes the slot: `fixer_started` = 14:48 in the local ROUND.json |
| 14:48-14:53 | **the same call does not return.** It is killed by the 300 s sandbox ceiling. Nothing was printed, and the claim commit never reached origin. |
| 14:53-15:41 | this run works: finishes the corpus conversion (214/214) and gets the gate passing in 68 s |
| 15:41 | the :45 fixer cron reads origin, sees a claim from 13:52 with a beat from 11:12 - stale - and claims legitimately (43c6df3d). Its beat is live 4 minutes later. |
| 15:47 | this run runs `--claim-fixer` and correctly reads `fixer busy - last activity 4 min ago` |

## The cause, measured

`round.py`'s `claim()` pushed with `timeout=250`, and on failure retried with `timeout=180`
(`git pull --rebase` + `git push`). 250 + 180 = 430 s, which **cannot fit in the 300 s call the
prompt gives every step**. When the network was slow on 29 Nov the first push hung, the retry was
started inside the same call, the call was killed at 300 s, and the function never reached either
its success line or its failure line. The run's own record therefore said nothing, while the
heartbeat kept beating and every tool that reads local `ROUND.json` said "you hold the slot".

Two independent confirmations that the claim was not on origin: `git log --oneline -1 origin/main`
read `release: baseline frees the slot` at 15:05, and `git push` was rejected as non-fast-forward.
`_remote_json()`'s `fixer_started` at 15:47 is 1795966881 (21:11 IST) - the rival's, not 14:48.

## The fix

1. Every push in `claim()` is bounded so the whole function returns inside one call:
   250 s -> 90 s, retry 180 s -> 60 s, fallback 180 s -> 60 s. Worst case is now 210 s.
2. **The claim is verified against origin, not against the push's exit code.** After the push,
   `claim()` reads `origin/main:ROUND.json` and compares `fixer_started` with its own. If they
   differ it prints `WARNING: the claim is LOCAL ONLY (origin says ...)`, returns 1, and tells the
   run to re-claim. Before this, the only statement that the run held the slot was its own file.

## How it was checked

- `python3 tools/p2w-bench/round.py --claim-fixer` on the live tree: `fixer busy - last activity 4
  min ago (stale after 45 min)`, **4.4 s**, exit 1 - the fast path, and it does not steal the rival's
  slot.
- The new verdict, exercised directly on the two cases it must separate, with origin as the
  independent source:

      origin fixer_started: 1795966881.3043938  29 Nov 21:11
      local only (my 14:48 claim, never pushed)  -> WARNING: LOCAL ONLY
      matches origin                             -> claimed at HH:MM (on origin)

- `ast.parse(round.py)` clean.

**Not proven, and stated as not proven:** the timeout path itself was not reproduced (it needs a
slow network on demand). The evidence for it is the killed call, the timestamps above, and the
arithmetic 250 + 180 > 300.

## What the next run should know

- The slot is held by the :45 run as of 15:41; this run released nothing (a release here would free
  someone else's claim).
- The corpus on this pod is fully converted (214/214) and the commit gate runs in **68 s**
  (`time git commit` with the hook), where it was being killed at 250 s with a partial corpus. The
  gate's third leg is starved for a different reason: `benchmarks/RANKING.csv` has no caller after
  an engine change. `rank.py` is the publisher, its refusals are R1-R7 in its own docstring, and it
  delegates the score to `p2w.py rank()` and the publish to `gate.py publish_ranking()` /
  `_write_state()`.
