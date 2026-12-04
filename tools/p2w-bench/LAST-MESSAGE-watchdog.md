# Watchdog - run report

**Nothing is stopped. The pipeline is moving.**

| stage | state | progress | age |
|---|---|---|---|
| measure-google | moving | 226 of 244 | 0.1 h |
| matrix | done | 244 of 244 | 0.3 h |
| classify | waiting | - | 13.6 h |
| fix | moving | 7 attempt(s) in 3 h | 0.6 h |
| txt | moving | 220 clean, 16 failing | 0.5 h |

health.py --stalled exits 0. classify is waiting on measure-google, and waiting is not stopped. matrix
carries 131 of 244 results on the engine in the tree; the rest are re-measured by the stale pass.

## The trend, and the one thing it says

Today's row against yesterday's: docx open 136 to 136, txt failing 16 to 16, google 236 to 236, google
clean 60 to 60. That is a second consecutive flat row, and the fixer's 7 attempts in the last 3 h sit
beside it, so the slot is working while the corpus stands still.

The Google column underneath is alive: measure-google has climbed to 226 of 244 since the engine
commit, and progress.py reads google clean 66 now against the 60 the row was written with. The flat
columns are one day old, not the multi-day dead stall that needs a decision.

round.py --phase prints fix, and it is the first round of three.

## What I acted on

Step four A and B were not run. This watchdog has no cron tool, so a paused or zombie cron cannot be
moved by automation. The calls I would have made for any stage the platform showed as stopped:
cron(action="list"), then cron(action="runs", cron_id=...). No stage is stopped, so neither was needed
this pass.

Step four C does not apply. round.py --phase is fix, not a finished phase, so no done phase is holding
failing documents.

Step four D was not invoked. The fixer slot is claimed by a run that started this hour with its attempts
recorded, and status.py reads SILENT only because it is inside its report step. The claim is younger
than the window round.py gates the slot on, and the ten-past relay is the mechanism that takes a wedged fifty-past
run. Releasing here would have taken the slot from a live run, which is a mistake this repository has
recorded before.

Step five: no stall older than a day that nothing moved. The previous pass left one test - if the
gverify fire had left measure-google at its floor, the cron was dead. It did not: the row now reads 226
of 244 at 0.1 h. Nothing parked, no class exhausted.

## Blockers

One is recorded in BLOCKERS.md: the missing cron tool, stated plainly, not a decision a person has to
make. The other is a watch item, not a blocker - docx open 136 and txt failing 16 unchanged for a second
day while the fixer keeps landing attempts. If the next row is flat again, that is the signal the brief
describes and it gets a decision, not another note.
