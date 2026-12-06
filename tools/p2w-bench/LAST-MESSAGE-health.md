# P2W Watchdog - Run Report

**06 Dec 2026 · 15:12 IST**

> Nothing is stopped. The pipeline is moving.

## Stages

| stage | state | progress | age |
|:--|:--|--:|--:|
| measure-google | done | 244 of 244 | 26.0 h |
| matrix | done | 244 of 244 (243 on the engine in the tree) | 8.6 h |
| classify | superseded | - | 3.1 h |
| fix | moving | 3 attempt(s) in 3 h | 0.2 h |
| txt | moving | 224 clean, 20 failing | 0.7 h |

Corpus is 244 documents. health.py --stalled exits 0. The one matrix result that does not carry the
engine in the tree is re-measured by gverify.py --lo-stale, so that row is not a stall.

## Trend - today against the last row

| | 2026-12-05 | 2026-12-06 | |
|:--|--:|--:|:--|
| .docx open | 134 | **134** | no change |
| .txt failing | 16 | **13** | -3 |
| Google measured | 236 | **236** | no change |
| Google clean | 71 | **71** | no change |

**The committed row is stale on one column, and the -3 is not an improvement.** The row records 13
failing .txt documents; the data now reads 224 clean and 20 failing. Commit 64bb196d restamped the .txt
table against the engine in the tree at 08:58, after today's row had already been written, reporting 224
clean and 20 failing with five newly failing documents. progress.py found today's row on disk, appended
nothing and touched no past row. The .txt column is being re-measured, not drifting.

## Round

round.py --phase prints round 1 of 3, phase fix: 243 of 244 documents scored, with classes still open.
The fixer runs until no class is open.

## Slot and gate

The slot is held by a live run and was left alone. The previous run ended at 09:28 and a fresh claim
landed at 09:30, so round.py --release-fixer --force was not run and no slot was released.

The measurement gate now prints READY - engine and tree agree and every document is measured. At 02:56
the relay recorded the same gate refusing on a docx engine change; that leg has since been stamped, so
the refusal recorded then is cleared.

## Crons

**No cron was created, recreated, paused or resumed this pass, so no id changed.**

This watchdog has no cron tool - not in the tool list this run was given, and a search for a cron list,
create, pause or resume operation returns nothing. So a paused cron, or one enabled but not firing,
cannot be listed and cannot be moved from here. That is a missing tool, not a judgement call for a
person. The calls that would be made, with ids read from the HEALTH-BRIEF table, are recorded in
BLOCKERS.md.

## Why this is not yet a STEP 5 case

Two columns are flat over the day - .docx open at 134 and Google clean at 71 - but "nothing moved" does
not hold: the .txt leg was restamped on the engine in the tree at 08:58, the measurement gate cleared to
READY, and the fix stage records 3 attempts in the last 3 h. Those attempts were measured and refuted at
the gate rather than silently dropped: one patch regressed the corpus and improved nothing, and was
closed; a second was refuted at the gate on the documents it worsened, and reverted. A fixer that measures and
refuses is the gate working, not a dead stage. There is no class to park and no approach to replace on
this evidence.

**What would overturn this.** A pass that finds cron in its tool list, or a stopped stage in health.py
--stalled. Separately: a pass that finds the fix stage still moving while .docx open, Google clean and
the commit log are all flat for a full day with no arm of a patch measured - that is the STEP 5 case and
will be decided on the evidence rather than recorded for a person.

## What was checked

* health.py and health.py --stalled - nothing stopped.
* progress.py - today's row present, nothing appended, no past row edited.
* round.py --phase - phase fix, not a finished phase, so --reopen is not applicable.
* The fixer claim - live, so no forced release.
* The measurement gate - READY.
* BLOCKERS.md - missing cron tool recorded with the exact calls.
