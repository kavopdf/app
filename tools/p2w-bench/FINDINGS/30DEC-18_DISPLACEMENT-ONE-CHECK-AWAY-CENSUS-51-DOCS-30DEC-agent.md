# 18_displacement: the one-check-away census

Read-only research. Repo `https://github.com/kavopdf/app`, shallow clone, HEAD `37cb7ddfde95bad115b03c44fabcba9ea400844a` (30 Dec 2026 04:51 UTC).
Nothing in the clone was modified, committed or pushed. Every number below is computed from the files in the clone; nothing is inferred.

## 0. Headline

| measurement | value |
|---|---:|
| `benchmarks/gverify/*.json` rows | 244 |
| clean (every applicable check passes) | **39** |
| fail at least one check | 205 |
| fail **exactly one** check | **51** |
| of those 51, the single failing check is `18_displacement` | **51 of 51 (100 %)** |
| documents failing `18_displacement` at all | 196 |

Reproduces the brief's numbers exactly (39 / 205 / 51 / 196). One discrepancy worth recording: the
29 Dec run report says "1 check from clean: 50 documents" and the 30 Dec run report says "51 of the 52
documents that are one check from clean fail it and nothing else" — the store as committed has **51**
documents with a single failing check, all 51 of them `18_displacement`, so there is no 52nd. The 50 -> 51
move is `legal-pleading-us-01`, whose store row was rewritten on 30 Dec 00:02 (41/42, `['18_displacement']`).

## 1. The 51 documents

`runs`/`budget`/`n_out` are the three-clause test of `18_displacement` in `tools/p2w-bench/verify_google.py`:
per page, runs further than `clamp(0.35*size, 1.5, 4.5)` pt from the source baseline must not exceed
`max(2, ceil(0.05*n))`; no page may be all-out; and **no single run may be more than twice its own tolerance out**.
`c3` = that third clause is violated. `tables`/`rows`/`in-cell` are from `tools/p2w-bench/18DEC-ingap-per-document.csv`.
`perrow` = `med_dy / rows`.

| # | document | passed/total | pages | med_dy | worst_dy | runs | budget | n_out | excess | worst_over_tol | c3 | tables | rows | in-cell paras | perrow | dy step |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|:--:|---:|---:|---:|---:|---:|
| 1 | `16_right_aligned_amounts_txtpos` | 41/42 | 1 | +8.2 | 32.7 | 64 | 4 | 53 | 49 | 10.37 | YES | 1 | 13 | 65 | 0.63 | 0.7 |
| 2 | `22_invoice_four_columns_txtpos` | 41/42 | 1 | +11.8 | 38.9 | 71 | 4 | 59 | 55 | 11.68 | YES | 2 | 16 | 56 | 0.74 | 0.8 |
| 3 | `25_signature_block_underscores_txtpos` | 41/42 | 1 | +9.8 | 40.8 | 39 | 2 | 26 | 24 | 13.72 | YES | 2 | 10 | 20 | 0.98 | 1.5 |
| 4 | `27_two_column_left_short_txtpos` | 41/42 | 1 | -2.5 | 5.3 | 33 | 2 | 12 | 10 | 1.72 | no | 1 | 4 | 26 | -0.62 | 0.3 |
| 5 | `29_dot_leaders_txtpos` | 41/42 | 1 | -1.2 | 9.3 | 52 | 3 | 12 | 9 | 2.41 | YES | 1 | 5 | 10 | -0.24 | 0.7 |
| 6 | `301_lab_report_panel` | 46/47 | 1 | +17.6 | 68.6 | 88 | 5 | 86 | 81 | 24.5 | YES | 1 | 14 | 70 | 1.26 | 0.7 |
| 7 | `302_radiology_report` | 41/42 | 1 | +12.6 | 21.0 | 33 | 2 | 30 | 28 | 9.22 | YES | 1 | 4 | 16 | 3.15 | 0.6 |
| 8 | `303_discharge_summary` | 46/47 | 1 | +15.0 | 15.6 | 45 | 3 | 37 | 34 | 6.39 | YES | 1 | 5 | 20 | 3.0 | 0.6499999999999999 |
| 9 | `306_clinical_protocol_synopsis` | 46/47 | 1 | +20.0 | 101.9 | 75 | 4 | 67 | 63 | 38.82 | YES | 2 | 20 | 94 | 1.0 | 1.0 |
| 10 | `316_contract_with_schedules` | 46/47 | 1 | +7.6 | 34.3 | 42 | 3 | 30 | 27 | 12.25 | YES | 1 | 5 | 15 | 1.52 | 0.4 |
| 11 | `320_balance_sheet_statutory` | 46/47 | 1 | +18.3 | 143.0 | 73 | 4 | 72 | 68 | 57.86 | YES | 2 | 21 | 79 | 0.87 | 1.0 |
| 12 | `325_demat_holdings_statement` | 46/47 | 1 | +12.1 | 48.6 | 84 | 5 | 82 | 77 | 19.27 | YES | 2 | 12 | 72 | 1.01 | 1.0 |
| 13 | `334_patent_document` | 41/42 | 1 | +1.2 | 25.9 | 32 | 2 | 2 | 0 | 10.58 | YES | 0 | 0 | 0 | - | 23.3 |
| 14 | `335_msds_safety_data_sheet` | 46/47 | 1 | +2.3 | 13.3 | 47 | 3 | 17 | 14 | 5.87 | YES | 1 | 4 | 16 | 0.57 | 0.5 |
| 15 | `341_shipping_manifest` | 46/47 | 1 | +20.8 | 328.3 | 304 | 16 | 274 | 258 | 151.27 | YES | 1 | 25 | 300 | 0.83 | 7.75 |
| 16 | `342_packing_list` | 46/47 | 1 | +17.4 | 18.6 | 51 | 3 | 50 | 47 | 7.59 | YES | 1 | 5 | 35 | 3.48 | 0.2 |
| 17 | `362_price_list_dense` | 41/42 | 1 | +7.7 | 11.1 | 258 | 13 | 255 | 242 | 4.54 | YES | 1 | 29 | 260 | 0.27 | 3.4 |
| 18 | `365_recipe_card` | 41/42 | 1 | +1.2 | 17.4 | 45 | 3 | 17 | 14 | 5.86 | YES | 2 | 12 | 24 | 0.1 | 1.15 |
| 19 | `370_offer_letter` | 46/47 | 1 | +12.8 | 15.8 | 35 | 2 | 26 | 24 | 4.65 | YES | 1 | 8 | 17 | 1.6 | 0.3 |
| 20 | `374_org_chart` | 41/42 | 1 | +4.5 | 52.2 | 21 | 2 | 20 | 18 | 24.45 | YES | 1 | 3 | 10 | 1.5 | 0.5 |
| 21 | `381_incident_report_timeline` | 46/47 | 1 | +13.5 | 58.5 | 65 | 4 | 60 | 56 | 22.3 | YES | 2 | 12 | 48 | 1.12 | 5.6 |
| 22 | `393_spectrum_peak_table` | 46/47 | 1 | +12.1 | 15.3 | 24 | 2 | 23 | 21 | 6.74 | YES | 1 | 4 | 20 | 3.02 | 1.0 |
| 23 | `402_calendar_month_grid` | 46/47 | 1 | +9.1 | 18.6 | 46 | 3 | 36 | 33 | 4.93 | YES | 1 | 6 | 47 | 1.52 | 0.2 |
| 24 | `415_inline_images` | 41/42 | 1 | +15.8 | 21.8 | 2 | 2 | 2 | 0 | 5.67 | YES | 0 | 0 | 0 | - | 12.0 |
| 25 | `417_rotate180_and_mirrored` | 41/42 | 2 | +2.3 | 51.5 | 8 | 4 | 8 | 4 | 13.37 | YES | 0 | 0 | 0 | - | 5.6 |
| 26 | `41_coloured_headings_white_bg` | 41/42 | 1 | +10.0 | 15.0 | 36 | 2 | 29 | 27 | 4.28 | YES | 3 | 12 | 24 | 0.83 | 0.7 |
| 27 | `53_single_space_body_15_headings` | 41/42 | 1 | -2.1 | 4.8 | 23 | 2 | 7 | 5 | 1.51 | no | 0 | 0 | 0 | - | 0.30000000000000004 |
| 28 | `61_two_col_abstract_spanning` | 41/42 | 1 | -4.4 | 8.6 | 39 | 2 | 26 | 24 | 2.78 | YES | 1 | 1 | 25 | -4.4 | 0.3 |
| 29 | `73_marksheet_subject_marks_grade` | 41/42 | 1 | +7.9 | 11.8 | 64 | 4 | 58 | 54 | 3.76 | YES | 1 | 9 | 54 | 0.88 | 0.25 |
| 30 | `annual-review-2col-uneven-columns` | 41/42 | 1 | -6.8 | 13.3 | 44 | 3 | 42 | 39 | 4.1 | YES | 1 | 3 | 40 | -2.27 | 0.3 |
| 31 | `balance-sheet-and-profit-loss` | 46/47 | 2 | -11.9 | 40.0 | 172 | 10 | 168 | 158 | 15.99 | YES | 2 | 47 | 188 | -0.25 | 0.8 |
| 32 | `balance-sheet-two-columns-of-figures` | 41/42 | 1 | +13.0 | 13.6 | 94 | 5 | 90 | 85 | 5.46 | YES | 2 | 16 | 96 | 0.81 | 0.2 |
| 33 | `bus-timetable-station-left-times-right` | 41/42 | 1 | +4.8 | 119.4 | 177 | 9 | 169 | 160 | 51.68 | YES | 1 | 33 | 165 | 0.15 | 0.1 |
| 34 | `electricity-bill` | 46/47 | 1 | +11.5 | 65.2 | 125 | 7 | 118 | 111 | 25.86 | YES | 3 | 23 | 120 | 0.5 | 0.7 |
| 35 | `eway-bill` | 46/47 | 1 | +27.1 | 162.1 | 129 | 7 | 124 | 117 | 72.35 | YES | 3 | 24 | 119 | 1.13 | 3.5 |
| 36 | `gst-invoice-3line-items` | 46/47 | 1 | +23.7 | 98.3 | 106 | 6 | 103 | 97 | 42.55 | YES | 2 | 13 | 88 | 1.82 | 8.95 |
| 37 | `insurance-policy-schedule` | 46/47 | 1 | +19.0 | 93.8 | 107 | 6 | 97 | 91 | 38.29 | YES | 3 | 22 | 98 | 0.86 | 0.5 |
| 38 | `invoice-line-items-qty-rate-amount` | 46/47 | 1 | +8.0 | 30.9 | 87 | 5 | 82 | 77 | 11.61 | YES | 1 | 12 | 72 | 0.67 | 0.4 |
| 39 | `landscape-page-inside-portrait-document` | 46/47 | 3 | +9.7 | 76.6 | 107 | 7 | 92 | 85 | 31.1 | YES | 1 | 11 | 88 | 0.88 | 0.7 |
| 40 | `legal-pleading-us-01` | 41/42 | 2 | -2.4 | 7.7 | 56 | 3 | 25 | 22 | 2.19 | YES | 2 | 2 | 82 | -1.2 | 0.2 |
| 41 | `marksheet-subject-left-marks-right` | 46/47 | 1 | +17.0 | 90.6 | 109 | 6 | 85 | 79 | 33.2 | YES | 3 | 20 | 80 | 0.85 | 0.25 |
| 42 | `marksheet-university-consolidated` | 46/47 | 1 | +15.6 | 163.3 | 164 | 9 | 150 | 141 | 64.79 | YES | 3 | 21 | 151 | 0.74 | 3.0 |
| 43 | `mobile-bill` | 46/47 | 1 | +10.4 | 174.9 | 112 | 6 | 107 | 101 | 78.07 | YES | 3 | 24 | 101 | 0.43 | 0.7 |
| 44 | `payslip-label-left-amount-right` | 41/42 | 1 | +7.3 | 91.4 | 117 | 6 | 97 | 91 | 38.4 | YES | 3 | 21 | 84 | 0.35 | 0.2 |
| 45 | `price-list-right-aligned-amounts` | 41/42 | 1 | +15.8 | 565.9 | 201 | 11 | 162 | 151 | 199.63 | YES | 1 | 38 | 152 | 0.42 | 0.4 |
| 46 | `purchase-order` | 46/47 | 1 | +9.6 | 105.4 | 106 | 6 | 99 | 93 | 43.01 | YES | 1 | 13 | 104 | 0.74 | 0.3 |
| 47 | `report-2col-table-spanning-both-columns` | 46/47 | 1 | +1.7 | 5.1 | 90 | 5 | 19 | 14 | 1.84 | no | 1 | 7 | 49 | 0.24 | 0.15000000000000002 |
| 48 | `salary-slip-corporate` | 46/47 | 1 | +10.8 | 49.6 | 155 | 8 | 150 | 142 | 19.14 | YES | 3 | 22 | 123 | 0.49 | 1.2 |
| 49 | `table-with-merged-cells` | 46/47 | 1 | +15.5 | 20.5 | 87 | 5 | 82 | 77 | 8.13 | YES | 1 | 12 | 91 | 1.29 | 1.2 |
| 50 | `table-with-no-header-row` | 46/47 | 1 | +11.1 | 371.7 | 215 | 11 | 196 | 185 | 143.52 | YES | 1 | 26 | 208 | 0.43 | 1.3 |
| 51 | `two-tables-stacked-with-no-gap` | 46/47 | 1 | +14.5 | 50.5 | 72 | 4 | 67 | 63 | 19.48 | YES | 1 | 13 | 65 | 1.12 | 0.4 |

### 1a. The shared signature (this is the useful part)

The 51 are **not one mechanism**, but they share a strong, measurable structural signature:

| quantity | the 51 | the 39 clean |
|---|---:|---:|
| documents with >= 1 top-level `w:tbl` | **47 of 51 (92 %)** | **4 of 39 (10 %)** |
| median table rows | 12 | 0 |
| median in-cell paragraphs | 65 | 0 |

The four tableless members are `334_patent_document`, `415_inline_images`, `417_rotate180_and_mirrored`,
`53_single_space_body_15_headings`. The four clean documents that do carry a table are
`315_gazette_notification` (1 row), `54_two_column_body_full_width_header_footer` (1 row),
`62_two_col_newsletter_pull_quote` (1 row) and `63_three_column_brochure` (2 rows) — i.e. **only one clean
document in the whole corpus has a table with more than one row**. Any table-scoped arm therefore has a
clean-document blast radius of at most 4 documents, and `315_gazette_notification` is a known casualty
(it lost `18_displacement`, n_out 0 -> 11, in the attempt-52 line-box experiment — ledger `reasons[49]`).

Three more signature facts:

1. **The drift is ~0.8 pt per table row.** Median `med_dy / rows` over the 47 table documents is
   **0.830 pt per row**. The measured Google charge for a
   ruled table row is 0.75 pt (`HYPOTHESES.md` §18_displacement, 27 Nov probe, 8 variants, both renderers).
   So the largest sub-class is exactly the ruled-row pitch charge: the error is one small constant per row
   and it accumulates down the page.
2. **`n_out / runs_matched` has median 0.91** — nine runs in ten are out of tolerance. This is not a
   handful of stray runs; the whole page is displaced.
3. **48 of 51 violate clause 3** (a single run more than twice its own tolerance out). Only three do not:
   `53_single_space_body_15_headings` (worst 4.83 pt at 10 pt = 1.51x), `27_two_column_left_short_txtpos`
   (1.72x), `report-2col-table-spanning-both-columns` (1.84x). And two documents have `n_out == budget`
   (`334_patent_document` 2 of 2, `415_inline_images` 2 of 2) — they fail **only** on clause 3, i.e. on one run.

So a drift fix alone cannot close a document unless it also fixes the largest outlier run. The worst
outliers are heterogeneous and are not all pitch drift: `price-list-right-aligned-amounts` worst run is
`₹` at 565.94 pt, `table-with-no-header-row` `Diesel` at 371.71 pt, `341_shipping_manifest` `INNSA` at
328.26 pt — those are reflow / cell-placement displacements, not a 0.75 pt staircase.

### 1b. Caveat on the store

The committed Google store is not one engine. Of the 51 rows, 42 sit on engine `dc5072e4a11656a6` and 3 on
`a4814b5246bc0114`, both dated **27 Dec**; 5 sit on `6766bc0114fdab3b` dated 29 Dec and 1 dated 30 Dec. HEAD's
engine after attempt 69 is `748d29186d4dd1ee` (attempt 70 reverted). Four of the 51 (`302`, `306`, `335`, `393`)
were restamped after attempt 69 moved them; the other 47 were last measured before attempts 64/65/69 landed.
`benchmarks/STATE.json` (29 Dec 20:55) carries engine `74e602e1c+421fe4f7e3`. The 29 Dec census sub-agent
flagged the same thing. **The 51 is the number the store says; it is not a 30 Dec measurement of all 51.**

## 2. What is already refuted, and what is still untried

### 2a. Refuted (measured, reverted or refused) — do not rebuild

From `tools/p2w-bench/ATTEMPTS.json` (`18_displacement`: 67 attempts recorded, 59 reasons, state `open`,
status `PARKED`, parked 06 Dec, re-opened 29 Dec 22:44), `HYPOTHESES.md` §18_displacement and the findings.

| # | mechanism | outcome |
|---:|---|---|
| 1 | **`w:trHeight` tuning** (lower the declared row height to match Google) | REFUTED. Google lays a ruled row at `trHeight + 0.75 pt`, LO at `trHeight`; 8 probe variants, both renderers: no value of `trHeight` and no `hRule` gives the same row height in both. Every attempt that lowered `trHeight` made LO worse by the same 0.75 pt, and `regress.py` gates on LO. (`HYPOTHESES.md` §18; `FINDINGS/TABLE-ROW-PITCH-IS-FLOORED-BY-GOOGLE-8-VARIANTS-28NOV-fixer.md`) |
| 2 | **whole-row charge** (row height = page pitch + cell baseline at the row foot, paid below the baseline) | REFUTED on a 243-doc corpus pass: 42 improved, 6 worse; `marksheet` 10.71 -> 17.93; gate refused. Its named discriminators (deficit/rowH, before/rowH, lines-per-cell, `hRule`, absolute row height, page-foot, per-row fire-fraction) all died on 14 documents. (reasons 2-11, 13, 14) |
| 3 | **per-row Bresenham ramp** | REFUTED: `two-tables-stacked-with-no-gap` 5 out -> 25 out. (reason 4) |
| 4 | **`tblBorders/insideH` -> per-cell `w:pBdr`** (arms 15/36/37/43-48) | The drift IS removed — pitch 19.15 -> 18.40 = the source, 26 rules still drawn — **but it clears no document**: the table top is a separate pre-existing +5.91 pt, and unscoped `w:pBdr` cost 5 Google checks and 10 LO checks. The 2-part arm (pBdr + spacer before 172->55) takes `table-with-no-header-row` from n_out 196 to **4 of budget 11**, med_dy 11.1 -> -1.2 — and it **still fails**, on one 216 pt run (the footer written as the last BODY paragraph). Same arm on 5 more solo-18 docs: n_out identical on 5 of 6, and `402_calendar_month_grid` LOSES `59_shape_anchor`. |
| 5 | **table-top deficit** (charge a negative spacer gap to row 0) | measured, not landed. (reason 20) |
| 6 | **spacer `w:line` charge / dose 0.70->1.00 / 40 tw hairline** | `362_price_list_dense` med_dy 7.7 -> 4.4; no document became clean. (reasons 24-28, 39) |
| 7 | **`rowgap.py` arm** (the table's carried gap) | closed at corpus scale: 61 of 244 moved, 8 improved, 25 worse in LO. (reasons 34-36) |
| 8 | **`AUTO_LINE_EM` 1.15 -> 1.20** (one constant for all faces) | 193 moved; 15 gained, **38 lost**, 2 page-count refusals; Google clean 30 -> 14. |
| 9 | **per-face auto line box** `autoLineEm(face)` (DejaVuSerif 1.2002, DejaVuSans 1.215, Noto ...) | 60 moved; 13 gained, 4 clean, 9 lost, 1 refusal. Refused. |
| 10 | **size-keyed DejaVuSerif box** (1.2002 only at >= 9.5 pt) | 25 moved; 7 gained, 3 clean, 1 lost. Refused. |
| 11 | **box-exact line box in the EXACT branch** (attempts 64/65) | **LANDED.** 2 clean (`304`, `317`), 0 lost. Google clean 36 -> 38. |
| 12 | **box-exact in the AUTO branch, scoped** (attempt 66) | 37 moved, displacement fell on every doc measured (303 med 15.0 -> 8.2) — **0 clean**, and `300_prescription_rx` became a page-count refusal 1 -> 2. Reverted. |
| 13 | **face whitelist on the cell arm** (attempt 67: Arial/TNR/Courier/Georgia/Calibri/Helvetica) | 21 moved, 0 gained, 0 clean. Reverted. |
| 14 | **hairline cell box arm + pitch cap** (attempt 68) | 17 moved, 10 gained `23_line_pitch`, but `402_calendar_month_grid` and `404_sudoku_grid` LOST `59_shape_anchor`. Reverted. |
| 15 | **size-scoped (<= 9.5 pt) hairline cell box arm** (attempt 69) | **LANDED.** 15 moved, 10 gained `23_line_pitch`, 0 lost, **0 new clean**. |
| 16 | **widened cell scope to `line < box`** (attempt 68b, 30 Dec) | 35 moved, 0 gained, 0 lost; displacement moved only 0.1-0.5 pt. Reverted. |
| 17 | **Arial auto box / Arial ascent box / Arial exact form** (attempts 56-58) | LO share@5 worse on every document measured. |
| 18 | **Arial auto-box in table cells** (attempt 61) | 41 moved, 0 gained, 0 clean. |
| 19 | **`w:sz` border-width probe** (attempt 62) | the one variable of the ruled-row construct never varied; refuted. |
| 20 | **linebox arm** (`w:line=13 exact` -> Google's 1.18 em floor, surplus paid out of `w:before`, then a debt off `w:pgMar/@w:top` limited to one-page sources) | **The only arm that ever made a solo-18 document CLEAN in Google: `415_inline_images` 41/42 -> 42/42, same-run control 41/42.** Full-corpus pass: **29 LibreOffice documents LOSE a check, 7 gain, net -29**. Refuted as landable; kept behind `P2W_LINEBOX_TIER2`, default off. It reaches only **19 of the 47** solo-18 documents (28 carry zero exact line boxes), and clears 1. |
| 21 | rung guard A1, row-rung withdrawal on uniform grids, cell slack 40 tw, page-baseline arm, Indic cluster join, prescribed last-row guard | each measured and refuted (reasons 12, 16, 19, 22, 23, 7, 10). |

Two negative results worth carrying forward:

- **No engine-visible predicate separates the gains from the losses**: 2806 thresholds screened, 0 separators.
- `HYPOTHESES.md` §18's own conclusion, 27 Nov, is still the class's honest summary: *"the horizontal rules
  must leave the table"* — and the arms that did move the rules (4, 14) then failed on a second, independent
  residual (table top / footer-as-body-paragraph / `59_shape_anchor`).

### 2b. Still untried

The 30 Dec sub-agent (`tools/p2w-bench/FINDINGS/30DEC-TWO-AGENTS-18DIS-BETWEEN-ROWS-RULE-CARRIER-AND-TXT-OWNER-MERGE-30DEC-agent.md`)
concluded the construct space is exhausted **except one family that was never built**:

> **the horizontal rule of a ruled table carried by a zero-height paragraph BETWEEN two `w:tr` rows
> (or by a line shape), instead of `w:tblBorders/insideH`.**

It has no attempt in `ATTEMPTS.json` and no finding. `HYPOTHESES.md` §18's `next:` line names both halves;
the first (per-cell `w:pBdr`) is arms 15/36/37/43-48 and is refuted, the second has never been built. The
engine emits no `w:pBdr` at all at HEAD.

- Blast radius: **26 of the 51** solo-18 documents carry a drawn `insideH` (82 of 244 corpus-wide).
- Cheapest discriminator, no build: one byte edit on the built `303_discharge_summary.docx` (delete `insideH`,
  insert a zero-height `w:pBdr` paragraph between each pair of `w:tr`), one Google render.
- **Expected effect: n_out 37 -> ~33, worst_dy 15.6 -> ~12.8 — still failing.** The prior is negative: the
  unscoped `w:pBdr` arm already lost 5 Google and 10 LO checks.

A second untried measurement (not a construct): the linebox arm was measured in Google on **one** document
(415) and in LibreOffice on all 244. A whole-corpus Google pass on the ceiling-scoped variant, which would
say whether the 29 LO losses are the only blocker, has never been run. The 22 Dec attempt-40 note is the
same gap in a different form: *"NOT landed: 8002 such paragraphs in 164 of 244 docs need a whole-corpus
Google pass."*

## 3. Is there ONE construct likely to clear a subset of the 51 without regressing the 39?

**No. `18_displacement` is a wall at HEAD.** Three measured reasons, in order of weight:

1. **The class is not one mechanism, and the check is three clauses.** 48 of the 51 already violate clause 3
   (one run more than 2x its own tolerance out), and the largest outlier runs are 100-566 pt displacements
   (`₹` at 565.94, `Diesel` at 371.71, `INNSA` at 328.26) — reflow and cell-placement errors, not a pitch
   staircase. A construct that removes the 0.75 pt/row drift leaves those documents failing. This is measured,
   not predicted: the `insideH`->`pBdr` + table-top arm took `table-with-no-header-row` from 196 out-runs to
   **4 of a budget of 11** and the document still failed, on one 216 pt run.
2. **The one construct that does clear a solo-18 document costs 29 documents in the secondary renderer.**
   The linebox arm is the only thing in 67 attempts that produced a Google clean document from this set
   (`415_inline_images` 41/42 -> 42/42, with a same-run control), and it was refuted at corpus scale on the
   LibreOffice leg (net -29 checks). `regress.py` gates on LibreOffice, so it cannot land as measured.
3. **Everything that landed on this class in the last week moved checks, not documents.** Attempts 64/65 and
   69 landed and took Google clean 36 -> 38, but the two documents they closed (`304`, `317`) were
   *not* in the solo-18 set at the time; attempt 69 landed 10 `23_line_pitch` gains and 0 new clean
   documents. The best measured attempt on the solo-51 (68, the hairline cell scope, 10 gains in Google,
   0 losses except two `59_shape_anchor` regressions) was still reverted.

**If one has to name the closest thing to a lead, it is not a table construct at all:**

| document | why it is the closest |
|---|---|
| `415_inline_images` | 2 runs total, budget 2, n_out 2 — fails on **one** run, 5.67x its tolerance, at 21.82 pt. It is one of the 19 documents that carry an exact line box, and the linebox arm is already **measured** to take it to 42/42 in Google. Its cost is the 29 LO regressions corpus-wide, not anything about 415. |
| `334_patent_document` | n_out 2 == budget 2; fails only clause 3, on `Dated this 18th day of March 2024` at -25.93 pt. Tableless, 10 anchored drawings. Also the only solo-51 document with `med_dy` 1.2 pt. |
| `53_single_space_body_15_headings` | the only solo-51 document that is both clause-3-clean (1.51x) and has no table; 23 runs, budget 2, n_out 7, excess 5. Its dy is a 0.30 pt/line ramp over single-spaced `w:line=240 w:lineRule=auto` body paragraphs — the exact shape attempts 64/65 fixed for two other documents. |

None of the three is cleared by any landed or measured arm at HEAD.

## 4. What would change the answer

A **measurement**, not a mechanism:

1. **Re-measure the 51 on the tree engine.** 45 of the 51 store rows are dated 27 Dec on engines
   `dc5072e4a11656a6` / `a4814b5246bc0114`; HEAD is `748d29186d4dd1ee` and attempts 64/65/69 landed after
   those rows were written. The store is not one engine, so "51 documents fail exactly one check" is a
   statement about the committed store, not about HEAD's build. This is the cheapest thing that could
   change the number, and it has not been done.
2. **A whole-corpus Google pass on the linebox arm** (tier 2 with the `w:pgMar`-top ceiling), the one arm
   already measured to close a solo-18 document. Only the LibreOffice leg was run on all 244 (29 lose, 7
   gain). If the 29 LO losses are a LibreOffice-leg artefact of the kind `FINDINGS/04DEC-REGRESSION-LIST-
   IS-A-LIBREOFFICE-ARTIFACT-ELECTRICITY-BILL-47-47-1446-fixer.md` describes, the arm becomes landable for
   **+1 clean document** — not a class fix, but a real one.
3. **The between-rows rule carrier** (zero-height `w:pBdr` paragraph between `w:tr` rows, or a line shape):
   never built, no attempt in the ledger, 26 of the 51 in blast radius, one byte edit on
   `303_discharge_summary` to falsify it. Expected to fail anyway.

What would **not** change it: another line-box constant, another `trHeight` value, another face whitelist,
another scope on the cell arm, or any arm that leaves the 100-566 pt outlier runs in place — those have all
been measured, most of them more than once.

### What the ROTATION.json entry actually says

`tools/p2w-bench/ROTATION.json` `exhausted.18_displacement` is dated **25 Nov 21:07** and its text is stale:
it says "20 recorded attempts have moved 1 document of this class's 122" while `ATTEMPTS.json` now records
**67** attempts, and the class was re-opened on 29 Dec 22:44 (`status: PARKED`, `state: open`, `why`:
"re-opened 2026-12-29T22:44Z; the skip state was lifted"). The `Overturned by:` clause — "one measured
attempt that moves a document under this class on the current engine" — **has been satisfied since**:
attempts 64 and 65 were KEPT and took `304_package_insert_small_print` (med_dy 117.3 -> -1.5, 45/47 -> 47/47)
and `317_rti_response` (med 18.1 -> -2.3, 41/42 -> 42/42) to Google clean by clearing `18_displacement`.
Attempts 54/55 and 51/52 (all reverted) had earlier produced clean documents on `310_court_judgment`,
`313_power_of_attorney`, `321_auditors_report`, `334_patent_document`, `370_offer_letter` and
`legal-pleading-us-01`. The exhaustion mark is an artefact of the 25 Nov text, not a live judgement.

## 5. Method

```
git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
# census: python3 over benchmarks/gverify/*.json  (244 files, failed[] length 1 and == ['18_displacement'])
# join:    tools/p2w-bench/18DEC-ingap-per-document.csv  (244 rows: top_level_tables, rows, in_cell_paragraphs)
# ledger:  tools/p2w-bench/ATTEMPTS.json['18_displacement']  (attempts 67, reasons 59, history 20)
# docs:    tools/p2w-bench/HYPOTHESES.md §18_displacement (lines 13-38);
#          tools/p2w-bench/FINDINGS/30DEC-TWO-AGENTS-18DIS-...-30DEC-agent.md;
#          tools/p2w-bench/FINDINGS/29DEC-AGENT-THE-27-SOLO-18-DOCS-WITH-NO-DRAWN-INSIDEH-...-29DEC-agent.md;
#          FINDINGS/29DEC-18DIS-SHAPE-A-CENSUS-44-DOCS-29DEC-agent.md;
#          FINDINGS/30DEC-18_DISPLACEMENT-ATT66-...; 30DEC-REGRESSION-364-ATTEMPT68/69/70-...
```

Nothing was built, converted, committed or pushed. The clone is unmodified.

