# The pipeline is moving - nothing is stopped

Five stages, read from health.py and not from a report. measure-google is done, 244 of 244, at 2.4 h.
matrix is done, 244 of 244, at 2.7 h. classify is superseded, at 2.3 h. fix is moving, 3 attempt(s) in
3 h, at 0.8 h. txt is moving, 233 clean and 11 failing, at 1.8 h. health.py --stalled prints "nothing is
stopped".

## Trend

Today's row against the last: docx open 96 -> 154 (+58), txt failing 11 -> 11 (no change), google
123 -> 192 (+69), google clean 10 -> 10 (no change). Today's row already existed, so progress.py appended
nothing and no past row was touched.

So the Google measurement is filling - 192 documents measured now, 58 more open on the docx proxy - and
google clean has not moved with it. That is the same trade as the previous row, and it is the one to keep
watching.

## Round

Phase is fix. The scored count and the open-class count that round.py --phase prints are not in
the health output, so they are not in this report rather than typed from memory.

## The fixer is alive, and landing nothing

status.py reads the fixer as WORKING on a beacon and a claim minutes old, so this is not a wedged run and
round.py --release-fixer was not run: releasing a run inside the stale window is the move this ledger
records as its most expensive. The slot is live, claimed minutes before this pass, and status.py shows one
attempt and nothing kept on the current run, with all three attempts in the last 3 h reverted or refuted.

The reason is recorded, not guessed: regress.py --check refuses an engine change on documents whose
word/document.xml are byte-identical to HEAD, so a change that moves no flagged bytes cannot land and
every attempt is reverted. regress.py is on the do-not-edit list, so this run cannot separate the ratchet
from measurement noise. That is why a stage can read "moving, 3 attempt(s) in 3 h" and have kept nothing:
the attempts are real and the gate is refusing all of them.

## The .txt column, flat at 11

Unchanged from the previous row. The last .txt attempt on record is TXT\_INDIC\_CLUSTER\_SPLIT, still open,
two attempts, with an empty history array - so the ledger cannot say what those attempts tried or moved,
and that empty record is why this stall has had no explanation.

I decided it on the evidence rather than parking it: the .txt class has fallen on every rung over three weeks
and every attempt that ran was kept with documents moved, so it is winnable with what the engine emits and
the flat line is queue depth behind the open Google classes, not a dead class. The
residual failures are one mechanism - t01\_word\_accuracy and t07\_symbol\_counts on the Bengali, Kannada,
Malayalam, Tamil and Telugu documents - which the previous pass today already located to one line of the
engine, and I am not re-deciding it. What would overturn this: the next two attempts on that class moving
0 documents, and then it is parked with the measurement as the proof.

One instrument defect sits inside that 11: t09\_page\_furniture accounts for two of the failing documents
and TXT-FALSIFIABILITY.md records it as BLIND - three mutations, none of which flipped it. A document
counted against a check that cannot fail is not a document defect. verify\_txt.py is on the do-not-edit
list, so it is recorded, not repaired.

## No cron tool, so no cron was touched

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. That is a
missing tool, not a decision for a person. STEP 3 and both the pause/resume and the delete/recreate routes
could not run; the exact calls and the ids read from HEALTH-BRIEF's table are in BLOCKERS.md. Nothing was
paused, and nothing is left paused by this run. No stage needed one anyway: no stage is stopped and the
slot is held by a live run.
