# STAGE 0 — per-document `share5` diff: current corpus vs the 15 Nov reference baseline

**Produced:** 5 Dec 2026 · repo `kavopdf/app` @ `f7876c5` (`claim: fixer takes the slot`) · working tree untouched.

**Files compared**

| role | path | rows | mean `share5` |
|:--|:--|--:|--:|
| current | `benchmarks/RANKING.csv` | 244 | **7.6548** |
| reference baseline (15 Nov) | `benchmarks/RANKING-BASELINE.csv` | 244 | **6.7140** |

Both files carry the same 21 columns; the document key column is `document` and the metric column is `share5`
(there are also `share1..share10`, `median_pt`, `p90_pt`, `max_pt`, `text_recall`, `chars_missing`, `worst_page`, `pages`).
Key sets are identical — 244 distinct names on each side, no duplicates, no orphans — so the join is one-to-one on `document`.

`benchmarks/RANKING.csv` is byte-identical in content to `tools/p2w-bench/FINDINGS/RANKING-04DEC-ea8e0248.csv`
(checked frame-to-frame; the only difference is the one unscored row below). The current table is therefore the
4 Dec measurement on engine `accfd263`; the baseline is the 15 Nov state on engine `ead0d0ef`.

## 0. What this metric is, and one thing it is not

* **Lower is better.** `share1..share10` are the share of text pixels further than N pt from where the source PDF put
  them; `share5` is that share at a 5 pt tolerance. A **rise is a regression**. (The repo has got this backwards once —
  `7b065368` claimed the 84 were improvements and was reverted 3 minutes later by `91aedeb0`.)
* **`share5` is a LibreOffice measurement of the `.docx` leg**, not a Google measurement and not a `.txt` measurement.
  `benchmarks/p2w.py` renders the converted `.docx` with `soffice` and scores the raster; there is no Google `share5`
  column anywhere in the repo.
* **Plainly: there is no `share5` in the `.txt` tables.** `tools/p2w-bench/txt/RANKING-TXT.csv` and
  `tools/p2w-bench/txt/RANKING-TXT-BASELINE.csv` carry `document, applicable, passed, failed, abstained, failed_ids` —
  pass/fail counts, no `share5` column, and `grep -rl share5 tools/p2w-bench/txt/` returns nothing. So this report is the
  per-document `share5` breakdown of the **docx/LibreOffice leg**. It is *not* a `.txt` regression report, and no figure
  here should be read as one. (The `.txt` leg's own state is recorded separately in `benchmarks/STATE.json`:
  `txt_checks: not-run`.)

## 1. Totals

| | count | mean `share5` | mean delta |
|:--|--:|--:|--:|
| documents joined | 244 | — | — |
| **compared** (both sides scored) | **243** | **6.7140 → 7.6548** | **+0.9408** |
| better (delta < 0) | 52 | — | -6.6648 |
| same (delta = 0) | 107 | — | 0.0000 |
| **worse (delta > 0)** | **84** | 4.2698 → 11.1171 | **+6.8474** |

* Corpus mean rose **6.7140 → 7.6548**, i.e. **+0.9408 share-points, +14.01%** — the known 14.01% headline, reproduced here from the files.
* Sum of all deltas: **+228.61**. The 84 worse documents contribute **+575.18**; the 52 better documents give back **-346.57**.
* **68 of the 84** worse documents moved by more than one share-point; **68** by one point or more.
* The better tail is much heavier than the worse tail: the largest single improvement is **-89.04**
  (`415_inline_images`), which alone offsets the top two regressions combined.
* Not compared: **`416_many_tiny_pages`** — `share5` is empty (NaN) in *both* files, so it has no delta.
  It is excluded from every number above and from the CSV; it is not counted as "same".

## 2. Every document that moved WORSE (84), worst first

`delta = current − baseline`. Positive = worse.

| # | document | baseline | current | delta |
|---:|:--|--:|--:|--:|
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
| 33 | `eq-display-02` | 4.35 | 9.54 | +5.19 |
| 34 | `36_embedded_subset_font` | 0.00 | 4.91 | +4.91 |
| 35 | `payslip-label-left-amount-right` | 5.59 | 10.47 | +4.88 |
| 36 | `74_balance_sheet_indented_subitems` | 0.03 | 4.80 | +4.77 |
| 37 | `two-tables-stacked-with-no-gap` | 17.20 | 21.93 | +4.73 |
| 38 | `80_gstin_pan_cin_ifsc_table` | 2.01 | 6.45 | +4.44 |
| 39 | `370_offer_letter` | 3.47 | 7.63 | +4.16 |
| 40 | `301_lab_report_panel` | 0.02 | 3.96 | +3.94 |
| 41 | `16_right_aligned_amounts_txtpos` | 0.00 | 3.83 | +3.83 |
| 42 | `02_stamp_rotated_15deg_upleft` | 0.00 | 3.68 | +3.68 |
| 43 | `404_sudoku_grid` | 0.27 | 3.63 | +3.36 |
| 44 | `390_wide_data_appendix` | 0.03 | 3.23 | +3.20 |
| 45 | `eway-bill` | 0.91 | 4.08 | +3.17 |
| 46 | `table-with-rotated-header` | 6.42 | 9.56 | +3.14 |
| 47 | `13_stamp_non_english` | 0.01 | 3.00 | +2.99 |
| 48 | `374_org_chart` | 5.92 | 8.84 | +2.92 |
| 49 | `332_bom_on_drawing` | 0.00 | 2.83 | +2.83 |
| 50 | `eq-inline-01` | 3.36 | 6.16 | +2.80 |
| 51 | `330_cad_drawing_sheet` | 4.91 | 7.63 | +2.72 |
| 52 | `363_warranty_card` | 10.58 | 13.29 | +2.71 |
| 53 | `314_tender_rfp_boq` | 0.00 | 2.53 | +2.53 |
| 54 | `42_table_coloured_header_alternating_rows` | 0.00 | 2.39 | +2.39 |
| 55 | `22_invoice_four_columns_txtpos` | 0.00 | 2.27 | +2.27 |
| 56 | `381_incident_report_timeline` | 0.00 | 1.79 | +1.79 |
| 57 | `326_itr_computation` | 0.63 | 2.38 | +1.75 |
| 58 | `52_one_cm_margin_wide_body` | 0.00 | 1.59 | +1.59 |
| 59 | `72_bank_statement_no_rules_right_amounts` | 0.00 | 1.57 | +1.57 |
| 60 | `364_event_ticket` | 0.25 | 1.64 | +1.39 |
| 61 | `302_radiology_report` | 0.00 | 1.36 | +1.36 |
| 62 | `01_stamp_rotated_15deg_upright` | 0.00 | 1.27 | +1.27 |
| 63 | `14_stamp_chars_positioned_td` | 3.89 | 5.08 | +1.19 |
| 64 | `333_datasheet_spec_tables` | 0.07 | 1.23 | +1.16 |
| 65 | `gst-invoice-multipage-item-table` | 10.44 | 11.56 | +1.12 |
| 66 | `306_clinical_protocol_synopsis` | 0.00 | 1.11 | +1.11 |
| 67 | `375_attendance_register` | 0.01 | 1.07 | +1.06 |
| 68 | `balance-sheet-two-columns-of-figures` | 0.57 | 1.61 | +1.04 |
| 69 | `07_stamp_over_table` | 1.82 | 2.66 | +0.84 |
| 70 | `362_price_list_dense` | 0.03 | 0.82 | +0.79 |
| 71 | `50_invoice_coloured_total_row` | 0.00 | 0.75 | +0.75 |
| 72 | `325_demat_holdings_statement` | 0.00 | 0.53 | +0.53 |
| 73 | `383_api_docs_page` | 0.30 | 0.80 | +0.50 |
| 74 | `23_timetable_grid_txtpos` | 5.16 | 5.58 | +0.42 |
| 75 | `403_crossword_puzzle` | 0.00 | 0.38 | +0.38 |
| 76 | `344_customs_declaration` | 0.61 | 0.98 | +0.37 |
| 77 | `300_prescription_rx` | 0.06 | 0.35 | +0.29 |
| 78 | `372_timesheet_grid` | 0.00 | 0.22 | +0.22 |
| 79 | `76_devanagari_table` | 7.91 | 8.10 | +0.19 |
| 80 | `question-paper-marks-right-margin` | 0.44 | 0.62 | +0.18 |
| 81 | `eq-fraction-03` | 31.73 | 31.83 | +0.10 |
| 82 | `323_credit_card_statement` | 0.00 | 0.09 | +0.09 |
| 83 | `351_omr_answer_sheet` | 0.00 | 0.01 | +0.01 |
| 84 | `59_landscape_mixed_portrait` | 0.00 | 0.01 | +0.01 |

*Tie note:* ranks 10 and 11 are exactly tied at **+15.75** (`360_restaurant_menu` and `mutual-fund-statement`); the
ordering between them is alphabetical and carries no meaning.

## 3. Attribution for the worst movers — measured reason, or "not attributed"

Sources used: `FINDINGS/REGRESSION-BISECT-04DEC-research.md` (a bisect of this exact table, which names the commit and
gives the `rung0` discriminating measurement), `FINDINGS/04DEC-REGRESSION-LIST-IS-A-LIBREOFFICE-ARTIFACT-ELECTRICITY-BILL-47-47-1446-fixer.md`
(the Google cross-check), `FINDINGS/18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md`, `FINDINGS/0K3CZA5V1E9A5AT051CEY213Z3-47_mB-02-MARGINS-ROOT-CAUSE-29NOV.md`.

`rung0` = the same document in `FINDINGS/RANKING-rung0-FULL-CORPUS-28NOV.csv` (28 Nov full-corpus run with
`ROW_RUNG_UNDER_TW = 0` and nothing else changed). It is what separates "the rung did it" from "something else did it".

| # | document | baseline → current | measured reason | Google verdict (47-check store) |
|---:|:--|:--|:--|:--|
| 1 | `table-with-no-header-row` | 0.61 → 46.58 (**+45.97**) | **attributed** — `8fb4f503` (27 Nov, `DocxWriter.java:6601`, `ROW_RUNG_UNDER_TW = 10` twips): every pitch-bound row is declared 0.5 pt short and the shortfall is added to where the next row starts, so the error is a ramp in row index (26 rows × 0.5 pt ≈ 13 pt at the table foot). rung0 table = **0.61**, the baseline value exactly. | 47/47 CLEAN on this engine (04DEC finding: one of the 5 proxy regressions already clean in Google) |
| 2 | `boq-tender-bill-of-quantities` | 7.10 → 41.48 (**+34.38**) | **attributed** — same rung `8fb4f503`, more rows. rung0 = **0.62**. | not measured in Google |
| 3 | `very-long-single-column-table` | 6.87 → 38.84 (**+31.97**) | **attributed** — same rung `8fb4f503`, compounded by the `SPACER_SPEND_FRAC = 0.70` cell-box re-split (`:6171`, `w:before` sum +525 tw on this document). rung0 = **2.38**. | 43/47 — fails 04_chars_missing, 18_displacement, 27_text_off_page, 44_header_footer |
| 4 | `balance-sheet-and-profit-loss` | 6.20 → 36.69 (**+30.49**) | **attributed** — same rung `8fb4f503`. rung0 = **0.21**, the baseline value exactly. | not measured in Google |
| 5 | `price-list-2col-dense-right-aligned` | 2.69 → 27.89 (**+25.20**) | **attributed** — `33863086` (27 Nov): a single-line cell is now written at its row's own height (`w:before` raised; sum 43662 → 51864 on the sibling `362_price_list_dense`); on a dense price list the ink crosses its own rules. rung0 = **27.89** — the rung is provably not involved. | 41/42 — fails 18_displacement |
| 6 | `table-across-page-break-repeated-header` | 9.41 → 33.52 (**+24.11**) | **attributed** — same rung `8fb4f503`; restored by rung0 to **0.53**. | 42/47 — fails 04_chars_missing, 18_displacement, 27_text_off_page, 44_header_footer, 60_text_column_right_edge |
| 7 | `electricity-bill` | 16.24 → 36.78 (**+20.54**) | **attributed** — `8fb4f503`, the commit written to fix this document (46/47 → 47/47 in Google). rung0 = **1.33**. | **47/47 CLEAN** — the +20.54 is a LibreOffice-proxy artifact, not damage |
| 8 | `salary-slip-factory-wages` | 18.09 → 35.15 (**+17.06**) | **attributed** — same rung `8fb4f503`; rung0 = **0.73**. | CLEAN in Google on this engine (04DEC finding: one of the 5) |
| 9 | `property-tax-receipt` | 10.78 → 27.45 (**+16.67**) | **attributed** — same rung `8fb4f503`; rung0 = **0.96**. | not measured in Google |
| 10 | `360_restaurant_menu` | 34.43 → 50.18 (**+15.75**) | **partly attributed / not attributed to a commit** — rung0 = **50.18**, i.e. the rung is *not* involved and removing it does not restore this document. The bisect names no commit for it; the only engine commits in the 27 Nov window are `8fb4f503` and `33863086`. Cause: **not attributed** beyond "not the rung". | 3 checks fail: 18_displacement, 43_within_10pt_x, 60_text_column_right_edge (census 04DEC); a separate 29 Nov finding traces its 12 pt to the writer selling a cell's indent to buy a line (`DocxWriter:6362–6366`) |
| 11 | `mutual-fund-statement` | 12.05 → 27.80 (**+15.75**) | **attributed** — same rung `8fb4f503`; rung0 = **0.21**. | 42/47 — fails 18_displacement, 25_invisible_text, 27_text_off_page, 59_shape_anchor, 66_table_cell_width |

### Engine history that brackets the window

`git log --oneline -- app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` (HEAD, full history):

```
accfd263 2026-12-04 engine: the pitch rung is a table-level decision (+3 clean, 0 regressions)
89263eab 2026-12-04 engine: bound a table's cumulative row excess, with a row-class ceiling
49afd2ea 2026-12-01 Revert "engine: rename DejaVu Serif to Libre Baskerville - 60_text_column_right_edge"
b66d1cba 2026-12-01 engine: rename DejaVu Serif to Libre Baskerville - 60_text_column_right_edge
5b0480b2 2026-12-01 revert the 18_displacement foot-box change: the gate refuses an unmeasured engine
925d76b9 2026-12-01 18_displacement: a single-line cell that fills its row gets half the row as its box, not a hairline
00851c15 2026-12-01 attempt: 60_text_column_right_edge -> lead (0 of None)
5869af4e 2026-12-01 engine: name DejaVu Serif as Noto Serif - Google has no DejaVu and substituted Arial
```

The baseline is engine `ead0d0ef` (15 Nov). The regression window is narrow by construction: `RANKING.csv` was last
measured on the pre-rung engine at `6582e6a7` (26 Nov) and regenerated at `560986db` (27 Nov), and between those two
commits there are exactly two engine commits — `8fb4f503` (27 Nov, `ROW_RUNG_UNDER_TW = 10` twips at
`DocxWriter.java:54`, applied at `:6601`) and `33863086` (27 Nov, the single-line-cell fill). Every top-five mover is one
of those two.

**`tools/p2w-bench/ATTEMPTS.json` names no document from this list.** Its keys are `18_displacement` and `D2` only; there
is no per-document entry for any of the 84. So it contributes no attribution here — stated rather than guessed.

## 4. Two caveats that change how the list should be read

1. **A `share5` rise is a LibreOffice-proxy claim, not proof of damage.** `electricity-bill` reads +20.54 here and is
   **47/47 CLEAN** in Google on this engine; `table-with-no-header-row` reads +45.97 and is also 47/47 clean; the 04 Dec
   finding lists five of these regressions as already clean in Google (`table-with-no-header-row`,
   `salary-slip-factory-wages`, `36_embedded_subset_font`, `370_offer_letter`, `302_radiology_report`) and says of the
   68-item list it examined: 5 clean, 18 on another engine with no verdict, 27 real failures. The 04 Dec file states the
   same number for `electricity-bill` (16.24 → 36.78, +20.54), digit for digit.
2. **This table's count of worse documents is 84; the repo's own 4 Dec bisect records 81.** Both numbers are computed
   from `benchmarks/RANKING-BASELINE.csv`; the difference is exactly three documents —
   `eq-display-02` (+5.19), `eq-inline-01` (+2.80), `eq-fraction-03` (+0.10) — which are absent from the bisect's
   appendix and present in this table's 84. `benchmarks/STATE.json` (5 Dec run) records `eq-display-02` and
   `eq-inline-01` as **within noise** against a stated `noise_floor` of 6.8, and records no regressions at all. The
   repo has therefore published 84, 81, and 68 as the regression count on different days and under different
   tolerances. **The number this report stands behind is 84 — computed here, at the tolerance stated below.**

## 5. Method, exactly

1. `git clone --depth 1 https://github.com/kavopdf/app` → read-only; nothing under the clone was written or modified.
2. `find . -name 'RANKING*.csv'` found 12 candidate tables. The `share5` metric exists only in the
   `benchmarks/RANKING*.csv` family; the `RANKING-TXT*.csv` tables have no `share5` column.
3. `benchmarks/RANKING.csv` was identified as *current* by its mean: **7.6548**, the known current figure (7.65).
   `benchmarks/RANKING-BASELINE.csv` mean is **6.7140** (known 6.71) and its provenance as the 15 Nov state is stated
   in `FINDINGS/GATE-84-REGRESSIONS-...-28NOV-relay.md` and in the 4 Dec bisect.
4. Printed `df.columns.tolist()` and the first 3 rows of both files before computing anything; the key is `document`,
   the metric is `share5`.
5. Outer join on `document`; dropped the one row with a NaN on either side; `delta = round(current − baseline, 2)`.
6. Classification, stated because it sets the counts: `delta > 0` → **worse**, `delta < 0` → **better**, `delta == 0` →
   **same**. Strictly greater than zero, no noise floor applied. (The repo's bisect used the same rule; the three
   documents that differ are named in §4.)
7. `git log --oneline` was run against a full-history clone (`--filter=blob:none`, 5,981 commits) because the
   `--depth 1` clone contains a single commit and cannot answer a `git log` question about an engine file.

## 6. Files written

* `/scratch/output/STAGE0-SHARE5-DIFF.md` — this report.
* `/scratch/output/stage0-share5-diff.csv` — 243 rows, columns `document, baseline_share5, current_share5, delta, moved`,
  sorted by `delta` descending (worst first).

## Open questions

* **Which table is "the current corpus"?** This report uses `benchmarks/RANKING.csv`, justified by its mean (7.65) and by
  `benchmarks/STATE.json` naming it the published ranking. Other candidates on disk: `RANKING-ARMC-02DEC.csv`
  (213 docs, mean 6.6982) and `tools/p2w-bench/FINDINGS/RANKING-a05b20eb05fe0fc8-FULL-CORPUS-27NOV.csv` (213 docs, mean
  7.6804). If the intended "current" is one of those, the per-document list changes and this report must be re-run.
* **Is the `.txt` leg meant to be in scope?** The task says ".txt corpus", but `share5` does not exist in any `.txt`
  table — only in the `.docx`/LibreOffice tables. Nothing was substituted; the `.txt` per-document regression report
  cannot be produced from `share5` and would need the `passed/failed` columns of `tools/p2w-bench/txt/RANKING-TXT.csv`
  against `RANKING-TXT-BASELINE.csv`.
* **The 84 vs 81 vs 68 discrepancy** (§4.2) is not resolved by this report and cannot be from the CSVs alone; it needs a
  decision on which tolerance and noise floor are authoritative.
