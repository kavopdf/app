# P2W Watchdog - Run Report

**29 Nov 2026 · 03:08 IST**

> Nothing is stopped.

Nothing is stopped, and that is the whole of the measurement. The fixer is alive and taking attempts, the text stage is still trimming failures, and the Google measurement is complete. Two things this pass could not settle sit outside that picture: the open gate blocker recorded before this run means an attempt can be made and still not land as a commit, and this run has no cron tool, so whether the schedules themselves are firing, paused or wedged with a free slot is not known here - the repository looks the same either way. Both are in BLOCKERS.md. A quiet fix stage next pass, with the same open document count, is the signal to look at the gate rather than the fixer.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 214 of 214 | 3.2 h |
| matrix | done | 214 of 214 | 19.6 h |
| classify | superseded |  | 0.6 h |
| fix | moving | 6 attempt(s) in 3 h | 0.1 h |
| txt | moving | 209 clean, 5 failing | 2.3 h |

## Trend

| | 2026-11-27 | 2026-11-28 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 6 | **5** | -1 |
| Google measured | 206 | **206** | no change |
| Google clean | 46 | **50** | +4 |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* Nothing needed moving.

