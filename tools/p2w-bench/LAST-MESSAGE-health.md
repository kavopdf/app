# P2W Watchdog - Run Report

**10 Dec 2026 · 00:06 IST**

> Nothing is stopped. All five stages are inside their thresholds, and the corpus moved on both axes
> that matter yesterday: Google clean 0 to 10, .docx open 100 to 96.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 2.0 h |
| matrix | done | 244 of 244 | 2.2 h |
| classify | superseded |  | 0.2 h |
| fix | moving | 1 attempt(s) in 3 h | 0.4 h |
| txt | moving | 233 clean, 11 failing | 2.6 h |

## Trend

| | 2026-12-08 | 2026-12-09 | |
|:--|--:|--:|:--|
| Google clean | 0 | **10** | +10 |
| Google measured | 54 | **123** | +69 |
| .docx open | 100 | **96** | -4 |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Amended today's trend row. It had been written before the last Google pass landed, so it read
  lower on both Google columns than the store does; the note in the row records what it replaced.
  No earlier row was touched.
* Touched no cron, because this watchdog has no cron tool. A paused or zombie cron cannot be moved
  by automation from here. The exact calls it would have made are in BLOCKERS.md, item 1. This is a
  missing tool, not a decision waiting for a person.
* Left the fix slot alone. ROUND.json holds a claim four minutes older than this read, so it is a run
  that just started, not a corpse holding the slot. Releasing it would have been the destructive
  direction on no evidence.
* Reopen not applicable: the phase is fix, round 1 of 3, so no phase has finished with documents
  still failing.

## The one flat column

.txt failing is 11 on this row and on the row before it, with the fixer's attempt count at 1 in 3 h.
The .docx and Google columns moved on the same rows, so this is one axis the class rotation has not
reached rather than a pipeline that has stopped: classpick ranks by what a class costs in Google, so a
.txt-only class is never the pick while docx classes are open. Recorded in BLOCKERS.md, item 4, with
what would overturn it.
