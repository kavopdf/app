# P2W Watchdog - Run Report

**16 Dec 2026 · 18:08 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

This pass found that the stopped stage was this pod, not the pipeline: the Google store holds a verdict for every document, and the row could not compare them because the corpus is not built here. That reading is now reported as unreadable rather than stopped, in health.py and in the report generator, so no later pass acts on it. The fixer slot is working and nothing was moved.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 8 of 244 | 6.5 h |
| matrix | done | 244 of 244 (8 on the engine in the tree) | 6.5 h |
| classify | waiting |  | 1.7 h |
| fix | moving | 4 attempt(s) in 3 h | 0.8 h |
| txt | moving | 233 clean, 11 failing | 2.6 h |

## Trend

| | 2026-12-15 | 2026-12-16 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 235 | **235** | no change |
| .docx open | 157 | **157** | no change |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.
* The fixer slot is busy and beating, so nothing was released; round.py --phase reads fix, so there was nothing to reopen.
* No cron tool on this watchdog, so no cron could be listed, paused or recreated. Nothing was recreated, no cron id changed, no cron was left paused; the exact calls and why neither fixer was deleted are in BLOCKERS.md.
