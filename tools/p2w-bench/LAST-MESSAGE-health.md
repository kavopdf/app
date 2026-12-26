# P2W Watchdog - Run Report

**26 Dec 2026 · 18:09 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

This pass found nothing stopped. The fixer slot is held by a live run whose beacons are minutes old, so no claim was released; the engine moved since the previous pass with a margin landing, and the clean count stood still. The documents table was stale and was rebuilt, both of the last two closed slots produced nothing and are recorded in BLOCKERS.md, and this watchdog still has no cron tool, so a paused or zombie cron could not be moved by automation.

## Clean count

truthnow.py: **clean 28 of 244** on engine 658d89848a3cca19, newest measurement 17:36 IST.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 44 of 244 | 0.5 h |
| matrix | done | 244 of 244 | 0.5 h |
| classify | waiting |  | 2.3 h |
| fix | moving | 6 attempt(s) in 3 h | 0.5 h |
| txt | moving | 241 clean, 3 failing | 0.5 h |

## Trend

| | 2026-12-25 | 2026-12-26 | |
|:--|--:|--:|:--|
| Google clean | 28 | **28** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **160** | -1 |
| .txt failing | 4 | **3** | -1 |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.

