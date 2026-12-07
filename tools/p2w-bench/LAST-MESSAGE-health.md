# Watchdog - run report

**The pipeline is not moving on fix.** health.py --stalled exits 1 on one row.

| stage | state | progress | age |
|---|---|---|---|
| measure-google | done | 244 of 244 | 2.4 h |
| matrix | done | 244 of 244, 74 of them on the engine in the tree | 2.6 h |
| classify | superseded | - | 2.3 h |
| fix | stopped | 0 attempt(s) in 3 h | 2.0 h |
| txt | moving | 233 clean, 11 failing | 3.2 h |

Round: phase fix, round 1 of 3, with the class list still carrying open rows.

## What stopped it

A fixer run claimed the slot, committed one config change, and then went silent: no beacon, no attempt,
no release. The claim aged past the stale window, so round.py would have handed the slot to the next run
anyway. status.py read LIKELY DEAD with 0 attempts and a zero attempt rate, which is a run not making
attempts rather than a slow one.

## What I did about it

Released the dead claim with round.py --release-fixer --force, which is STEP 4 D and needs no cron tool.
A release commit from the pipeline itself landed one minute before mine, so mine was the second of two
releases of the same stale claim - neither took a live slot. The slot is now free and status.py reads
IDLE, so the next fixer run claims a clean slot with nothing to wait out.

## The trend, against the previous row

docx open 134 -> 134, no change. txt failing 11 -> 11, no change. google 236 -> 236, no change. google
clean 62 -> 64, two better. The .docx column has stood at 134 for three days with 0 attempts in the last
3 h beside it, and that is written into BLOCKERS.md rather than left in the table.

## What this pass cannot see

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation, and nothing
here claims otherwise. The run that died may still be listed running on the platform, which would stop
its own cron from firing again; only the relay cron takes the slot in that case. The calls that would
answer it - cron list, then cron runs on the fixer and the relay - are not available to this pass.
