# P2W Watchdog - Run Report

**06 Dec 2026 · 09:20 IST**

> Nothing is stopped. The pipeline is moving.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 20.0 h |
| matrix | done | 244 of 244 (243 on the engine in the tree) | 2.6 h |
| classify | superseded | - | 15.0 h |
| fix | moving | 6 attempt(s) in 3 h | 0.8 h |
| txt | moving | 231 clean, 13 failing | 6.9 h |

Corpus is 244 documents. The one document whose result does not carry the engine in the tree
is re-measured by gverify.py --lo-stale, so the matrix row is not a stall.

## Trend - today against the last row

| | 2026-12-05 | 2026-12-06 | |
|:--|--:|--:|:--|
| .docx open | 134 | **134** | no change |
| .txt failing | 16 | **13** | -3 |
| Google measured | 236 | **236** | no change |
| Google clean | 71 | **71** | no change |

The row moved on txt, so the "running and producing nothing" signal does not fire. Today's row was
already on disk and committed when this pass ran progress.py; nothing was appended and no past row was
edited.

## Round

round.py --phase prints fix. Its summary line puts this in the first of the planned rounds, with
one hundred and seventy-eight classes open and every document but one scored. The fixer holds the slot:
a fresh claim landed at 08:51 IST, which is the hourly fixer on its normal grid, and the last beat is
inside the stale window. The slot is held by a live run, so it was not released.

## Crons

**No cron was created, recreated, paused or resumed this pass, so no id changed.**

This watchdog has no cron tool. It was not in the tool list this run was given, and a search for a
cron list, create, pause or resume operation returns nothing, so cron(action="list") cannot be called.
A paused cron, or one that is enabled but not firing, is therefore invisible to health.py and cannot be
moved by automation from here. That is a missing tool, not a judgement call for a person; the exact
calls that would be made are recorded in BLOCKERS.md with the ids read from the HEALTH-BRIEF table.

## What was checked

* health.py --stalled exits 0 - nothing stopped.
* round.py --reopen not applicable: the phase is fix, not a finished phase with documents failing.
* No slot held by a dead run, so round.py --release-fixer --force was not run.
* BLOCKERS.md updated with the missing cron tool, the live claim, and the trend note.

## What would overturn this

A pass that finds cron in its tool list, or a stopped stage in health.py --stalled. Separately: if a
later pass finds the fix stage still moving while .docx open and Google clean stay flat for a full day,
that becomes the STEP 5 question about the class itself, not a coordination question.
