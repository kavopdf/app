# 09 Dec, 06:08 IST - all five stages are moving; the fixer's engine change has reset the Google store, and nothing is stopped

Nothing was released, reopened or recreated this pass. The fixer is landing changes and the .docx
column moved. One correction of my own is recorded at the end.

## The five stages

| stage | state | progress | age |
|---|---|---|---|
| measure-google | moving | 0 of 244 | 0.4 h |
| matrix | done | 244 of 244 | 0.4 h |
| classify | waiting | - | 1.7 h |
| fix | moving | 6 attempt(s) in 3 h | 0.0 h |
| txt | moving | 233 clean, 11 failing | 0.4 h |

measure-google reads 0 of 244 because the engine moved twice in this hour: the fixer landed
85f05ff87 and then kept an attempt at 700f184da. Every Google and LibreOffice result in the store is
now stamped on an older engine, so nothing counts as measured on the tree engine until gverify
re-measures. That is a reset, not a stop - the stage reads moving, and the matrix is done on the tree
engine.

## The trend

| | today | against 08 Dec |
|---|---|---|
| docx open | 96 | 100 -> 96, -4 |
| txt failing | 11 | 11 -> 11, no change |
| google measured | 54 | 54 -> 54, no change |
| google clean | 0 | 0 -> 0, no change |

The .docx column is the one that moved, and the fixer caused it: the form-value attempt was kept and
2 documents improved. I amended today's row to the live tables after the engine change, because the
row I first appended was read on the ranking that predates it.

## The round

round.py --phase reads fix. status.py reads WORKING on a fresh beacon: the run is an hour in, its
step is corpus-slice, and it is now recording attempts rather than only converting. The slot is held
by a live run, so there was nothing to release.

## What I decided about the Google column

google clean has read 0 on the 08 and 09 Dec rows and the one before them, while the measurement
itself keeps moving. Most of the corpus is refused on page count rather than scored, and that refusal
is one construct, already probed as live rather than stale. The class is not the problem: classpick
will not name any class while the pending list is open, and the pending list is falling but not yet
empty, so the fixer cannot reach the refusal class at all.

So the order stands for one more pass - the list is shrinking, and the run before this one recorded
attempts. What would overturn it: the pending list no smaller at the next watchdog pass, or the list
empty and classpick still not naming the refusal class. Either of those makes pending.py's order the
thing to change, not the class.

## One correction, recorded in BLOCKERS.md

I ran round.py --claim-fixer to read whether the slot was held, and it is a write: it took the fixer
claim, reset the run ledger and rewrote the handoff. The live run's next commit carried my stamp, so
the false claim is in history. I restored the state files in my tree but did not push the restore,
because the live run had already absorbed the stamp and rewriting it under a live run risks its own
release refusing. No work was lost and the slot is still the live run's. status.py is the read this
pass should have used, and the next pass uses it.

## No cron tool

This watchdog has no cron tool, so STEP 3 and the zombie and stale-next-fire branches did not run and
are not claimed to have run. A paused or zombie cron cannot be moved by automation from here. The
calls I would have made are in BLOCKERS.md, in order, with the fixer's two ids read from the brief's
table.
