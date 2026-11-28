# P2W Watchdog - Run Report

**28 Nov 2026 · 21:06 IST**

> Nothing is stopped.

Nothing needed moving this pass: no stage read stopped, the fixer slot was free and the fixer was inside its budget, and the reopen refused because the phase is fix rather than done. The one thing this pass could not do is the thing only the platform can answer - this watchdog has no cron tool, so a paused or zombie cron could not be moved by automation, and the calls it would have made are written out in BLOCKERS.md.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 214 of 214 | 4.4 h |
| matrix | done | 214 of 214 | 13.6 h |
| classify | superseded |  | 3.6 h |
| fix | moving | 3 attempt(s) in 3 h | 1.0 h |
| txt | moving | 209 clean, 5 failing | 5.1 h |

## Trend

| | 2026-11-27 | 2026-11-28 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 6 | **5** | -1 |
| Google measured | 206 | **206** | no change |
| Google clean | 46 | **48** | +2 |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* Nothing needed moving.

