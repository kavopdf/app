# P2W Watchdog - Run Report

**01 Jan 2027 · 12:10 IST**

> **1 stage(s) stopped: txt**

This pass found one stage stopped: txt. The .txt table was re-scored this morning on the engine in the tree, then the fixer's kept attempt moved DocxWriter.java and health.py refuses the stamp after it. The baseline cron is the feeder for that table and refreshed it earlier this hour; the fixer slot is held by a live run, so nothing was released and no cron could be touched. The trend row moved up one document in Google.


## Clean count

truthnow.py: **clean 47 of 244** on engine 84eaae32edcc7944, newest measurement 11:13 IST.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 0.3 h |
| matrix | done | 244 of 244 (2 on the engine in the tree) | 0.3 h |
| classify | moving |  | 1.4 h |
| fix | moving | 1 attempt(s) in 3 h | 1.5 h |
| txt | **stopped** | 243 clean, 1 failing | 34.8 h |

## Trend

| | 2026-12-31 | 2027-01-01 | |
|:--|--:|--:|:--|
| Google clean | 46 | **47** | +1 |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 1 | **1** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **A stage is stopped** - see BLOCKERS.md.


## The slot

Round 1 of 3, phase fix. status.py verdict WORKING - claim 8 min old, beacon 8 min ago, this run
started at 11:02 IST. The slot is held by a live run, so round.py --release-fixer --force was not
called. round.py --reopen does not apply: the phase is fix, not done.

## Wasted slots

RUN-HISTORY.json: the last two closed fixer runs are 09:13 IST (killed - never released the slot,
0 attempt(s), 0 documents improved, 39.7 min, produced_nothing true) and 10:03 IST (killed - never
released the slot, 1 attempt, 3 documents improved, 40.1 min, produced_nothing false). The empty
streak is broken by the 10:03 run. The attempt count beside the fix stage is 1 attempt(s) in 3 h.

## The txt stop

health.py reads txt stopped at 34.8 h, 243 clean, 1 failing. The .txt table was re-scored at 11:21
IST on the engine in the tree (STATE-TXT.json committed 05:51 UTC by the baseline cron); at 11:55
IST the fixer's kept attempt changed DocxWriter.java, so the stamp is refused and the age falls
back to the table's 30 Dec commit. The baseline cron refreshed the .txt half at 05:51 UTC and fires
hourly at :00. No force action was taken. Written up in BLOCKERS.md.

## No cron tool

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. STEP 3
and STEP 4 A/B did not run and could not. No cron was created, paused, resumed or deleted.
