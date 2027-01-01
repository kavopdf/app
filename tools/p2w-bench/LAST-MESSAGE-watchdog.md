# P2W Watchdog - Run Report

**01 Jan 2027 · 21:11 IST**

> Nothing is stopped.

## Clean count

truthnow.py: **clean 47 of 244** on engine 84eaae32edcc7944, newest measurement 11:13 IST.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 9.3 h |
| matrix | done | 244 of 244 (2 on the engine in the tree) | 9.3 h |
| classify | superseded |  | 8.3 h |
| fix | moving | 2 attempt(s) in 3 h | 0.7 h |
| txt | moving | 243 clean, 1 failing | 8.8 h |

## Trend

| | 2026-12-31 | 2027-01-01 | |
|:--|--:|--:|:--|
| Google clean | 46 | **47** | +1 |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 1 | **1** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* Nothing needed moving.


## The slot

Round 1 of 3, phase fix, 243 of 244 documents scored. The fixer claimed the slot at 21:02 IST
(commit "claim: fixer takes the slot"); status.py verdict WORKING, beacon and claim both fresh,
the run started at 20:55. The slot is held by a live run, so round.py --release-fixer --force was
not called. round.py --reopen does not apply: the phase is fix and documents still fail.

## Wasted slots

RUN-HISTORY.json: the last two closed fixer runs both carry produced_nothing - 1 attempt and 2
attempts, 0 documents improved each. Six closed fixer runs in a row produced nothing; the last
kept attempt that improved a document was at 12:02 IST today (18_displacement, now past its
hundredth attempt). The attempt count beside the fix stage is 2 attempt(s) in 3 h. Written up in
BLOCKERS.md with attempts and minutes.

## STEP 5

Not triggered. The stall began at the last kept attempt at 12:02 IST today, under a day old. What
would trigger it: a day in which no kept attempt moves a document.

## No cron tool

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation.
tool_search returned no cron operation. No cron was listed, paused, resumed, created or deleted
this pass, and none was needed because the slot is held by a live run. The calls that are not
available: cron list, cron runs for the fixer id in HEALTH-BRIEF, pause and resume on a stale
next_fire_at, delete and create on a zombie run.
