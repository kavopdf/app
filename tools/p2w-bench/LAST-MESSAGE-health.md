# P2W Watchdog - Run Report

**09 Dec 2026 · 21:09 IST**

> Nothing is stopped. The pipeline is moving, and the Google column moved for the first time in four rows: 6 documents now pass every check in Google's own renderer, up from 0 on the row before.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | moving | 122 of 244 | 1.2 h |
| matrix | done | 244 of 244 (0 on the engine in the tree) | 9.7 h |
| classify | waiting |  | 2.4 h |
| fix | moving | 0 attempt(s) in 3 h | 0.7 h |
| txt | moving | 233 clean, 11 failing | 2.5 h |

## Trend

| | 2026-12-08 | 2026-12-09 | |
|:--|--:|--:|:--|
| Google clean | 0 | **6** | +6 |
| Google measured | 54 | **92** | +38 |
| .docx open | 100 | **96** | -4 |
| .txt failing | 11 | **11** | no change |

The row needed amending: it carried google 54 with 0 clean while the live tables read 92 with 6. Today's row now matches the tables. No past row was touched.

## What this pass did

* Read health.py, health.py --stalled, status.py, progress.py and round.py --phase. Nothing is stopped, so nothing was released or reopened.
* STEP 4 C not applicable - the phase is fix, not done, so round.py --reopen has nothing to refuse.
* STEP 4 D not applicable - status.py reads WORKING on a beacon one minute old, so the slot is held by a live run, not a dead one. The fixer is doing a corpus-slice and has recorded no attempt yet.

## The .txt column

11 failing, unchanged on today's row and the row before it, with the fixer's attempt count beside it at 0 in 3 h. That is the STEP 2 signal, and the STEP 5 decision on it is: not parked, and not a coordination failure. The pending list has grown rather than shrunk since this morning, and the growth is the page-count class created when the refused documents were re-measured today - new evidence, not the same list stalling. Google clean moving 0 to 6 on the same day says the order is producing documents, just not .txt ones yet. What would overturn it: a pass where the pending list prints zero and .txt is still 11 while the fixer chooses non-TXT classes.

One caveat, not a stopped stage: matrix reads done at 244 of 244 while 0 of 244 LibreOffice results carry the engine in the tree, so the .docx column is a proxy and that half is stale against HEAD. Re-measuring it is the gverify cron's job; I did not run it.

## Crons

No cron was listed, paused, resumed, deleted or recreated, and none could be: this watchdog has no cron tool. A paused or zombie cron therefore cannot be moved by automation, which is a missing tool and not a decision for a person. The pair of fixer crons was not touched.
