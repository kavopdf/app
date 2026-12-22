# P2W Watchdog - Run Report

**22 Dec 2026 · 18:04 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

Nothing needed moving this pass. The fixer is live and producing attempts, the slot is held by a running pass rather than a dead one, and the phase is still fix, so there was nothing to reopen or force-release. Two things were not what they first looked: the documents ranking table was stale against the store and was rebuilt, and this watchdog has no cron tool, so a paused or wedged cron cannot be moved by automation here - the exact calls it would have made are written into BLOCKERS.md beside the flat row and the fixer's attempt count.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 31 of 244 | 0.3 h |
| matrix | done | 244 of 244 (234 on the engine in the tree) | 0.3 h |
| classify | waiting |  | 17.1 h |
| fix | moving | 8 attempt(s) in 3 h | 0.3 h |
| txt | moving | 233 clean, 11 failing | 0.5 h |

## Trend

| | 2026-12-21 | 2026-12-22 | |
|:--|--:|--:|:--|
| Google clean | 21 | **21** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.

