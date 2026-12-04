# P2W Watchdog - Run Report

**05 Dec 2026 · 00:13 IST**

> **1 stage stopped: txt.** The feeder behind it is alive; the score inside it has not moved since 03 Dec.

## Stages

> **Today's row is stale** - docx_open: committed row says 136, the data says 134; google_clean: committed row says 60, the data says 70. The trend below is the committed row; the data has moved.

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | moving | 126 of 244 | 0.5 h |
| matrix | done | 244 of 244 (14 on the engine in the tree) | 1.0 h |
| classify | waiting |  | 1.0 h |
| fix | moving | 4 attempt(s) in 3 h | 0.6 h |
| txt | **stopped** | 220 clean, 16 failing | 12.5 h |

## Trend

| | 2026-12-03 | 2026-12-04 | |
|:--|--:|--:|:--|
| .docx open | 136 | **136** | no change |
| .txt failing | 16 | **16** | no change |
| Google measured | 236 | **236** | no change |
| Google clean | 60 | **60** | no change |

## The stopped row

txt is stopped on age, not on a dead cron. Its only feeder is the gverify pass, which calls the txt gate at 60 documents a run; measure-google is moving at 0.5 h and the gate wrote a fresh row after the engine's last change, reading 220 clean and 16 failing. What makes the table read stopped is that its last commit predates the engine change at 18:04, and one gate run cannot re-score the whole corpus.

The number that matters is the flatness, not the state. txt failing reads 16 on the 03 Dec row and 16 on the 04 Dec row, and every gate row since 03 Dec reads 220/16, while the fixer logged 4 attempts in 3 h and the engine commit at 18:04 claims a sub-metric moved from 55.8% to 87.3%. The check count did not move with it.

## What this pass did

* Read health.py, health.py --stalled, progress.py, round.py --phase and the txt gate history.
* Left the feeder alone - it is working, and it is the only thing that re-scores the table.
* Did not take the fixer slot: it carries a live beat and a claim at 18:32.
* Did not reopen: the phase is fix, not done.
* Regenerated the stale per-document ranking table from the Google store; it now passes its own check.
* Wrote the decision, the evidence and what would overturn it into BLOCKERS.md.

**This watchdog has no `cron` tool**, so a paused or zombie cron cannot be moved by automation. The calls I would have made are written out in BLOCKERS.md with the gverify id from HEALTH-BRIEF's table. Nothing needed them this pass: no stage is stopped for want of a cron firing.
