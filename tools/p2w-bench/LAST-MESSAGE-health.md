# P2W Watchdog - Run Report

**22 Dec 2026 · 21:03 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

What this pass did: read the stage table and the stall check, which name nothing stopped; found today's trend row already appended and unchanged against the previous day, and wrote that flatness with the fixer's attempt count into BLOCKERS.md; tried the reopen, which refused because the phase is fix; and found the fixer's slot held by a live, beating run, so no release was made. One thing is missing that no evidence can supply: this watchdog's tool list carries no cron operation, so a paused cron or a zombie run cannot be moved from here. Nothing was paused, resumed, deleted or created.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 31 of 244 | 0.5 h |
| matrix | done | 244 of 244 (234 on the engine in the tree) | 0.5 h |
| classify | waiting |  | 1.4 h |
| fix | moving | 2 attempt(s) in 3 h | 0.0 h |
| txt | moving | 233 clean, 11 failing | 1.4 h |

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

