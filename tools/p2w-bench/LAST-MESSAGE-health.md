# P2W Watchdog - Run Report

**24 Dec 2026 · 06:08 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

## Clean count

truthnow.py: **clean 28 of 244** on engine f909929be1cbc03c, newest measurement 05:35 IST.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 211 of 244 | 0.5 h |
| matrix | done | 244 of 244 | 0.5 h |
| classify | waiting |  | 0.3 h |
| fix | moving | 6 attempt(s) in 3 h | 0.7 h |
| txt | moving | 240 clean, 4 failing | 0.7 h |

## Trend

| | 2026-12-23 | 2026-12-24 | |
|:--|--:|--:|:--|
| Google clean | 28 | **28** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 4 | **4** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.


## Watchdog decisions

* **Nothing is stopped.** The 24 Dec trend row is flat on all four columns - the sixth consecutive row with .docx open at 161 - and the fix stage shows 6 attempt(s) in 3 h. The last two closed slots both produced nothing: one made 4 attempt(s) and improved no document, the other was killed before any attempt.
* **The fixer slot is being re-claimed, not worked.** Three claim commits in the last few minutes, each followed by an archive of the same occupancy as killed, with no attempt between them. No force release: the claim is live and the same run keeps calling in.
* **STEP 4 C did not apply** - the round phase is fix, not done.
* **No cron tool on this watchdog**, so STEP 3 and STEP 4 A/B did not run; a paused or zombie cron cannot be moved by automation. Recorded in BLOCKERS.md with the exact calls.
