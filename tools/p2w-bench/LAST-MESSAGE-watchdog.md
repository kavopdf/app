# P2W Watchdog - Run Report

**06 Dec 2026 · 00:07 IST**

> Nothing is stopped.

## Stages

> **Today's row is stale** - txt_failing: committed row says 16, the data says 15. The trend below is the committed row; the data has moved.


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 10.9 h |
| matrix | done | 244 of 244 (242 on the engine in the tree) | 6.3 h |
| classify | superseded |  | 6.0 h |
| fix | moving | 3 attempt(s) in 3 h | 0.4 h |
| txt | moving | 221 clean, 15 failing | 3.8 h |

## Trend

| | 2026-12-04 | 2026-12-05 | |
|:--|--:|--:|:--|
| .docx open | 136 | **134** | -2 |
| .txt failing | 16 | **16** | no change |
| Google measured | 236 | **236** | no change |
| Google clean | 60 | **71** | +11 |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* Nothing needed moving.


## The gap this pass could not close

This watchdog has no cron tool. Both tool search and describe_tools return TOOL_NOT_FOUND for it, so
the two faults health.py can never see - a cron enabled but not firing, and a cron left paused - are
unwatched, and a paused or zombie cron cannot be moved by automation. The exact calls are recorded in
BLOCKERS.md. That is a missing tool, not a decision for a person.

## What was checked, and what was left alone

The round phase is fix, not done, so the reopen does not apply. No slot was held by a dead run: the
fixer claim in ROUND.json is fresh, so the slot was left alone and release-fixer was not run. The
fixer claimed this pass and has not yet reported a beacon; the relay cron is the designed fallback if
it does not, so this is not acted on here.

The committed trend row for today is stale by one on txt\_failing - the committed row says 16, the live
data says 15. A past row is never edited, so the committed row stands and the generator flags it.
