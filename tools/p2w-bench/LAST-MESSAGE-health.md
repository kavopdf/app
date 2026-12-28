# P2W Watchdog - Run Report

**28 Dec 2026 · 09:06 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

This pass found nothing stopped, so no slot was released and no round was reopened. The fixer slot was claimed fresh shortly before this pass, after the previous run's two attempts on defect-group-big:field both reverted, so the fix stage is moving while no document improved. The trend row is flat on all four columns and the clean count is STALE on the engine in the tree. This watchdog has no cron tool in its tool list, so no cron could be listed, paused, resumed, deleted or recreated; the exact calls it would have made are written in BLOCKERS.md.

## Clean count

truthnow.py: **clean 0 of 244** on engine 2adf93eb9e144e04, newest measurement 05:14 IST. 30 row(s) pass every check but were measured on another engine and are not counted. **STALE** - 30 row(s) are not a measurement of the bytes this tree emits: do not quote this as the current count; measure, then read it again.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 3 of 244 | 3.0 h |
| matrix | done | 244 of 244 | 3.0 h |
| classify | waiting |  | 2.3 h |
| fix | moving | 2 attempt(s) in 3 h | 1.2 h |
| txt | moving | 242 clean, 2 failing | 0.9 h |

## Trend

| | 2026-12-27 | 2026-12-28 | |
|:--|--:|--:|:--|
| Google clean | 30 | **30** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 160 | **160** | no change |
| .txt failing | 2 | **2** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.

