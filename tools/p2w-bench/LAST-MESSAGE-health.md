# P2W Watchdog - Run Report

**11 Dec 2026 · 03:07 IST**

> Nothing is stopped. All five stages are inside their thresholds, the phase is fix, and the slot is held by a run that started minutes ago.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 0.5 h |
| matrix | done | 244 of 244 | 1.3 h |
| classify | moving | | 1.3 h |
| fix | moving | 2 attempt(s) in 3 h | 1.2 h |
| txt | moving | 233 clean, 11 failing | 7.8 h |

## Trend

| | 2026-12-09 | 2026-12-10 | |
|:--|--:|--:|:--|
| Google clean | 10 | **13** | +3 |
| Google measured | 123 | **222** | +99 |
| .docx open | 96 | **155** | +59 |
| .txt failing | 11 | **11** | no change |

The Google axis moved hard and the .docx axis moved with it. The .txt axis did not move at all: 11 failing on this row, 11 on the row before, with 2 attempt(s) in 3 h from the fixer. That is one axis the class rotation has not reached, not a pipeline that has stopped, and it is written into BLOCKERS.md with the fixer's attempt count beside it.

## What this pass did

- Ran health.py, health.py --json, stage state, progress.py and round.py --phase. Nothing needed moving.
- Today's trend row disagreed with the live tables, so it was corrected with progress.py --amend, which only ever rewrites a row dated today. No past row was touched.
- The per-document table was stale, so it was regenerated from the Google store it is built from. It is a build product, never hand-edited, and its own check now exits clean.
- No engine file, no verdict, no check and no score was touched.

## Not acted on, and why

- **No cron tool.** This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. The platform step did not run and is not claimed to have run. This is a missing tool, not a decision a person has to make; the exact calls that would have been made are in BLOCKERS.md.
- **The fix slot was not force-released.** The claim in ROUND.json was taken 21:23:58 UTC, HEAD is the claim commit, and the run reports work in progress. A claim inside the stale window is a run that has just started, not a corpse holding the slot.
- **No stage is re-opened and no stage is advanced.** The phase is fix and every stage agrees with it.
