# P2W Watchdog - Run Report

**05 Dec 2026 · 15:06 IST**

> Nothing is stopped.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 1.7 h |
| matrix | done | 244 of 244 (145 on the engine in the tree) | 1.7 h |
| classify | superseded |  | 1.7 h |
| fix | moving | 1 attempt(s) in 3 h | 0.2 h |
| txt | moving | 220 clean, 16 failing | 1.7 h |

## Trend

| | 2026-12-04 | 2026-12-05 | |
|:--|--:|--:|:--|
| .docx open | 136 | **134** | -2 |
| .txt failing | 16 | **16** | no change |
| Google measured | 236 | **236** | no change |
| Google clean | 60 | **71** | +11 |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* Nothing needed moving.

## The one number that did not move

.txt failing is 16 again, unchanged from 2026-12-04, with 1 ledgered fixer attempt beside it
(18_displacement, outcome lead, moved 0). Google clean is up 11 and .docx open is down 2, so the
measurement layer moved while the .txt class did not. If 16 is still 16 after another day of ledgered
attempts, the class is not moving under the current approach and that becomes a decision about the class
itself rather than about coordination.

## A tool this watchdog does not have

This run has no cron tool, so a paused, stale or zombie cron cannot be moved by automation here. That is
a missing tool, not a decision a person has to make. The calls that would have been made are written out
in BLOCKERS.md with the cron ids from HEALTH-BRIEF's table: list, then runs for each of the two fixer crons, then pause and resume for a stale next_fire_at,
or delete and create for a zombie run. The fix row
age is 0.2 h and the newest ledgered attempt is at 14:52, so the crons are firing - but that is read from
files, not from the platform.

## Recorded this pass

* BLOCKERS.md entry written for this pass.
* progress.py --amend rewrote today's row from the live tables; the note keeps what it used to say.
* docs-rank.py rebuilt the stale documents table and docs-rank.py --check exits 0.
* status.py verdict IDLE, so the fixer slot was not force-released; phase is fix, so --reopen did not apply.
