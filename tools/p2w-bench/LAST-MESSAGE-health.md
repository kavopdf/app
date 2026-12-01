# P2W Watchdog - Run Report

**01 Dec 2026 · 15:06 IST**

> **1 stage(s) stopped: fix**

Nothing needed moving. The one stopped row is a fixer run that stopped speaking inside its own stale window, and the slot it would hold reads free, so the next fixer that fires takes it without anything being touched; the phase the fixer would act on is measure, not fix, so it stands down by its own check anyway. The Google pass advanced and the .txt leg moved, so the pipeline is producing new answers rather than idling. What I did write down is that the reason this file has been giving for leaving the .docx leg alone - no upload path - is contradicted by this repository's own measurement from last night.

## Stages

> **Today's row is stale** - txt_failing: committed row says 5, the data says 4. The trend below is the committed row; the data has moved.


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | moving | 183 of 214 | 0.3 h |
| matrix | done | 214 of 214 (212 on the engine in the tree) | 1.2 h |
| classify | waiting |  | 16.5 h |
| fix | **stopped** | 5 attempt(s) in 3 h | 0.5 h |
| txt | moving | 210 clean, 4 failing | 1.6 h |

## Trend

| | 2026-11-30 | 2026-12-01 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 5 | **5** | no change |
| Google measured | 206 | **206** | no change |
| Google clean | 48 | **52** | +4 |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **A stage is stopped** - see BLOCKERS.md.

