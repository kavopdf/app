# The pipeline is moving again, but the trend row did not move

The fix stage read stopped when this run started and reads moving now. It was not stopped by work in
progress: the slot had been claimed and the claim's only heartbeat predated the claim itself, so the
run that took it never beat once. Released with round.py --release-fixer --force, and health.py now
reads fix as moving.

## Stages, from health.py

| stage | state | progress | age |
|---|---|---|---|
| measure-google | done | 244 of 244 | 1.0 h |
| matrix | done | 244 of 244 | 1.0 h |
| classify | moving | | 5.3 h |
| fix | moving | 6 attempt(s) in 3 h | 1.0 h |
| txt | moving | 233 clean, 11 failing | 0.7 h |

Corpus: 244 documents.

## The trend, from progress.py

Appended the 2026-12-15 row: docx open 158, txt failing 11 of 244, google 229 with 13 clean.

Against the 2026-12-14 row: docx open 158 to 158, txt failing 11 to 11, google 229 to 229, google
clean 13 to 13. No column moved, and the fixer's 6 attempts in 3 h sit beside that flat row.

## The round, from round.py --phase

Phase fix, round 1 of 3, most of the corpus scored and a long list of open classes still open.

## What this run changed

- Released a dead fixer claim that was holding the slot, with the reason recorded in BLOCKERS.md.
- Rebuilt the stale documents table that health.py kept reporting. docs-rank.py rebuilt it and health.py now reads it as up to date.
- Committed the new progress row.
- A fixer re-claimed the slot while this run was pushing, so the stage is held by a live run, not idle.

## The decision on a stall older than a day

Nothing moved google clean since the 2026-12-11 row, docx open since the 2026-12-13 row, or txt
failing for longer still. That is past the point where it is a coordination problem, so it is
decided here.

The class is not exhausted and was not parked. classpick.py refuses to open a new class until the
pending list prints zero, and that list is large and almost all of it is closeable by a patch. The
fixer's recorded attempts are all the same page-count row, all reverted, all moving nothing. So the
pipeline is held by its own two rules disagreeing: Stage A allows only the page-count row while a
renderer has refusals, and classpick will not open a class until pending is empty. The approach is
what is wrong, not the class.

What replaces it: work the pending list in pending.py order, and settle the scope question that is
the only thing blocking the measured Arm C patch, which is already scored better on both renderers.

What would overturn this: a fixer run that works the pending list for a full slot and closes nothing.
Then the pending list is not closeable either, the page-count row is the only lever left, and the next
run takes the untried arms before parking anything.

## One limit on this run

This watchdog has no cron tool. Two searches for cron list, create, pause, resume and runs returned no
cron operations at all, so STEP 3 never ran and the zombie and stale-fire actions could not. The exact
calls are written into BLOCKERS.md. That is a missing tool, not a decision waiting for a person. It
cost nothing here, because the one failure the paired fixer crons cannot survive is a slot held but
dead, and round.py released that without cron.
