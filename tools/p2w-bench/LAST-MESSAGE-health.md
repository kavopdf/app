# The pipeline is moving - nothing is stopped

Five stages, read from health.py and not from a report. measure-google is moving, 12 of 244, at 0.2 h.
matrix is done, 244 of 244, at 4.1 h. classify is waiting, at 1.0 h. fix is moving, 6 attempt(s) in 3 h,
at 0.2 h. txt is moving, 233 clean and 11 failing, at 3.7 h.

## Trend

Today's row against the last: docx open 96 -> 154 (+58), txt failing 11 -> 11 (no change), google
123 -> 192 (+69), google clean 10 -> 10 (no change). The row already existed and disagreed with the live
tables, so progress.py --amend rewrote today's row from the tables and named what it used to say. No past
row was touched.

So the Google measurement is filling and google clean has not moved with it. The docx proxy gave up 58
documents and the renderer the users open gained none. That is the trade to keep watching, and it is the
second row in a row where it has held.

## Round

Phase is fix, round 1 of 3. The scored and open-class counts that round.py --phase prints are not in
the health output, so they are not in this report rather than typed from memory.

## The .txt column, and why it is still flat

11 failing against 233 clean, unchanged from the previous row, while the fixer recorded 6 attempt(s) in
3 h and the .txt table was restamped on the tree engine several times during the day with no verdict
changed. This is not neglect: refusals come first, and while a refusal stands the only row a run may take
is page-count, so the .txt class is correctly not the fixer's target at this stage. The construct that
would move it was named on evidence earlier today and is in BLOCKERS.md beside the attempt count.

## What I did not do, and why

The phase is fix, not done, so round.py --reopen had nothing to refuse and was not run. The fixer slot
was claimed after the previous run released it and before this run started, so it sits inside round.py's
stale window and is not a dead run: round.py --release-fixer was not run, because releasing a run that is
still inside that window is the move this ledger records as its most expensive.

## No cron tool, so no cron was touched

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. That is a
missing tool, not a decision for a person. STEP 3 and both the pause/resume and the delete/recreate routes
could not run; the exact calls and the cron ids read from HEALTH-BRIEF's table are in BLOCKERS.md.
Nothing was paused, and nothing is left paused by this run.

## Instrument

health.py reported the documents table stale and docs-rank.py --check agreed, so the table was rebuilt
from the store; --check now prints up to date. It went stale because the Google store moved while
measure-google was moving, not because the instrument is lying.
