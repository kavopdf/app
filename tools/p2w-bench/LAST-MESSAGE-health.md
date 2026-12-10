## The pipeline is moving - nothing is stopped

Five stages, read from health.py, not from a report. measure-google is done, 244 of 244, at 1.2 h. matrix
is done, 244 of 244, at 1.2 h. classify is superseded at 0.3 h. fix is moving, 2 attempt(s) in 3 h, at
0.4 h. txt is moving, 233 clean and 11 failing, at 0.9 h. The blocker list health.py carries is empty.

## Trend

Today's row against the last: docx open 96 -> 154 (+58), txt failing 11 -> 11 (no change), google
measured 123 -> 187 (+64), google clean 10 -> 10 (no change). The row already existed and disagreed with
the live tables, so progress.py --amend rewrote today's row from the tables and named what it used to
say. No past row was touched.

So the Google measurement is still filling and google clean has not moved with it. The docx proxy gave up
58 documents and the renderer the users open did not gain one, which is the trade to keep watching.

## Round

Phase is fix, round 1 of 3. round.py --phase prints the phase and nothing else, so the scored and
open-class counts are not in the report rather than typed from memory.

## What I did, and what I deliberately did not

The phase is fix, not done, so round.py --reopen has nothing to refuse and was not run. The fixer slot
is held by a run that is still beaconing and is inside round.py's stale window, so it is not a dead run
and round.py --release-fixer was not run: releasing a run that is still beating is the move round.py's
own ledger says has cost the most work.

The .txt column is flat at 11 on every row of this month. That is past a day, so step five is owed on it
again, and the evidence moved since the last pass decided it. The probe the last pass asked for has now
been run and measured: the pen rule was built, it fixed Tamil, and it cost the Malayalam script document
one word, so it was reverted. Three further levers are refuted in the same finding. The way in is now
named precisely - the gap is measured from the glyph's ink box rather than its advance, so the fix
belongs in the glyph collector and the floor test must be left alone. That is a named construct with a
named guard, not a wall, so the class is not parked and classpick.py --exhaust was not run.

## No cron tool, so no cron was touched

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. That is a
missing tool, not a decision for a person. The calls it would have made are recorded in BLOCKERS.md with
the ids read from HEALTH-BRIEF's table.

One instrument was lying and is fixed: health.py reported the documents table stale, docs-rank.py --check
agreed, and the table has been regenerated from the store and now reads up to date.
