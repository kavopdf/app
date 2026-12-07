# Fixer report - 2026-12-07 10:58

```
# P2W Fixer - Run Report

**07 Dec 2026 · slot 10:58 → running IST · 1h 51m**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **64** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 31 documents |
| 3 or more | 107 documents |

## Progress

| Check-instances passing | **9651** of 10283 (93.9%) on 236 documents |
| Check-instances still failing | **632** |
| Kept attempts vs documents clean | **6** classes with a kept attempt, **64** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 64 were scored on the full 47-check set; the other 50 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **64** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (64 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> Three patches were in hand, all three applied cleanly, all three were built and measured, and all
> three were reverted. This is the run's own account of why.
>
> **The patch inventory is not a queue of work, it is a museum.** 210 `.patch` files sit in the tree;
> 56 still apply to HEAD, and a full audit this run (one sub-agent, every hunk's pre-image matched
> against the live source) found 6 with a live claim, 55 already refuted in writing, 130 stale, 19 that
> apply but carry no measurement. The first patch the audit called landable —
> `patches/whole-row-charge-paid-below-baseline-05dec.patch`, 8 documents improved and 0 worse on its
> own 12-document sample — turned out to be refuted by its own sibling finding,
> `FINDINGS/18-WHOLE-ROW-CHARGE-REFUTED-IN-GOOGLE-05DEC-fixer.md`: both arms built and measured in
> Google, one document fixed, one broken, net zero and a regression. The number in the patch file is
> real and it is a LibreOffice number; the Google number beside it is the one that decides.
>
> **Attempt 1 — `TXT_INDIC-CLUSTER-SPLIT-ATTEMPT2`.** The strongest evidence of the three: the `.txt`
> gate had already passed on all 244 documents, 1 improved and 0 worse. What was missing was the
> `.docx` leg. Built it, converted the whole corpus, and a content hash (zip entries, not bytes — the
> zip clock makes bytes useless) said the change moves exactly 3 of 244 documents. That is a cheap
> question answered cheaply: screen those three. `script-malayalam-06` 6.54 → 5.34, better.
> `script-telugu-03` unchanged. `script-tamil-01` 4.04 → 5.24, worse by 1.20. The one document the
> patch was aimed at is the one it damages. Reverted.
>
> **Attempt 2 — `29NOV-PA-FIT-RESERVE`.** The best-evidenced patch in the tree: measured through Drive
> on 29 Nov, two page-count refusals become verdicts, both confirmed in Google and invisible in
> LibreOffice. Built it; the content hash said 7 documents move. Screened all 7. Five unchanged, none
> better, and two much worse — `350_question_paper` 0.11 → 83.51, `itr-computation-with-slab-table`
> 38.48 → 46.64. The same document whose page count the patch fixes is the document it destroys: the
> fit reserve now reaches the squeeze, and squeezing a page that LibreOffice was laying correctly costs
> 83 points. Reverted.
>
> **Attempt 3 — `47-margins-cell-border-inset`.** The only patch whose defect is a real page-space
> number: every digit on `404_sudoku_grid` 2.1 pt right of where the page drew it, because the writer
> adds a border rule on top of the cell's own inset and a renderer charges both. Built it and checked
> the emitted XML: `w:ind w:left` 318 → 278 twips on all 30 digits, exactly the 2 pt border. The patch
> fires. LibreOffice's score for that document did not move by a single point. That is the finding: the
> defect is Google-side and the proxy is blind to it, so the change is unverifiable with the instrument
> this slot has. I could not reach a Drive measurement for it here. Not landed, because "no measurement"
> is not "no regression".
>
> **What the three attempts together proved.** Every surviving patch in this tree is one of two things:
> already refuted in Google, or aimed at a construct LibreOffice cannot see. The second kind is not a
> patch problem, it is an instrument problem — and the instrument is what has to move before that
> family of patches can ever be judged. Two of the three attempts also show the same shape: the patch
> helps the document it was designed for and hurts the same document through a different check. That is
> not bad luck three times; it is what a per-document calibration applied corpus-wide looks like, and
> it is the same conclusion the previous run reached from `0001-rung-only-when-it-moves`.
>
> **What was actually done, that is not a patch.** The engine was built from a cold pod (JDK fetched,
> 41 s compile), the corpus was converted and re-verified at 244/244 valid `.docx` with zero truncated
> outputs, the full-corpus regression gate was run and PASSES at HEAD, and three attempts were recorded
> in the ledger with their before-and-after numbers. No document became clean, and no number in the
> tables moved, because nothing landed.

### The run before this one said

> The patch was in hand and it applied cleanly. It did not land because it costs two documents, and
> that is a measurement, not a judgement.
>
> `FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch` guards the 27 Nov rung
> (`ROW_RUNG_UNDER_TW`, DocxWriter:7085) so the row is shortened only where the shortening moves the
> height Google will lay. I built it, and two conditional variants of it, and measured each against HEAD
> on 15 probe documents with p2w.py's own measure_doc() - one document at a time through ConvertOne, so
> the score is the document's and not its batch's. The harness reproduced RANKING.csv to the digit on
> HEAD before I used it.
>
> All three forms take table-with-no-header-row from 46.58 to 34-36 and eight other documents with it.
> All three also push table-inside-two-column-page 30.72 -> 36.86 or very-long-single-column-table
> 38.84 -> 40-41. The rung is load-bearing on those two: it is a per-document calibration being applied
> corpus-wide, and no guard written in terms of Google's 0.75 pt staircase separates the rows where it
> is right from the rows where it is pure shrink.
>
> The corpus rule refused all three. regress.py --check and the txt gate both PASS with any of them in
> the tree - the gate does not re-measure the .docx leg on a changed engine, so it would have let a
> two-document regression land silently. The refusal came from the measurement, not from the gate.
>
> What would land it: a Google verdict on those two documents (gverify.py --lo), because both are
> LibreOffice rises with no Google measurement behind them, and Google is the truth.

Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **3.3 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 10:58 → running · 1h 51m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 32 |
| Longest silence | **37.3 min** — from 12:10:16, after `corpus-slice: 90 of 90 converted` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **8 min** | `##` |
| fix - diagnose and change the engine | **37 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 00m** | `############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 67 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.


## The patches in hand, and what happened to each

| # | patch | applies | built | measured on | result | landed |
|--:|:--|:--|:--|:--|:--|:--|
| 1 | `FINDINGS/TXT-INDIC-CLUSTER-SPLIT-ATTEMPT2-PASSES-TXT-GATE-06DEC-fixer.patch` | yes | yes | 3 of 244 `.docx` moved (content hash) | `.txt` gate already PASS; `.docx` screen: 1 better, 1 same, **1 worse** (`script-tamil-01` 4.04 -> 5.24) | **no** |
| 2 | `FINDINGS/29NOV-PA-FIT-RESERVE.patch` | yes | yes | 7 of 244 `.docx` moved (content hash) | 5 same, 0 better, **2 worse** (`350_question_paper` 0.11 -> 83.51, `itr-computation-with-slab-table` 38.48 -> 46.64) | **no** |
| 3 | `patches/47-margins-cell-border-inset.patch` | yes | yes | `404_sudoku_grid` | the patch fires (`w:ind` 318 -> 278 twips, the 2 pt border) but the LibreOffice score does not move; the 2.1 pt offset is Google-side and could not be measured here | **no** |

A fourth patch was rejected before it was built. `patches/whole-row-charge-paid-below-baseline-05dec.patch`
carries a measured "8 improved, 0 worse" on its own sample, and the patch-audit sub-agent called it the
only landable file in the tree - but its own sibling finding,
`FINDINGS/18-WHOLE-ROW-CHARGE-REFUTED-IN-GOOGLE-05DEC-fixer.md`, records both arms built and measured in
Google: one document fixed, one broken, net zero plus a regression. Reading the refutation cost a minute
and saved a forty-minute corpus pass.

**Patches landed: none.** Rows closed: none. Rows opened: none.

## Attempts

Three, each a change in the tree that differed from HEAD, each built, each converted and scored, each
reverted with its numbers written to the ledger.

| row | attempts after this run | what it proved |
|:--|:--|:--|
| `TXT_INDIC_CLUSTER_SPLIT` | 2 of 3 | the `.txt` gate is not the gate that decides; the `.docx` leg damages the one document the patch targets |
| `29NOV-PA-FIT-RESERVE` | 1 of 3 | the fit reserve reaching the squeeze fixes a Google page count and destroys the same page in LibreOffice, by 83 points |
| `47-margins-cell-border-inset` | 1 of 3 | a real 2 pt page-space defect, a patch that demonstrably fires, and an instrument blind to it |

## Skipped

None new. Eight rows were already skipped before this run and none was re-opened:
`18_displacement`, `content-present-partly-displaced`, `content-present-wholly-displaced`,
`row-rung-one-bucket`, `TXT_COLUMN_REORDER`, `TXT_DRAWN_MARKS`, `TXT_PAGE_WIDTH`, `TXT_WORD_PLACEMENT`.
Each carries its own written proof; between them they say that the displacement and text-placement
families have been attacked from every angle the LibreOffice instrument can see, and that the next move
there is an instrument, not a patch.

## The per-document share5 diff against RANKING-BASELINE.csv

243 documents compared, and this run moved none of them - the engine in the tree is the engine the table
was measured on. The standing diff is unchanged by this run: better than 15 Nov 56, identical 103, worse
84. The five worst movers, for orientation, are the rows `pending.py` puts first:

| document | 15 Nov | now | change |
|:--|--:|--:|--:|
| `table-with-no-header-row` | 0.61 | 46.58 | +45.97 |
| `boq-tender-bill-of-quantities` | 7.10 | 41.48 | +34.38 |
| `very-long-single-column-table` | 6.87 | 38.84 | +31.97 |
| `balance-sheet-and-profit-loss` | 6.20 | 36.69 | +30.49 |
| `price-list-2col-dense-right-aligned` | 2.69 | 27.89 | +25.20 |

## Clean documents this run

`.docx` documents that became CLEAN: none. `.txt` documents that became CLEAN: none. Documents that
moved at all: none.

## Structure count

`STRUCTURE-LAST.json`: 27 failing of 244 measured - `t15_page_width` 22, `t16_columns` 5,
`t18_structure` 2, `t17_token_split` 0. Unchanged, because nothing landed.

## What remains

`pending.py` reports 67 items a fixer can close, and 53 more that close by re-measurement rather than by
work. The patch inventory is not one of those 67 in any useful sense: 210 patch files sit in the tree, 56 still apply
and only 6 carry a live claim, and this run measured 3 of those 6 and refuted all 3.

The finding worth carrying forward is the one attempt 3 produced. A patch can be correct about a page
and still be unjudgeable, because LibreOffice does not reproduce the construct the page uses. That is an
instrument gap, and no amount of patch-writing closes it.

## Run duration

Claimed 10:52 IST, released 12:53 IST - 2h 01m. Roughly 35 minutes went to corpus conversions (nine
full passes of 244 documents, several killed at the 300-second sandbox ceiling and resumed), 40 minutes
to measurement and screening, and the rest to the patch audit, the build, the gate and this report.


---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
