# Watchdog - run report

Nothing is stopped. The fixer slot is WORKING on a claim made at 20:57 IST, txt is moving, and the one row that reads badly is this pod rather than the pipeline. One false alarm was coming out of a tool and it is fixed.

## The five stages

| stage | state | progress | age |
|---|---|---|---|
| measure-google | unreadable | 8 of 244 | 9.5 h |
| matrix | done | 244 of 244 | 9.5 h |
| classify | waiting | - | 4.6 h |
| fix | moving | 4 attempts in 3 h | 1.0 h |
| txt | moving | 233 clean, 11 failing | 5.6 h |

measure-google reads unreadable, not stopped: most of the verdicts carry a document hash whose .docx is not built on this pod, so they cannot be compared to the engine in the tree. The 18:12 pass made that row say so instead of claiming a stop, and it still does.

## Today against the last row

progress.py appended nothing, because today's row already existed. Against 15 Dec: docx open 157 to 157, txt failing 11 to 11, google 235 to 235, google clean 13 to 13. Every number flat, and the fixer's count beside that row is 4 attempts in 3 h. google clean has read 13 on every row since 10 Dec while google scored rose to 235 - the measurement filled in and the clean count did not follow it.

Round: round 1 of 3, phase fix, and the class table is still open.

## What I did

The slot is claimed and alive, so nothing was released and nothing was re-claimed. round.py --reopen refused, correctly: the phase is fix, not done, so there is nothing to reopen.

I fixed one tool. status.py was printing the run that ended at 20:18 as though it were the live run: verdict WORKING and beacon fresh, then reported the dead run's clock as this run's - a start at 19:11, well over an hour elapsed, 1 attempt, 0.5 attempts an hour, and the warning that this is a run not making attempts. That run had already ended and freed the slot. status.py takes the claim from ROUND.json but the clock and the attempt count from RUN.json, which is only rewritten once a run starts attempting, so for the first minutes of every slot it still holds the dead run. It now prints the clock and the rate only when the record is not older than the claim, and otherwise says no record yet and names the run that ended. A watchdog acting on the old reading would have force-released a healthy five-minute-old claim.

## The decision on the flat row

The score has not moved for eight rows, so this is a stall older than a day and it is decided here, not deferred.

It is not the instrument: Google reads 9 refused of 244 and LibreOffice 0 refused of 244, and the matrix verifies 244 of 244.

It is not the approach: at 14:35 an arm was built, converted over the whole corpus and measured on Google against a HEAD control in the same Drive session - Google 9 down to 7, LibreOffice unchanged - and the gate refused it because it moved a whole tranche of documents' pixel debt with 7 of them worse. It was reverted, not argued about. An approach that refuses a real Google win on pixel debt is converging behind a real bar.

So the class is not parked, classpick.py --exhaust was not run, and no approach was declared wrong. What would overturn this: an arm that clears a Google refusal and is still refused on the same two pixel rises with no reduction in either, or a pass in which no arm clears a Google refusal at all. Then the class is parked with that proof.

The next pass has a free test and should take it: strip every anchor from eq-matrix-05 and read its page count. If it is still 2, the drawing population is not what Google is charging for, and the last no-pixel-cost arm on that row is closed.

## The one thing this watchdog cannot do

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. Nothing was recreated, no cron id changed, the table in HEALTH-BRIEF.md is untouched, and no cron was left paused. The calls it would have made, against the ids read from that table, are cron list, then cron runs for the fixer and for the relay - both of the pair, both read - and only then a delete and a same-name create for a zombie whose newest run is still running with no end time, started over an hour ago, with the slot free; or a pause and resume for a stale next fire time. It would not have deleted either fixer: the slot is alive, both crons are one owner through round.py --claim-fixer, and deleting one of the pair is what puts the silent-dead failure back.

The attempt rate is the number to watch, not the verdict word: the run that ended at 20:18 worked a little over an hour for 1 attempt and kept none. A slot that reads WORKING while producing an attempt an hour is exactly the shape status.py exists to name, and it is recorded in BLOCKERS.md so the next pass reads the ratio.
