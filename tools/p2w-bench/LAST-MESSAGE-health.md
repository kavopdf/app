# P2W Watchdog - Run Report

**13 Dec 2026 · 15:01 IST**

> Nothing is stopped.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 2.4 h |
| matrix | done | 244 of 244 | 8.4 h |
| classify | superseded |  | 1.6 h |
| fix | moving | 9 attempt(s) in 3 h | 1.4 h |
| txt | moving | 233 clean, 11 failing | 7.7 h |

## Trend

| | 2026-12-12 | 2026-12-13 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 224 | **228** | +4 |
| .docx open | 157 | **158** | +1 |
| .txt failing | 11 | **11** | no change |

## What this pass checked, and what it did not touch

* health.py --stalled exits 0. Nothing is stopped, so STEP 4 C (round.py --reopen, which only applies when the phase is done) and STEP 4 D (round.py --release-fixer --force) had nothing to act on. No slot was released, no cron touched, no engine file opened.
* round.py --phase reads fix. The fixer slot is held by a run that claimed it this hour and beaconed minutes ago, inside the staleness window, so it was left alone. It has not landed an attempt yet; the two fixer crons are one owner on one slot, so the relay takes the work if this one wedges.
* progress.py appended nothing: today already carries a row, and that row matches the live tables.
* gverify.py --report on the engine in the tree: 244 verified, 13 pass every check, both renderers at 244 of 244. The measurement is current, so no number here is being quoted off a stale engine.

## The row is flat again, and that is decided here, not left for a person

* The .txt failing count has read 11 on every row from 12 Dec to today and Google clean has read 13 on the same rows, while .docx open went 157 -> 158, the wrong way, with 9 attempt(s) in 3 h behind it.
* Decision: not parked, not a new approach, not a lying instrument. Not parked, because classpick.py --exhaust is unavailable while pending.py's list is non-empty and nothing measured says the class is unwinnable. Not a new approach, because OWNERSHIP's order makes [page-count] the only row while either renderer refuses anything, and an arm on it landed today. Not lying, because both renderers now carry a verdict for 244 of 244 on the engine in the tree: the trend column is coarse, not false, since it counts documents passing every check and clearing a refusal only shows there once the next failure behind it is cleared too.
* What would overturn it: two more rows with Google clean still 13 while the refusal count in gverify.py --report falls. Then the trend column is measuring the wrong thing and should be replaced by the refusal count, not re-argued.

## STEP 3 and STEP 4 A and B could not run

This watchdog has no cron tool. Its tool list carries shell, file, search and web tools and no cron operation at all, so a paused or zombie cron cannot be moved by automation. The exact calls it would have made: cron(action="list"); for a run still running with ended_at null, started over an hour ago with the slot free, cron(action="delete", cron_id="<the id in HEALTH-BRIEF's table>") then cron(action="create", name=<same>, schedule=<same>, prompt=<same>), with that table updated afterwards because the id changes; for a stale next_fire_at, cron(action="pause", cron_id="<id>") then cron(action="resume", cron_id="<id>") in the same run, never left paused. That is a missing tool, not a decision waiting on a person. No cron was recreated by this pass, and both fixer crons were left in place.
