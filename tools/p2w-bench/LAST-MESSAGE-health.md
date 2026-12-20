# P2W Watchdog - Run Report

**20 Dec 2026 · 18:06 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 9 of 244 | 1.7 h |
| matrix | done | 244 of 244 (234 on the engine in the tree) | 1.7 h |
| classify | waiting |  | 3.3 h |
| fix | moving | 5 attempt(s) in 3 h | 1.4 h |
| txt | moving | 233 clean, 11 failing | 3.2 h |

## Trend

| | 2026-12-19 | 2026-12-20 | |
|:--|--:|--:|:--|
| Google clean | 13 | **21** | +8 |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.


## The slot was held by a run that stopped beaconing, and it was released

When this pass opened, health.py read fix `stopped` with 5 attempt(s) in 3 h and an age of 1.4 h, and
health.py --stalled printed STOPPED: fix. The claim on the slot belonged to a run that had gone silent:
the fixer's beacon branch had not moved past the claim, and no attempt and no commit of its own had
landed since it took the slot. round.py --phase reads `fix`, so STEP 4 C did not apply, and STEP 4 A and
B need the cron tool, which this pass does not have.

So STEP 4 D was run on that evidence:

    round.py --release-fixer --force --reason "claimed and never beaconed"

It printed "fixer released (forced)". On the same data health.py then read fix `moving` with 5
attempt(s) in 3 h at an age of 1.4 h, status.py read IDLE with the slot free, and health.py --stalled
exits clean. The release is committed as 0cf5ed33d.

## No cron tool: a missing tool, not a decision

This watchdog has no cron operation in its tool list, so a paused or zombie cron cannot be moved by
automation from this run. Nothing was paused, resumed, deleted or recreated; no cron id changed; the
table in HEALTH-BRIEF.md is untouched; no cron was left paused. The calls it would have made, in the
brief's order: cron(action="list"); then cron(action="runs", cron_id=<id>) for both fixer crons, ids read
from HEALTH-BRIEF's table and never from memory, because the id changed twice; then cron(action="pause")
followed by cron(action="resume") once per stalled stage for a stale next_fire_at; and cron(action="delete")
then cron(action="create", name=<same>, schedule=<same>, prompt=<same>) only for a zombie run whose newest
run is running with ended_at null and the slot free.

Consequence: whether the two fixer crons - the fixer and its relay, which share the slot - are enabled and firing is unverified by this pass.
Repository evidence is that the pair is not covering the slot - a fixer claimed it, beat a few times, and
then stopped, and no fixer commit landed after that claim while the classifier did commit later in the
same window. That is a cron-level question, and this pass cannot read or act on cron state.

## STEP 5: the flat rows, decided on this pass's evidence

progress.py appended nothing - today's row was already written and matches the live tables - and prints
against the previous row: docx open 161 -> 161 no change, txt failing 11 -> 11 no change, google 244 ->
244 no change, google clean 13 -> 21, up 8. So the two outcome counters the brief names are flat, with
5 attempt(s) in 3 h beside them.

Decision: no park, no reopen. txt failing 11 has been flat for many rows, but the txt instrument is
current - health.py reads it measured at 244 documents, 3.2 h old, inputs 4.2 h old - the fixer is still
taking attempts, and the newly clean Google documents landed in GOOGLE only, not in txt. What would
overturn it: pending.py printing no closeable row while txt failing stays 11; an arm that is kept and
moves docx open without moving txt failing; or the txt failing set changing identity without the count
moving, which would make this a ranking defect rather than a queue.
