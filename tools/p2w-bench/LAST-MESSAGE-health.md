# P2W Watchdog - Run Report

**25 Dec 2026 · 09:09 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

Nothing needed moving this pass: no stage is stopped, the fix slot is held by a live run claimed minutes ago, and no force release was called. The trend row is flat again and the last two fixer slots produced nothing, both written up in BLOCKERS.md. This watchdog has no cron tool, so the platform's cron state could not be checked.

## Clean count

truthnow.py: **clean 28 of 244** on engine f909929be1cbc03c, newest measurement 08:31 IST.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 212 of 244 | 0.6 h |
| matrix | done | 244 of 244 | 0.6 h |
| classify | waiting |  | 0.3 h |
| fix | moving | 3 attempt(s) in 3 h | 1.1 h |
| txt | moving | 240 clean, 4 failing | 0.6 h |

## Trend

| | 2026-12-24 | 2026-12-25 | |
|:--|--:|--:|:--|
| Google clean | 28 | **28** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 4 | **4** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.

