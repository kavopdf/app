# Pipeline watchdog - 13 Dec, 09:05 IST

**Nothing is stopped.** All five stages are done or moving, each with the age health.py gives it:

- measure-google: done, 244 of 244, 2.8 h
- matrix: done, 244 of 244, 2.5 h
- classify: superseded, 2.2 h
- fix: moving, 8 attempt(s) in 3 h, 1.4 h
- txt: moving, 233 clean and 11 failing of 244, 1.8 h

health.py --stalled exits clean, so the two dead-slot steps had nothing to act on. round.py --phase says
fix. The fixer slot is live: ROUND.json's fixer_started is minutes before this pass and status.py
reads WORKING on a fresh beacon, so no release was due and none was made. No engine file, no verify
script and no past row of the trend was touched.

## The trend

2026-12-12 to 2026-12-13, with the fixer's attempt count beside it:

- docx open 157 to 158, one worse
- txt failing 11 to 11, no change
- google measured 224 to 228
- google clean 13 to 13, no change

txt failing has read 11 on every row since the eighth of December and google clean has read 13 on
every row since the tenth, with the fix stage at 8 attempt(s) in 3 h. progress.py --amend was run on
today's own row because the row it found disagreed with the live tables - stored docx 157 against live
158, stored google 224 against live 228. No past row was edited.

## What moved that the row cannot see

gverify.py --report, on the engine in the tree: 244 verified, 13 pass every check offered, and the
rest fail at least one, with both renderers at 244 of 244. Its page-count refusal count is the gate
OWNERSHIP's order reads, and today's engine commit reports clearing Google
page-count refusals with LibreOffice unchanged. The two columns the trend leads with cannot show that:
they count documents passing every check, so a refusal cleared appears there only when the document's
next failure is cleared too.

The one column that moved, moved worse: docx open 157 to 158. That is share@5px above 1.0, not a
refusal, and the same commit is the only engine change between the two rows. Not proven to be its
cause; recorded in BLOCKERS.md so the next baseline run checks it instead of re-deriving it.

## The flat row is decided here, not left

The stall passes the twenty-four hour bar, so it is not left open for anyone. Not parked: classpick.py
--exhaust is unavailable while pending.py's list is non-empty, and nothing measured says the class is
unwinnable. Not the approach: the fixer is on page-count, the only row OWNERSHIP's order allows while
either renderer refuses anything, and it landed one arm today. The instrument is coarse rather than
wrong, and BLOCKERS.md records what would overturn that - further rows where google clean stays 13
while the refusal count falls.

## Missing tool: this watchdog has no cron

There is no cron operation in this watchdog's tool list, so the platform step and both cron repairs
could not run. A paused or zombie cron cannot be moved by automation from here. The exact calls are
written out in BLOCKERS.md, including that a recreated cron gets a new id and HEALTH-BRIEF's table
must be updated with it. Both fixer crons, the hourly one and its relay, are in place; neither
was deleted or recreated by this pass. That is a missing tool, not a decision waiting on a person.
