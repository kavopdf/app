# P2W Watchdog - Run Report

**24 Dec 2026 · 18:15 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

## Clean count

truthnow.py: **clean 28 of 244** on engine f909929be1cbc03c, newest measurement 17:36 IST. No STALE line.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 212 of 244 | 0.5 h |
| matrix | done | 244 of 244 | 0.5 h |
| classify | waiting |  | 0.6 h |
| fix | moving | 4 attempt(s) in 3 h | 0.7 h |
| txt | moving | 240 clean, 4 failing | 0.6 h |

health.py --stalled: nothing is stopped. The measure-google row is unreadable because the corpus is not built on this pod, not because the stage stopped.

## Trend

The 2026-12-24 row was already in PROGRESS.md, so progress.py appended nothing. Against the 23 Dec row: Google clean 28 -> 28, Google measured 244 -> 244, .docx open 161 -> 161, .txt failing 4 -> 4. No column moved, the third day running.

## The 24-hour stall: decided, and the ledger group parked

The last slot that improved a document closed on 23 Dec 18:01 IST so the stall is now a day old. Decision, on the evidence:

- The 24 h's attempts went to frozen snapshot rows; 7 of them to defect-group-big:ledger, every one outcome lead, 0 documents improved.
- No Google check is named ledger: verify_google's check ids contain none. An attempt on that group cannot make a document clean.
- Parked: classpick.py --exhaust "defect-group-big:ledger", with the reason and the overturn condition in ROTATION.json.
- The gate stays shut: classpick.py refuses PENDING FIRST: 2 frozen row(s) carry no attempt record (regression:332_bom_on_drawing, regression:333_datasheet_spec_tables). Neither is in ATTEMPTS.json. Written up in BLOCKERS.md.

## The slot

Phase: fix, round 1 of 3. round.py --reopen is for a done phase and was not called. The slot is not stale, so round.py --release-fixer was not called: the claim is younger than the stale window and was re-stamped at 18:01 IST.

The 17:56 window is sealed in RUN-HISTORY as dead - 0 attempts, 1.0 min, "found dead, no beat" - while ROUND.json's last beat is 24 s before that seal and the same window is the live claim (RUN.json ended null). Written up in BLOCKERS.md.

## Wasted slots

RUN-HISTORY.json: the trailing closed fixer slots all carry produced_nothing. The last two: 17:02 IST, 2 attempts, 0 documents improved; 17:56 IST, 0 attempts, 1.0 min. The last slot that improved a document closed on 23 Dec 18:01 IST.

## No cron tool

This watchdog has no cron tool - it is not in this run's tool list, and tool_search returns no cron operation - so a paused or zombie cron cannot be moved by automation. The calls it would have made (cron list, cron runs for the fixer id in HEALTH-BRIEF, pause and resume on a stale next_fire_at, delete and create on a zombie run) are written out in BLOCKERS.md. None was made, and no cron was recreated.
