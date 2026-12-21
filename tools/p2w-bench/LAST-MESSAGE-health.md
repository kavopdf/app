# P2W Watchdog - Run Report

**22 Dec 2026 · 00:06 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

Nothing is stopped, so this pass moved no cron, released no slot and reopened nothing. What the trend says is that the .docx column has not moved across the recent dated rows while the fixer keeps spending measured attempts that revert with nothing moved, so I recorded an instrument decision in BLOCKERS.md rather than report the attempt count as progress. This watchdog still has no cron tool: a paused or zombie cron cannot be moved by automation here, and the exact calls it would have made are written into BLOCKERS.md.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 27 of 244 | 0.5 h |
| matrix | done | 244 of 244 (234 on the engine in the tree) | 0.5 h |
| classify | waiting |  | 4.2 h |
| fix | moving | 9 attempt(s) in 3 h | 0.5 h |
| txt | moving | 233 clean, 11 failing | 0.5 h |

## Trend

| | 2026-12-20 | 2026-12-21 | |
|:--|--:|--:|:--|
| Google clean | 21 | **21** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.

