# P2W Watchdog - Run Report

**29 Nov 2026 · 09:12 IST**

> Nothing is stopped.

## Stages

> **Today's row is stale** - google_clean: committed row says 50, the data says 48. The trend below is the committed row; the data has moved.


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | moving | 137 of 214 | 0.4 h |
| matrix | done | 214 of 214 (118 on the engine in the tree) | 0.0 h |
| classify | waiting |  | 6.7 h |
| fix | moving | 7 attempt(s) in 3 h | 0.1 h |
| txt | moving | 209 clean, 5 failing | 8.4 h |

## Trend

| | 2026-11-28 | 2026-11-29 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 5 | **5** | no change |
| Google measured | 206 | **206** | no change |
| Google clean | 50 | **50** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* Nothing needed moving.


## The round, and the cron platform

round.py --phase reads fix: the round is open and the fixer owns the work, so the reopen path does not apply. The fixer slot is held by a live run, not a dead one, so nothing was force-released.

No cron was recreated, paused or resumed this pass. This run's tool list has no cron operation, so a paused or zombie cron cannot be moved by automation - that is a missing tool, not a decision. BLOCKERS.md carries the exact calls that would have been made and the evidence behind them.
