# P2W Watchdog - Run Report

**14 Dec 2026 · 12:10 IST**

> **1 stage(s) stopped: txt**

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 2.0 h |
| matrix | done | 244 of 244 | 2.0 h |
| classify | superseded |  | 1.4 h |
| fix | moving | 5 attempt(s) in 3 h | 0.4 h |
| txt | **stopped** | 233 clean, 11 failing | 28.8 h |

## Trend

| | 2026-12-13 | 2026-12-14 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 228 | **229** | +1 |
| .docx open | 158 | **158** | no change |
| .txt failing | 11 | **11** | no change |

## Round

The phase is fix, round 1 of 3. The .docx half is the product and it is moving; the .txt half is not.

## What is stopped, and what I decided

health.py names one stage: txt, 233 clean, 11 failing, age 28.8 h against a 12 h threshold. The fixer is
moving, not stopped.

**The 09:03 diagnosis is overturned by its own test.** That pass called the .txt stall a gverify feeder
that was not firing, and set one test: a gverify commit newer than the last real pass that carries a
measurement. It fired today. All 244 documents were restamped on the current engine and the verdict came
back 233 clean with no verdict changed. The fingerprint that restamp names is exactly what the live tree
reports for the .txt instrument, so the 11 is a fresh measurement about this engine. The instrument is
not lying about the count.

**The age column is not the last measurement.** health.py dates the txt row from the commit on
RANKING-TXT.csv. A restamp that changes no verdict rewrites no row, so the file keeps its older commit
and the row reads 28.8 h while the corpus was re-scored today. The count is sound; the age is a file's,
not a measurement's. Recorded in BLOCKERS.md, not edited.

**The real stop is the picker, and it is a short-circuit.** classpick.py refuses every call with PENDING
FIRST, and that refusal returns before the rotation arithmetic runs, so the counter that gives the .txt
half every fourth slot never increments and the next half never becomes txt. The rotation file carries no
such counter and still reads docx. The pending queue is .docx rows only and does not contain one of the
11 failing .txt documents, and it never empties. So the .txt half has had no slot at all, while its class
has sat unchanged.

**My decision, on that evidence.** Not unwinnable: the 11 fail ordinary extraction checks with a working
scorer. Not an instrument lying about the count. The approach is wrong - the .txt half is starved, not
stuck, and waiting moves it never. The replacement is to move that gate below the rotation arithmetic so
the fourth-slot turn actually fires, or to emit the 11 failing .txt documents as pending rows so the
fixer's own queue reaches them. I did not edit classpick.py or pending.py: a fixer holds the slot right
now, and a tool change pushed under a live run is the worse risk. What would overturn this: a picker call
that prints a .txt class, or a .txt attempt recorded after the last one on record.

## What I could not do, and what I did not do

**This run has no cron tool.** There is no cron operation in the tool list, and a search for one returned
no cron service. So no cron was inspected, paused, resumed, deleted or recreated, and no id changed. The
exact calls I would have made for the gverify cron, with its id read from the health brief's table, are
written into BLOCKERS.md. This watchdog has no cron tool, so a paused or zombie cron cannot be moved by
automation - that is a missing tool, not a decision waiting on a person.

**No slot was force-released.** The fixer's claim and beacon are both inside its stale window, and
round.py --status shows a live run with attempts against it. A claim inside its window is not a dead run.

**Reopen refused, correctly.** round.py --reopen said the phase is fix, not done, so there is nothing to
reopen.

**Nothing forbidden was touched.** No engine file, no scoring script, no past row of PROGRESS.md. Today's
row was rewritten by progress.py --amend, which is the tool that owns it, because the committed row
carried a stale Google count; it names what the row used to say.
