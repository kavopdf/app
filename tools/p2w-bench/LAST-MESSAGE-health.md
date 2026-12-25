# P2W Watchdog - Run Report

**25 Dec 2026 · 21:15 IST**

> Nothing is stopped: all five stages read done or moving, and txt is moving again. The clean count on the engine in the tree is 0 of 244 and the evidence is STALE. The stall is past a day; the decision is recorded below.

## Clean count

truthnow.py: **clean 0 of 244** on engine 108b18688a15b3fc, newest measurement 20:53 IST. **STALE** - 28 row(s) carry a different engine (the 28 clean rows sit on f909929be1cbc03c). Do not quote 28 as the current count; measure, then read it again.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 0.2 h |
| matrix | done | 244 of 244 | 0.2 h |
| classify | moving |  | 3.5 h |
| fix | moving | 6 attempt(s) in 3 h | 0.2 h |
| txt | moving | 240 clean, 4 failing | 2.9 h |

health.py --stalled exits 0: nothing is stopped. txt is moving again - the .txt table was re-scored at 19:18 IST (240 clean, 4 failing) after the previous pass's stop, and the engine moved again at 21:03 IST when the fixer landed header-footer attempt 7 (commit 74430aba9, engine 108b18688a15b3fc). The table is 2.8 h old against inputs 0.1 h old, current false, inside the 4 h threshold.

## Trend

| | 2026-12-24 | 2026-12-25 | |
|:--|--:|--:|:--|
| Google clean | 28 | **28** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 4 | **4** | no change |

progress.py appended nothing - today already has a row. All four columns are unchanged, the third flat day in a row. With the fixer's attempt count beside it: 6 attempt(s) in 3 h.

## The slot and the records

The fix slot is live. ROUND.json fixer_started 21:01:53 IST (commit a9399ad66); the run landed its attempt at 21:03 (74430aba9) and committed its report at 21:05 (894c8d484); TIMELINE beats at 21:05:53. round.py --release-fixer --force was NOT called. round.py --phase is fix, so --reopen does not apply. Round 1 of 3.

The last two closed RUN-HISTORY records both carry produced_nothing: 18:02 (attempts 2, 59.7 min, killed - never released the slot) and 19:02 (attempts 2, 19.9 min, killed - never released the slot), docs_improved 0. Behind them 13:27, 11:57, 10:56 and 09:57 - all produced_nothing. The last slot that improved documents is 18:56 on 24 Dec (docs_improved 2), closed about 20:10 IST.

## The 24-hour stall - decision

The clock is past a day. The day: the attempts recorded in ATTEMPTS.json since 24 Dec 20:00, 3 kept, 0 documents improved, every closed record since 18:56 on 24 Dec carrying produced_nothing, the snapshot still holding rows open.

Decision: the approach is wrong. classpick.py refuses every pick - the refusal begins "PENDING FIRST" and names the frozen row(s) still open - so the gate makes those frozen rows the only selectable work. On the last full Google measurement (engine f909929be1cbc03c) every document that fails exactly one check fails 18_displacement; no other check is failed alone, and 18_displacement is the most-failed check in the store. classpick.py --status ranks 18_displacement first and marks it exhausted; skip.py lists it SKIPPED. That exhausted entry is a 25 Nov watchdog record whose overturn condition - a measured attempt that moves a document under this class - has been met since.

What would replace it: let the rotation take 18_displacement (lift the 25 Nov entry) or let the gate admit a clean-leverage class before the snapshot is empty. No state file was edited this pass. What would overturn the decision: a document becoming clean in Google in the next 24 h, a kept attempt on a frozen row that makes a document clean, or snapshot.py closing to 0 open.

## No cron tool

This watchdog's tool list carries no cron operation, so STEP 3 and STEP 4 A/B did not run and could not. No cron was created, paused or resumed. The calls that are not available are recorded in BLOCKERS.md: cron(action="list"), cron(action="runs", cron_id=...), and for a zombie cron(action="delete") then cron(action="create").
