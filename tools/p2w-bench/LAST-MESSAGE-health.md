# P2W Watchdog - Run Report

**22 Dec 2026 · 03:11 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 28 of 244 | 0.6 h |
| matrix | done | 244 of 244 (234 on the engine in the tree) | 0.6 h |
| classify | waiting |  | 2.3 h |
| fix | moving | 6 attempt(s) in 3 h | 0.4 h |
| txt | moving | 233 clean, 11 failing | 0.4 h |

## Trend

| | 2026-12-20 | 2026-12-21 | |
|:--|--:|--:|:--|
| Google clean | 21 | **21** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 11 | **11** | no change |

## Round

round.py --phase says **fix**. classify reads `waiting`, not stopped: the class table is behind the
results, which is where it belongs while the fixer is working.

## What this pass did

* Read health.py, health.py --stalled, status.py, progress.py and round.py --phase. Nothing is stopped.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be
  compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod
  that has one. That row is an instrument gap, not a stop.
* progress.py: today's row already existed, so nothing was appended and there is nothing to commit
  from the trend step. Every tracked column is flat against the previous row.
* The documents table was STALE; docs-rank.py rebuilt it and it is committed with this pass. An
  instrument repair, not a measurement.
* **STEP 4 D was not run.** status.py reports the fixer WORKING on a beacon minutes old with a live
  claim, so the slot is held by a run that is alive. Releasing a live run's slot would corrupt the
  attempt in flight, so --release-fixer --force was not used.
* **STEP 4 C was not run.** The phase is `fix`, not `done`, so --reopen does not apply.

## This watchdog has no cron tool

STEP 3 and STEP 4 A and B cannot run here, and that is a missing tool, not a decision waiting on a
person. The calls I would have made, with ids read from HEALTH-BRIEF's table, are cron list, then for
a zombie run cron delete and cron create with the same name, schedule and prompt, and for a stale
next fire time cron pause then cron resume. Nothing on this pass needed one: no stage is stopped and
the slot is live. If a stage does stop, no run of this cron can restart it, and the two fixer crons
sharing one slot are the only recovery left.

## The decision on the flat columns

The four tracked columns have not moved against the previous row, and .txt failing has stood at 11 for
eleven days. The decision recorded in the 2026-12-21 09:10 row stands, and this pass found nothing to
overturn it: those 11 documents carry one to a few failed checks each across Indic script, equation,
pleading and form documents, so they are not one parkable class, and the two documents the fixer keeps
re-attempting are measured against committed marks from an engine the tree does not build.

The pipeline is nonetheless moving: the relay row above this one records Stage A closed today with
Google refusals at zero, and round.py --phase agrees the phase is `fix`. What would overturn the decision is a
corpus re-proved on this pod where regress.py --check agrees with the committed marks and the same
attempt then still moves nothing - that would make the construct wrong rather than the instrument.
