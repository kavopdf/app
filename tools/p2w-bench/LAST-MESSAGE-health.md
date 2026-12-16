# P2W Watchdog - Run Report

**17 Dec 2026 · 00:04 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 8 of 244 | 12.5 h |
| matrix | done | 244 of 244 (8 on the engine in the tree) | 12.5 h |
| classify | waiting |  | 7.6 h |
| fix | moving | 7 attempt(s) in 3 h | 0.2 h |
| txt | moving | 233 clean, 11 failing | 0.7 h |

## Trend

| | 2026-12-15 | 2026-12-16 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 235 | **235** | no change |
| .docx open | 157 | **157** | no change |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, health.py --stalled, progress.py, round.py --phase, status.py and gverify.py --report.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.

This pass moved nothing and found nothing stopped: the fix slot is held by a live run whose beat is minutes old, so no slot was released, no round was reopened while the phase reads fix, and nothing was committed for the trend because the day's row already existed. What it records instead is that the flat row is now the fifth for .docx open and the sixth for .txt failing while the fixer keeps refuting arms, that the Google refusal count in the store has not fallen, and that a completed pass has now cleared no refusal - the condition the earlier pass named for parking the page-count class. It is not parked here, and the reason is written down: one refuted arm is not proof that a class is unwinnable, and the same class carries the documents that are still open. The missing cron tool is still missing, so a paused or zombie cron cannot be moved by automation, and the calls it would have made are in BLOCKERS.md. One more fact for whoever reads the trail: the previous watchdog entry is hours older than this one on a three-hour schedule, so one pass is unaccounted for and nothing in the repository can say whether it never fired, was paused, or fired and failed.
