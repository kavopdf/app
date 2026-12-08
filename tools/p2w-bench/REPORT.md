# Fixer report - 2026-12-08 12:55

```
# P2W Fixer - Run Report

**08 Dec 2026 · slot 12:55 → running IST · 15 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **4** documents - one class fix finishes each outright |
| 2 checks from clean | 3 documents |
| 3 or more | 47 documents |

## Progress

| Check-instances passing | **2061** of 2322 (88.8%) on 54 documents |
| Check-instances still failing | **261** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       0 clean of 53 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       0 clean of 54 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **67** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+14.13%** — mean 6.71 → 5.77 |
| Regressions | **61** (a rise over 0.05 on share5) — price-list-2col-dense-right-aligned, salary-slip-factory-wages, 360_restaurant_menu |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **54** re-measured on this engine - **0** of the 54 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **190** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **42** — improved, not fixed |
| Classes solved | 0 of 28 clear — 28 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> **One patch was measured, twice, and neither variant could be committed - and the reason is a real
> construct, not a dead end.**
>
> The row was `regression:41_coloured_headings_white_bg` (item 1 of `pending.py`, attempt 5 of 5). Its
> Google state at HEAD was 36/42: `01_page_count` 1->2, `23_line_pitch` 18.0 -> 23.7, plus
> `18_displacement`, `32_stroke_lines`, `44_header_footer`, `55_orientation_mix`. The running footer sat
> alone on page 2.
>
> The construct: `DocxWriter` declares every flowed line as a **hairline** (`HAIRLINE_EM = 0.069`, so
> `w:line="13"` = 0.65 pt on a 13 pt run) and solves the pitch in that hairline. Google lays the run's
> own line box - measured on this document, 15.3 pt for a 13 pt run, ~1.18 em. So
> `LINE_BASE * (real box - hairline)` of every advance is never paid, and it compounds: the drift on
> this one sheet is +11.7 pt at the first line, +148.4 pt at the last body line, and the footer goes off
> the paper.
>
> **Variant A** - declare the line as the box the renderer lays (`LINE_FACTOR` = 1.15 em). Google:
> **36/42 -> 41/42, page count 2 -> 1**, only `18_displacement` left. The full-corpus gate refused it on
> `google-safe`, not on `share5`: no document got worse in LibreOffice, but
> `marksheet-subject-left-marks-right` went 5 -> 9 `w:drawing` and
> `report-2col-table-spanning-both-columns` 2 -> 35 - overflow discharged as anchored text boxes, a
> construct Google does not honour. That refusal is correct.
>
> **Variant B** - keep the hairline declared, use the natural box only in the placement arithmetic.
> Google: **37/42**, `23_line_pitch` fixed, page count still 2. The page count needs the declaration, not
> only the arithmetic.
>
> So the answer this run buys is precise: **the hairline line box is the page-count regression on 41, and
> the guard that would let it land is in `fitPage` / `BREAK_WHEN_UNFITTABLE`, not in the box.** The two
> victims are named and the next question is one `-Dp2w.debugFlow` run away. Written up in
> `tools/p2w-bench/FINDINGS/08DEC-HAIRLINE-LINE-BOX-IS-THE-PAGE-COUNT-REGRESSION-fixer.md`.

### The run before this one said

> Two patches were in hand and neither landed.
>
> The first was the 07 Dec costed attempt 2, `deficitTw <= 84` on the cell fill. It is refuted on
> evidence: the 07 Dec finding costs it on the reading that `360_restaurant_menu` triggers at 90-98 tw,
> and dumped from the engine's own guard on today's tree 360 triggers at 40 / 71 / 73 / 74 / 85. The
> 90-98 population no longer exists, so the bound excludes two cells of 360 and nothing else. Full
> corpus, 244 converted and 243 scored: 1 better, 4 worse, 238 unchanged.
>
> The second was the cell fill carried in `w:after` instead of `w:before`, and it is worth 15 documents.
> `before + LINE_BASE*box` is the baseline's distance from the row's top edge, so `before = rowHeight -
> box` does not fill the row, it parks the cell's text at the foot and discards the page's measured
> baseline. `w:after` adds the same twips to the content height, which is what the row is laid at, and
> adds nothing to the baseline. Measured on a 17-document probe, one JVM each: 15 better, 1 worse.
> price-list-2col 27.89 to 2.69, bus-timetable 11.40 to 0.27, payslip 10.47 to 0.39, 35_four 9.10 to
> 2.22, 73_marksheet 7.95 to 0.00, 79_inr 7.77 to 0.78, 74_balance 4.80 to 0.03, 16_right 3.83 to 0.00,
> 362 0.82 to 0.03, 36 4.91 to 0.00, 33_sans 10.73 to 4.73, 75_merged 26.77 to 13.72, 370 7.63 to 6.94,
> 360 50.18 to 43.75.
>
> `regress.py --check` refuses it on one document: `68_journal_wide_table_spanning` 5.29 to 9.60.
>
> No per-cell shape separates 68 from the rest. Its cells are rowTw=380 before=295 box=11 deficit=74,
> identical to 16's second population (before=294 box=12 deficit=74) and to 360's (before=294/295
> box=31/33 deficit=73/74), and the fill helps those two and hurts 68. What separates them is structure:
> 68's table spans pages, so its row heights are a sum that has to be exact, where a single-page table
> can lean on the page's own baseline. That is one guard for the next run.
>
> `365_recipe_card` was pinned separately and is a different construct: instrumented, its 12 rows are
> rung rows (rowH=300 pitch=300 laidShort=300 rungRepairs=true), and with the rung off it returns to
> 0.02 exactly, the whole +13.82. The rung is not revertible - ROW_RUNG_UNDER_TW = 0 is 4 better and 63
> worse corpus-wide - and this run re-confirmed 4 of those 63 (79_inr, 35_four, bus-timetable, 362) at
> their exact published values. The `w:after` patch does not touch 365 at all.
>
> Four attempts were made on three rows: 79_inr 2 of 5, 35_four 1 of 5, 365_recipe 1 of 5. No row
> closed, none was skipped, 277 remain.
>
>
>
>
>
>
>
> Row 1 of `pending.py` was worked to its fourth attempt of five, and the patch that fixes it was
> built, converted over all 244 documents, scored on all 243, compared against HEAD, and refused.
> It is committed as a finding (`9269cb2e1`), not as an engine change. The engine change was
> reverted; `regress.py --check` passes on the tree as pushed.
>
> The patch was the removal of `accfd263`'s pitch-rung relaxation in `DocxWriter.java`. It does
> exactly what it was aimed at and then some: row 1's document falls 14.14 to 2.16, pending row 2's
> `365_recipe_card` falls 13.84 to 1.30, `marksheet-subject-left-marks-right` falls 10.71 to 2.15.
> Eleven documents improve. Fifteen rise, and two of them were **clean** and stopped being clean -
> `06_rect_paid_stamp_red_transparent` 0.00 to 6.90 and `30_mixed_font_sizes_one_baseline_txtpos`
> 0.00 to 1.90. `71_invoice_space_aligned_no_rules` rises 14.32 to 26.99. Mean share5 over the 243
> compared is flat: 5.765 to 5.772.
>
> So the relaxation is load-bearing, and there is no discriminator in the code between the ten-row
> table that needs it and the ten-row table it damages. The instrument already records the quantity
> that separates them - `benchmarks/DISP-TABLE.csv` `lo_per_row_growth_pt` is 1.74 for
> `71_invoice_space_aligned_no_rules` and 0.13 for `41_coloured_headings_white_bg` - but the engine
> has no equivalent input and the next attempt must compute one from `rowEdge`, not from a CSV.
> `06_rect_paid_stamp_red_transparent` (growth 0.12) is the control that kills a row count as the
> discriminator.
>
> A second, separate defect was proved and not yet tried: `ROW_RUNG_MAX_ROWS = 10` is derived from a
> unit error. Its docstring says the metric scores a pixel wrong at 5 pt; the tolerance is 5 **px**,
> which at 150 DPI is 2.4 pt, so the budget is 4 rows, not 10. Ten runged rows accumulate 5.0 pt =
> 10.4 px at the foot of the table, which is exactly `41`'s `max_pt 4.80` and `365`'s `max_pt 5.28`.
> Changing the constant was not attempted because it would also refuse the rung on `71`, which this
> attempt has just shown needs it.
>
>
>
>
>
>
> **The patch was built, measured on the whole corpus and refused — see "The patch in hand" below.**
>
>
>
>
> The largest regression construct in the repo was taken apart this run and came back one document short.
>
> The construct is `33863086`'s cell fill - a single-line cell's `w:before` raised to the row's foot so
> that Google, which drops `w:trHeight`, lays the row at its declared height. In any renderer that
> honours `w:trHeight` as a floor the row keeps its height and only the text moves, which is a
> displacement the page never drew. The 07 Dec finding measured it at 43 documents damaged and 9
> repaired and handed forward one build: the share/8 guard and the `w:after` + `w:trHeight -= deficit`
> mechanism together.
>
> Five builds, each compiled (34-36 s) and each measured with the new `tools/p2w-bench/measure1.py` -
> one document, converted by the engine in the tree, rendered and scored against its source PDF:
>
> * **A** (share/8 + the mechanism): price-list 27.89 -> 2.69, bus-timetable 11.40 -> 0.27, 75_merged
> 26.77 -> 7.62, newsletter-3col 0.33 -> 0.20, but 370_offer 8.58 and 68_journal 12.09. The guard and
> the mechanism reach the SAME population, so combining them gives away what the raise was doing.
> * **B** (quarter bound, split at an eighth - repay below the text when the shortfall is at most 1/8 of
> the row, keep the old raise when it is more): five documents improve, three to their 15 Nov baseline
> to the hundredth; 68_journal and 370_offer are recovered to HEAD exactly; six unchanged; **one
> rises** - marksheet-subject-left-marks-right 10.71 -> 11.84.
> * **C/D/E** (`rowParts == 1`, `parasAt(r,c).size() < 2`, `!cellPlaced`): each loses every win and
> keeps the rise. The winners are multi-paragraph cells placed from a measured baseline, which is
> exactly the shape of the one document that refuses.
>
> `regress.py` refuses any rise (`c > pv + 1e-9`, no tolerance), so build B is unlanded and kept as a
> patch. A `p2w.celldebug` dump of the three cells settles that the difference is not geometric: all
> three are single-paragraph, placed, with a deficit between a seventh and a fifth of the row; the raise
> moves price-list's text 2.0 pt, bus-timetable's 2.9 pt and marksheet's 1.4 pt, and it is right for the
> smallest move and wrong for the two larger ones. The next attempt is not another guard - it is
> settling whether `yOf()`'s baseline is right for that document, which is a model question.
>
> Two rows were also taken off the construct by measurement: salary-slip-factory-wages (row 1 of
> `pending.py`, 35.15) and 41_coloured_headings_white_bg (14.14) are identical under every build,
> including deletion. And rows 3 and 4 now have their cause measured rather than attributed: at
> `89263eab` they read 2.16 and 1.30, so `accfd263` alone is worth +11.98 and +12.54.
>
>
>
> **Row 1 of `pending.py` was worked. One patch was built, measured on the whole corpus, and refused by the
> gate. Nothing was kept. One finding was committed and pushed (`2856cbe14`).**
>
> Accounts share 17% of their significant words - a different account (the cut is 50%).

Accounts share 12% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **52 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 12:55 → running · 15 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 36 |
| Longest silence | **10.7 min** — from 12:56:26, after `attempt.py: recording an attempt` |
| Silences over 2 min | 1 |
| Time with no tool call | **10 min of 15 = 71%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `##` |
| build - compiling the engine | **2 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.16 | -51.66 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |
| `two-tables-stacked-with-no-gap` | 17.20 | 0.77 | -16.43 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 276 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
