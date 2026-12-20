# P2W Watchdog - Run Report

**21 Dec 2026 · 00:07 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

Nothing needed moving this pass. No stage was stopped, the fixer slot was free rather than held, and the run that last held it freed it itself minutes before this pass after measuring an arm and reverting it, so neither a reopen nor a force-release applied. The two outcome counters are flat against yesterday's row while the attempt log keeps growing, and that flat row with the fixer count beside it is written into the blockers file. What this pass could not do at all is look at the cron platform: the cron tool is not in this run's tool list, so whether the fixer pair is enabled and firing is unverified here, and the blocker carries the exact calls it would have made.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 26 of 244 | 0.5 h |
| matrix | done | 244 of 244 (234 on the engine in the tree) | 0.5 h |
| classify | waiting |  | 2.2 h |
| fix | moving | 3 attempt(s) in 3 h | 0.2 h |
| txt | moving | 233 clean, 11 failing | 1.5 h |

## Trend

| | 2026-12-19 | 2026-12-20 | |
|:--|--:|--:|:--|
| Google clean | 13 | **21** | +8 |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.

