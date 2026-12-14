# P2W Watchdog - Run Report

**15 Dec 2026 · 00:05 IST**

> **1 stage(s) stopped: txt**

This run has no cron tool, so a paused or zombie cron cannot be moved by automation; the exact calls it would have made are written into BLOCKERS.md with the ids read from HEALTH-BRIEF's table. What it did instead was check whether the age column was telling the truth, and it was not: the txt age was the commit date of the table, not the time of the last re-score, so a full re-score that changed no verdict left the row reading a two-day stall that never happened. Three earlier passes had already re-diagnosed that phantom as three different faults. The age now comes from the last measurement. The state did not change and the stage is still stopped, this time for the reason recorded in BLOCKERS.md: its feeder stands down when the Google measurement finishes, and that measurement finished. Nothing under the engine was touched, no cron was recreated and no id changed, and the fixer's slot was free so nothing was released.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 7.9 h |
| matrix | done | 244 of 244 | 13.9 h |
| classify | superseded |  | 7.6 h |
| fix | moving | 6 attempt(s) in 3 h | 0.5 h |
| txt | **stopped** | 233 clean, 11 failing | 13.5 h |

## Trend

| | 2026-12-13 | 2026-12-14 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 228 | **229** | +1 |
| .docx open | 158 | **158** | no change |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **A stage is stopped** - see BLOCKERS.md.

