# P2W Watchdog - Run Report

**29 Dec 2026 · 12:04 IST**

> **1 stage(s) stopped: fix**

This pass: the fix slot was held by a claim that never beaconed and never committed, so the dead claim was released with the force release and the stale documents table was rebuilt. The trend row did not move on .docx open or .txt failing. This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation - the exact calls it would have made are written in BLOCKERS.md.

## Clean count

truthnow.py: **clean 33 of 244** on engine 315bbe2480f682a8, newest measurement 09:37 IST.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 2.4 h |
| matrix | done | 244 of 244 | 2.4 h |
| classify | superseded |  | 3.3 h |
| fix | **stopped** | 0 attempt(s) in 3 h | 4.2 h |
| txt | moving | 242 clean, 2 failing | 3.6 h |

## Trend

| | 2026-12-28 | 2026-12-29 | |
|:--|--:|--:|:--|
| Google clean | 30 | **33** | +3 |
| Google measured | 244 | **244** | no change |
| .docx open | 158 | **158** | no change |
| .txt failing | 2 | **2** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **A stage is stopped** - see BLOCKERS.md.

