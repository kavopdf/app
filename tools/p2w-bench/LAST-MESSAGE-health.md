# P2W Watchdog - Run Report

**29 Nov 2026 · 12:09 IST**

> **1 stage(s) stopped: classify**

classify is the one red row and it is the fix-phase stand-down the earlier pass already proved, not a dead cron: the picker this pass was following a held lead, not a count read off the stale table. Nothing was restarted, released or reopened - the phase is fix, so a reopen does not apply, and the fixer slot was free with a live run beating in the timeline. Today's trend row was amended to what the live tables say, and Google clean fell as the measurement settled onto the engine in the tree; that is the first movement in the row in days and it went the wrong way, so it is recorded rather than smoothed. The gate that refuses every engine change before the change under test is considered is still red and still un-re-marked, which is why the fixer's attempts are all leads and reverts. This pass has no cron tool, so a paused or zombie cron could not be moved by automation.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 214 of 214 | 1.5 h |
| matrix | done | 214 of 214 (195 on the engine in the tree) | 0.8 h |
| classify | **stopped** |  | 9.6 h |
| fix | moving | 5 attempt(s) in 3 h | 0.3 h |
| txt | moving | 209 clean, 5 failing | 2.2 h |

## Trend

| | 2026-11-28 | 2026-11-29 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 5 | **5** | no change |
| Google measured | 206 | **206** | no change |
| Google clean | 50 | **48** | -2 |

## What this pass did

* Read health.py, health.py --stalled, stage.py, progress.py and round.py --phase.
* **A stage is stopped** - see BLOCKERS.md.

