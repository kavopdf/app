# P2W Watchdog - Run Report

**14 Dec 2026 · 18:07 IST**

> **1 stage(s) stopped: txt**

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 2.0 h |
| matrix | done | 244 of 244 | 8.0 h |
| classify | superseded |  | 1.6 h |
| fix | moving | 1 attempt(s) in 3 h | 1.9 h |
| txt | **stopped** | 233 clean, 11 failing | 34.8 h |

## Trend

| | 2026-12-13 | 2026-12-14 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 228 | **229** | +1 |
| .docx open | 158 | **158** | no change |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* progress.py appended nothing - today already has a row, and no past row was touched.
* round.py --reopen not run as an action: the phase is fix, so it refuses.
* round.py --release-fixer not run. The fixer claim is 13 min old with status.py verdict SILENT, but the fixer fire landed and the relay fire has not yet come, so there is no missed fire - and claim age alone is not evidence a run died.
* No cron was recreated and no cron id changed. **This watchdog has no cron tool**, so a paused or zombie cron cannot be moved by automation; the exact calls are written into BLOCKERS.md.
* txt reads stopped at 34.8 h with 11 failing, unchanged across the trend row, beside 1 attempt in 3 h on the fix stage. health.py reports the .txt table current, so this is the engine's real result and not a stale one - the stall is outcome, not instrument. Written into BLOCKERS.md with the attempt count and the decision that already stands.
