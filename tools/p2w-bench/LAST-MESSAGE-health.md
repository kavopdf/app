# P2W Watchdog - Run Report

**08 Dec 2026 · 15:07 IST**

> Nothing is stopped.

## Stages


| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | moving | 190 of 244 | 1.4 h |
| matrix | done | 244 of 244 (0 on the engine in the tree) | 1.4 h |
| classify | waiting |  | 0.4 h |
| fix | moving | 0 attempt(s) in 3 h | 0.5 h |
| txt | moving | 233 clean, 11 failing | 0.6 h |

## Trend

| | 2026-12-07 | 2026-12-08 | |
|:--|--:|--:|:--|
| .docx open | 116 | **116** | no change |
| .txt failing | 18 | **11** | -7 |
| Google measured | 53 | **54** | +1 |
| Google clean | 0 | **0** | no change |

## What this pass did

* Read health.py, health.py --stalled, progress.py and round.py --phase. Nothing needed moving.
* Found and repaired a blind instrument: the clone this pass started with was shallow, and health.py
  reads a stage's age from commit time, so every stage read 0.0 h and no stage could have shown as
  stopped. A full fetch on the same tree read 1.4 / 1.4 / 0.4 / 0.4 / 0.6 h. HEALTH-BRIEF's clone line
  now forbids a shallow clone, with the measurement beside it.

## The fix slot

A claim was taken at 08:27 UTC and its newest beat is at 09:14 UTC - after the claim, and well inside
the window the pipeline waits before calling a claim stale. Its beacon reads `corpus-slice` with the
slice converted. The slot is therefore held by a live run, and I did not release it: a force release is
the destructive direction and the evidence does not support it. The fixer cron and the relay cron already cover
a run that dies holding the slot.

## The trend

Today's row was already on disk when this pass ran, so progress.py appended nothing and there was no new
row to commit. The .docx column is flat at 116 across two rows with 0 attempt(s) in 3 h beside it; the
.txt column moved 18 -> 11 on the same two rows, so the day was not flat on every axis. No fixer
regression is implied by the flat column.

## Round

Phase: fix. This pass changed no engine code and ran no attempt, so the phase is where the fixer left it.

## Cron

This watchdog has no cron tool, so a paused or zombie cron cannot be moved by automation. STEP 3 and
STEP 4 A/B did not run and are not claimed to have run. The calls I would have made, with the ids read
from HEALTH-BRIEF's table rather than from memory:

- cron(action="list")
- cron(action="runs", cron_id="<the fixer>")
- cron(action="runs", cron_id="<the relay>")

On this evidence I would not have deleted, paused or recreated either fixer: nothing is stopped, and a
pair that looks like a duplicate is the mechanism that survives a zombie.

## Written down

BLOCKERS.md carries this pass: the shallow-clone blindness with the before-and-after measurement, the
flat .docx column with the fixer's attempt count beside it, the unbeaten-claim decision and what would
overturn it, and the missing cron tool with the exact calls.

