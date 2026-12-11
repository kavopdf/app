# P2W Watchdog - Run Report

**11 Dec 2026 · 09:25 IST**

> **1 stage(s) stopped: measure-google**

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | **stopped** | 0 of 244 | 4.6 h |
| matrix | done | 244 of 244 (0 on the engine in the tree) | 4.5 h |
| classify | waiting |  | 3.7 h |
| fix | moving | 7 attempt(s) in 3 h | 0.3 h |
| txt | moving | 233 clean, 11 failing | 5.1 h |

## Trend

| | 2026-12-10 | 2026-12-11 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 222 | **216** | -6 |
| .docx open | 155 | **155** | no change |
| .txt failing | 11 | **11** | no change |

## What this pass found

The only stopped stage is measure-google, and the evidence says it is a reset, not a stalled cron. Every one of the 244 records in the Google store is stamped with the engine from before the a0c4ca550 commit, which landed ten minutes before this pass; an engine change zeroes the count by design, and the store's age is the age of the last full measurement, taken when all 244 documents were already scored and there was nothing left to measure.

gverify owns that stage and its slot is the one at twenty past the hour, which falls after this pass. Whether that cron is enabled, paused or wedged cannot be read from the repository, and this watchdog has no cron tool. The calls it would have made, ids from the health brief's table and never from memory: cron(action="list") and cron(action="runs", cron_id=...) for the gverify id. That is a missing tool, not a decision for a person.

## What this pass did

* Appended today's row to the progress table: Google measured 222 -> 216, Google clean 13 -> 13, docx open 155 -> 155, txt failing 11 -> 11. The Google drop is a re-measurement of the same 244 documents, not documents getting worse.
* STEP 4 C: round.py --reopen refused - the phase is fix, not done, so there is nothing to reopen.
* STEP 4 D: not applied. status.py reads IDLE, the slot free and no claim held, so no dead run is holding it.
* No cron was listed, paused, resumed, deleted or recreated.

## The flat columns, with the attempt count beside them

docx open is 155 against yesterday's 155 while the fixer made 7 attempt(s) in 3 h, all on the page-count row: one reverted having moved 1 document, the later one reverted with no movement. The engine did move twice, so this is a live fixer on a hard row, not a stopped one.

txt failing is 11 for a sixth consecutive row with the same 7 attempt(s) in 3 h. The standing decision from the 10 Dec pass is unchanged and its overturn conditions have not been met: the class is winnable, it is not parked, and the probe that pass named - dump PdfToWord.Result for script-tamil-01 and read whether the split is one paragraph with two line positions or two paragraphs - has not been run, because the ranking puts the Google page-count row ahead of the script cluster.

What would overturn this: a progress row where txt failing falls, or that probe measured with 0 documents moved. For measure-google, a gverify slot that passes with the store still at 0 of 244 while the fixer keeps landing engines would be a stopped cron, not a reset, and would be recorded as one.
