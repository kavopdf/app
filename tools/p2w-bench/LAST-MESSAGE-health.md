# P2W Watchdog - Run Report

**23 Dec 2026 · 18:08 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 1 of 244 | 0.8 h |
| matrix | done | 244 of 244 (235 on the engine in the tree) | 0.6 h |
| classify | waiting |  | 1.3 h |
| fix | moving | 3 attempt(s) in 3 h | 0.8 h |
| txt | moving | 235 clean, 9 failing | 0.8 h |

## Trend

| | 2026-12-22 | 2026-12-23 | |
|:--|--:|--:|:--|
| Google clean | 26 | **28** | +2 |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 9 | **9** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.


## The clean count, and what it is measured on

truthnow.py reads the store against the engine in the tree and prints **1 of 244 clean on engine
f4e0d0b33f6d2398**, and prints STALE beside it: rows pass every check but were measured on another
engine. That is the only clean count quoted here, and it carries the STALE line.

## Round

Round **1 of 3**, phase **fix**. Nothing is due for release: the fixer runs until no class is OPEN.

## Wasted slots

The last three closed fixer runs all recorded produced_nothing. Attempts 0, then 3, then 0; documents
improved 0 in every one. The two most recent are consecutive, which is the stall condition.

## Crons

This watchdog has **no cron tool**, so it cannot list, pause, resume, delete or recreate a cron. It
could not check last_run_status or next_fire_at for either fixer, and it could not have moved a paused
or zombie cron. The call it would have made is `cron(action="list")`, then
`cron(action="delete", cron_id="<id>")` and `cron(action="create", name=<same>, schedule=<same>,
prompt=<same>)` for a zombie. None of that ran, and nothing here should be read as saying the crons are
healthy.

## What this pass did, and did not do

* `round.py --reopen` was run and refused: the phase is fix, not done.
* The fixer slot was **not** force-released. ROUND.json shows a claim 0.1 h old, and force-releasing a
  claim that young is the double-run defect BLOCKERS.md already records from 15:34.
* docs-rank.py was run because health.py reported the documents table STALE. It now reads up to date.
