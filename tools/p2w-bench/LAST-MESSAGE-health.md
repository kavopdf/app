# Pipeline health — 2026-12-20

## Is it moving?
Partly: two stages done, two moving, one stopped.

- measure-google: done, 244 of 244, age 0.5 h
- matrix: done, 244 of 244, age 0.5 h (233 of the 244 LibreOffice results carry the engine in the tree)
- classify: stopped, age 7.3 h
- fix: moving, age 0.3 h
- txt: moving, 233 clean, 11 failing, age 0.5 h

## The trend
Today's row against the previous one: docx open 161, txt failing 11, google 244 with 13 clean — no
change on any of them. The fixer is inside its slot and attempting; nothing it attempts is closing a
document. That flat row, with the fixer's attempt count beside it, is written into BLOCKERS.md.

## The round
round.py --phase prints fix. The slot is claimed and the run holding it is still inside round.py's own
stale window, so fix reads moving, not hung. I did not force-release the slot: no dead run holds it.
The reopen check does not apply — the phase is not done, so there is nothing to reopen.

## What I acted on
- classify: the class table is older than the newest Google result, so a classify run is due and none has
  landed for 7.3 h. This watchdog has no cron tool. It could not list the classifier cron, read its runs,
  or pause and resume it, so no cron was recreated and no id changed. The exact calls that are missing are
  written into BLOCKERS.md.
- The two fixer crons were left alone: one slot across two crons is the mechanism that survives a zombie.
- Nothing under engine/ was touched, no verification script was edited, no past PROGRESS.md row was changed.
