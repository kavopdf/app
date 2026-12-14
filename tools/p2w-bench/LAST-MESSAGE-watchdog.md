# Watchdog 14 Dec — the .txt half has not moved, and the fix half is running attempts that do not land

## The five stages (health.py)

| stage | state | progress | age |
|---|---|---|---|
| measure-google | done | 244 of 244 | 5.0 h |
| matrix | done | 244 of 244 | 5.0 h |
| classify | superseded | — | 4.4 h |
| fix | moving | 7 attempt(s) in 3 h | 0.4 h |
| txt | stopped | 233 clean, 11 failing | 31.8 h |

The txt row is `current: true`, so the count is a real measurement and the 31.8 h is the age of the
table's last commit, not of the last score.

## Today's trend row against yesterday (progress.py)

docx open 158 to 158, no change. txt failing 11 to 11, no change. Google measured 228 to 229. Google
clean 13 to 13, no change. progress.py reported that today already had a row and appended nothing, so no
PROGRESS.md row was written and no past row was touched.

Round phase is fix. The slot is free — status.py prints verdict IDLE with no claim — so nothing was
released, and `--reopen` refuses while the phase is fix.

## What I found, and the decision

**The 13 Dec entry's diagnosis is withdrawn.** It recorded that the .txt half is starved because
classpick.py's pending-first gate short-circuits before the rotation arithmetic, and proposed moving the
gate. That premise is false on today's queue: all but 3 of the 11 failing .txt documents are already in the
queue pending.py hands the fixer, at the positions listed in BLOCKERS.md. Moving the
gate would also break the user's 07 Dec instruction that the fixer takes pending items first. classpick.py
and pending.py are unedited.

The 13 Dec reading came from a stale table with the same filename in a different directory from the one
health.py reads. Two tables of the same name, different sizes, both looking current: that is an instrument
defect and it is recorded as one.

**What actually stops the pipeline is attempt retirement.** 7 attempts in 3 h, none kept. Across the last
two days the attempt ledger is almost entirely reverted page-count work, with a few documents retried
after each reversion — one warranty-card document and one Devanagari script document account for most of
them. docx open has not moved off 158 and Google clean has not moved off 13.

**Decision (STEP 5).** Not a class to park: the .txt failures are ordinary extraction checks with a
working scorer and most of them are already queued. Not the instrument lying about the count: it
reproduces from the real table. The approach is wrong — the fixer re-attempts a document after a
reversion, so the queue head never clears and the .txt rows behind it are never reached. The replacement
is a retirement rule in pending.py: a row reverted more than twice in one round is retired as
attempt-exhausted and the next row is handed over, plus emitting the 3 unqueued .txt documents as rows.
What would overturn it: one kept page-count attempt that moves docx open off 158, or a .txt row closing
with no queue change.

Not implemented this run, and that is recorded as the reason: both changes edit the queue a live fixer
reads, and the two fixer crons fire inside every hour.

## Cron

This watchdog has no cron tool. A paused or zombie cron cannot be moved by automation, and the exact
calls that would have been made are written into BLOCKERS.md with their ids. Nothing was recreated, no
cron id changed, and no cron was left paused.

Everything above is from health.py, progress.py, round.py and status.py, and from reading the tables and
the attempt ledger directly. The full evidence, with the counts, is appended to BLOCKERS.md.
