# P2W Watchdog - Run Report

**20 Dec 2026 · 21:10 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

Nothing needed moving this pass. All five rows were read, nothing was stopped, and the fixer slot was left with the run that holds it because its silence is well inside the threshold this file derived. What is worth saying plainly is that the release made at the previous pass was the right call: work started landing in the attempt log within hours of it and has kept landing since. The blocker written this pass carries the two flat outcome counters and the fixer count beside them, and the step-five decision on them, which is that the engine work continues and I did not park a class.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 9 of 244 | 4.7 h |
| matrix | done | 244 of 244 (234 on the engine in the tree) | 1.9 h |
| classify | waiting |  | 6.3 h |
| fix | moving | 2 attempt(s) in 3 h | 1.0 h |
| txt | moving | 233 clean, 11 failing | 3.1 h |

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

