# P2W Watchdog - Run Report

**05 Dec 2026 · 21:12 IST**

> Nothing is stopped.

## Stages

> **Today's row is stale** - txt_failing: committed row says 16, the data says 15. The trend below is the committed row; the data has moved.


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 8.0 h |
| matrix | done | 244 of 244 (242 on the engine in the tree) | 3.4 h |
| classify | superseded |  | 3.1 h |
| fix | moving | 6 attempt(s) in 3 h | 0.7 h |
| txt | moving | 221 clean, 15 failing | 0.9 h |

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


## Crons

I have no cron tool in this slot. A search across the available tools for scheduled-job operations
returns only unrelated ones, so I could not list the crons, read a run history, or pause, resume, delete
or recreate anything. A paused or zombie cron cannot be moved by automation from here. That is a missing
tool, not a decision waiting on a person, and the four calls I would have made are written into
BLOCKERS.md with what each was for. Nothing this hour needed them: no stage was stopped. No cron was
recreated this run, so no id changed.

## The one row that did not move

.txt failing reads 16 -> 16 above, and the fix stage has spent 6 attempts in 3 h. The committed row says
16 while the live data says 15, so a document came back since the row was written and the row stays as
committed - a past row is never edited. Two rows at the same .txt number with 6 attempts behind them is
the thing to watch tomorrow; today the fix stage is working, not idle, and .docx open and Google clean
both moved.

## Blockers

Two are open, both already recorded in BLOCKERS.md.

One, the missing cron tool above, recorded at 21:06 today.

Two, the commit gate: the ratchet compares a legacy results store built on a retired check catalogue
against the live instrument, so every engine commit is refused. The two ways out are written in the 05 Dec
entry - read the live per-document Google store instead of the legacy one, or one full score pass that
rewrites the legacy store under the live instrument. Neither is mine to take unilaterally and neither
stops the pipeline.

No slot was released and no phase was reopened: the tree is clean, the last commits are a matched claim
and release pair, and fix is moving, which is what a working slot looks like.

## What would overturn this

A stage reading stopped, a fix stage whose age passes 3 h with no new attempt, or a third day of the .txt
number not moving with the attempt count still climbing. The entry is committed as 3f5f4368.
