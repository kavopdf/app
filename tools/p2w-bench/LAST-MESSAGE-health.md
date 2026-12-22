# P2W Watchdog - Run Report

**23 Dec 2026 · 00:11 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 3 of 244 | 0.7 h |
| matrix | done | 244 of 244 (234 on the engine in the tree) | 0.6 h |
| classify | waiting |  | 1.4 h |
| fix | moving | 7 attempt(s) in 3 h | 1.0 h |
| txt | moving | 235 clean, 9 failing | 0.6 h |

## Trend

| | 2026-12-21 | 2026-12-22 | |
|:--|--:|--:|:--|
| Google clean | 21 | **21** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 11 | **9** | -2 |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.


## What this pass decided

The trend row is flat where it matters. docx open 161 has read the same on the last four rows and Google clean 21 on the last three, while the fixer made 7 attempts in 3 h and kept only .txt arms. That is written into BLOCKERS.md with the attempt count beside it, together with the trigger that would make me park a class: if the next row still reads 161 after the next three Google arms, park the top class with classpick.py --exhaust naming what those arms proved.

* Amended today's row from the stored .txt count to the live 9, through progress.py, so the trend is not read off a stale row.
* Released no slot. The fixer slot is held by a run that has not ended, so the holder is live, not dead.
* Recreated no cron. This run has no cron tool, so it cannot list, pause, resume, delete or create one, and a paused or zombie cron cannot be moved by automation here. The calls I would have made, with the ids from the brief, are written into BLOCKERS.md.
* The measure-google row cannot be read from a fresh pod and that is the instrument, not a stopped stage. corpus-convert.py --status finds no corpus PDFs and no cached .docx here, so the --ensure the row recommends has nothing to build from. The replacement I would make is recorded in BLOCKERS.md.
