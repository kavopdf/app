# P2W Watchdog - Run Report

**11 Dec 2026 · 15:06 IST**

> Nothing is stopped.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | moving | 1 of 244 | 0.2 h |
| matrix | done | 244 of 244 (0 on the engine in the tree) | 1.7 h |
| classify | waiting |  | 0.2 h |
| fix | moving | 6 attempt(s) in 3 h | 0.2 h |
| txt | moving | 233 clean, 11 failing | 1.7 h |

## Trend

| | 2026-12-10 | 2026-12-11 | |
|:--|--:|--:|:--|
| Google clean | 13 | **13** | no change |
| Google measured | 222 | **218** | -4 |
| .docx open | 155 | **156** | +1 |
| .txt failing | 11 | **11** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* Nothing needed moving.


## Cron control

This watchdog run has no cron tool, so a paused or zombie cron cannot be moved by automation here. The
calls it would have made are cron(action="list") and, for a wedged run, cron(action="delete",
cron_id=<id>) then cron(action="create", name=<same>, schedule=<same>, prompt=<same>). That is a missing
tool, not a decision waiting on a person. Nothing is stopped this pass, so nothing was lost.
