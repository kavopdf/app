# P2W Watchdog - Run Report

**29 Nov 2026 · 06:11 IST**

> **1 stage(s) stopped: measure-google**

This pass found one stage stopped and nothing inside the repository that would restart it. The Google measurement has not landed a result since yesterday evening, the engine has moved since, and the cron that produces those results is outside what this run can see or touch - the operation that would list it, pause it or recreate it is not in this run's tool list, so the exact calls I could not make are written into BLOCKERS.md instead. What the repository can still show is there too. I also cleared the merge-conflict markers that a rebase had committed into the trace and the run log, keeping every line of both sides.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | **stopped** | 8 of 214 | 6.2 h |
| matrix | done | 214 of 214 (0 on the engine in the tree) | 22.7 h |
| classify | waiting |  | 3.7 h |
| fix | moving | 4 attempt(s) in 3 h | 1.0 h |
| txt | moving | 209 clean, 5 failing | 5.3 h |

## Trend

| | 2026-11-28 | 2026-11-29 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 5 | **5** | no change |
| Google measured | 206 | **206** | no change |
| Google clean | 50 | **50** | no change |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **A stage is stopped** - see BLOCKERS.md.

