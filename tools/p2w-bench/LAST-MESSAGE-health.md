# P2W Watchdog - Run Report

**02 Jan 2027 · 09:11 IST**

> Nothing is stopped.

## Clean count

truthnow.py: **clean 48 of 244** on engine 67b6838169db6e7a, newest measurement 08:17 IST.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 0.8 h |
| matrix | done | 244 of 244 (5 on the engine in the tree) | 0.8 h |
| classify | superseded |  | 8.4 h |
| fix | moving | 3 attempt(s) in 3 h | 0.3 h |
| txt | moving | 243 clean, 1 failing | 3.6 h |

## Trend

| | 2027-01-01 | 2027-01-02 | |
|:--|--:|--:|:--|
| Google clean | 48 | **48** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 1 | **1** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* Nothing needed moving.

## The slot

round.py --phase: fix, round 1 of 3, 243 of 244 documents scored. The fixer claimed the slot at
09:04 IST (commit "claim: fixer takes the slot"), minutes before this pass; the claim is fresh,
so the slot is held by a live run and round.py --release-fixer --force was not called.
round.py --reopen does not apply: the phase is fix and documents still fail.

## Wasted slots

RUN-HISTORY.json: twenty closed fixer runs in a row carry produced_nothing. The newest five:
04:59 (released the slot itself, 1 attempt, 40.4 min, 0 documents improved), 05:54 (killed -
never released the slot, 1 attempt, 20.0 min, 0), 07:00 (released the slot itself, 1 attempt,
36.3 min, 0), 07:59 (released the slot itself, 2 attempts, 21.1 min, 0), 08:21 (released the
slot itself, 1 attempt, 27.0 min, 0). Written up in BLOCKERS.md with the attempts and the
minutes. The last run that improved a document was the one at 10:03 on 01 Jan.

## STEP 5

Not triggered. The last movement was google clean to 48 (committed 01 Jan 18:51 UTC), about
9 h old, under a day. What would trigger it: a day with no kept attempt that moves a document.

## No cron tool

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation.
tool_search returned no cron operation in two searches. No cron was listed, paused, resumed,
created or deleted this pass, and none was needed: the slot is held by a live run. The calls
that are not available: cron list, cron runs for the fixer id in HEALTH-BRIEF, pause and
resume on a stale next_fire_at, delete and create on a zombie run.
