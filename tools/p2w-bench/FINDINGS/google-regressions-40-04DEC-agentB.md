# Are the 84 share5 "regressions" real in Google?

Read-only investigation of `/scratch/work/CS` (github.com/kavopdf/app), 04 Dec 2026.

## The store

Google check verdicts live in **`benchmarks/gverify/<document>.json`** — one file per document, written by
`tools/p2w-bench/gverify.py` (`RES = benchmarks/gverify`) and `tools/p2w-bench/refresh-google.py`
(`RES = benchmarks/gverify`). `tools/p2w-bench/verify_google.py` is the scorer that produces them;
`classify_google.py` and `score-slice.py` only read them.

Fields used, verbatim from the JSON:

- `engine` — `sha256(name + bytes of every engine/*.java except TxtWriter.java)[:16]`
  (`regress.engine_fingerprint("docx")`, regress.py:108-121), stamped at measurement time
- `at` — ISO-8601 timestamp of the measurement (present on 195 of 244 files; the 49 without it are
  older `source`/`render`-shaped records)
- `passed`, `total`, `failed[]` — the Google check verdict; `failed` names the checks that failed
- `status` — `ok` / `SKIPPED` for the few records that carry it

**The store keeps no history.** Each file holds only the most recent verdict. The history is in **git**:
each commit that re-measured a document rewrites that file, so
`git log -- benchmarks/gverify/<doc>.json` plus `git show <commit>:benchmarks/gverify/<doc>.json`
gives every past verdict with its own `engine` and `at`. That is the source used here (159 commits touch
`benchmarks/gverify`).

`benchmarks/gverify-lo/` is the same schema for the LibreOffice render; `benchmarks/gverify-carrier-2008/`
is a 16-document side experiment on engine `462353f9` + a patch and was not used.

## Method

- 40 documents = the first 40 `[regression]` rows of `python3 tools/p2w-bench/pending.py` (66 regression
  rows exist; ordering is pending.py's own, by share5 delta).
- share5 from `benchmarks/RANKING-BASELINE.csv` (15 Nov) and `benchmarks/RANKING.csv` (current), column `share5`.
- "before the rung" = the **last** Google measurement whose `at` timestamp precedes the rung commit
  `8fb4f503` (2026-11-27 02:13:46 UTC). Cross-checked against commit ancestry
  (`git merge-base --is-ancestor <c> c11b57a8`, the rung's parent): both criteria pick the same
  measurement for all 40 documents (0 disagreements).
- "latest" = the most recent measurement in that document's history.
- Verdict compares the number of failing checks (`total - passed`) between the two; every document is
  measured on the same check universe before and after (42, 44 or 47 checks), so the counts are comparable.
- A second column isolates the rung itself: last pre-rung measurement vs the **first** post-rung
  measurement (27 Nov, engines `74a152e7` / `d28ca75`). Only `8fb4f503` touched `app/.../engine/`
  between 26 Nov 17:47 and the rung, so this window is as close to a clean A/B as the record allows.
- All 40 documents have a pre-rung Google measurement; none is unmeasured.

### Provenance caveat on the engine stamp

The `engine` stamp identifies the build, not a commit: it is a hash of the engine sources as they stood
when the measurement ran, which may include uncommitted edits. For 40 of the 80 before/latest stamps the
hash equals the fingerprint of the engine tree at the commit that recorded it; for the other 40 it does
not (e.g. the 26 Nov measurements carry `a4d8fca469bba636` while the tree at those commits hashes to
`a4de7df896875a39`). Timestamps, not hashes, are what place a measurement before or after the rung.

## Table

| # | document | share5 15 Nov | share5 now | Google before the rung (date, engine) | Google latest (date, engine) | verdict (latest vs before) | rung-window verdict (last pre-rung vs first post-rung) |
|---|---|---|---|---|---|---|---|
| 1 | boq-tender-bill-of-quantities | 7.10 | 41.48 | 45/47 — 2026-11-26, a4d8fca4 | 46/47 — 2026-12-04, ffc0602a | Google-better | neutral |
| 2 | very-long-single-column-table | 6.87 | 38.84 | 45/47 — 2026-11-26, 025fe9de | 43/47 — 2026-12-04, ffc0602a | Google-worse | worse |
| 3 | balance-sheet-and-profit-loss | 6.20 | 36.69 | 45/47 — 2026-11-26, 025fe9de | 45/47 — 2026-12-04, ffc0602a | Google-neutral | worse |
| 4 | price-list-2col-dense-right-aligned | 2.69 | 27.89 | 41/42 — 2026-11-26, a4d8fca4 | 41/42 — 2026-12-04, ffc0602a | Google-neutral | neutral |
| 5 | table-across-page-break-repeated-header | 9.41 | 33.52 | 46/47 — 2026-11-26, 025fe9de | 42/47 — 2026-12-04, ffc0602a | Google-worse | worse |
| 6 | 03_stamp_vertical_90deg | 16.98 | 34.38 | 37/44 — 2026-11-26, a4d8fca4 | 37/44 — 2026-12-04, ffc0602a | Google-neutral | better |
| 7 | property-tax-receipt | 10.78 | 27.45 | 44/47 — 2026-11-26, a4d8fca4 | 44/47 — 2026-12-04, ffc0602a | Google-neutral | better |
| 8 | 360_restaurant_menu | 34.43 | 50.18 | 38/42 — 2026-11-26, a4d8fca4 | 39/42 — 2026-12-04, ffc0602a | Google-better | neutral |
| 9 | mutual-fund-statement | 12.05 | 27.80 | 43/47 — 2026-11-26, 025fe9de | 42/47 — 2026-12-04, ffc0602a | Google-worse | worse |
| 10 | form16-part-b | 12.32 | 26.45 | 45/47 — 2026-11-26, 025fe9de | 44/47 — 2026-12-04, ffc0602a | Google-worse | worse |
| 11 | bus-timetable-station-left-times-right | 0.27 | 11.40 | 41/42 — 2026-11-26, a4d8fca4 | 41/42 — 2026-12-04, ffc0602a | Google-neutral | neutral |
| 12 | bank-statement-5-pages | 3.09 | 13.97 | 46/47 — 2026-11-26, 025fe9de | 42/47 — 2026-12-04, ffc0602a | Google-worse | worse |
| 13 | price-list-right-aligned-amounts | 1.79 | 12.37 | 39/42 — 2026-11-26, a4d8fca4 | 40/42 — 2026-12-04, ffc0602a | Google-better | neutral |
| 14 | marksheet-university-consolidated | 16.78 | 27.14 | 45/47 — 2026-11-26, a4d8fca4 | 46/47 — 2026-12-04, ffc0602a | Google-better | neutral |
| 15 | purchase-order | 5.30 | 14.34 | 44/47 — 2026-11-26, a4d8fca4 | 46/47 — 2026-12-04, ffc0602a | Google-better | neutral |
| 16 | 79_inr_indian_digit_grouping_table | 0.74 | 7.77 | 41/42 — 2026-11-26, a4d8fca4 | 41/42 — 2026-12-04, ffc0602a | Google-neutral | worse |
| 17 | 35_four_typefaces_one_page | 2.19 | 9.10 | 42/42 — 2026-11-26, a4d8fca4 | 40/42 — 2026-12-04, ffc0602a | Google-worse | worse |
| 18 | 06_rect_paid_stamp_red_transparent | 0.00 | 6.90 | 39/42 — 2026-11-26, a4d8fca4 | 38/42 — 2026-12-04, ffc0602a | Google-worse | neutral |
| 19 | 311_fir_police_form | 0.00 | 5.59 | 42/47 — 2026-11-26, a4d8fca4 | 43/47 — 2026-12-04, ffc0602a | Google-better | better |
| 20 | payslip-label-left-amount-right | 5.59 | 10.47 | 39/42 — 2026-11-26, a4d8fca4 | 39/42 — 2026-12-04, ffc0602a | Google-neutral | neutral |
| 21 | 74_balance_sheet_indented_subitems | 0.03 | 4.80 | 41/42 — 2026-11-26, a4d8fca4 | 41/42 — 2026-12-04, ffc0602a | Google-neutral | better |
| 22 | two-tables-stacked-with-no-gap | 17.20 | 21.93 | 46/47 — 2026-11-26, a4d8fca4 | 46/47 — 2026-12-04, ffc0602a | Google-neutral | neutral |
| 23 | 80_gstin_pan_cin_ifsc_table | 2.01 | 6.45 | 36/42 — 2026-11-26, a4d8fca4 | 35/42 — 2026-12-04, ffc0602a | Google-worse | neutral |
| 24 | 56_table_indented_from_margin | 0.00 | 4.13 | 39/42 — 2026-11-26, a4d8fca4 | 40/42 — 2026-12-04, ffc0602a | Google-better | neutral |
| 25 | 02_stamp_rotated_15deg_upleft | 0.00 | 3.68 | 39/42 — 2026-11-26, a4d8fca4 | 38/42 — 2026-12-04, ffc0602a | Google-worse | worse |
| 26 | 22_invoice_four_columns_txtpos | 0.00 | 3.49 | 42/42 — 2026-11-26, a4d8fca4 | 40/42 — 2026-12-04, ffc0602a | Google-worse | worse |
| 27 | 59_landscape_mixed_portrait | 0.00 | 3.47 | 42/42 — 2026-11-26, a4d8fca4 | 40/42 — 2026-12-04, ffc0602a | Google-worse | worse |
| 28 | 404_sudoku_grid | 0.27 | 3.63 | 43/47 — 2026-11-26, a4d8fca4 | 43/47 — 2026-12-04, ffc0602a | Google-neutral | neutral |
| 29 | 406_passport_mrz_page | 3.45 | 6.79 | 40/42 — 2026-11-26, a4d8fca4 | 38/42 — 2026-12-04, ffc0602a | Google-worse | worse |
| 30 | 390_wide_data_appendix | 0.03 | 3.23 | 43/47 — 2026-11-26, a4d8fca4 | 44/47 — 2026-12-04, ffc0602a | Google-better | neutral |
| 31 | eway-bill | 0.91 | 4.08 | 45/47 — 2026-11-26, a4d8fca4 | 46/47 — 2026-12-04, ffc0602a | Google-better | neutral |
| 32 | table-with-rotated-header | 6.42 | 9.56 | 42/47 — 2026-11-26, a4d8fca4 | 43/47 — 2026-12-04, ffc0602a | Google-better | neutral |
| 33 | 13_stamp_non_english | 0.01 | 3.00 | 35/42 — 2026-11-26, a4d8fca4 | 35/42 — 2026-12-04, ffc0602a | Google-neutral | neutral |
| 34 | 374_org_chart | 5.92 | 8.84 | 41/42 — 2026-11-26, a4d8fca4 | 39/42 — 2026-12-04, ffc0602a | Google-worse | worse |
| 35 | 332_bom_on_drawing | 0.00 | 2.83 | 43/47 — 2026-11-26, a4d8fca4 | 42/47 — 2026-12-04, ffc0602a | Google-worse | worse |
| 36 | 363_warranty_card | 10.58 | 13.29 | 40/42 — 2026-11-26, a4d8fca4 | 41/42 — 2026-12-04, ffc0602a | Google-better | neutral |
| 37 | 42_table_coloured_header_alternating_rows | 0.00 | 2.39 | 40/42 — 2026-11-26, a4d8fca4 | 40/42 — 2026-12-04, ffc0602a | Google-neutral | better |
| 38 | 30_mixed_font_sizes_one_baseline_txtpos | 0.00 | 1.90 | 40/42 — 2026-11-26, a4d8fca4 | 40/42 — 2026-12-04, ffc0602a | Google-neutral | better |
| 39 | 38_faux_bold_italic_synthesised | 0.01 | 1.86 | 40/42 — 2026-11-26, a4d8fca4 | 39/42 — 2026-12-04, ffc0602a | Google-worse | worse |
| 40 | 314_tender_rfp_boq | 0.00 | 1.59 | 42/47 — 2026-11-26, a4d8fca4 | 43/47 — 2026-12-04, ffc0602a | Google-better | better |

## Totals (of 40)

| verdict, latest vs last pre-rung | count |
|---|---|
| Google-worse | 15 |
| Google-neutral | 13 |
| Google-better | 12 |
| no pre-rung Google measurement | 0 |

| verdict, last pre-rung vs first post-rung (the rung window) | count |
|---|---|
| worse | 15 |
| neutral | 18 |
| better | 7 |

84 documents have a share5 higher than the 15 Nov baseline (`benchmarks/RANKING.csv` vs
`benchmarks/RANKING-BASELINE.csv`, column `share5`, 243 common documents). `pending.py` prints 66 of them
as `[regression]` rows; the other 18 are reported separately as closed by a measurement.
Of the top 40, 12 are now **better** in Google than before the rung and 13 unchanged.

## The 15 that are worse, and what they gained

- **very-long-single-column-table** — before: 18_displacement, 60_text_column_right_edge; latest: 04_chars_missing, 18_displacement, 27_text_off_page, 44_header_footer; newly failing: 04_chars_missing, 27_text_off_page, 44_header_footer
- **table-across-page-break-repeated-header** — before: 18_displacement; latest: 04_chars_missing, 18_displacement, 27_text_off_page, 44_header_footer, 60_text_column_right_edge; newly failing: 04_chars_missing, 27_text_off_page, 44_header_footer, 60_text_column_right_edge
- **mutual-fund-statement** — before: 18_displacement, 59_shape_anchor, 60_text_column_right_edge, 66_table_cell_width; latest: 18_displacement, 25_invisible_text, 27_text_off_page, 59_shape_anchor, 66_table_cell_width; newly failing: 25_invisible_text, 27_text_off_page
- **form16-part-b** — before: 18_displacement, 60_text_column_right_edge; latest: 04_chars_missing, 18_displacement, 27_text_off_page; newly failing: 04_chars_missing, 27_text_off_page
- **bank-statement-5-pages** — before: 18_displacement; latest: 18_displacement, 25_invisible_text, 27_text_off_page, 44_header_footer, 59_shape_anchor; newly failing: 25_invisible_text, 27_text_off_page, 44_header_footer, 59_shape_anchor
- **35_four_typefaces_one_page** — before: none; latest: 18_displacement, 59_shape_anchor; newly failing: 18_displacement, 59_shape_anchor
- **06_rect_paid_stamp_red_transparent** — before: 04_chars_missing, 13_text_colours, 35_rotation; latest: 04_chars_missing, 13_text_colours, 35_rotation, 46_text_crossing_rule; newly failing: 46_text_crossing_rule
- **80_gstin_pan_cin_ifsc_table** — before: 04_chars_missing, 17_matched_runs, 18_displacement, 44_header_footer, 45_char_accuracy, 59_shape_anchor; latest: 04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 44_header_footer, 45_char_accuracy, 59_shape_anchor; newly failing: 23_line_pitch
- **02_stamp_rotated_15deg_upleft** — before: 04_chars_missing, 13_text_colours, 35_rotation; latest: 04_chars_missing, 13_text_colours, 35_rotation, 46_text_crossing_rule; newly failing: 46_text_crossing_rule
- **22_invoice_four_columns_txtpos** — before: none; latest: 18_displacement, 46_text_crossing_rule; newly failing: 18_displacement, 46_text_crossing_rule
- **59_landscape_mixed_portrait** — before: none; latest: 18_displacement, 59_shape_anchor; newly failing: 18_displacement, 59_shape_anchor
- **406_passport_mrz_page** — before: 18_displacement, 60_text_column_right_edge; latest: 18_displacement, 26_text_overlap, 59_shape_anchor, 60_text_column_right_edge; newly failing: 26_text_overlap, 59_shape_anchor
- **374_org_chart** — before: 26_text_overlap; latest: 18_displacement, 26_text_overlap, 59_shape_anchor; newly failing: 18_displacement, 59_shape_anchor
- **332_bom_on_drawing** — before: 18_displacement, 26_text_overlap, 47_margins, 60_text_column_right_edge; latest: 18_displacement, 26_text_overlap, 47_margins, 59_shape_anchor, 60_text_column_right_edge; newly failing: 59_shape_anchor
- **38_faux_bold_italic_synthesised** — before: 04_chars_missing, 60_text_column_right_edge; latest: 04_chars_missing, 46_text_crossing_rule, 60_text_column_right_edge; newly failing: 46_text_crossing_rule

Newly failing checks across the 15: `59_shape_anchor` ×6, `27_text_off_page` ×5, `18_displacement` ×4,
`46_text_crossing_rule` ×4, `04_chars_missing` ×3, `44_header_footer` ×3, `25_invisible_text` ×2,
`60_text_column_right_edge`, `23_line_pitch`, `26_text_overlap` ×1 each.

## Step-to-step noise

Across all 696 consecutive same-universe measurement pairs in these 40 documents' histories, the change
in failing-check count is 0 for 555 pairs (80%), 1 for 88 (13%), 2 for 41, 3 for 5, 4 for 7. A one-check
move is ordinary engine-to-engine movement; a two-or-more-check move is not.

## What the numbers imply

The LibreOffice share5 list is a poor work list, but not because the damage is imaginary. Twelve of the
top 40 (30%) are *better* in Google now than before the rung and thirteen are unchanged — so 25 of the 40
"regressions" are documents the user's actual renderer does not see as worse, and working them in share5
order would spend the next runs on artefacts. The remaining 15 did lose Google checks, and the rung
window reproduces the same count (15 worse / 18 neutral / 7 better) between two builds one commit apart,
so the loss is not simply accumulated drift. But the composition of that loss is mixed: only 4 of the 15
newly fail `18_displacement`, the check that corresponds to share5's question, while the largest
contributors are `59_shape_anchor`, `27_text_off_page`, `46_text_crossing_rule` and `04_chars_missing` —
content-placement and anchor failures, not sub-point baseline drift, and several are single-check moves
inside the ±1 band the store shows between consecutive builds. So: the 84-document list overstates the
problem by roughly two thirds and mis-orders it — the honest work list is the ~15 that lost Google checks,
ranked by which check they lost, with the 4 that lost `18_displacement` at the front and the rest verified
once more before anyone spends a run on them.
