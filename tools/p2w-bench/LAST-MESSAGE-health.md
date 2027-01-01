# P2W Watchdog - Run Report

**02 Jan 2027 · 00:14 IST**

> Nothing is stopped.

## Clean count

truthnow.py: **clean 47 of 244** on engine 84eaae32edcc7944, newest measurement 11:13 IST.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 12.3 h |
| matrix | done | 244 of 244 (2 on the engine in the tree) | 12.3 h |
| classify | superseded |  | 11.4 h |
| fix | moving | 2 attempt(s) in 3 h | 1.7 h |
| txt | moving | 243 clean, 1 failing | 11.9 h |

## Trend

| | 2026-12-31 | 2027-01-01 | |
|:--|--:|--:|:--|
| Google clean | 46 | **47** | +1 |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 1 | **1** | no change |

## What this pass did

* Read health.py, health.py --stalled, progress.py, status.py and round.py --phase.
* Fixed the instrument: status.py read only the committed ROUND.json, so the fix row read stopped while the run's own beacon showed it alive. health.py now reads fix moving.

## The fix row and the instrument

health.py first printed fix stopped: status.py took the claim's age from the committed ROUND.json, whose last beat predates the 23:00 claim. The run's own beacon on origin (beacon-fixer, the branch round.py --heartbeat pushes to) carries a beat after the claim, doing "corpus-slice: 9 of 9 converted". round.py's claim gate reads that branch and calls the run alive, so round.py --release-fixer --force was NOT called.

Fixed the instrument in status.py (commit 770c391d2): when the committed state reads stale it now reads the beacon branch, the same source round.py uses. No threshold moved. health.py now prints fix moving and health.py --stalled exits 0.

## Wasted slots

The last two closed fixer runs both produced nothing: 21:02 IST (1 attempt, 0 documents, 6.8 min, killed) and 21:59 IST (1 attempt, 0 documents, 40.8 min, released the slot itself). .docx open and .txt failing did not move from the previous row; 18_displacement carries the most attempts in ATTEMPTS.json, the last at 22:33 IST.

## No cron tool

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. The calls that would have been made: cron(action="list"), cron(action="runs", cron_id=...), and for a zombie cron(action="delete") then cron(action="create"), for a stale next_fire_at cron(action="pause") then cron(action="resume"). No cron was created, paused, resumed or deleted.
