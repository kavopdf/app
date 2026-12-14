# P2W Watchdog - Run Report

**15 Dec 2026 · 03:10 IST**

> Nothing is stopped. The pipeline is moving and the number it exists to move is not.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 2.8 h |
| matrix | done | 244 of 244 | 2.8 h |
| classify | superseded |  | 2.4 h |
| fix | moving | 7 attempt(s) in 3 h | 0.2 h |
| txt | moving | 233 clean, 11 failing | 1.8 h |

## Trend

| | 2026-12-13 | 2026-12-14 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 228 | **229** | +1 |
| .docx open | 158 | **158** | no change |
| .txt failing | 11 | **11** | no change |

## What I did

Nothing needed moving. The fixer slot is free, no claim is held, and `round.py --reopen` refused because the phase is fix, not done. The .txt stage is no longer the phantom the last four passes argued about: a re-score of all 244 landed on the engine in this tree and changed no verdict, so its age is now time since it was measured, which is what the corrected instrument was built to say.

## The decision this pass owed

The stall is past a day and both published columns are flat - .docx open 158 and .txt failing 11 unchanged from the previous row, with the fixer's 7 attempt(s) in 3 h beside them. Google clean has read 13 in every row of the table since 10 Dec.

I am not parking the class. It is winnable and there is a measurement that says so: an arm built this morning took a document from three pages to two and cleared a Google refusal. It was reverted, because it moved one page on another document, and the keep rule treats a page change in either direction as a regression with no override.

So the approach is what is wrong, and it is the keep rule. The fixer's own brief tells it that a trade between two documents is its decision to take on evidence; the gate it must pass refuses every such trade. Those two rules cannot both be obeyed, and a class whose whole subject is page count cannot be fixed by a rule that forbids any page count from changing anywhere else in a corpus of 244 documents sharing one engine. That is why the fixer spends 7 attempt(s) in 3 h and keeps none.

What replaces it: keep an arm when net passing check-instances rise and no document falls below a floor the arm declares before it is built, with the trade written into that arm's finding. A page move beyond the declared budget is still refused. That is the trade the brief already authorises, given a bound. It is not a change this watchdog may make - it lands in the gate, the regression check or the brief - so it is specified in BLOCKERS.md for the next fixer run.

What would overturn it: one kept attempt that moves Google clean or .docx open, which would prove the rule is not the binding constraint.

## The missing tool

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation from this slot. The exact calls I would have made are recorded in BLOCKERS.md with the ids read from the health brief's table. No cron was recreated and no id changed. No engine file was touched, and no past row of the progress table was edited.
