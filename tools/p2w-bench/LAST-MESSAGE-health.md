# P2W Watchdog - Run Report

**29 Dec 2026 · 03:12 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

## Clean count

truthnow.py: **clean 0 of 244** on engine d18f7d0f42813e8d, newest measurement 19:43 IST. 30 row(s) pass every check but were measured on another engine and are not counted. **STALE** - 30 row(s) are not a measurement of the bytes this tree emits: do not quote this as the current count; measure, then read it again.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 13 of 244 | 6.6 h |
| matrix | done | 244 of 244 | 6.6 h |
| classify | waiting |  | 6.4 h |
| fix | moving | 4 attempt(s) in 3 h | 0.7 h |
| txt | moving | 242 clean, 2 failing | 0.6 h |

## Trend

| | 2026-12-27 | 2026-12-28 | |
|:--|--:|--:|:--|
| Google clean | 30 | **30** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 160 | **158** | -2 |
| .txt failing | 2 | **2** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.


## Watchdog pass (this run)

* The fixer slot is live - claim and beacon 8 min old, SILENT, inside the stale window - so nothing was released; round.py --reopen does not apply, the phase is fix.
* Nothing is stopped: health.py --stalled exited 0. measure-google is unreadable because the corpus is not built on this pod, not because it stopped.
* The movement signal is flat a second day: Google clean 30 and .txt failing 2 unchanged from the previous row; .docx open moved 160 to 158.
* The last three closed fixer runs all produced nothing (1 attempt each, 0 documents improved, 40.7, 66.9 and 39.6 min); recorded in BLOCKERS.md with the attempt counts.
* classpick still refuses PENDING FIRST: 3 frozen rows carry no attempt record, and snapshot.py reads the snapshot NOT clear. Recorded in BLOCKERS.md, unchanged from the 00:06 pass.
* STEP 5 is not triggered: a kept attempt on 04_chars_missing at 20:34 IST on 28 Dec moved 5 documents, 6.5 h ago, though the RUN-HISTORY record for that slot reads 0 documents improved. Recorded in BLOCKERS.md with what would overturn it.
* No cron was created, paused or resumed - this watchdog has no cron tool.
