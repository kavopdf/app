# P2W Watchdog - Run Report

**02 Jan 2027 · 15:04 IST**

> Nothing is stopped. The clean count moved today: 48 -> 49.

## Clean count

truthnow.py: **clean 49 of 244** on engine 2b499e4bd64c16df, newest measurement current against the engine in the tree.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 1.2 h |
| matrix | done | 244 of 244 (3 on the engine in the tree) | 1.2 h |
| classify | superseded |  | 0.3 h |
| fix | moving | 1 attempt(s) in 3 h | 1.2 h |
| txt | moving | 243 clean, 1 failing | 0.8 h |

## Trend

| | 2027-01-01 | 2027-01-02 | |
|:--|--:|--:|:--|
| Google clean | 48 | **49** | +1 |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 1 | **1** | no change |

progress.py found today's row disagreeing with the live tables (google clean 48 stored, 49
live) and asked for an amend; the row was rewritten from the live tables by progress.py
--amend. The mover is the 13:58 landing of the attempt that made 73_marksheet clean in Google and
LibreOffice and moved 3 of 244 docx. .docx open has read 161 for three
rows running; .txt failing 1 for four. Fixer attempts beside them: ATTEMPTS.json
18_displacement, PARKED, last attempt 02 Jan 05:50Z, last_moved 1.

## Wasted slots (STEP 2b)

RUN-HISTORY.json: the 09:04 run is produced_nothing (1 attempt, 0 documents improved); the
09:59 run is not (2 attempts, 7 documents improved, kept 1). The last two do not both carry
produced_nothing, so no stall.

The newest closed record is the 09:59 -> 11:55 slot. The 13:01 slot that landed the attempt
and freed the slot itself at 14:08 left no record in RUN-HISTORY.json, so today's one
productive slot is missing from that file. Recorded in BLOCKERS.md; not written by this pass.

## Phase and slot

round.py --phase: fix, round 1 of 3, 243 of 244 documents scored, open classes remain. Documents
still fail, so round.py --reopen does not apply. ROUND.json: the fixer slot was claimed at
15:01 IST, minutes before this pass, so a live run holds it and round.py --release-fixer
--force was not called.

## What this pass did

* Read truthnow.py, health.py, health.py --stalled, progress.py, round.py --phase and
  RUN-HISTORY.json. Nothing was stopped, so no stage was reopened or released.
* Ran progress.py --amend to correct today's row against the live tables.
* Regenerated the stale documents table with docs-rank.py; health.py now reports it up to
  date.

## STEP 5

Not triggered: google clean moved today, 48 -> 49, committed 01 Jan 18:37 UTC. What would
trigger it: a day with no kept attempt that moves a document.

## No cron tool

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation.
STEP 3 and STEP 4 A/B did not run and could not. tool_search returned no cron operation. The
exact calls that would have been made: cron(action="list"); cron(action="runs",
cron_id=<fixer id from HEALTH-BRIEF>); for a zombie cron(action="delete", cron_id=...) then
cron(action="create", name=<same>, schedule=<same>, prompt=<same>); for a stale next_fire_at
cron(action="pause", cron_id=...) then cron(action="resume", cron_id=...). No cron was
created, paused, resumed or deleted.
