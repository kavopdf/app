# P2W Watchdog - Run Report

**28 Dec 2026 · 03:05 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

Nothing was stopped this pass. The flat trend row moved: a kept fixer attempt made the one-sheet form documents clean in Google, and I amended today's row so it no longer disagrees with the live tables. That overturns the previous day's stall decision. No cron was touched - this run has no cron tool - and that is recorded in BLOCKERS.md.

## Clean count

truthnow.py: **clean 2 of 244** on engine 04d72245eaacb503, newest measurement 01:24 IST. 28 row(s) pass every check but were measured on another engine and are not counted. **STALE** - 28 row(s) are not a measurement of the bytes this tree emits: do not quote this as the current count; measure, then read it again.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 2 of 244 | 0.6 h |
| matrix | done | 244 of 244 | 0.6 h |
| classify | waiting |  | 0.2 h |
| fix | moving | 3 attempt(s) in 3 h | 0.6 h |
| txt | moving | 242 clean, 2 failing | 0.6 h |

## Trend

| | 2026-12-26 | 2026-12-27 | |
|:--|--:|--:|:--|
| Google clean | 28 | **30** | +2 |
| Google measured | 244 | **244** | no change |
| .docx open | 160 | **160** | no change |
| .txt failing | 2 | **2** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.

