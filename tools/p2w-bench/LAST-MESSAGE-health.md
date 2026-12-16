# Watchdog - run report

**Is the pipeline moving? Yes. Every stage that can move is moving, nothing is stopped, nothing was acted on, and the score row is flat for a sixth day.**

## The five stages

| stage | state | progress | age |
|---|---|---|---|
| measure-google | done | 244 of 244 | 11.2 h |
| matrix | done | 244 of 244 | 11.5 h |
| classify | superseded | class table older than the results | 10.3 h |
| fix | moving | 5 attempt(s) in 3 h | 0.3 h |
| txt | moving | 233 clean, 11 failing | 11.2 h |

Nothing is stopped, and health.py --json reports no blockers. classify reads superseded, which is not a
stall: the class table is older than the results by design while the fixer works.

## The trend

Today's row already existed when progress.py ran, so it appended nothing and there was nothing to commit
on it. Against the previous row: docx open 157 -> 157, txt failing 11 -> 11, google 235 -> 235, google
clean 13 -> 13.

That is a flat row, and the number that has to sit beside it is the fixer's 5 attempt(s) in 3 h. A hard
row, not an idle one. google clean has read 13 on every row since 10 Dec while google scored rose to
235: the measurement filled in and the clean count did not follow it.

## The round

The phase is fix. round.py --phase prints that word and nothing else, so the round and class
counts are not in this report: no tool behind it prints them.

## What was done, and what was not

The slot is free - status.py reads IDLE - so there was nothing to release and the forced release was not
run. Reopening does not apply either: the phase is fix, not done. No cron was recreated, so no cron id
changed.

**This watchdog has no cron tool.** A paused or zombie cron cannot be moved by automation here: no cron
was listed, no run history was read, nothing was paused and nothing was left paused. The exact calls I
would have made, against the ids in the health brief's table, are written into BLOCKERS.md.

## The decision on the flat row

A sixth day without the clean count moving is not a coordination problem: the slot is free, 5 attempt(s)
landed in the last 3 h, and a measured finding was committed minutes before this pass. It is not the
instrument either - both done stages read 244 of 244 and no blocker is recorded.

So no class was parked this pass. Two untried arms with measured doses are on record, and the next fixer
slot should take one of them rather than a further page-count construct, which this engine has now
refused twice. What would overturn that: both arms built and refused with their numbers, and then the
class is parked with that proof, not argued again.
