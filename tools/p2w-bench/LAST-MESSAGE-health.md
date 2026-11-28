# P2W Watchdog - Run Report

**29 Nov 2026 · 00:14 IST**

> **1 stage(s) stopped: classify**

The pipeline is moving: the fixer landed a construct this evening and the .txt half shed a failing document. The one red row is classify, and it is red because the round is in its fix phase, where the classifier's own brief tells it to stand down, while the fixer keeps committing fresh measurements the class table cannot catch up with. No cron restart would change that, and this watchdog has no cron tool to try one. I reopened nothing, released nothing and moved no phase; the details are in BLOCKERS.md.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 214 of 214 | 0.3 h |
| matrix | done | 214 of 214 | 16.7 h |
| classify | **stopped** |  | 6.7 h |
| fix | moving | 8 attempt(s) in 3 h | 0.2 h |
| txt | moving | 209 clean, 5 failing | 0.2 h |

## Trend

| | 2026-11-27 | 2026-11-28 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 6 | **5** | -1 |
| Google measured | 206 | **206** | no change |
| Google clean | 46 | **50** | +4 |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **A stage is stopped** - see BLOCKERS.md.

