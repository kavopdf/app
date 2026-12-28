# P2W Watchdog - Run Report

**28 Dec 2026 · 12:07 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

This pass found the fix stage stopped on a dead fixer claim (no beacon past the stale window) and released it with round.py --release-dead-fixer. A new fixer claim had taken the slot seconds earlier; that claim was kept, and after the release status.py reads WORKING and health.py reads fix moving. The trend row is flat on all four columns and the clean count is STALE on the engine in the tree. This watchdog has no cron tool in its tool list, so no cron could be listed, paused, resumed, deleted or recreated; the exact calls it would have made are written in BLOCKERS.md.

## Clean count

truthnow.py: **clean 0 of 244** on engine 2adf93eb9e144e04, newest measurement 05:14 IST. 30 row(s) pass every check but were measured on another engine and are not counted. **STALE** - 30 row(s) are not a measurement of the bytes this tree emits: do not quote this as the current count; measure, then read it again.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 3 of 244 | 6.0 h |
| matrix | done | 244 of 244 | 6.0 h |
| classify | waiting |  | 5.4 h |
| fix | moving | 2 attempt(s) in 3 h | 2.4 h |
| txt | moving | 242 clean, 2 failing | 4.0 h |

## Trend

| | 2026-12-27 | 2026-12-28 | |
|:--|--:|--:|:--|
| Google clean | 30 | **30** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 160 | **160** | no change |
| .txt failing | 2 | **2** | no change |

## What this pass did

* Released a dead fixer claim with round.py --release-dead-fixer; the release collided with a new claim the fixer cron had taken moments earlier, and the new claim was kept in ROUND.json. After the release status.py reads WORKING and health.py reads fix moving.
* Read health.py, progress.py and round.py --phase. Phase is fix, round 1 of 3.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.
