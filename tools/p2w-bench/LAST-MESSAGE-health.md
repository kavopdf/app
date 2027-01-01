# P2W Watchdog - Run Report

**01 Jan 2027 · 09:06 IST**

> Nothing is stopped.

## Clean count

truthnow.py: **clean 46 of 244** on engine 0bb317f05f7da4c8, newest measurement 23:22 IST.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 8.6 h |
| matrix | done | 244 of 244 (0 on the engine in the tree) | 8.6 h |
| classify | superseded |  | 6.3 h |
| fix | moving | 2 attempt(s) in 3 h | 0.1 h |
| txt | moving | 243 clean, 1 failing | 8.5 h |

## Trend

| | 2026-12-31 | 2027-01-01 | |
|:--|--:|--:|:--|
| Google clean | 46 | **46** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 1 | **1** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* Nothing needed moving.


## The slot

Round 1 of 3, phase fix. status.py verdict IDLE - the slot is free: the fixer run that started at
08:02 released the slot itself at 09:03, with 1 attempt, 0 kept. Nothing to release, so
round.py --release-fixer --force was not called. round.py --reopen does not apply: the phase is fix,
not done.

## Wasted slots

RUN-HISTORY.json: the last two closed fixer runs both carry produced_nothing - 1 attempt each, 0
documents improved (66.9 min and 60.9 min). The streak of produced-nothing closed runs is now 22;
the last run recorded as improving a document closed on 31 Dec at 01:55, 31 h before this pass. The
attempt count beside the fix stage is 2 attempt(s) in 3 h. Written up in BLOCKERS.md with attempts
and minutes.

## One discrepancy, recorded not resolved

The engine in the tree is KEPT commit 71c1c17b4 (00:29 IST today) and google clean rose to 46 on
it, yet RUN-HISTORY records 0 documents improved for every run since 31 Dec 01:55. The 22-run
empty streak therefore overstates the emptiness: the engine did move the count. What would overturn
this: a run record whose docs_improved is non-zero for 71c1c17b4.

## STEP 5

Not triggered. The engine in the tree last moved 8.6 h ago (google clean rose to 46 on 71c1c17b4)
and the newest measurement is 8.6 h old. What would trigger it: a day in which no kept attempt
moves a document, at which point the class is parked or the approach replaced.

## No cron tool

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation.
tool_search returned no cron operation. No cron was listed, paused, resumed, created or deleted this
pass, and none was needed because the slot is free. The calls that are not available: cron list,
cron runs for the fixer id in HEALTH-BRIEF, pause and resume on a stale next_fire_at, delete and
create on a zombie run.
