## Pipeline is moving - no stage is stopped

health.py, 21:01 IST, corpus 244:

- measure-google: moving, 39 of 244, age 0.1 h
- matrix: done, 244 of 244, age 5.5 h
- classify: waiting, age 5.3 h
- fix: moving, 17 attempts in 3 h, age 0.1 h
- txt: moving, 233 clean, 11 failing, age 5.7 h

Every stage sits inside its own threshold, so there is no zombie to delete and no stale
next\_fire\_at to bounce.

## Trend, today against yesterday

Today's row: docx open 157, txt failing 11, google measured 221, google clean 13.
Against 10 Dec: docx open 155 -> 157 (+2), txt failing 11 -> 11 (no change), google 222 -> 221 (-1),
google clean 13 -> 13 (no change).

Today's row already existed and disagreed with the live tables, so it was amended in place. No past
row was touched.

## Round

Phase is fix. round.py --reopen refused: the phase is fix, not done, so there is nothing to reopen.

## What I could not do

This watchdog has no cron tool. No cron was listed, read, paused, resumed, deleted or recreated, and
nothing is claimed to have been. If a stage had been stopped, the call would have been
cron(action="list") and then, for a zombie, cron(action="delete") followed by cron(action="create")
with the same name, schedule and prompt - and the health table would have had to be updated because the
id changes. A paused or zombie cron cannot be moved by automation from here.

Nothing was force-released either: status.py reads verdict IDLE, no fixer claim, the slot is free, so
there was no dead run holding it. Both fixer crons stay in place; the pair sharing one slot is how a
zombie is survived.

## The one flat line

txt failing is 11, unchanged for a fourth consecutive row, against 17 fixer attempts in the last 3 h.
That is not the fixer idling: the page-count refusals in gverify.py --report are still above zero, so
the ranking keeps the fixer on that row and the .txt class is not the one it reaches. The deferral
decision recorded earlier today stands, the class is not parked, and no baseline was re-recorded.

What would overturn it: a health row reading stopped at its threshold, a status verdict of IDLE with
no claim while attempts stop being recorded, a fixer claim older than an hour with the slot free, or
the page-count refusals reaching zero while .txt failing stays at 11.

Recorded in BLOCKERS.md with the same evidence.
