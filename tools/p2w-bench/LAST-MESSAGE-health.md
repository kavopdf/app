# P2W Watchdog - Run Report

**24 Dec 2026 · 15:15 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

## Clean count

truthnow.py: **clean 28 of 244** on engine f909929be1cbc03c, newest measurement 14:28 IST. No STALE line.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 212 of 244 | 0.7 h |
| matrix | done | 244 of 244 | 0.7 h |
| classify | waiting |  | 0.3 h |
| fix | moving | 1 attempt(s) in 3 h | 1.4 h |
| txt | moving | 240 clean, 4 failing | 0.7 h |

health.py --stalled: nothing is stopped. The measure-google row is unreadable because the corpus is not built on this pod, not because the stage stopped.

## Trend

The 2026-12-24 row was already in PROGRESS.md, so progress.py appended nothing. Against the 23 Dec row: Google clean 28 -> 28, Google measured 244 -> 244, .docx open 161 -> 161, .txt failing 4 -> 4. No column moved, the second day running. Beside it the fixer's own count: 1 attempt in 3 h (health.py), 1 attempt on defect-group:header-footer in ATTEMPTS.json, 0 documents improved.

## The slot

Phase: fix, round 1 of 3. round.py --reopen is for a done phase and was not called.

The slot is not dead, so round.py --release-fixer was not called. A fixer claimed it at 09:36 UTC and again at 09:41 UTC; the claim was 12 min old when this pass read it. The previous slot (13:24 IST) died with its last beat at 08:22 UTC and was archived as produced_nothing.

## Wasted slots

RUN-HISTORY.json: every one of the trailing closed fixer slots carries produced_nothing, 0 documents improved between them. The last two: 13:24 IST, 0 attempts, 5.7 min; 14:52 IST, 0 attempts, 13.5 min. The last slot that improved a document closed on 23 Dec 18:01 IST.

Two record defects, both written up in BLOCKERS.md:

- The 13:24 slot's RUN.json said attempts 1, class defect-group:header-footer, and the log holds its attempt commit at 08:21 UTC and its report at 08:27 UTC. RUN-HISTORY archives the same window as 0 attempts, ended 08:00 UTC, 5.7 min.
- The 14:52 record is not a fixer slot at all: its start timestamp equals the classifier's run window, archived at 09:36 UTC as a dead fixer claim. That is one phantom in the trailing produced_nothing count.

## No cron tool

This watchdog has no cron tool - it is not in this run's tool list, and tool_search returns no cron operation - so a paused or zombie cron cannot be moved by automation. The calls it would have made (cron list, cron runs for the fixer id in HEALTH-BRIEF, pause and resume on a stale next_fire_at, delete and create on a zombie run) are written out in BLOCKERS.md. None was made, and no cron was recreated.
