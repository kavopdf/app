# P2W Watchdog - Run Report

**20 Dec 2026 · 12:08 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 57 of 244 | 1.3 h |
| matrix | done | 244 of 244 (234 on the engine in the tree) | 1.3 h |
| classify | waiting |  | 1.2 h |
| fix | moving | 6 attempt(s) in 3 h | 0.3 h |
| txt | moving | 233 clean, 11 failing | 0.7 h |

## Trend

| | 2026-12-19 | 2026-12-20 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.

* The reopen step was run and refused: round.py --reopen answers that the phase is fix, not done, so
  there is nothing to reopen. The release step was not run - status.py reads the fixer IDLE with the
  slot free, so no dead run is holding it.
* No cron was recreated, deleted, paused or resumed, and no cron id changed. This watchdog has no cron
  tool: cron(action="list") is not in its tool list, so whether the fixer crons are enabled and firing
  is unverified by this pass. That is a missing tool, not a decision anyone is waiting on.
* The three crons that write beats are all live: baseline 11:15, classifier 10:56, fixer 11:51. The
  baseline beat was 107.6 h dead at the previous pass and is beating again, so that note is closed.
* The flat trend is recorded in BLOCKERS.md with the attempt count beside it, and the .txt table was
  re-scored at 12:05 against the current docx ranking, reading the same 233 clean and 11 failing - the
  instrument is current, not stale.
