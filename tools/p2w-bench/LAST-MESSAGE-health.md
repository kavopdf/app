# P2W Watchdog - Run Report

**27 Dec 2026 · 18:05 IST**

> Nothing is stopped. The fixer slot is free and the last run that held it kept an attempt that moved two documents.

## Clean count

truthnow.py: **clean 28 of 244** on engine dc5072e4a11656a6, newest measurement 17:47 IST, CURRENT — every row current against the engine in the tree.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 0.3 h |
| matrix | done | 244 of 244 | 0.3 h |
| classify | superseded |  | 0.3 h |
| fix | moving | 2 attempt(s) in 3 h | 0.3 h |
| txt | moving | 242 clean, 2 failing | 8.7 h |

health.py --stalled exits 0: nothing is stopped. round.py --phase: fix.

## Trend

| | 2026-12-26 | 2026-12-27 | |
|:--|--:|--:|:--|
| Google clean | 28 | **28** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 160 | **160** | no change |
| .txt failing | 2 | **2** | no change |

progress.py found today's row already present and appended nothing. The row is flat on all four columns, and has been since 26 Dec. Beside it, health.py reads 2 attempt(s) in 3 h on the fix stage.

## The slot

Free. ROUND.json fixer_started is 0 and fixer_last_beat is 17:49 IST, so no run holds it and round.py --release-fixer --force was not called. The last run closed at 17:58 IST and released the slot itself (forced) after 55.3 min: 1 attempt, 2 documents improved, 1 kept on defect-group-big:column. round.py --reopen does not apply: the phase is fix and documents are failing.

## Wasted slots

RUN-HISTORY.json, last five closed runs: 10:01 killed with 1 attempt and 0 documents improved; 11:57 killed with 1 attempt and 0 documents improved; 13:31 killed with 2 attempts and 0 documents improved; 14:19 killed with 1 attempt and 0 documents improved; 17:03 released the slot itself (forced) with 1 attempt and 2 documents improved. The last record produced documents, so the two-consecutive-empty-slots condition is not met this pass. The four empty records before it stand as the stall record.

## Snapshot and table

snapshot.py --status: 3 frozen rows still open — defect-group-big:column, defect-group-big:field, defect-group-big:font. docs-rank.py was run: health.py had printed the documents table STALE and it now reads up to date.

## STEP 5 decision

The approach decision recorded on 25 Dec stands, and its overturn condition is not met: Google clean reads 28 on today's row and 28 on the previous one, and no document became clean through an attempt. What would overturn it: a document becoming clean in Google on the engine in the tree through an attempt, a kept attempt on a frozen row that makes a document clean, or snapshot.py closing to no open rows.

## No cron tool

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. tool_search for a cron operation returned only unrelated Hugging Face, Google Drive and Google Sheets operations, so STEP 3 and STEP 4 A/B did not run and could not. No cron was created, paused or resumed. The calls that were not available: cron(action="list"); cron(action="runs", cron_id=...) for a stopped stage; cron(action="delete", cron_id=...) then cron(action="create", name, schedule, prompt) for a zombie; cron(action="pause", cron_id=...) then cron(action="resume", cron_id=...) for a stale next_fire_at.
