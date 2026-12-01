# P2W Watchdog - Run Report

**01 Dec 2026 · 15:11 IST**

> **1 stage(s) stopped: classify**

The one stopped row is the class table, and it went red in the last few minutes for the right reason: the Google pass finished, so the table that was correct while the pass was incomplete is now overdue, and the classifier slot owns it. The fixer row that was red when this pass opened cleared itself without anything being touched - that run was silent, not dead, and it is speaking again on its own. What I did write down is that the reason this file has been giving for leaving the .docx leg alone - no upload path - is contradicted by this repository's own measurement from last night.

## Stages

> **Today's row is stale** - txt_failing: committed row says 5, the data says 4. The trend below is the committed row; the data has moved.


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 214 of 214 | 0.1 h |
| matrix | done | 214 of 214 (212 on the engine in the tree) | 1.3 h |
| classify | **stopped** |  | 16.6 h |
| fix | moving | 5 attempt(s) in 3 h | 0.5 h |
| txt | moving | 210 clean, 4 failing | 1.7 h |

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

