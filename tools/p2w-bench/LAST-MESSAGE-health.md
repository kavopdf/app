# P2W Watchdog - Run Report

**25 Dec 2026 · 18:15 IST**

> One stage is stopped: txt. The .txt table predates the engine that landed at 17:32 IST, and its only feeder, the hourly gverify cron, stood down at 09:36 while the stage was fix.

## Clean count

truthnow.py: **clean 0 of 244** on engine 1d44b3a95c7de533, newest measurement 16:32 IST. 28 row(s) pass every check but were measured on another engine and are not counted. **STALE** - 28 row(s) carry a different engine: do not quote this as the current count; measure, then read it again.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 9 of 244 | 0.7 h |
| matrix | done | 244 of 244 | 0.7 h |
| classify | waiting |  | 0.5 h |
| fix | moving | 3 attempt(s) in 3 h | 0.7 h |
| txt | **stopped** | 240 clean, 4 failing | 13.0 h |

health.py --stalled exits 1: STOPPED: txt. measure-google reads unreadable in this pod only because the corpus is not built here (no corpus PDFs on this pod); health.py says that is a corpus that is not built here, not a stage that stopped.

## Trend

| | 2026-12-24 | 2026-12-25 | |
|:--|--:|--:|:--|
| Google clean | 28 | **28** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 4 | **4** | no change |

progress.py appended nothing - today already has a row. All four columns are unchanged, the third flat day in a row. With the fixer's attempt count beside it: 3 attempt(s) in 3 h.

## What this pass did

* **txt is stopped** (240 clean, 4 failing, 13.0 h old, inputs 0.7 h old, current false). The .txt table was last scored 05:16 IST. The engine moved at 17:32 IST, when the fixer landed its margin change (commit a4720e876), so the table now describes an engine that is not in the tree. The .txt table has one feeder: the hourly gverify cron, whose plan path runs txt_gate.py --score 60. gverify's last report (09:36 IST) said the stage had moved to fix and stopped. stage.py now reads measure-google again, so the next gverify fire is the next chance to re-score the table. Recorded in BLOCKERS.md with what would overturn the decision.
* **The fix slot is held by a live claim.** ROUND.json fixer_started 18:02:38 IST; status.py reads SILENT, no beacon since the claim, inside the stale window - not a dead claim, so round.py --release-fixer --force was not called. A baseline claim is stamped at 18:08:24 IST. round.py --phase is fix, so --reopen does not apply.
* **Wasted slots.** The last two closed RUN-HISTORY records both carry produced_nothing true: the 11:57 record (attempts 0, killed - never released the slot) and the 13:27 record (attempts 2, killed - never released the slot), both docs_improved 0. The last slot that improved documents is the 18:56 slot on 24 Dec (docs_improved 2), closed about 20:10 IST.
* **Phase.** round.py --phase: fix, round 1 of 3.
* **The day-old stall decision is not triggered yet:** the last slot that improved documents closed on 24 Dec about 20:10 IST, under a day ago. If the next row is still flat and the clock passes a day, that pass decides - park a class with classpick.py --exhaust, or name the approach that is wrong.
* **No cron tool.** This watchdog's tool list carries no cron operation, so STEP 3 and STEP 4 A/B did not run and could not. No cron was created, paused or resumed, and whether the gverify cron fires at 18:20 IST is unknown from this pass. The calls that are not available are recorded in BLOCKERS.md: cron(action="list"), cron(action="runs", cron_id=...), and for a zombie cron(action="delete") then cron(action="create").
