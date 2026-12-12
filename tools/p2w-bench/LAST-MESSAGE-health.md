# P2W Watchdog - Run Report

**13 Dec 2026 · 03:05 IST**

> **2 stage(s) stopped: fix, txt**

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 14.1 h |
| matrix | done | 244 of 244 | 15.1 h |
| classify | superseded |  | 13.6 h |
| fix | **stopped** | 0 attempt(s) in 3 h | 3.3 h |
| txt | **stopped** | 233 clean, 11 failing | 20.6 h |

## Trend

| | 2026-12-11 | 2026-12-12 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 221 | **224** | +3 |
| .docx open | 157 | **157** | no change |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **A stage is stopped** - see BLOCKERS.md.


## What stopped, and what this pass did about it

fix read moving when the pass opened and stopped while it ran. The run that holds the slot has not
beaconed since before it claimed it, so this claim never beat: the stage has 0 attempt(s) in 3 h and the
verdict is a likely-dead run rather than a slow one. I did not force-release it. round.py frees a fixer
claim by itself once the claim stops beating, and the relay cron that shares the slot takes it at that
point; force-releasing a slot the code already frees is how a live fixer loses its work. The working
tree is clean, so no engine change was at stake either way, and both fixer crons were left in place.

txt is the other stopped stage: 233 clean, 11 failing, 20.6 h, and 11 on both of the last two trend
rows. That is not orphaned work - the phase is fix, so the .txt re-score has not had its turn.
round.py --reopen refused with "the phase is fix, not done - there is nothing to reopen", and a refusal
is not evidence.

The trend has not moved: .docx open 157 and .txt failing 11 are unchanged from the previous row, while
Google measured 221 to 224. The only column moving is Google measurement, which is the gverify cron's
work, not the fixer's.

This watchdog has no cron tool. Its declared tool list carries no cron operation, so the cron steps
could not run and nothing here says they did. The calls it would have made: cron(action="list"); for a
run still marked running with ended_at null and no beacon, cron(action="delete", cron_id=...) then
cron(action="create", name=..., schedule=..., prompt=...), with the id table in HEALTH-BRIEF updated
afterwards because the id changes; for a stale next_fire_at, cron(action="pause", ...) then
cron(action="resume", ...) in the same run, never left paused.
