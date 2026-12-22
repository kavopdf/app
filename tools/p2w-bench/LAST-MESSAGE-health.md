# P2W Watchdog - Run Report

**23 Dec 2026 · 03:08 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

Nothing needed moving. The fixer slot is held by a claim that started minutes before this pass and is still inside round.py's own grace window, so I force-released nothing, and round.py --reopen refused because the phase is fix, not done. A construct landed and was kept on the Google leg and another on the .txt side since the previous watchdog pass, so the parking trigger that pass set is overturned by its own condition and no class was parked. This watchdog still has no cron tool: a paused, stale-firing or zombie cron cannot be moved by automation, and the exact calls I would have made, with ids read from HEALTH-BRIEF's table, are written into BLOCKERS.md along with the Google leg's unreadable row on a fresh pod and the amend note's shifted labels.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 164 of 244 | 0.6 h |
| matrix | done | 244 of 244 (235 on the engine in the tree) | 0.6 h |
| classify | waiting |  | 1.4 h |
| fix | moving | 7 attempt(s) in 3 h | 1.4 h |
| txt | moving | 235 clean, 9 failing | 0.7 h |

## Trend

| | 2026-12-21 | 2026-12-22 | |
|:--|--:|--:|:--|
| Google clean | 21 | **26** | +5 |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 11 | **9** | -2 |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.

