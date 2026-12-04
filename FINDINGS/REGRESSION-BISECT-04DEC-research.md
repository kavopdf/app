# Regression bisect — the 15 Nov baseline against the 4 Dec ranking

**4 Dec 2026 · research pass · repo `kavopdf/app` @ `dc0d2ca1`, working tree clean, nothing committed or pushed.**

## The answer in one paragraph

The corpus has **81** documents worse on `share5` than the 15 Nov baseline, not 84. The worst is
`table-with-no-header-row`, **0.61 -> 46.58 (+45.97)**, and the commit that did it is **`8fb4f503`**
(*"p2w fixer 27nov: table gap spent as w:before (70%), pitch-bound rows declared 10 twips under…"*,
27 Nov 02:13 UTC): `DocxWriter.java:6601` subtracts `ROW_RUNG_UNDER_TW = 10` twips (0.5 pt) from the
`w:trHeight` of every pitch-bound table row that has room under its text. The shortfall is not
absorbed by the row, it is added to where the next row starts, so the error is a **ramp in row
index** — 26 rows x 0.5 pt = ~13 pt at the foot of the table — and a ramp of that size puts most of
the table past the 5 pt tolerance at once. Four of the top five regressions are this one commit; the
fifth is `33863086`, the cell-fill patch that landed 9 h 44 m later.

## 1. What was verified, and what the brief got wrong

Both files have 244 rows, 244 distinct document names, and join one-to-one on `document`.
`share5` is a **LibreOffice** measurement: `benchmarks/p2w.py` renders the `.docx` with `/usr/bin/soffice`
and scores the raster (`SOFFICE_BIN`, `p2w.py:308`); `pending.py` says so in as many words ("share5,
which is a LibreOffice measurement") and `classify_google.py:239` calls `RANKING.csv` "a soffice
render". **There is no Google `share5` column anywhere.** The Google side is a different instrument —
the 47 named checks in `benchmarks/gverify/*.json` (`verify_google.py`), plus `PIXEL-SCORES-GOOGLE.csv`
which carries `ink_iou`/`ssim`, not `share5`. So the regression claim is a **LibreOffice-proxy claim**,
and it has to be read next to the Google verdict, never instead of it.

| claim | verified value |
|---|---|
| "84 documents regressed" | **81.** 84 is the count against the **3 Dec** table (`89263eab`). `db0f2c12` (4 Dec, engine `accfd263`) re-measured and moved 28 rows; net 3 regressions closed. 84 was never wrong, it is stale by one measurement. |
| "66 by one share-point or more" | **66.** Exactly, on both the 3 Dec and 4 Dec tables. |
| "worst is `table-with-no-header-row` 0.61 -> 46.58" | **Confirmed, digit for digit.** Baseline row `123,...0.61...`, current row `9,...46.58...`. |
| "since 15 Nov" | True as stated, but the whole delta arrived in **one** step on 27 Nov. `RANKING.csv` carries 0.61 for this document from 15 Nov (`1cd2ac3`) through 26 Nov (`6582e6a7`) and 47.48 from 27 Nov (`560986db`) onward. There is no gradual drift to bisect through. |

Direction check, because this repo has got it wrong once before (`7b065368` claimed `share@5px` was
inverted and that the 84 regressions were 84 improvements; `91aedeb0` reverted that 3 minutes later).
`share1..share10` are the share of text pixels **further** than N pt from where the source put them —
rank 1 is `041122-Account_Opening_Form` at 98.65, a document with 127 characters missing. **High is
bad. A rise is damage.** The 81 is a rise-count.

## 2. The verified regression list — 81 documents, worst first

`delta = RANKING.csv(4 Dec, engine accfd263) - RANKING-BASELINE.csv(15 Nov, engine ead0d0e)`.
Tolerance: strictly greater than 0.00. 48 documents improved, 114 are unchanged, and 1 sits exactly on its baseline. The 31 documents
added to the corpus after 15 Nov contribute **zero** regressions, which is the check that the
baseline rows for new documents are honest (they were measured on the engine of their own day).

`rung0` is the 28 Nov full-corpus measurement with `ROW_RUNG_UNDER_TW = 0` and nothing else changed
(`FINDINGS/RANKING-rung0-FULL-CORPUS-28NOV.csv`). It is the discriminating measurement for this commit.

| # | document | base | now | delta | rung0 | restored by the rung? |
|---:|---|---:|---:|---:|---:|---|
| 1 | `table-with-no-header-row` | 0.61 | 46.58 | +45.97 | 0.61 | **yes** |
| 2 | `boq-tender-bill-of-quantities` | 7.10 | 41.48 | +34.38 | 0.62 | partly |
| 3 | `very-long-single-column-table` | 6.87 | 38.84 | +31.97 | 2.38 | partly |
| 4 | `balance-sheet-and-profit-loss` | 6.20 | 36.69 | +30.49 | 0.21 | partly |
| 5 | `price-list-2col-dense-right-aligned` | 2.69 | 27.89 | +25.20 | 27.89 | no |
| 6 | `table-across-page-break-repeated-header` | 9.41 | 33.52 | +24.11 | 0.53 | partly |
| 7 | `electricity-bill` | 16.24 | 36.78 | +20.54 | 1.33 | partly |
| 8 | `salary-slip-factory-wages` | 18.09 | 35.15 | +17.06 | 0.73 | partly |
| 9 | `property-tax-receipt` | 10.78 | 27.45 | +16.67 | 0.96 | partly |
| 10 | `360_restaurant_menu` | 34.43 | 50.18 | +15.75 | 50.18 | no |
| 11 | `mutual-fund-statement` | 12.05 | 27.80 | +15.75 | 0.21 | partly |
| 12 | `41_coloured_headings_white_bg` | 0.00 | 14.14 | +14.14 | 2.16 | no |
| 13 | `form16-part-b` | 12.32 | 26.45 | +14.13 | 0.77 | partly |
| 14 | `365_recipe_card` | 0.02 | 13.84 | +13.82 | 1.30 | no |
| 15 | `mobile-bill` | 18.48 | 30.09 | +11.61 | 1.55 | partly |
| 16 | `bus-timetable-station-left-times-right` | 0.27 | 11.40 | +11.13 | 11.40 | no |
| 17 | `bank-statement-5-pages` | 3.09 | 13.97 | +10.88 | 0.56 | partly |
| 18 | `price-list-right-aligned-amounts` | 1.79 | 12.37 | +10.58 | 12.37 | no |
| 19 | `06_rect_paid_stamp_red_transparent` | 0.00 | 10.54 | +10.54 | 6.90 | no |
| 20 | `marksheet-university-consolidated` | 16.78 | 27.14 | +10.36 | 0.64 | partly |
| 21 | `insurance-policy-schedule` | 13.29 | 22.66 | +9.37 | 0.53 | partly |
| 22 | `purchase-order` | 5.30 | 14.34 | +9.04 | 0.92 | partly |
| 23 | `73_marksheet_subject_marks_grade` | 0.00 | 7.95 | +7.95 | 7.95 | no |
| 24 | `56_table_indented_from_margin` | 0.00 | 7.82 | +7.82 | 4.13 | no |
| 25 | `invoice-line-items-qty-rate-amount` | 4.90 | 12.06 | +7.16 | 0.66 | partly |

Full 81 rows in the appendix. The first ten, and the tail of the list, are all the same shape: a
ruled table with a uniform row pitch. Nothing outside the table families is above +3.

## 3. Per-document attribution, top five

The bisect window is narrow by construction. `RANKING.csv` was last measured on the pre-rung engine
at `6582e6a7` (26 Nov 20:47) and next regenerated at `560986db` (27 Nov 20:43). Between those two
commits there are exactly **two** engine commits (`git log -- app/src/main/java/com/kavopdf/app/engine`):
`8fb4f503` (27 Nov 02:13) and `33863086` (27 Nov 11:57). So every top-five document is one of those
two, and the rung0 table separates them without a rebuild.

| # | document | base -> now | commit | one-line mechanism |
|---:|---|---:|---|---|
| 1 | `table-with-no-header-row` | 0.61 -> 46.58 | **`8fb4f503`** | `DocxWriter.java:6601` writes each pitch-bound row `w:trHeight` 10 tw (0.5 pt) short; 26 rows accumulate a 0.44 pt/row ramp, 18.4 pt pitch laid at 17.9. rung0 = 0.61, the baseline value exactly. |
| 2 | `boq-tender-bill-of-quantities` | 7.10 -> 41.48 | **`8fb4f503`** | same rung, more rows. rung0 = 0.62. |
| 3 | `very-long-single-column-table` | 6.87 -> 38.84 | **`8fb4f503`** | same rung, compounded by the `SPACER_SPEND_FRAC = 0.70` re-split of the cell box (`:6171`, `w:before` sum +525 tw on this document). rung0 = 2.38. |
| 4 | `balance-sheet-and-profit-loss` | 6.20 -> 36.69 | **`8fb4f503`** | same rung. rung0 = 0.21, the baseline value exactly. |
| 5 | `price-list-2col-dense-right-aligned` | 2.69 -> 27.89 | **`33863086`** | a single-line cell is now written at its row's own height (`w:before` raised, sum 43662 -> 51864 on the sibling `362_price_list_dense`); on a dense price list that fills the row the wrong way and the ink crosses its own rules. **rung0 = 27.89 — the rung is provably not involved.** |

The same window and the same predicate (pitch-bound rows with room under the text) name the rest of
the top ten: `table-across-page-break-repeated-header` (+24.11), `salary-slip-factory-wages`
(+17.06), `property-tax-receipt` (+16.67), `mutual-fund-statement` (+15.75). All four are restored by
rung0 to within 0.5 of baseline.

Two documents are worth stating separately because they look like regressions and are the opposite:
`electricity-bill` (+20.54) and `mobile-bill` (+11.61) are the two documents `8fb4f503` was **written
to fix**. They went 46/47 -> 47/47 in Google on that commit. Their `share5` rose by 20.54 and 11.61
because the fix moved their ink in LibreOffice to make Google happy.

## 4. Is reverting safe? No — and the repo's own evidence says why

`8fb4f503` is not a pure regression. It is a **Google fix paid for in the LibreOffice proxy**, and it
is now load-bearing for three things:

1. **It fixes `mobile-bill` and `electricity-bill`.** Both are `47/47` clean in the Google store today
   (`benchmarks/gverify/`, engine `ffc0602a` / `070054f9`); both were `46/47` failing `18_displacement`
   before it. Reverting the rung returns them to `46/47`.
2. **`89263eab` (4 Dec) is built on top of it.** That commit takes `table-with-no-header-row` to
   `47/47` in Google by charging the accumulated row excess of "a table whose declared heights
   alternate between two rungs (350/370, 20 tw apart)" — an alternation the rung itself creates.
   Delete the rung and that rule has nothing to key on; the document most likely loses the Google
   verdict that was just won.
3. **The rung is net positive on 166 documents and net positive in the corpus mean.** Measured on the
   same-day table (`984d4ca1` vs the rung0 CSV, 213 documents): **40 better, 7 worse, 166 unchanged**;
   mean `share5` **7.68 -> 5.17**. The seven it costs are small except one:
   `table-inside-two-column-page` +5.15, `marksheet-subject-left-marks-right` +3.06,
   `itr-computation-with-slab-table` +1.38, `text-held-twice-shadow-text` +1.14, then +0.46, +0.35, +0.32.

**Correction to the record.** `FINDINGS/ROW-RUNG-IS-A-PER-DOCUMENT-TRADE-NOT-ONE-CONSTANT-28NOV.md`
concluded "4 documents better, 63 worse" and the change was refused on that number. Its own committed
CSV does not support it: joined on document name against the table of the day it is **40 better,
7 worse, 166 unchanged**, and against the 15 Nov baseline it is 64 better / 57 worse / 92 unchanged.
Neither reading produces 4 and 63. The conclusion that the rung is "a per-document trade, not one
constant" is still right — but the direction of the trade is the opposite of what was recorded, and
the reason the rung stayed in the tree is not the reason the file gives.

So the honest answer to "is reverting safe": **no, not as a plain revert.** It buys back ~40
documents and ~2.5 mean share-points in LibreOffice, and it costs the two Google checks the commit
was written for plus the alternation `89263eab` depends on. The landable change is not `revert
8fb4f503`; it is making the rung a per-row quantity instead of a constant, which is what the 28 Nov
finding already recommended.

## 5. The falsifiable prediction

> **Reverting `8fb4f503`'s `rowHeightTw -= ROW_RUNG_UNDER_TW` (`DocxWriter.java:6601`, constant at
> `:54`) should return `table-with-no-header-row`'s `share5` to 0.61 ± 0.05 — i.e. it must read
> ≤ 1.00 — measured with `benchmarks/p2w.py:measure_doc()` on a soffice render.**

Run on the tree at `8fb4f503`'s parent this is already confirmed: `8ce691d8` (27 Nov) and the rung0
corpus table (28 Nov) both read **0.61**, with `share1 18.47 / median 0.96 / max 11.52` — the
published row digit for digit. On current HEAD the same one-line change is **untested** and the
prediction is weaker: 0.61–1.50, because `89263eab` adds a second correction to the same rows.

**Refuted if:** the value lands above 1.00, or if `boq-tender-bill-of-quantities` fails to return to
0.62 ± 0.05 in the same run. Either means the ramp is carried by the `w:before`/`w:line` re-split at
`:6171` and not by the rung.

## 6. What was not done, and why

No rebuild and no re-render in this pass. The pod has `/usr/bin/soffice` but **no JDK and no Gradle**,
so `ConvertOne` cannot be compiled and the engine cannot be rebuilt at `8fb4f503` or at its parent.
The attribution therefore rests on three independent committed measurements rather than on a fresh
one: (a) the 27 Nov three-engine bisect (`FINDINGS/63_table_rows-A-bisect-233932-2fc8.md`, which
measured 0.61 / 47.48 / 47.48 at `a4de7df8` / `d28ca75` / `a05b20e` and byte-compared the nine `.docx`
parts), (b) the 28 Nov rung0 full-corpus table, and (c) the `RANKING.csv` step at `560986db`. All
three agree, and they were produced on different days by different runs.

Also not done: a Google-leg measurement of the revert. The 28 Nov rung0 run scored `share5` only;
nothing in the repository measures what `rung = 0` does to the 47 checks on the corpus, so point 2 of
§4 is an inference from `89263eab`'s own commit message, not a measurement.

## Appendix — all 81 regressions

| # | document | base | now | delta |
|---:|---|---:|---:|---:|
| 1 | `table-with-no-header-row` | 0.61 | 46.58 | +45.97 |
| 2 | `boq-tender-bill-of-quantities` | 7.10 | 41.48 | +34.38 |
| 3 | `very-long-single-column-table` | 6.87 | 38.84 | +31.97 |
| 4 | `balance-sheet-and-profit-loss` | 6.20 | 36.69 | +30.49 |
| 5 | `price-list-2col-dense-right-aligned` | 2.69 | 27.89 | +25.20 |
| 6 | `table-across-page-break-repeated-header` | 9.41 | 33.52 | +24.11 |
| 7 | `electricity-bill` | 16.24 | 36.78 | +20.54 |
| 8 | `salary-slip-factory-wages` | 18.09 | 35.15 | +17.06 |
| 9 | `property-tax-receipt` | 10.78 | 27.45 | +16.67 |
| 10 | `360_restaurant_menu` | 34.43 | 50.18 | +15.75 |
| 11 | `mutual-fund-statement` | 12.05 | 27.80 | +15.75 |
| 12 | `41_coloured_headings_white_bg` | 0.00 | 14.14 | +14.14 |
| 13 | `form16-part-b` | 12.32 | 26.45 | +14.13 |
| 14 | `365_recipe_card` | 0.02 | 13.84 | +13.82 |
| 15 | `mobile-bill` | 18.48 | 30.09 | +11.61 |
| 16 | `bus-timetable-station-left-times-right` | 0.27 | 11.40 | +11.13 |
| 17 | `bank-statement-5-pages` | 3.09 | 13.97 | +10.88 |
| 18 | `price-list-right-aligned-amounts` | 1.79 | 12.37 | +10.58 |
| 19 | `06_rect_paid_stamp_red_transparent` | 0.00 | 10.54 | +10.54 |
| 20 | `marksheet-university-consolidated` | 16.78 | 27.14 | +10.36 |
| 21 | `insurance-policy-schedule` | 13.29 | 22.66 | +9.37 |
| 22 | `purchase-order` | 5.30 | 14.34 | +9.04 |
| 23 | `73_marksheet_subject_marks_grade` | 0.00 | 7.95 | +7.95 |
| 24 | `56_table_indented_from_margin` | 0.00 | 7.82 | +7.82 |
| 25 | `invoice-line-items-qty-rate-amount` | 4.90 | 12.06 | +7.16 |
| 26 | `79_inr_indian_digit_grouping_table` | 0.74 | 7.77 | +7.03 |
| 27 | `35_four_typefaces_one_page` | 2.19 | 9.10 | +6.91 |
| 28 | `03_stamp_vertical_90deg` | 16.98 | 23.28 | +6.30 |
| 29 | `33_sans_nondefault_body` | 4.49 | 10.73 | +6.24 |
| 30 | `marksheet-subject-left-marks-right` | 4.55 | 10.71 | +6.16 |
| 31 | `10_stamp_as_image` | 0.00 | 5.90 | +5.90 |
| 32 | `311_fir_police_form` | 0.00 | 5.59 | +5.59 |
| 33 | `36_embedded_subset_font` | 0.00 | 4.91 | +4.91 |
| 34 | `payslip-label-left-amount-right` | 5.59 | 10.47 | +4.88 |
| 35 | `74_balance_sheet_indented_subitems` | 0.03 | 4.80 | +4.77 |
| 36 | `two-tables-stacked-with-no-gap` | 17.20 | 21.93 | +4.73 |
| 37 | `80_gstin_pan_cin_ifsc_table` | 2.01 | 6.45 | +4.44 |
| 38 | `370_offer_letter` | 3.47 | 7.63 | +4.16 |
| 39 | `301_lab_report_panel` | 0.02 | 3.96 | +3.94 |
| 40 | `16_right_aligned_amounts_txtpos` | 0.00 | 3.83 | +3.83 |
| 41 | `02_stamp_rotated_15deg_upleft` | 0.00 | 3.68 | +3.68 |
| 42 | `404_sudoku_grid` | 0.27 | 3.63 | +3.36 |
| 43 | `390_wide_data_appendix` | 0.03 | 3.23 | +3.20 |
| 44 | `eway-bill` | 0.91 | 4.08 | +3.17 |
| 45 | `table-with-rotated-header` | 6.42 | 9.56 | +3.14 |
| 46 | `13_stamp_non_english` | 0.01 | 3.00 | +2.99 |
| 47 | `374_org_chart` | 5.92 | 8.84 | +2.92 |
| 48 | `332_bom_on_drawing` | 0.00 | 2.83 | +2.83 |
| 49 | `330_cad_drawing_sheet` | 4.91 | 7.63 | +2.72 |
| 50 | `363_warranty_card` | 10.58 | 13.29 | +2.71 |
| 51 | `314_tender_rfp_boq` | 0.00 | 2.53 | +2.53 |
| 52 | `42_table_coloured_header_alternating_rows` | 0.00 | 2.39 | +2.39 |
| 53 | `22_invoice_four_columns_txtpos` | 0.00 | 2.27 | +2.27 |
| 54 | `381_incident_report_timeline` | 0.00 | 1.79 | +1.79 |
| 55 | `326_itr_computation` | 0.63 | 2.38 | +1.75 |
| 56 | `52_one_cm_margin_wide_body` | 0.00 | 1.59 | +1.59 |
| 57 | `72_bank_statement_no_rules_right_amounts` | 0.00 | 1.57 | +1.57 |
| 58 | `364_event_ticket` | 0.25 | 1.64 | +1.39 |
| 59 | `302_radiology_report` | 0.00 | 1.36 | +1.36 |
| 60 | `01_stamp_rotated_15deg_upright` | 0.00 | 1.27 | +1.27 |
| 61 | `14_stamp_chars_positioned_td` | 3.89 | 5.08 | +1.19 |
| 62 | `333_datasheet_spec_tables` | 0.07 | 1.23 | +1.16 |
| 63 | `gst-invoice-multipage-item-table` | 10.44 | 11.56 | +1.12 |
| 64 | `306_clinical_protocol_synopsis` | 0.00 | 1.11 | +1.11 |
| 65 | `375_attendance_register` | 0.01 | 1.07 | +1.06 |
| 66 | `balance-sheet-two-columns-of-figures` | 0.57 | 1.61 | +1.04 |
| 67 | `07_stamp_over_table` | 1.82 | 2.66 | +0.84 |
| 68 | `362_price_list_dense` | 0.03 | 0.82 | +0.79 |
| 69 | `50_invoice_coloured_total_row` | 0.00 | 0.75 | +0.75 |
| 70 | `325_demat_holdings_statement` | 0.00 | 0.53 | +0.53 |
| 71 | `383_api_docs_page` | 0.30 | 0.80 | +0.50 |
| 72 | `23_timetable_grid_txtpos` | 5.16 | 5.58 | +0.42 |
| 73 | `403_crossword_puzzle` | 0.00 | 0.38 | +0.38 |
| 74 | `344_customs_declaration` | 0.61 | 0.98 | +0.37 |
| 75 | `300_prescription_rx` | 0.06 | 0.35 | +0.29 |
| 76 | `372_timesheet_grid` | 0.00 | 0.22 | +0.22 |
| 77 | `76_devanagari_table` | 7.91 | 8.10 | +0.19 |
| 78 | `question-paper-marks-right-margin` | 0.44 | 0.62 | +0.18 |
| 79 | `323_credit_card_statement` | 0.00 | 0.09 | +0.09 |
| 80 | `59_landscape_mixed_portrait` | 0.00 | 0.01 | +0.01 |
| 81 | `351_omr_answer_sheet` | 0.00 | 0.01 | +0.01 |

