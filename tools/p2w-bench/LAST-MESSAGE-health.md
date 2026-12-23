# P2W Watchdog - Run Report

**24 Dec 2026 · 03:09 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

The fixer is live and the pipeline is moving, so nothing needed moving. This pass committed a blocker entry recording that a force release made from a stale clone was discarded before it reached origin, and that RUN-HISTORY still seals the live slot as dead. This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation.

## Clean count

truthnow.py: **clean 27 of 244** on engine f909929be1cbc03c, newest measurement 02:32 IST. 1 row(s) pass every check but were measured on another engine and are not counted. **STALE** - 1 row(s) carry a different engine: do not quote this as the current count; measure, then read it again.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 210 of 244 | 0.1 h |
| matrix | done | 244 of 244 | 0.1 h |
| classify | waiting |  | 0.1 h |
| fix | moving | 4 attempt(s) in 3 h | 0.1 h |
| txt | moving | 240 clean, 4 failing | 0.1 h |

## Trend

| | 2026-12-22 | 2026-12-23 | |
|:--|--:|--:|:--|
| Google clean | 26 | **28** | +2 |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 9 | **4** | -5 |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.

