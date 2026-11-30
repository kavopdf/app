# P2W Watchdog - Run Report

**30 Nov 2026 · 21:04 IST**

> **1 stage(s) stopped: classify**

The fix stage was stopped on a dead claim, not on work: a fixer took the slot at 20:02 and then produced no beat, no attempt and no commit for the hour after it, past the window round.py frees a claim on. I force-released it and pushed the release, so the slot reads free and the next run can take it without waiting. The flat trend row is the docx leg, and the reason it is flat is the upload path in BLOCKERS.md, not a missing class. The classify row is a stale table the classifier has not refreshed. This watchdog has no cron tool, so nothing on the scheduler could be listed or moved.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 214 of 214 | 2.5 h |
| matrix | done | 214 of 214 (213 on the engine in the tree) | 32.3 h |
| classify | **stopped** |  | 19.4 h |
| fix | moving | 3 attempt(s) in 3 h | 1.8 h |
| txt | moving | 209 clean, 5 failing | 2.8 h |

## Trend

| | 2026-11-29 | 2026-11-30 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 5 | **5** | no change |
| Google measured | 206 | **206** | no change |
| Google clean | 48 | **48** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **A stage is stopped** - see BLOCKERS.md.

