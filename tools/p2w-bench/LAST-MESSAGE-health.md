# P2W Watchdog - Run Report

**24 Dec 2026 · 12:09 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

## Clean count

truthnow.py: **clean 28 of 244** on engine f909929be1cbc03c, newest measurement 37 min old. No STALE line.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 212 of 244 | 0.5 h |
| matrix | done | 244 of 244 | 0.5 h |
| classify | waiting |  | 0.4 h |
| fix | moving | 4 attempt(s) in 3 h | 0.4 h |
| txt | moving | 240 clean, 4 failing | 0.3 h |

health.py --stalled: nothing is stopped. The measure-google row is unreadable because the corpus is not built on this pod, not because the stage stopped.

## Trend

The 2026-12-24 row was already in PROGRESS.md, so progress.py appended nothing.

| | 2026-12-23 | 2026-12-24 | |
|:--|--:|--:|:--|
| Google clean | 28 | **28** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 4 | **4** | no change |

## The slot

Live, not released. ROUND.json holds a fixer claim stamped 06:35 UTC and the beacon-fixer ref is
06:39:31 UTC, 2 min before this pass read it, so the claim is beating. round.py --release-fixer was
not called. round.py --reopen refused: the phase is fix, not done. Phase: fix.

## Wasted slots

RUN-HISTORY.json: the last 14 closed fixer slots all carry produced_nothing, 0 documents
improved between them. The last two: 09:02 IST, 1 attempt, 11.2 min; 11:00 IST, 1 attempt, 3.3 min.
The last slot that improved a document closed on 23 Dec. The fix stage reads 4 attempt(s) in 3 h.
The newest slot record and the slot disagree: it closes at 05:33:56 UTC with 1 attempt, while
RUN.json for the same window ends 06:23:56 UTC with attempts 0, and two attempt commits (06:05 and
06:15) sit inside that window. Written up in BLOCKERS.md.

## No cron tool

This watchdog has no cron tool - it is not in this run's tool list - so a paused or zombie cron
cannot be moved by automation. The calls it would have made (cron list, cron runs for the fixer id in
HEALTH-BRIEF, pause and resume on a stale next_fire_at, delete and create on a zombie run) are written
out in BLOCKERS.md. None was made, and no cron was recreated.
