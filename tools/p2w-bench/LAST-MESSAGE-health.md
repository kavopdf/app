# P2W Watchdog - Run Report

**29 Nov 2026 · 18:11 IST**

> Nothing is stopped.

Nothing needed moving: every stage read done or moving, and the fixer took the slot minutes before this pass read the round state, so no slot was released and no cron was touched. This watchdog has no cron tool, so a paused or zombie cron could not be moved by automation - the exact calls it would have made are recorded in BLOCKERS.md. The docx trend row is flat for the third day with no attempt credited today, and the gate decision taken earlier today stands.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 214 of 214 | 7.5 h |
| matrix | done | 214 of 214 (213 on the engine in the tree) | 5.4 h |
| classify | superseded |  | 1.5 h |
| fix | moving | 1 attempt(s) in 3 h | 3.0 h |
| txt | moving | 209 clean, 5 failing | 5.2 h |

## Trend

| | 2026-11-28 | 2026-11-29 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 5 | **5** | no change |
| Google measured | 206 | **206** | no change |
| Google clean | 50 | **48** | -2 |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* Nothing needed moving.

