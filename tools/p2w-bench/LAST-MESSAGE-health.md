# P2W Watchdog - Run Report

**19 Dec 2026 · 06:11 IST**

> **1 stage(s) stopped: txt**

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 11.9 h |
| matrix | done | 244 of 244 (233 on the engine in the tree) | 11.7 h |
| classify | superseded |  | 10.4 h |
| fix | moving | 13 attempt(s) in 3 h | 0.5 h |
| txt | **stopped** | 233 clean, 11 failing | 14.8 h |

## Trend

| | 2026-12-18 | 2026-12-19 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 241 | **241** | no change |
| .docx open | 157 | **157** | no change |
| .txt failing | 11 | **11** | no change |

Round 1 of 3, phase fix.

## What this pass did

* Read health.py, health.py --stalled, progress.py, round.py --phase and status.py.
* Appended the 2026-12-19 row and committed it. It is flat on all four columns against 18 Dec, with the fixer's 13 attempt(s) in 3 h beside it - the last three attempts on the page-count class are leads, not reverts.
* Rebuilt the stale documents table; docs-rank.py --check now exits up to date.
* No cron was recreated, no id changed and nothing was paused: this run has no cron tool.

## The one stopped stage

txt is the .txt leg: 233 clean, 11 failing, and health.py reports the score as current on the engine in the tree, so the failures are real and not stale. It cannot be worked yet. Google still refuses 3 of 244 and LibreOffice refuses none, and the owner's order makes the page-count row the only legal row while a refusal stands. txt is blocked by that order, not by a dead feeder - the gverify cron runs txt_gate beside the Google pass, and it has nothing to measure while Google is complete.

## STEP 5 - decided, not deferred

The previous pass set its own overturn condition: a full day in which Google measured, the Google refusal count and .docx open are all unchanged. That day has now happened - all four trend columns are flat from 18 Dec to 19 Dec. So this pass decides instead of deferring, and the decision is that the class is **not** parked and the approach is **not** replaced.

The evidence is the 19 Dec finding THE-REFUSAL-IS-GOOGLES-FONT-FLOOR-NOT-A-HEIGHT-DOSE. It measured the cause of the two Account-form refusals rather than arguing it: those documents declare a 1 pt run size that Google Docs clamps upward, so the page count is U-shaped in the emitted size and its floor sits above the source's own page count; at the middle of that curve both renderers agree, and the residual sheet is a table whose content is taller than the page. That names a construct - the true drawn size and a table that fits the sheet at that size, landed together - and the fixer is already producing leads on the same class.

What would overturn this: a further day in which Google measured, the refusal count and .docx open are all unchanged, **and** no arm has produced a measured page reduction on any refused document. Then the class is parked with classpick.py --exhaust on that proof. Both flat rows, with the attempt count beside them, and this decision are written into BLOCKERS.md with the measurements they rest on.

## What is missing

This run has no cron tool, so a paused or zombie cron cannot be moved by automation. STEP 3 and STEP 4A/4B did not run and the calls it would have made are in BLOCKERS.md verbatim. STEP 4C does not apply - the phase is fix, not a finished phase. STEP 4D does not apply - the fixer slot was claimed minutes before this pass, inside round.py's stale window, so no dead run is holding it.
