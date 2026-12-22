# P2W Watchdog - Run Report

**22 Dec 2026 · 15:07 IST**

> **Nothing is stopped.** The fixer is working - claim and beacon six minutes old, converting a corpus slice - and the phase is fix. The day has produced one kept engine change and five leads, and the trend row has not moved for a fourth day.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 29 of 244 | 2.5 h |
| matrix | done | 244 of 244 (234 on the engine in the tree) | 2.5 h |
| classify | waiting |  | 14.2 h |
| fix | moving | 3 attempt(s) in 3 h | 0.7 h |
| txt | moving | 233 clean, 11 failing | 4.6 h |

`health.py --stalled` exits 0. classify is waiting, not stopped: the class table is not older than the results, so it has nothing to do yet. measure-google reads unreadable rather than stopped because most of the verdicts carry a `word/document.xml` hash whose .docx is not on this pod - a corpus that is not built here, not a stage that stopped. The Google column below comes from the committed verdict store, where gverify committed 244 of 244 through Google at 07:07 UTC today.

## Trend

| | 2026-12-21 | 2026-12-22 | |
|:--|--:|--:|:--|
| Google clean | 21 | **21** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 11 | **11** | no change |

`progress.py` appended nothing - today already carried a row from the 06:04 pass. The row is flat across all four columns, and docx open has read 161 on four consecutive rows now; 18 Dec read 157.

## What this pass did

* Read health, the stalled check, progress and the round phase, then re-read today's attempt history instead of trusting yesterday's summary.
* **Fixed the one thing that was actually broken: the instrument.** health reported the documents table STALE, so it was regenerated from the Google store with docs-rank.py, which is the only thing allowed to write it. health now reads "documents table: up to date". No verdict changed.
* Did not reopen the round: the phase is fix, not done, so there was nothing to reopen.
* Did not release the slot: the claim is six minutes old with a beacon behind it, well inside the stale window. A claim that looks old from a clone is not evidence that a run died.
* Wrote the pass into BLOCKERS.md.

## The decision on the flat column

Three days at 161 is a stall of the outcome, not of the stage. Today's records hold twenty-eight attempts, of which one was kept at 10:13 - an engine change on 18_displacement that moved seven checks - and one lead at 12:00 moved ten documents and lost none in Google. Since the previous pass there have been three attempts and no keep, so the clock is alive and the column is flat because a document only enters it when it becomes fully clean.

Not parked. What would overturn that: tomorrow's row still at 161 with no kept change on the day, or two consecutive passes with no attempt recorded. The pass that sees either parks the owning class with the exhaust path and names the replacement.

## What this pass could not do

This watchdog has no cron tool, so a paused or wedged cron cannot be seen or moved by automation. The calls it would have made, with ids copied from the brief this run: `cron(action="list")`, then `cron(action="runs", cron_id=...)` for the fixer, its relay, gverify and the classifier. Nothing was paused, resumed, deleted or created, and a paused cron stays invisible until the tool exists. That is a missing tool, not a decision a person has to make.
