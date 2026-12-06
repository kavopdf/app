# P2W Watchdog - Run Report

**06 Dec 2026 · 12:10 IST**

> Nothing is stopped. The pipeline is moving.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 4.8 h |
| matrix | done | 244 of 244 (243 on the engine in the tree) | 4.8 h |
| classify | superseded | - | 4.8 h |
| fix | moving | 1 attempt(s) in 3 h | 0.9 h |
| txt | moving | 228 clean, 16 failing | 0.2 h |

Corpus is 244 documents. health.py --stalled exits 0. The one document whose result does not carry the
engine in the tree is re-measured by gverify.py --lo-stale, so the matrix row is not a stall.

## Trend - today against the last row

| | 2026-12-05 | 2026-12-06 | |
|:--|--:|--:|:--|
| .docx open | 134 | **134** | no change |
| .txt failing | 16 | **13** | -3 |
| Google measured | 236 | **236** | no change |
| Google clean | 71 | **71** | no change |

Today's row was already on disk and committed when this pass ran progress.py, so nothing was appended
and no past row was edited. The live txt count now reads 228 clean and 16 failing, so it has moved back
up since the row was written; commit 69694e9 restamped the .txt table on a new engine at 228 of 244
clean, with a few newly failing. That column is being re-measured, not drifting.

## Round

round.py --phase prints fix: the first of the planned rounds, every document but one scored, and classes
still open. The fixer slot is held by a live run - the 08:51 run ended at 11:25 having improved nothing
and released the slot, and a fresh claim landed at 11:32, inside the stale window - so it was not
released.

## Crons

**No cron was created, recreated, paused or resumed this pass, so no id changed.**

This watchdog has no cron tool. It is not in the tool list this run was given, and a search for a cron
list, create, pause or resume operation returns nothing, so cron(action="list") cannot be called. A
cron left paused, or one enabled but not firing, is therefore invisible to health.py and cannot be moved
by automation from here. That is a missing tool, not a judgement call for a person; the exact calls that
would be made are in BLOCKERS.md with the ids read from the HEALTH-BRIEF table.

## Why this is not yet a STEP 5 case

A stall older than a day that nothing moved would be decided here. It does not hold: today's commits are
fixer work - two agent findings landed, the .txt leg was restamped on a new engine, and the fix stage
records an attempt in the last 3 h. The named blocker is technical and specific: Arm C measured better
than it worsened across the documents it touched and passed a full-corpus rank check with the open debt
falling sharply, and it is uncommitted only because a DocxWriter.java edit moves the txt engine
fingerprint, which the gate reads as an unmeasured txt table. That is a leg to stamp, not a class to park.

## What was checked

* health.py --stalled exits 0 - nothing stopped.
* round.py --reopen not applicable: the phase is fix, not a finished phase with documents failing.
* No slot held by a dead run, so round.py --release-fixer --force was not run.
* BLOCKERS.md updated with the missing cron tool, the live claim, the trend and the STEP 5 test.

## What would overturn this

A pass that finds cron in its tool list, or a stopped stage in health.py --stalled. Separately: a pass
that finds the fix stage still moving while .docx open, Google clean and the commit log are all flat for
a full day with no patch arm measured - that is the STEP 5 case, and it will be decided on the evidence.
