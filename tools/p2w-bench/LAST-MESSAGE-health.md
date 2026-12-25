# P2W Watchdog - Run Report

**25 Dec 2026 · 06:11 IST**

> **1 stage(s) stopped: fix**

This pass found the fix stage stopped because the fixer slot is held by the last run and its claim is stale. It left the slot to round.py, whose stale window hands it to the relay fire, so no force release was made. It appended the trend row and recorded the flat row, the two empty fixer records and the stopped stage in BLOCKERS.md. This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation.

## Clean count

truthnow.py: **clean 28 of 244** on engine f909929be1cbc03c, newest measurement 04:33 IST.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 212 of 244 | 1.6 h |
| matrix | done | 244 of 244 | 1.6 h |
| classify | waiting |  | 0.8 h |
| fix | **stopped** | 5 attempt(s) in 3 h | 0.9 h |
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
* **A stage is stopped** - see BLOCKERS.md.

