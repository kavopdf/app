# P2W Watchdog - Run Report

**29 Dec 2026 · 00:08 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

## Clean count

truthnow.py: **clean 0 of 244** on engine d18f7d0f42813e8d, newest measurement 19:43 IST. 30 row(s) pass every check but were measured on another engine and are not counted. **STALE** - 30 row(s) are not a measurement of the bytes this tree emits: do not quote this as the current count; measure, then read it again.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 13 of 244 | 3.6 h |
| matrix | done | 244 of 244 | 3.6 h |
| classify | waiting |  | 3.3 h |
| fix | moving | 3 attempt(s) in 3 h | 0.4 h |
| txt | moving | 242 clean, 2 failing | 2.7 h |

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

* The fixer slot is live - a claim and beacon 2 min old - so nothing was released; round.py --reopen does not apply, the phase is fix.
* The txt stage reads moving again: the .txt table was re-scored and its stamp is current, 242 clean, 2 failing.
* The movement signal is flat: Google clean 30 and .txt failing 2 are unchanged from the previous row; .docx open moved 160 to 158.
* The last two closed fixer runs both produced nothing; recorded in BLOCKERS.md with the fixer's attempt count.
* Rebuilt the STALE documents table with docs-rank.py.
* No cron was created, paused or resumed - this watchdog has no cron tool.
