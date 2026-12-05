# P2W Watchdog - Run Report

**06 Dec 2026 · 03:14 IST**

> Nothing is stopped.

## Stages

> **Today's row is stale** - txt_failing: committed row says 16, the data says 13. The trend below is the committed row; the data has moved.


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 14.0 h |
| matrix | done | 244 of 244 (242 on the engine in the tree) | 9.4 h |
| classify | superseded |  | 9.1 h |
| fix | moving | 4 attempt(s) in 3 h | 0.8 h |
| txt | moving | 231 clean, 13 failing | 0.9 h |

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


## What this pass did

* `round.py --phase` is `fix`, so the reopen path does not apply - that is for a phase that is done
  while documents still fail, and this phase is not done.
* No slot held by a dead run. The fixer claim in `ROUND.json` is fresh, so the slot was left alone and
  `--release-fixer --force` was not run.
* `progress.py` appended nothing - today's row already exists - and the working tree was clean, so
  there was nothing to commit.
* The pass is recorded in `BLOCKERS.md`, committed and pushed.

## The tool I do not have

This watchdog has no cron tool, so the cron platform steps cannot run here and I did not pretend they
did. No cron was recreated and no id changed.

That leaves two faults unwatched on every pass: a cron enabled but not firing, and a cron left paused.
A paused cron is the quietest way this pipeline dies, and nothing on this agent can un-pause it. The
exact calls I would have made are written into `BLOCKERS.md` with the ids from the health brief, so a
later pass that has the tool can run them verbatim. This is a missing tool, not a decision for a person.
