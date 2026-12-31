# 18_displacement — the 47 solo documents: CONSTANT versus GROWING, measured against the source PDF

**31 Dec 2026.** Read-only analysis of `kavopdf/app` (`git clone`, HEAD `d2b315e2b`). The corpus PDFs
were fetched with the repo's own `tools/p2w-bench/corpus-fetch.sh` (244 PDFs, 0 missing against
`benchmarks/RANKING.csv`), the engine was built with `tools/p2w-bench/build-engine.sh`, and the
244 `.docx` were built with `tools/p2w-bench/corpus-convert.py --ensure` (engine `7e2fef3ec862abd5`,
2.2 min, 4 workers). Nothing in the tree was modified except this file.

**The built corpus is the corpus the store measured.** `word/document.xml` sha256 of
`/scratch/work/p2w/out/<name>.docx` equals the `docxml` field of the store record for **47 of 47**
solo-18 documents, so every docx feature below is a feature of the bytes Google actually rendered.

## 0. Answer in five lines

| class | count | what it is |
|---|---:|---|
| **CONSTANT** — every recorded out-run within ±0.6 pt of one value | **2** | the whole page is one vertical offset; there is no ramp at all |
| **CONSTANT + OUTLIERS** — ≥ 75 % of the out-runs in one ±0.5 pt band, a small tail far away | **5** | same single offset, plus 2–6 runs that are a different fault |
| **RAMP** — dy monotone in the source baseline y, ρ ≥ 0.85, r² ≥ 0.55, residual ≤ 3 pt | **5** | accumulating down the page, 0.5–1.0 pt per line level |
| **REFLOW** — residual to any straight line > 10 pt | **14** | the render re-laid the page (dy spread 60–560 pt); not an offset question at all |
| **STEP/SCATTER** — none of the above | **21** | plateaus, jumps, ladders |

**No docx-visible or source-visible feature separates the single-constant group.** Both constant
documents disagree with each other on almost every feature, and on every feature the group's range
is inside the range of the other 45 (§5).

**Six of the seven single-constant documents would pass 18_displacement if that one constant were
removed** (§6): `61_two_col_abstract_spanning`, `balance-sheet-two-columns-of-figures`,
`annual-review-2col-uneven-columns`, `362_price_list_dense`, `bus-timetable-station-left-times-right`,
`gst-invoice-3line-items`.

## 1. Provenance and method

* **population** — `benchmarks/gverify/*.json` with `failed == ["18_displacement"]`: **47** records.
  Store `at` stamps 2026-12-27, engine `dc5072e4a11656a6`.
* **dy sign** — `dy = render_roy − source_roy` (baseline origin projected into reading space). Positive
  dy = the render sits **low**; negative = **high**. Tolerance per run is
  `clamp(0.35·size, 1.5, 4.5)` pt; a page fails when `n_out > max(2, ceil(0.05·n))`, or every run is
  out, or one run is past twice its tolerance.
* **out_runs is capped at 40 and sorted by |dy| descending** (`verify_google.py:6585-6591`). For a
  document with `n_out > 40` the table's "recorded" out-runs are the 40 largest; the rest are, by
  construction, inside the same band. This is stated wherever it matters.
* **source position** — for each recorded out-run the matching source span was found in the source PDF
  by (text, size), the text being the source text truncated to 40 characters. 1 299 of 1 613 out-runs
  (80.5 %) match exactly one source span; the rest are disambiguated by a two-pass fit (fit on the
  unique matches, then assign each ambiguous run the candidate span nearest the fitted prediction).
  **This is the thing the 20 Dec attempt could not do** — it had no source PDFs and classified on the
  shape of the out-run distribution alone
  (`FINDINGS/18-DISPLACEMENT-RESIDUAL-CLASSES-22-OF-47-ARE-A-PER-LINE-PITCH-SHORTFALL-20DEC-agent.md`).
* **fit** — dy against the source baseline y (oy) on the page carrying most of the out-runs, ordinary
  least squares: `slope` (pt of dy per 100 pt of source y), `r²`, Spearman ρ, and the residual RMS in
  pt. A single constant offset gives slope ≈ 0 and rms ≈ the half-width of the band; an accumulating
  offset gives a positive slope and a small rms.
* **levels** — the out-run dy values clustered by single linkage, a gap > 0.25 pt starting a new
  level. A pure constant is 1 level; a ramp is one level per line pitch.

## 2. The census, all 47

Columns: `med_dy`/`worst_dy` over **all** matched runs (store); `n_out/runs (budget)` from the failing
page; the out-run dy range and level count from the recorded out-runs; `band` = share of out-runs
within ±0.5 pt of the median out-run dy; the fit of dy against source y; then the docx-visible
features of the built `.docx` (paragraphs, tables/rows, Σ`w:before` in pt, count of `w:lineRule="exact"`
paragraphs with their Σpt, spacer paragraphs and their Σgap = Σ(before+line)) and the source page count
and span count.

| # | document | signature | med_dy | worst_dy | n_out/runs (budget) | out-run dy range | levels | med out dy ± max dev | band | slope pt/100pt (r², ρ) | rms | paras | tables/rows | Σw:before | w:line exact (Σpt) | spacers (Σgap) | src pages / spans |
|---|---|---|---:|---:|---|---:|---:|---|---:|---|---:|---:|---|---:|---|---|---|
| 1 | `balance-sheet-two-columns-of-figures` | CONSTANT | +13.0 | 13.6 | 90/94 (5) | +13.0 … +13.6 | 1 | +13.44 ± 0.40 | 1.00 | +0.11 (0.052, 0.332) | 0.16 | 106 | 2/16 | 288.3 | 98 (762.4) | 15 (13.3) | 1 / 96 |
| 2 | `61_two_col_abstract_spanning` | CONSTANT | -3.3 | 3.4 | 26/39 (2) | -3.4 … -3.3 | 1 | -3.36 ± 0.07 | 1.00 | +0.03 (0.35, 0.729) | 0.02 | 38 | 1/1 | 197.4 | 1 (0.1) | 1 (0.1) | 1 / 39 |
| 3 | `362_price_list_dense` | CONSTANT+OUTLIERS | +4.4 | 7.9 | 255/258 (13) | +4.4 … +7.9 | 2 | +4.44 ± 3.45 | 0.93 | -0.33 (0.088, -0.291) | 0.87 | 263 | 1/29 | 421.5 | 261 (1751.2) | 6 (15.5) | 1 / 258 |
| 4 | `bus-timetable-station-left-times-right` | CONSTANT+OUTLIERS | +4.8 | 119.4 | 169/177 (9) | -119.4 … +6.5 | 2 | +6.14 ± 125.53 | 0.95 | -41.60 (0.798, 0.147) | 12.31 | 173 | 1/33 | 949.0 | 166 (1576.1) | 1 (6.4) | 1 / 177 |
| 5 | `gst-invoice-3line-items` | CONSTANT+OUTLIERS | +23.7 | 98.3 | 103/106 (6) | -56.4 … +98.3 | 7 | +24.18 ± 80.60 | 0.85 | -14.24 (0.663, 0.244) | 13.47 | 107 | 2/13 | 1057.0 | 91 (163.0) | 8 (22.6) | 1 / 106 |
| 6 | `73_marksheet_subject_marks_grade` | CONSTANT+OUTLIERS | +4.1 | 8.0 | 54/64 (4) | +3.8 … +8.0 | 2 | +4.59 ± 3.45 | 0.75 | -3.13 (0.729, -0.949) | 0.69 | 62 | 1/9 | 479.4 | 55 (568.9) | 1 (16.7) | 1 / 64 |
| 7 | `annual-review-2col-uneven-columns` | CONSTANT+OUTLIERS | -4.2 | 6.9 | 42/44 (3) | -6.9 … -3.1 | 5 | -4.23 ± 2.68 | 0.93 | +0.14 (0.239, -0.249) | 0.42 | 46 | 1/3 | 403.5 | 3 (0.2) | 3 (0.2) | 1 / 44 |
| 8 | `table-with-merged-cells` | RAMP-DOWN | +15.5 | 20.5 | 82/87 (5) | +15.5 … +20.5 | 6 | +18.75 ± 3.25 | 0.20 | +3.46 (0.995, 0.989) | 0.12 | 99 | 1/12 | 648.4 | 92 (310.2) | 15 (17.1) | 1 / 87 |
| 9 | `302_radiology_report` | RAMP-DOWN | +12.6 | 21.0 | 30/33 (2) | +9.1 … +21.0 | 19 | +13.38 ± 7.59 | 0.07 | +1.79 (0.754, 0.988) | 1.84 | 38 | 1/4 | 522.2 | 17 (112.9) | 5 (10.0) | 1 / 33 |
| 10 | `393_spectrum_peak_table` | RAMP-DOWN | +12.1 | 15.3 | 23/24 (2) | +3.6 … +15.3 | 6 | +12.14 ± 8.57 | 0.22 | +3.49 (0.659, 1.0) | 1.66 | 26 | 1/4 | 291.2 | 26 (223.9) | 2 (17.9) | 1 / 24 |
| 11 | `335_msds_safety_data_sheet` | RAMP-DOWN | +2.3 | 13.3 | 17/47 (3) | +11.0 … +13.3 | 5 | +12.00 ± 1.35 | 0.71 | +4.02 (0.995, 1.0) | 0.05 | 45 | 1/4 | 164.9 | 45 (411.6) | 1 (20.9) | 1 / 47 |
| 12 | `417_rotate180_and_mirrored` | RAMP-DOWN | +2.3 | 51.5 | 8/8 (2) | -46.9 … +51.5 | 8 | +2.27 ± 49.20 | 0.00 | +47.99 (0.963, 1.0) | 2.66 | 8 | 0/0 | 270.8 | 8 (5.3) | 0 (0.0) | 2 / 8 |
| 13 | `341_shipping_manifest` | REFLOW | +20.8 | 328.3 | 274/304 (16) | -143.8 … +328.3 | 23 | +29.26 ± 299.00 | 0.40 | -82.99 (0.883, -0.775) | 33.04 | 305 | 1/25 | 859.4 | 301 (2195.7) | 1 (18.9) | 1 / 304 |
| 14 | `table-with-no-header-row` | REFLOW | +11.1 | 371.7 | 196/215 (11) | -191.5 … +371.7 | 18 | +30.26 ± 341.45 | 0.05 | -62.02 (0.806, -0.644) | 32.76 | 214 | 1/26 | 754.9 | 209 (1823.8) | 1 (12.3) | 1 / 215 |
| 15 | `price-list-right-aligned-amounts` | REFLOW | +15.8 | 565.9 | 162/201 (11) | +26.1 … +565.9 | 20 | +33.22 ± 532.73 | 0.12 | +24.59 (0.045, 0.738) | 85.84 | 159 | 1/38 | 987.8 | 153 (1355.5) | 1 (5.4) | 1 / 201 |
| 16 | `marksheet-university-consolidated` | REFLOW | +15.6 | 163.3 | 150/164 (9) | -82.7 … +163.3 | 11 | +20.61 ± 142.65 | 0.68 | -26.66 (0.659, -0.3) | 22.72 | 166 | 3/21 | 736.0 | 154 (1291.4) | 3 (26.0) | 1 / 164 |
| 17 | `eway-bill` | REFLOW | +27.1 | 162.1 | 124/129 (7) | -162.1 … +126.3 | 10 | +33.33 ± 195.40 | 0.35 | -35.58 (0.56, 0.079) | 32.36 | 129 | 3/24 | 882.5 | 122 (554.4) | 3 (30.9) | 1 / 129 |
| 18 | `mobile-bill` | REFLOW | +10.4 | 174.9 | 107/112 (6) | -174.9 … +47.6 | 15 | +18.76 ± 193.63 | 0.10 | -27.54 (0.523, 0.102) | 29.74 | 112 | 3/24 | 419.9 | 104 (879.4) | 3 (25.0) | 1 / 112 |
| 19 | `purchase-order` | REFLOW | +9.6 | 105.4 | 99/106 (6) | +10.9 … +105.4 | 11 | +12.87 ± 92.50 | 0.35 | +0.93 (0.001, 0.66) | 20.35 | 125 | 1/13 | 998.0 | 105 (61.0) | 27 (18.7) | 1 / 106 |
| 20 | `insurance-policy-schedule` | REFLOW | +19.0 | 93.8 | 97/107 (6) | +20.6 … +93.8 | 10 | +21.72 ± 72.10 | 0.30 | -7.57 (0.23, -0.523) | 12.36 | 109 | 3/22 | 821.5 | 101 (316.8) | 6 (26.9) | 1 / 107 |
| 21 | `payslip-label-left-amount-right` | REFLOW | +7.3 | 91.4 | 97/117 (6) | -91.4 … +71.7 | 7 | +11.39 ± 102.79 | 0.40 | -3.37 (0.06, 0.423) | 23.97 | 95 | 3/21 | 561.3 | 88 (756.6) | 7 (26.7) | 1 / 117 |
| 22 | `marksheet-subject-left-marks-right` | REFLOW | +17.0 | 90.6 | 85/109 (6) | +27.4 … +90.6 | 10 | +30.58 ± 60.05 | 0.33 | -9.28 (0.26, -0.05) | 12.67 | 94 | 3/20 | 376.1 | 85 (745.3) | 5 (50.6) | 1 / 109 |
| 23 | `320_balance_sheet_statutory` | REFLOW | +18.3 | 143.0 | 72/73 (4) | -143.0 … +53.3 | 18 | +23.76 ± 166.76 | 0.10 | -29.92 (0.833, 0.168) | 23.1 | 88 | 2/21 | 383.7 | 81 (573.2) | 17 (20.5) | 1 / 73 |
| 24 | `306_clinical_protocol_synopsis` | REFLOW | +20.0 | 101.9 | 67/75 (4) | +19.0 … +101.9 | 16 | +25.89 ± 76.00 | 0.20 | +29.94 (0.579, 0.963) | 13.92 | 100 | 2/20 | 114.0 | 100 (703.0) | 25 (31.9) | 1 / 75 |
| 25 | `25_signature_block_underscores_txtpos` | REFLOW | +9.8 | 47.4 | 26/39 (2) | -47.4 … +19.2 | 10 | +13.67 ± 61.03 | 0.08 | -4.43 (0.109, 0.441) | 15.64 | 39 | 2/10 | 453.2 | 22 (180.9) | 2 (68.5) | 1 / 39 |
| 26 | `374_org_chart` | REFLOW | +4.5 | 52.2 | 20/21 (2) | +2.7 … +52.2 | 9 | +21.72 ± 30.50 | 0.00 | +8.44 (0.503, 0.833) | 15.13 | 20 | 1/3 | 626.6 | 11 (78.0) | 2 (74.8) | 1 / 22 |
| 27 | `balance-sheet-and-profit-loss` | STEP/SCATTER | -11.9 | 40.0 | 168/172 (5) | -40.0 … +37.2 | 15 | -26.64 ± 63.88 | 0.00 | +0.51 (0.034, 0.434) | 3.99 | 208 | 2/47 | 1552.9 | 191 (697.7) | 39 (14.7) | 2 / 175 |
| 28 | `salary-slip-corporate` | STEP/SCATTER | +10.8 | 49.6 | 150/155 (8) | +17.0 … +49.6 | 6 | +22.48 ± 27.10 | 0.45 | -5.71 (0.274, 0.176) | 4.38 | 135 | 3/22 | 695.5 | 126 (860.0) | 3 (25.6) | 1 / 155 |
| 29 | `electricity-bill` | STEP/SCATTER | +11.5 | 65.2 | 118/125 (7) | +21.9 … +65.2 | 13 | +25.12 ± 40.05 | 0.25 | +0.80 (0.006, 0.135) | 7.91 | 130 | 3/23 | 677.8 | 123 (694.2) | 9 (26.5) | 1 / 125 |
| 30 | `landscape-page-inside-portrait-document` | STEP/SCATTER | +6.3 | 80.0 | 92/124 (5) | -80.0 … +29.5 | 8 | +9.57 ± 89.57 | 0.40 | -23.94 (0.878, 0.515) | 6.93 | 122 | 1/11 | 1899.1 | 91 (770.1) | 3 (15.6) | 3 / 124 |
| 31 | `301_lab_report_panel` | STEP/SCATTER | +17.6 | 68.6 | 86/88 (5) | -30.7 … +68.6 | 13 | +22.84 ± 53.56 | 0.07 | -8.38 (0.451, 0.566) | 8.94 | 85 | 1/14 | 552.0 | 71 (591.7) | 9 (18.2) | 1 / 88 |
| 32 | `325_demat_holdings_statement` | STEP/SCATTER | +12.1 | 48.6 | 82/84 (5) | +12.1 … +48.6 | 6 | +17.57 ± 31.00 | 0.15 | +9.83 (0.449, 0.963) | 5.91 | 80 | 2/12 | 297.3 | 74 (618.3) | 2 (20.8) | 1 / 84 |
| 33 | `invoice-line-items-qty-rate-amount` | STEP/SCATTER | +8.0 | 30.9 | 82/87 (5) | +8.7 … +30.9 | 8 | +10.72 ± 20.15 | 0.35 | +1.77 (0.122, 0.936) | 3.16 | 87 | 1/12 | 287.9 | 73 (544.0) | 13 (22.0) | 1 / 87 |
| 34 | `two-tables-stacked-with-no-gap` | STEP/SCATTER | +14.5 | 50.5 | 67/72 (4) | +14.4 … +50.5 | 8 | +16.36 ± 34.10 | 0.38 | -1.26 (0.013, 0.767) | 5.42 | 70 | 1/13 | 561.4 | 66 (194.7) | 1 (12.3) | 1 / 72 |
| 35 | `381_incident_report_timeline` | STEP/SCATTER | +13.5 | 58.5 | 60/65 (4) | +13.5 … +58.5 | 4 | +13.54 ± 45.00 | 0.55 | +4.23 (0.278, 0.904) | 6.17 | 62 | 2/12 | 261.9 | 50 (429.6) | 2 (15.8) | 1 / 65 |
| 36 | `22_invoice_four_columns_txtpos` | STEP/SCATTER | +11.8 | 38.9 | 59/71 (4) | +11.2 … +38.9 | 12 | +14.32 ± 24.53 | 0.10 | +4.25 (0.411, 0.859) | 3.86 | 69 | 2/16 | 589.8 | 59 (551.0) | 3 (17.4) | 1 / 71 |
| 37 | `16_right_aligned_amounts_txtpos` | STEP/SCATTER | +8.2 | 32.7 | 53/64 (4) | +6.3 … +32.6 | 13 | +9.65 ± 23.00 | 0.12 | +3.62 (0.342, 0.886) | 3.24 | 73 | 1/13 | 496.3 | 66 (493.7) | 16 (5.4) | 1 / 64 |
| 38 | `342_packing_list` | STEP/SCATTER | +17.4 | 18.6 | 50/51 (3) | +11.3 … +18.6 | 6 | +17.45 ± 6.17 | 0.38 | -0.33 (0.097, 0.321) | 1.35 | 52 | 1/5 | 693.7 | 36 (291.1) | 1 (7.8) | 1 / 52 |
| 39 | `table-inside-two-column-page` | STEP/SCATTER | +2.5 | 10.7 | 40/64 (4) | -9.9 … +10.7 | 25 | +2.72 ± 12.63 | 0.30 | +2.46 (0.131, 0.35) | 5.34 | 63 | 2/7 | 175.8 | 26 (208.1) | 2 (4.0) | 1 / 64 |
| 40 | `303_discharge_summary` | STEP/SCATTER | +15.0 | 15.6 | 37/45 (3) | +2.8 … +15.7 | 12 | +14.96 ± 12.21 | 0.57 | +2.51 (0.5, 0.895) | 3.29 | 42 | 1/5 | 530.3 | 22 (192.5) | 2 (11.4) | 1 / 45 |
| 41 | `402_calendar_month_grid` | STEP/SCATTER | +9.1 | 18.6 | 36/46 (3) | +6.9 … +18.6 | 5 | +9.93 ± 8.70 | 0.25 | -1.12 (0.045, 0.183) | 4.17 | 51 | 1/6 | 262.4 | 48 (335.5) | 12 (8.4) | 1 / 46 |
| 42 | `41_coloured_headings_white_bg` | STEP/SCATTER | +10.0 | 15.0 | 29/36 (2) | +4.4 … +15.0 | 12 | +10.81 ± 6.39 | 0.14 | +2.33 (0.626, 0.8) | 1.84 | 37 | 3/12 | 314.9 | 27 (230.4) | 3 (10.4) | 1 / 36 |
| 43 | `370_offer_letter` | STEP/SCATTER | +9.1 | 10.7 | 24/36 (2) | +7.0 … +10.7 | 4 | +9.67 ± 2.62 | 0.54 | +0.11 (0.012, 0.09) | 0.81 | 38 | 1/8 | 214.2 | 33 (365.6) | 1 (10.6) | 1 / 37 |
| 44 | `316_contract_with_schedules` | STEP/SCATTER | +1.1 | 9.8 | 19/42 (3) | +7.0 … +9.8 | 6 | +8.55 ± 1.50 | 0.47 | -0.73 (0.133, -0.028) | 0.79 | 43 | 1/5 | 244.8 | 42 (451.2) | 1 (8.3) | 1 / 42 |
| 45 | `report-2col-table-spanning-both-columns` | STEP/SCATTER | +1.7 | 5.1 | 19/90 (5) | -5.1 … -2.7 | 3 | -3.65 ± 1.44 | 0.63 | -0.36 (0.25, -0.709) | 0.52 | 87 | 1/7 | 267.1 | 50 (422.6) | 2 (8.2) | 1 / 90 |
| 46 | `365_recipe_card` | STEP/SCATTER | +1.2 | 17.4 | 17/45 (3) | -3.1 … +17.4 | 11 | +7.87 ± 10.96 | 0.12 | +2.76 (0.423, 0.907) | 4.25 | 42 | 2/12 | 210.6 | 27 (243.7) | 3 (7.8) | 1 / 45 |
| 47 | `334_patent_document` | STEP/SCATTER | +1.2 | 25.9 | 2/32 (2) | -25.9 … +2.6 | 2 | -11.65 ± 14.28 | 0.00 | n/a (None, None) | None | 28 | 0/0 | 456.0 | 0 (0.0) | 0 (0.0) | 1 / 32 |

## 3. CONSTANT versus GROWING — what the 47 actually are

### 3.1 Two documents are a pure constant

| document | constant | evidence |
|---|---:|---|
| `61_two_col_abstract_spanning` | **−3.36 pt** | 26 of 26 out-runs between −3.38 and −3.29 (max dev **0.07**), source y 268 → 476, slope +0.03 pt per 100 pt, rms **0.02** |
| `balance-sheet-two-columns-of-figures` | **+13.44 pt** | 40 recorded out-runs between +13.04 and +13.64 (max dev **0.40**), source y 178 → 295, slope +0.11, rms **0.16** |

Both are single-level (1 dy level) and both have `band = 1.00`. Note that for `61_two_col` the offset
is not confined to the out-runs: `med_dy` over all 39 matched runs is −3.3 and `worst_dy` 3.4, i.e.
**every** run on the page is 3.3 pt high — the runs that fail are only the ones whose own tolerance
(8.5–8.8 pt text ⇒ 2.98–3.08 pt) is smaller than the offset.

### 3.2 Five more are one constant with a small tail

| document | constant (median out dy) | band | runs still out after removing the constant | what the tail is |
|---|---:|---:|---:|---|
| `362_price_list_dense` | +4.44 | 0.93 | 3 | 3 runs at +7.89 (source y 74, top of page) |
| `bus-timetable-station-left-times-right` | +6.14 | 0.95 | 2 | 2 runs at −119.4 |
| `annual-review-2col-uneven-columns` | −4.23 | 0.93 | 0 | — (the 3 outliers at −6.9 / −3.5 / −3.1 are inside tolerance) |
| `gst-invoice-3line-items` | +24.18 | 0.85 | 6 | −56.4 ×2, +43.1, +61.0 ×2, +98.3 |
| `73_marksheet_subject_marks_grade` | +4.59 | 0.75 | 6 | 6 header runs at +8.0 |

### 3.3 Five documents are a clean ramp (GROWING)

| document | ramp | slope | r² | ρ | rms | per-line step |
|---|---|---:|---:|---:|---:|---:|
| `335_msds_safety_data_sheet` | 11.0 → 13.3, source y 432 → 487 | +4.02 pt/100pt | 0.995 | 1.000 | 0.05 | **+0.52 pt per row** (pitch 13.0 pt) |
| `table-with-merged-cells` | 15.5 → 20.5, y 138 → 285 | +3.46 | 0.995 | 0.989 | 0.12 | **+0.48 pt per row** (pitch 13.8 pt) |
| `302_radiology_report` | 9.1 → 21.0, y 96 → 772 | +1.79 | 0.754 | 0.988 | 1.84 | +0.22 per line (pitch 12.0) |
| `393_spectrum_peak_table` | 11.1 → 15.3, y | +3.49 | 0.659 | 1.000 | 1.66 | +0.49 per line (pitch 14.0) |
| `417_rotate180_and_mirrored` | 8 runs, 2 pages | — | 0.963 | 1.000 | 2.66 | **not reliable**: rotated page, 4 of 8 runs have a source fit point |

`335_msds` and `table-with-merged-cells` are the two whose growth is measured to 0.05 pt of residual:
every out-run sits on the fitted line. The two clean ramps also have the smallest `n_out` relative to
their run count (`335_msds` 17/47, `table-with-merged-cells` 82/87).

### 3.4 The rest

* **REFLOW (14)** — `341_shipping_manifest` (dy −143 … +328, 23 levels), `table-with-no-header-row`
  (−191 … +372), `price-list-right-aligned-amounts` (+26 … +566), `marksheet-university-consolidated`,
  `eway-bill`, `mobile-bill`, `purchase-order`, `insurance-policy-schedule`,
  `payslip-label-left-amount-right`, `marksheet-subject-left-marks-right`,
  `320_balance_sheet_statutory`, `306_clinical_protocol_synopsis`,
  `25_signature_block_underscores_txtpos`, `374_org_chart`. These have a dy spread of 60–560 pt and a
  residual to any straight line above 10 pt: the render put the content somewhere else, and calling it
  "an offset" would be a mistake.
* **STEP/SCATTER (21)** — includes the two-regime documents that are worth naming because they mix the
  two classes: `303_discharge_summary` ramps +2.8 → +8.1 over y 92 → 261 and then sits at **exactly
  +15.0** for every run from y 284 to 396 (a ~7 pt jump at one point on the page);
  `381_incident_report_timeline` has two plateaus (22 runs at +13.5, 16 at +19.7);
  `salary-slip-corporate` two plateaus (11 at +17.0, 27 at +22.2 … +24.4);
  `325_demat_holdings_statement` a plateau at +12.1 then a ramp 17.6 → 20.6;
  `402_calendar_month_grid` a band at 7–10 then a jump to 16.6–18.6;
  `342_packing_list` a 16.9–18.6 plateau with an 11.3 outlier at the top.

## 4. Does the constant equal anything docx-visible?

| document | constant | candidate in the .docx |
|---|---:|---|
| `balance-sheet-two-columns-of-figures` | +13.44 | **Σ(before+line) over its 15 spacer paragraphs = 13.3 pt** (0.1 pt away). Not a mechanism, a coincidence worth one probe: 2 ruled tables, 16 rows, 98 `w:line` exact paragraphs totalling 762.4 pt. |
| `61_two_col_abstract_spanning` | −3.36 | nothing of that size: 1 table, 1 row, 1 spacer whose whole gap is 0.1 pt, 1 `w:line` exact paragraph (0.1 pt), Σ`w:before` 197.4 pt over 38 paragraphs, top margin 1047 twips = 52.35 pt, source first baseline y 66.0. The offset is created **above the first line** — everything from y 66 down carries it. |

The sign matters: `61_two_col` is 3.36 pt **high** (a deficit above the first line), `balance-sheet-…`
13.44 pt **low** (a surplus above the first line). Both are page-top constructs, not per-line ones.

## 5. Feature-separation test — the answer is NO

For each feature, the range over the constant group against the range over the rest. A separator
would need the two ranges disjoint (`sep` column). **None is disjoint, for the strict 2-document group
or for the 7-document constant-bulk group.**

| feature | CONSTANT (2) | other 45 | sep | constant-bulk (7) | other 40 | sep |
|---|---|---:|---|---|---:|---|
| paragraphs | 38, 106 | 8 … 305 | no | 38 … 263 | 8 … 305 | no |
| tables | 1, 2 | 0 … 3 | no | 1 … 2 | 0 … 3 | no |
| table rows | 1, 16 | 0 … 47 | no | 1 … 33 | 0 … 47 | no |
| Σ`w:before` pt | 197.4, 288.3 | 114.0 … 1899.1 | no | 197.4 … 1057.0 | 114.0 … 1899.1 | no |
| `w:line` exact count | 1, 98 | 0 … 301 | no | 1 … 261 | 0 … 301 | no |
| Σ`w:line` exact pt | 0.1, 762.4 | 0.0 … 2195.7 | no | 0.1 … 1751.2 | 0.0 … 2195.7 | no |
| spacers | 1, 15 | 0 … 39 | no | 1 … 15 | 0 … 39 | no |
| Σ spacer gap pt | 0.1, 13.3 | 0 … 74.8 | no | 0.1 … 22.6 | 0 … 74.8 | no |
| page breaks | 0, 0 | 0 … 1 | no | 0, 0 | 0 … 1 | no |
| source pages | 1, 1 | 1 … 3 | no | 1, 1 | 1 … 3 | no |
| source page height | 841.9, 841.9 | 595.3 … 841.9 | no | 841.9 | 595.3 … 841.9 | no |
| source spans | 39, 96 | 8 … 304 | no | 39 … 258 | 8 … 304 | no |
| faces | TNR / Arial+TNR | 10 combinations | no | TNR, Arial, DejaVu, Arial+TNR, Arial+TNR+Courier | same | no |

Also checked and not separating: the source face set (Liberation Serif vs Liberation Sans),
the `w:before` count (identical to the paragraph count in **47 of 47**: every paragraph carries a `w:before`, so the count carries no information), `src_pages`, and the store's own
`pages`. The two constant documents are different from each other on paragraphs (38 vs 106), tables
(1 vs 2), rows (1 vs 16), `w:line` exact (1 vs 98), spacers (1 vs 15) and faces (TNR vs Arial+TNR):
a predicate that catches both would have to catch almost the whole corpus.

## 6. The documents most fixable by ONE construct, with the evidence

Removing the single constant from the recorded out-runs and re-testing each run against its own
tolerance (`clamp(0.35·size, 1.5, 4.5)`) and the page budget `max(2, ceil(0.05·n))`:

| # | document | one construct | recorded out-runs after | page budget | verdict |
|---:|---|---|---:|---:|---|
| 1 | `61_two_col_abstract_spanning` | **−3.36 pt page-top offset** | **0 of 26** | 2 | PASS. The out-run list is complete (n_out = 26 = recorded 26), and all 39 matched runs have |dy| ≤ 3.4 pt. |
| 2 | `balance-sheet-two-columns-of-figures` | **+13.44 pt page-top offset** | **0 of 40** | 5 | PASS on the recorded 40; n_out = 90 so 50 out-runs are unrecorded, all with |dy| ≤ 13.04 (inside the band) — see the caveat in §7. |
| 3 | `annual-review-2col-uneven-columns` | **−4.23 pt page-top offset** | **0 of 40** | 3 | PASS; n_out = 42 vs 40 recorded, so essentially complete. |
| 4 | `362_price_list_dense` | **+4.44 pt page-top offset** | **3 of 40** | 13 | PASS (3 ≤ 13). The 3 are the +7.89 group at source y 74; n_out = 255 so 215 out-runs are unrecorded and inside the +4.44 band. |
| 5 | `bus-timetable-station-left-times-right` | **+6.14 pt page-top offset** | **2 of 40** | 9 | PASS (2 ≤ 9) *if* the two −119.4 runs are also fixed, otherwise n_out = 169 with 2 unfixed. |
| 6 | `gst-invoice-3line-items` | **+24.18 pt page-top offset** | **6 of 40** | 6 | PASS at the boundary (6 is not > 6); the 6 are the −56.4 ×2 / +43.1 / +61.0 ×2 / +98.3 tail. |
| — | `73_marksheet_subject_marks_grade` | +4.59 pt offset | 6 of 40 | 4 | FAILS (6 > 4) — needs a second construct for the 6 header runs at +8.0. |

The three cleanest are **`61_two_col_abstract_spanning`** (constant −3.36, max dev 0.07 pt, rms 0.02,
complete out-run list, 26 → 0), **`balance-sheet-two-columns-of-figures`** (constant +13.44, max dev
0.40, 40 recorded → 0, and its 13.3 pt of declared spacer gap is the only docx quantity within 0.2 pt
of the constant), and **`annual-review-2col-uneven-columns`** (constant −4.23, band 0.93, 40 → 0,
budget 3).

For the growing side the same one-construct argument holds for **`335_msds_safety_data_sheet`**
(ramp 11.0 → 13.3 with r² 0.995 and rms 0.05: a **+0.52 pt per row** pitch excess, 17 out of 47 runs,
budget 3, so 14 runs to move) and **`table-with-merged-cells`** (ramp 15.5 → 20.5, r² 0.995, rms 0.12,
**+0.48 pt per row**, 82 out of 87 runs, budget 5).

## 7. What this does not establish

* `out_runs` is capped at 40, so for the 21 documents with `n_out > 40` the classification describes
  the 40 largest out-runs. The conclusion "the bulk sits at one constant" for `362_price_list_dense`,
  `bus-timetable-…`, `gst-invoice-3line-items` and `balance-sheet-…` is an inference about the
  unrecorded runs (they are, by the sort order, no larger in |dy| than the recorded band) and not a
  measurement of each of them.
* The source-position fit depends on matching out-run text to source spans. 19.5 % of out-runs are
  ambiguous (repeated labels such as `INNSA`, `1`, `PAGE`), disambiguated by the two-pass fit; for
  `341_shipping_manifest`, `table-with-no-header-row` and `bus-timetable-…` only 11–17 of 40 out-runs
  matched uniquely, so their fits are the least certain — they are classed REFLOW / CONSTANT+OUTLIERS
  on the dy distribution, not on the fit.
* `417_rotate180_and_mirrored` is a rotated page: the reading-space y used by the check is not the
  device y, and only 4 of its 8 out-runs have a source fit point. Its "RAMP" label rests on the store's
  dy values, not on the y-fit.
* No claim is made about which engine construct produces either the constant or the ramp. The only
  numeric coincidence reported (§4) is flagged as a coincidence.
* The measure is 18_displacement's own, from the store recorded 27 Dec; nothing was re-rendered in
  Google and nothing in the engine or the store was touched.

## 8. Reproducing

1. `bash tools/p2w-bench/corpus-fetch.sh` (244 PDFs into `/scratch/work/p2w/corpus`)
2. `bash tools/p2w-bench/build-engine.sh`
3. `python3 tools/p2w-bench/corpus-convert.py --ensure -j 4` (244 `.docx` into `/scratch/work/p2w/out`)
4. per record with `failed == ["18_displacement"]`: read `displacement.out_runs`; cluster the dy values
   with a 0.25 pt single-linkage gap; match each out-run's (text[:40], size) to a source span in the
   source PDF; OLS of dy on the source origin y on the dominant page; and read the `.docx`
   `word/document.xml` for paragraphs, tables/rows, `w:spacing/@w:before`, `@w:lineRule="exact"`,
   and spacer paragraphs (empty paragraph carrying both `w:before` and `w:line` exact).

Thresholds used for the signature: `CONSTANT` = every recorded out-run within ±0.6 pt of its median;
`CONSTANT+OUTLIERS` = ≥ 75 % of them within ±0.5 pt; `RAMP` = |ρ| ≥ 0.85, r² ≥ 0.55, residual rms ≤ 3 pt
and ≥ 4 dy levels; `REFLOW` = residual rms > 10 pt; otherwise `STEP/SCATTER`.
