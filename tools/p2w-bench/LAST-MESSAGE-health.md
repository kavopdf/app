## The clean count

TRUTH: clean 0 of 244, engine ded5e02b6021dfbd, measured 9 min ago.
STALE: 28 rows pass every check offered but were measured on another engine, so this number is not the current count and must not be quoted alone.

## The five stages

| stage | state | progress |
|---|---|---|
| measure-google | unreadable | 28 of 244; most verdicts carry a docx hash that is not on this pod |
| matrix | done | 244 of 244 |
| classify | waiting | - |
| fix | moving | 5 attempt(s) in 3 h |
| txt | moving | 240 clean, 4 failing |

Phase fix, round 1 of 3.

## The trend, today against 22 Dec

docx open 161 -> 161. txt failing 9 -> 4. google 244 -> 244. google clean 26 -> 28.

Two of the four columns moved today, both in the right direction, and the txt leg is at 4 failing against 9. The .docx open line is flat for the fifth row.

## The last slot was recorded dead while it was working, and I corrected the record

RUN-HISTORY carried the 19:59 occupancy as killed, never released the slot, found dead, no beat, with 0 attempts and a duration of 3.4 min. Its own live record, same started_ts, carried attempts 2 and two agents, and the run committed five times before releasing the slot itself at 21:00. It was alive for 60.5 min.

The archive path closes any open record it finds at the next claim or force release, and only protects a claim whose started_ts is within two minutes of the occupant's own first claim, so a release from outside that window seals a live run. I restored attempts, agents, ended_ts, duration and how it ended from the run's own record and left docs_improved at 0, so the slot still reads as having produced nothing: 2 attempt(s), 0 document(s) improved.

The last two closed records do not both carry produced_nothing - the 18:01 force-released run improved documents in 35\_rotation and kept a fix - so the three-empty-slots entry earlier today has cleared on its own. But until the archive path stops sealing live runs, the empty-slot count overstates the stall and must not be used to park a class.

## The flat line, decided

I rebuilt the ranking table first, so the flat .docx open reading is not a stale-table artefact. It is the real value of a share@5px distribution measure, and it has not moved while google clean moved 26 -> 28 and the txt leg moved 9 -> 4. Not parked: .docx open is not a named class, and the corpus is moving on both other measures. What would overturn it: two more rows with .docx open at 161 and google clean flat.

## What I could not do

This watchdog has no cron tool. STEP 3 and STEP 4 A and B did not run and could not run. The call that was not available is cron(action="list") to read last_run_status, last_run_at and next_fire_at for both fixer crons, and for a zombie cron(action="delete") then cron(action="create") with the same name, schedule and prompt. Nothing about either fixer cron's platform health is known from this pass and this entry does not clear them. That is a missing tool, not a decision waiting for a person.

I also ran round.py --release-fixer without --force against a slot that was already free - the 19:59 run had released it a minute before this clone - so nothing live was taken, and it printed "fixer released" rather than refusing. Recorded in BLOCKERS.md.

round.py --reopen was not run: phase is fix, not done. No engine file and no measurement tool was edited. progress.py --amend was run once, because today's row stored a txt count of 9 against a live 4, and it named what it used to say. No past row was touched.
