# 21 Dec relay - fixer slot 12:17 -> running IST, 35 min. Stage B, one row closed, one patch landed.

## Stage and the two numbers that decide it

**STAGE B** - both refusal counts are zero, so the pending list is the work.

    google refused (page count)      0 of 243
    libreoffice refused (page count) 0 of 244

## Clean counts, both renderers, both bases

    Google        on the engine in the tree (52aee07e3fb0f26f)   21 of 243
                  across all engines                            21 of 244   (243 of 243 rows current on the tree engine)
    LibreOffice   on the engine in the tree                     70 of 244
                  across all engines                            70 of 244   (244 of 244 rows current)

Google first, as always. The 243 denominator is the corpus minus the exempt document (416_many_tiny_pages).

## The slot

The :50 run's claim was 24 minutes old with no heartbeat since the claim (last beat 47 min old - past
CLAIM_NO_BEAT_GRACE_MIN=15 and past CLAIM_STALE_MIN=45). Forced release, reason recorded, claimed at 12:17.
Two attempts were already recorded against that dead claim; this run added one.

## The patch in hand, and it landed

**`a427c1f2f` - `report.py`'s self-check was printing two false zeros.**

It read `/scratch/work/p2w/.stamp` for the tree's `word/document.xml` hashes and treated an absent file as
"no row in the store is the tree's document". On this pod the corpus build had been killed by the 300 s call
limit before it wrote the stamp, so the report printed "0 row(s) are the tree's document" and named every restamped row as
carrying document bytes that were "inherited for a DIFFERENT document", while
`gverify.py --report` printed the whole Google store as current against the engine in the tree. 158 verdicts were
accused of being about another document on the evidence of a missing file.

The fix imports the predicate (`gverify._record_current` plus `_docxml_sha`) instead of copying it, and labels
a row counted on the engine stamp as the weaker evidence it is. Nothing loosened: a row whose built bytes
differ still fails the byte proof and still fires. The same commit keeps the concurrent run's `_QUEUE_NOTE`
(the two runs reached "one older engine is a re-measure queue, not a disagreement" from opposite ends) and
refreshes the charter block in `FIXER-BRIEF.md`.

    self-check disagreements   6 before  ->  1 after
    restamp proof              every restamped row byte-proven once the build completed
    regress.py --check         PASS, full corpus, no document worse, debt ratchet unchanged at 170

The one disagreement left is this run's remaining defect: the merged `FIXER-BRIEF.md` landed without its
corpus/today/gap block, so the next run should re-run `charter.py --write`.

## Rows closed

**1.** `regression:balance-sheet-two-columns-of-figures` - closed by exhaustion at 5 attempts of 5.
`pending.py` will not list it again until `skip.py --reset`.

    PENDING 190 at the start of this run -> 179 now (153 closeable by a patch, 22 skipped by the skip rule)

## The attempt, with its numbers

Attempt 5 on row 1: extend the shipped one-line-cell arm one twip the other side of zero. `GOOGLE_CELL_SLACK_TW`
pays 40 tw only where a one-line value already fits its cell; this arm paid the measured shortfall (deficit plus
one twip, bounded at 40 tw) where the page drew a value on one line up to 2 pt wider than the cell, on the
theory that the broken line makes a cantSplit row taller and moves every row under it (18_displacement).

    built         engine 3a575f31d187a129, corpus converted 244 of 244
    before        share5 2.10  share10 0.07  median 0.96  max 6.24
    after         share5 2.10  share10 0.07  median 0.96  max 6.24   - unchanged: the arm never reaches this document
    corpus        4 of 244 .docx changed (corpus-changed.py --record)
    gate          regress.py --check REFUSED - lo-leg 10 of 244 carry the tree engine

Reverted under 4d: no effect on the row it was aimed at, and an engine change that would cost 234 LibreOffice
re-measurements for 4 documents. Engine rebuilt at HEAD, corpus reconverted to 52aee07e3fb0f26f, attempt
recorded in ATTEMPTS.json as reverted with the reason.

Forensics this run established, so no run re-derives them: `share5` is a LibreOffice measure (worst page, 150
dpi, t=5 px = 2.4 pt) - there is no Google share5. The +1.53 that makes this row a "regression" is three steps:
`338630864` +1.04, `e3d0ac784` +0.71, `140c368bd` -0.22. Neither check the row names is the regression:
`18_displacement` has failed since at least 19 Nov, and `60_text_column_right_edge` is horizontal and is what is
actually left.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 09:35** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 12:17 → running · 35 min |
| Tool beats | 68 |
| Longest silence | **14.5 min** — from 12:36:42, after `relay: fixed report.py false-zero self-check (6->4 disagreements), com` |
| Silences over 2 min | 5 |
| Time with no tool call | **25 min of 35 = 73%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `######` |
| build - compiling the engine | **1 min** | `#` |
| fix - diagnose and change the engine | **14 min** | `############` |
| record - attempt, handoff, class rows | **2 min** | `##` |

## What remains

* Stage B: 179 pending rows. Row 1 is now `regression:351_omr_answer_sheet` (share5 0.00 -> 0.98, failing
  18_displacement and 59_shape_anchor).
* The engine is fully measured on both renderers (243 of 243 Google, 244 of 244 LO) - the first time this run
  could say it, because the corpus build was completed here (`corpus-convert.py --ensure -j 1`; `-j 4` OOMs
  this pod at 1607 MiB).
* Debt: 170 documents frozen. It grew 169 -> 170 at `50b05f463` (`table-across-page-break-repeated-header`
  2.01 -> 32.40), which 4d forbids; the narrow form that keeps the page count and deepens no row is not built.
