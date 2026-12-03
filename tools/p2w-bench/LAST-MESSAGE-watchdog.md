# P2W Watchdog - Run Report

**03 Dec 2026 · 11:56 IST**

> **1 stage(s) stopped: fix**

## Stages

> **Today's row is stale** - txt_failing: committed row says 3, the data says 16. The trend below is the committed row; the data has moved.


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 0.1 h |
| matrix | done | 244 of 244 (240 on the engine in the tree) | 0.1 h |
| classify | superseded |  | 0.1 h |
| fix | **stopped** | 4 attempt(s) in 3 h | 0.1 h |
| txt | moving | 220 clean, 16 failing | 0.1 h |

## Trend

| | 2026-12-02 | 2026-12-03 | |
|:--|--:|--:|:--|
| .docx open | 116 | **136** | +20 |
| .txt failing | 3 | **3** | no change |
| Google measured | 206 | **236** | +30 |
| Google clean | 52 | **54** | +2 |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **A stage is stopped** - see BLOCKERS.md.

