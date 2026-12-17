# P2W Watchdog - Run Report

**17 Dec 2026 · 21:08 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 1 of 244 | 2.0 h |
| matrix | done | 244 of 244 (41 on the engine in the tree) | 1.9 h |
| classify | waiting |  | 1.6 h |
| fix | moving | 2 attempt(s) in 3 h | 0.3 h |
| txt | moving | 233 clean, 11 failing | 1.6 h |

## Trend

| | 2026-12-16 | 2026-12-17 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 237 | **238** | +1 |
| .docx open | 157 | **157** | no change |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **measure-google** cannot be read on this pod - the corpus is not built here, so its store cannot be compared to the engine in the tree. Build it with corpus-convert.py --ensure, or read it on a pod that has one.


## What moved, and what did not

.docx open sits at 157 and .txt failing at 11, both unchanged from the previous row, and the fixer's
count beside that row is 2 attempt(s) in 3 h. Google measured went 237 to 238; Google clean stayed
13. So the score row is flat for a week while the pipeline underneath it is running.

## The flat row, decided on the evidence

The 00:02 entry set the parking test: the next completed pass that clears no Google refusal, with its
arms refuted for reach rather than for tuning, is the proof, and the class is parked then. That test
was not met in this window. Commit bdb3ed145 at 13:36Z kept the page-ink-room arm, and the Google
refusal count fell by one. A pass that clears a refusal is the opposite of a class proved unwinnable,
and the class table still stands open beside 157 open .docx, so nothing was parked and
classpick.py --exhaust was not run.

What the flat row does show is an instrument gap, recorded and not fixed here. .docx open counts the
LibreOffice proxy over the corpus, while the movement today was in Google's refusal count, which the
trend row does not carry. The row can read flat on a day the score moved. progress.py is the tool
that would have to change, and the watchdog may not edit it, so it is named in BLOCKERS.md for
whoever owns it.

What would overturn this: a completed pass that clears no Google refusal and whose arms are refuted
for reach, or .docx open moving off 157 with no refusal clearing.

## Slot

status.py reads WORKING, the beacon and the claim both a few minutes old, one attempt in this run.
round.py reads phase fix on round 1 of 3. --release-fixer --force was not run: a live beacon is
evidence of a live process, which is the rule the 18:50 correction in BLOCKERS.md left. --reopen was
not run either: the phase is fix, not a finished phase with documents still failing.

## No cron tool

This watchdog has no cron operation, so a paused or zombie cron cannot be moved by automation. No
cron was created, deleted, paused or recreated, no id changed, and the table in HEALTH-BRIEF.md is
untouched. The calls it would have made, in the brief's order: cron(action="list"); then
cron(action="runs", cron_id=<id>) for both fixer crons, ids read from HEALTH-BRIEF's table and never
from memory; then cron(action="pause", cron_id=<id>) followed by cron(action="resume", cron_id=<id>)
once per stalled stage for a stale next_fire_at; and cron(action="delete", cron_id=<id>) followed by
cron(action="create", name=<same>, schedule=<same>, prompt=<same>) only for a zombie run. Whether the
fixer cron and the relay cron are firing is unverified by this pass: the claim and the beacon are
repository evidence, not platform evidence.

## Committed

The amended 17 Dec trend row, the BLOCKERS.md entry above, and this report.
