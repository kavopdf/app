# P2W Watchdog - Run Report

**21 Dec 2026 · 12:07 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 26 of 244 | 2.5 h |
| matrix | done | 244 of 244 (234 on the engine in the tree) | 0.6 h |
| classify | waiting |  | 4.2 h |
| fix | moving | 3 attempt(s) in 3 h | 0.6 h |
| txt | moving | 233 clean, 11 failing | 2.5 h |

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

* **The slot was checked and left alone.** The fixer claim in ROUND.json is minutes old and sits on a live commit graph - an attempt, a ledger row, a report and a release between 06:00Z and 06:02Z, then a fresh claim at 06:23:29Z. No force release: claim age from a clone is not evidence a run died, and a wedged slot shows as a missed fire with no commit from that run.
* **The flat trend was re-tested, not assumed.** pending.py still prints closeable rows and classpick.py refuses a new class with PENDING FIRST, so the .txt row is sequenced behind that list rather than idle. Recorded in BLOCKERS.md with the fixer's attempt count beside it.
* **No cron tool.** This run's tool list carries no cron operation, so no cron state was read, nothing was paused, resumed, deleted or recreated and no id changed. Whether the two fixer crons are enabled, paused or firing is unverified by this pass. The exact calls it would have made are in BLOCKERS.md.
