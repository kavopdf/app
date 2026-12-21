# P2W Watchdog - Run Report

**21 Dec 2026 · 18:07 IST**

> **measure-google cannot be read on this pod** - the corpus is not built here, so the store cannot be compared to the engine in the tree. That is not a stop.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | unreadable | 3 of 244 | 0.4 h |
| matrix | done | 244 of 244 (5 on the engine in the tree) | 0.4 h |
| classify | waiting |  | 1.2 h |
| fix | moving | 4 attempt(s) in 3 h | 0.4 h |
| txt | moving | 233 clean, 11 failing | 0.4 h |

## Trend

| | 2026-12-20 | 2026-12-21 | |
|:--|--:|--:|:--|
| Google clean | 21 | **21** | no change |
| Google measured | 244 | **244** | no change |
| .docx open | 161 | **161** | no change |
| .txt failing | 11 | **11** | no change |

## What this pass did

Nothing is stopped: health.py --stalled exits zero and prints "nothing is stopped". No stage was stopped, so no stage needed acting on.

The measure-google row reading unreadable is the pod fact the banner names, not a stopped stage. gverify.py --report says the same thing to the document - not built here over the whole corpus - and counts the rows current on the engine stamp.

The trend row did not move and progress.py appended nothing, because today's row already existed. Every figure in it is identical to the day before, with the fixer at 4 attempt(s) in 3 h. The one figure that moved this week is Google clean, and it moved on the previous row, not this one.

round.py --phase reads phase fix, with open classes still open. round.py --reopen was called and refused, correctly: the phase is fix, not done, so there is nothing to reopen.

No slot action was taken. The fixer claim is beating inside round.py's stale window, so releasing it with force would have broken the rule that a slot still beating is never released, and the claim's own doing line is live engine work on row 1. Nothing was force-released, and nothing was reopened.

## The cron I cannot reach

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. The calls this pass would have made - a list, runs on the fixer id read from HEALTH-BRIEF's table and never from memory, pause then resume for a stale next fire, delete and create for a zombie - were not made. This report claims nothing about cron state. No cron was recreated and no id changed.

## The flat row, and the decision on it

The .txt row has read the same failing count on every row since the middle of the month while the fixer made 4 attempt(s) in 3 h. It is not parked. classpick.py refuses a new class until the pending list is empty, and the pending list is not empty, so the .txt leg has been starved by queue order rather than proven unwinnable - five of the eleven are Indic-script documents and two are the same account form, one coherent class with no attempts behind it. Parking needs the numbers that say why, and this pass has a shape, not a measurement. The composition, the mechanism and what would overturn it are written into BLOCKERS.md.
