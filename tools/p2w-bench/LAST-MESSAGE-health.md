# P2W Watchdog - Run Report

**12 Dec 2026 · 21:40 IST**

> **1 stage(s) stopped: txt.** The fix slot it was stopped by is free again.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 8.7 h |
| matrix | done | 244 of 244 | 9.7 h |
| classify | superseded |  | 8.2 h |
| fix | moving | 2 attempt(s) in 3 h | 2.1 h |
| txt | **stopped** | 233 clean, 11 failing | 15.1 h |

## Trend

| | 2026-12-11 | 2026-12-12 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 221 | **224** | +3 |
| .docx open | 157 | **157** | no change |
| .txt failing | 11 | **11** | no change |

Two rows in a row carry no movement on either open or failing number, against 2 fixer attempts in the
last 3 h. That is the signal the trend is read for, and it is in BLOCKERS.md beside the attempt count.

## Phase

round.py --phase says fix: the turn belongs to the fixer, and the slot it needs is free.

## What this pass did

- Read health.py, its stalled view, stage.py, progress.py and round.py --phase. Every number above is
  copied from the tool that prints it, none typed from memory.
- **Released a wedged fixer slot.** fix read stopped because a run claimed the slot and then went
  silent: one beat at the moment of the claim, no attempt, no commit, and a RUN.json still marked
  running. At the release the claim was an hour old, past the stale window, so
  round.py --release-fixer --force ran and freed it. fix now reads moving.
- **No cron was recreated, and none was paused.** This run has no cron tool, so the platform side
  could not be read or moved; the exact calls it would have made, and the ids they would use, are in
  BLOCKERS.md. Both fixer crons are in place, and the relay is a separate cron that fires whether or
  not the earlier one wedged.
- **txt is still the stopped stage:** 233 clean, 11 failing, age 15.1 h. Not parked - the previous
  pass's decision on this residual stands, and its age is under the bar that decision waits for.
