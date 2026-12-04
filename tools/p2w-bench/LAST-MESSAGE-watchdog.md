# P2W Watchdog - Run Report

**04 Dec 2026 · 09:13 IST**

> **1 stage(s) stopped: measure-google**

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | **stopped** | 8 of 244 | 12.1 h |
| matrix | done | 244 of 244 (0 on the engine in the tree) | 11.4 h |
| classify | waiting |  | 10.6 h |
| fix | moving | 6 attempt(s) in 3 h | 0.4 h |
| txt | moving | 220 clean, 16 failing | 0.4 h |

## Trend

| | 2026-12-03 | 2026-12-04 | |
|:--|--:|--:|:--|
| .docx open | 136 | **136** | no change |
| .txt failing | 16 | **16** | no change |
| Google measured | 236 | **236** | no change |
| Google clean | 60 | **60** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py, round.py --phase and status.py.
* **measure-google is the one red row, and the commit log explains it.** The fixer landed an engine change at 08:48 IST (89263eab). The engine in the tree is now ffc0602ac3221d26; every Google result file but two carries e2e92d44fae74de4, and the 8 that still count are page-count refusals, not measurements. stage.py now prints measure-google: 8 through Google, 0 scored, next measure more.
* **The stage was complete before that commit, so the 12.0 h age is not a stalled run.** The corpus finished on the previous engine at 03 Dec 14:10 UTC ("244 of 244 measured through Google"), and the 06:04 IST pass recorded done 244 of 244. Nothing could move the Google column while the engine was stable.
* **No gverify run has happened since the engine moved, and that is expected.** Its last beacon is 19:30 IST on 03 Dec with one document left; the hourly gverify cron next fires at 09:20 IST, after this pass. The row is red because the work reappeared twelve minutes ago.
* **Nothing was released and nothing was reopened.** round.py --phase is fix, not a finished phase, so STEP 4 C has nothing to reopen. The fixer slot is claimed by a live run - 6 attempts in 3 h, commits at 03:22 UTC, status.py reading SILENT below its own dead threshold - so STEP 4 D was not invoked.
* **The trend row did not move.** 03 Dec and 04 Dec are identical in every column: docx open 136, txt failing 16, google 236, google clean 60. The fixer recorded 6 attempts in 3 h and kept one, so the slot is working and the corpus has not moved.
* **This watchdog has no cron tool**, so a paused or zombie cron cannot be moved by automation. The exact calls it would have made are in BLOCKERS.md. No cron was known to need one: the single red row is explained by an engine commit, and the test for the next pass is whether the 09:20 IST fire starts producing results again.
