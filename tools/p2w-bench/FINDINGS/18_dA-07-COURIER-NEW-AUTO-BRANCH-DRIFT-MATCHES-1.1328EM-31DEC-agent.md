# 18_displacement — the 50 documents whose only failing Google check it is

Read-only analysis of the committed measurement store `benchmarks/gverify/*.json` (244 records) and the
built `.docx` corpus. No repository file was modified and no renderer was run.

## Sources, and how each column was obtained

| quantity | source |
|---|---|
| population (`failed == ["18_displacement"]`) | `benchmarks/gverify/*.json` → **50** records |
| sign of the drift | `displacement.med_dy` — the check's own sign, `dy = render_roy − source_roy`, so **positive = render sits low**, negative = render sits high |
| `worst_dy`, `n_out`, `runs_matched`, `budget` | `displacement.worst_dy`, `displacement.n_out`, `displacement.runs_matched`, `displacement.pages[0].budget` |
| observed step (pt/line) | median gap between consecutive distinct `|dy|` levels in `displacement.out_runs` |
| accumulation test | ladder score (share of those gaps within 15% of the step), `n_distinct` levels, modal share |
| run size used for the prediction | median `size` of `displacement.out_runs` (the *displaced* runs, not the document's body size) |
| `w:lineRule` counts | every `w:p` of `word/document.xml`, by its `w:pPr/w:spacing/@w:lineRule` |
| faces and point sizes | every run carrying text, `w:rFonts/@w:ascii` and `w:sz/@w:val`÷2, weighted by character count |
| `w:tbl` | presence of a `w:tbl` element in `word/document.xml` |

**The `.docx` corpus.** The brief points at `/scratch/work/p2w/out/<name>.docx`; that directory does not
exist in this sandbox (neither does `/scratch/work/p2w/corpus`). The corpus was read instead from the
repository's committed build, `tools/engine-verify/--help/<name>.docx` (244 files, one per record).
For **32 of the 50** the sha256 of `word/document.xml` equals the record's `docxml` field, so those are
provably the measured build; for the other **18** it is not (no committed version of those files
reproduces the stored hash — the store was written from a local build that was never committed). For
those, structure is used as build-stable evidence, as the 23DEC census did. `legal-pleading-us-01` is one
of the 18; its numbered paragraphs are `Courier New 10 pt` in both the 23 Dec and the 22 Dec committed
builds, and the record's own `out_runs` (10 pt, text `"4"`…`"28"`) fix the run size and the ladder
independently of the bytes.

**Two further limits of the store**, both stated in the repo's own check code:

* `out_runs` carries no y coordinate (`abs_pt`, `dy`, `size`, `text` only), so "accumulates with line
  number" is *inferred* from the shape of the `|dy|` levels, not read off a y axis.
* `out_runs` is the top 40 by `|dy|` (truncated for 31 of the 50), and `n_out` is summed only over
  failing pages.
* The 50 records are stamped with 4 different `engine` hashes (dc5072e4×39, 6766bc01×6, 617f6a1e×2, a4814b52×3) and dates 27–30 Dec, so this is not
  one homogeneous measurement run.

## Ranked table — negative (render-high), accumulating drift, against the Courier New prediction

`predicted step` = `0.0172 em × run size`: the per-line loss if Google lays a **1.1328 em** line box where
the engine's `AUTO_LINE_EM = 1.15` (and the docx's `w:line="240" w:lineRule="auto"`) assumed 1.15 em.
Ranked by `observed / predicted` — 1.00 is an exact match.

| # | document | sign | observed step (pt/line) | run size (pt) | observed (em) | predicted step, Courier New at that size (pt) | obs/pred | n_out | budget | uses Courier New | has w:tbl | ladder | n_distinct |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|:--:|:--:|---:|---:|
| 1 | `legal-pleading-us-01` | negative (render high) | 0.17 | 10.0 | 0.0170 | 0.172 | **0.99** | 25 | 3 | yes (3% of chars) | yes | 1.00 | 25 |
| 2 | `27_two_column_left_short_txtpos` | negative (render high) | 0.33 | 8.8 | 0.0375 | 0.151 | **2.18** | 12 | 2 | no | yes | 0.67 | 10 |
| 3 | `annual-review-2col-uneven-columns` | negative (render high) | 0.35 | 9.3 | 0.0376 | 0.160 | **2.19** | 42 | 3 | no | yes | 0.80 | 31 |
| 4 | `61_two_col_abstract_spanning` | negative (render high) | 0.35 | 8.8 | 0.0398 | 0.151 | **2.31** | 26 | 2 | no | yes | 0.82 | 18 |

Only the first row matches the Courier New line box. The other three sit at 0.0375–0.0398 em per line,
2.2× the −0.0172 em delta — that would need a face whose line box is 1.112 em, which no measured face
has; and none of the three uses Courier New at all (all three are Times New Roman documents).

### The one exact match: `legal-pleading-us-01`

* Its 25 out-runs are the pleading's **line numbers**, `"4"` … `"28"`, all 10 pt, all with negative `dy`.
* Using the line number as the line index, the regression of `dy` on line number is
  **−0.17190 pt/line, R² = 0.999995, over lines 4–28**; the prediction is
  `−0.0172 × 10 = −0.1720 pt/line` — a 0.06% match.
* The built `.docx` shows the mechanism at source: each of those numbered paragraphs is
  `w:rFonts w:ascii="Courier New"`, `w:sz w:val="20"` (10 pt), and
  `w:spacing w:line="240" w:lineRule="auto"` — the **auto** construct, so Google lays its own box.
* It is the only document in the 50 whose displaced runs are Courier New runs: all **25 of 25** out-runs
  match a `Courier New` run in the built document. The only other Courier New documents in the 50 are
  `price-list-right-aligned-amounts` (9 of its 40 reported runs) and `payslip-label-left-amount-right`
  (1 of 40), and both are positive-drift.
* Google's measured Courier New box is 1.1328 em against the assumed 1.15 em, so the render loses
  `0.0172 × 10 = 0.172 pt` per line and the loss accumulates; the line numbers, being consecutive, are
  the only instrument in the corpus that measures the per-line step directly.

## All 50 — the four requested measurements

`auto / exact` = number of `w:p` whose `w:spacing` says `lineRule="auto"` / `lineRule="exact"` (any
remainder has no `w:spacing`). `accumulates` = the ladder test above.

| document | (a) sign of drift | (b) accumulates with line no. | (c) auto / exact | (d) faces and point sizes (char share) | med_dy | worst_dy | n_out / matched | budget |
|---|---|:--:|---|---|---:|---:|---:|---:|
| `balance-sheet-and-profit-loss` | negative (render high) | no | 17 / 191 | Arial 7.0pt 66%; Arial 6.5pt 16%; Arial 6.0pt 10%; Times New Roman 11.0pt 4% | -11.9 | 40.0 | 168 / 172 | 5 |
| `annual-review-2col-uneven-columns` | negative (render high) | yes | 43 / 3 | Times New Roman 9.0pt 90%; Arial 6.5pt 2%; Times New Roman 9.5pt 2%; Arial 7.5pt 2% | -6.8 | 13.3 | 42 / 44 | 3 |
| `61_two_col_abstract_spanning` | negative (render high) | yes | 37 / 1 | Times New Roman 8.5pt 89%; Times New Roman 13.0pt 4%; Times New Roman 8.0pt 3%; Times New Roman 12.0pt 2% | -4.4 | 8.6 | 26 / 39 | 2 |
| `27_two_column_left_short_txtpos` | negative (render high) | yes | 31 / 4 | Times New Roman 8.5pt 61%; Times New Roman 9.0pt 23%; Times New Roman 8.0pt 5%; Times New Roman 7.5pt 5% | -2.5 | 5.3 | 12 / 33 | 2 |
| `legal-pleading-us-01` | negative (render high) | yes | 106 / 3 | Times New Roman 12.0pt 97%; Courier New 10.0pt 3% | -2.4 | 7.7 | 25 / 112 | 3 |
| `53_single_space_body_15_headings` | negative (render high) | no | 21 / 0 | Times New Roman 10.0pt 75%; Times New Roman 9.0pt 13%; Times New Roman 8.5pt 5%; Arial 8.0pt 3% | -2.1 | 4.8 | 7 / 23 | 2 |
| `29_dot_leaders_txtpos` | negative (render high) | no | 18 / 11 | Times New Roman 10.0pt 77%; Times New Roman 8.5pt 11%; Arial 8.0pt 4%; Times New Roman 9.5pt 3% | -1.2 | 9.3 | 12 / 52 | 3 |
| `316_contract_with_schedules` | positive (render low) | no | 27 / 16 | DejaVuSerif 9.5pt 83%; DejaVuSans 8.0pt 9%; DejaVuSerif 10.0pt 6%; DejaVuSerif 12.0pt 2% | 1.1 | 9.8 | 19 / 42 | 3 |
| `334_patent_document` | positive (render low) | no | 28 / 0 | DejaVuSerif 8.5pt 76%; DejaVuSans 7.0pt 9%; DejaVuSans 9.0pt 6%; DejaVuSans 8.5pt 5% | 1.2 | 25.9 | 2 / 32 | 2 |
| `365_recipe_card` | positive (render low) | no | 15 / 27 | DejaVuSerif 8.5pt 57%; DejaVuSans 8.5pt 30%; DejaVuSans 8.0pt 11%; DejaVuSerif 20.0pt 1% | 1.2 | 17.4 | 17 / 45 | 3 |
| `report-2col-table-spanning-both-columns` | positive (render low) | no | 37 / 50 | Times New Roman 9.0pt 78%; Arial 7.0pt 12%; Times New Roman 7.0pt 4%; Arial 7.5pt 3% | 1.7 | 5.1 | 19 / 90 | 5 |
| `335_msds_safety_data_sheet` | positive (render low) | no | 0 / 45 | DejaVuSerif 8.0pt 70%; DejaVuSans 7.0pt 18%; DejaVuSans 6.5pt 7%; DejaVuSans 7.5pt 4% | 2.3 | 13.3 | 17 / 47 | 3 |
| `417_rotate180_and_mirrored` | positive (render low) | no | 0 / 9 | Arial 11.0pt 88%; Arial 16.0pt 12% | 2.3 | 51.5 | 8 / 8 | 2 |
| `374_org_chart` | positive (render low) | no | 9 / 11 | DejaVuSans 7.0pt 32%; DejaVuSans 7.5pt 30%; DejaVuSans 6.5pt 16%; DejaVuSans 5.5pt 12% | 4.5 | 52.2 | 20 / 21 | 2 |
| `bus-timetable-station-left-times-right` | positive (render low) | yes | 7 / 166 | Arial 8.0pt 44%; Times New Roman 8.5pt 22%; Arial 7.0pt 11%; Arial 6.0pt 10% | 4.8 | 119.4 | 169 / 177 | 9 |
| `payslip-label-left-amount-right` | positive (render low) | no | 7 / 88 | Arial 8.0pt 32%; Arial 7.5pt 29%; Arial 7.0pt 25%; Arial 6.5pt 7% | 7.3 | 91.4 | 97 / 117 | 6 |
| `362_price_list_dense` | positive (render low) | no | 2 / 261 | DejaVuSans 5.5pt 62%; DejaVuSansMono 5.5pt 32%; DejaVuSans 6.5pt 4%; DejaVuSans 11.0pt 1% | 7.7 | 11.1 | 255 / 258 | 13 |
| `73_marksheet_subject_marks_grade` | positive (render low) | no | 7 / 55 | Times New Roman 9.0pt 75%; Times New Roman 8.0pt 11%; Times New Roman 10.5pt 7%; Times New Roman 13.0pt 4% | 7.9 | 11.8 | 58 / 64 | 4 |
| `invoice-line-items-qty-rate-amount` | positive (render low) | no | 14 / 73 | Arial 7.5pt 59%; Arial 7.0pt 35%; Arial 9.0pt 3%; Arial 13.0pt 2% | 8.0 | 30.9 | 82 / 87 | 5 |
| `16_right_aligned_amounts_txtpos` | positive (render low) | no | 7 / 66 | Times New Roman 9.0pt 66%; Times New Roman 8.5pt 21%; Arial 8.0pt 6%; Times New Roman 11.0pt 3% | 8.2 | 32.7 | 53 / 64 | 4 |
| `370_offer_letter` | positive (render low) | no | 20 / 18 | DejaVuSerif 10.5pt 57%; DejaVuSans 8.5pt 24%; DejaVuSans 7.5pt 7%; DejaVuSerif 10.0pt 5% | 9.1 | 10.7 | 24 / 36 | 2 |
| `402_calendar_month_grid` | positive (render low) | yes | 3 / 48 | DejaVuSans 11.0pt 35%; DejaVuSans 6.0pt 26%; DejaVuSans 8.0pt 19%; DejaVuSans 7.0pt 14% | 9.1 | 18.6 | 36 / 46 | 3 |
| `purchase-order` | positive (render low) | no | 21 / 105 | Arial 7.0pt 57%; Arial 6.5pt 35%; Arial 6.0pt 5%; Arial 12.0pt 2% | 9.6 | 105.4 | 99 / 106 | 6 |
| `landscape-page-inside-portrait-document` | positive (render low) | no | 31 / 91 | Times New Roman 9.0pt 59%; Arial 7.0pt 26%; Arial 6.5pt 4%; Times New Roman 8.5pt 3% | 9.7 | 76.6 | 92 / 124 | 5 |
| `25_signature_block_underscores_txtpos` | positive (render low) | no | 17 / 22 | Times New Roman 10.0pt 56%; Times New Roman 8.5pt 15%; Times New Roman 9.5pt 14%; Arial 8.0pt 5% | 9.8 | 40.8 | 26 / 39 | 2 |
| `41_coloured_headings_white_bg` | positive (render low) | no | 10 / 27 | Times New Roman 10.0pt 49%; Times New Roman 9.0pt 24%; Arial 8.0pt 8%; Arial 9.0pt 7% | 10.0 | 15.0 | 29 / 36 | 2 |
| `mobile-bill` | positive (render low) | no | 8 / 104 | Arial 7.0pt 71%; Arial 6.5pt 16%; Arial 6.0pt 12%; Arial 13.0pt 1% | 10.4 | 174.9 | 107 / 112 | 6 |
| `salary-slip-corporate` | positive (render low) | no | 9 / 126 | Arial 7.0pt 54%; Arial 6.5pt 16%; Arial 7.5pt 16%; Arial 8.0pt 11% | 10.8 | 49.6 | 150 / 155 | 8 |
| `table-with-no-header-row` | positive (render low) | no | 5 / 209 | Arial 7.0pt 90%; Arial 6.0pt 4%; Arial 6.5pt 3%; Times New Roman 13.0pt 2% | 11.1 | 371.7 | 196 / 215 | 11 |
| `electricity-bill` | positive (render low) | no | 7 / 123 | Arial 7.0pt 70%; Arial 6.5pt 21%; Arial 6.0pt 4%; Arial 10.5pt 3% | 11.5 | 65.2 | 118 / 125 | 7 |
| `22_invoice_four_columns_txtpos` | positive (render low) | no | 10 / 59 | Times New Roman 9.0pt 66%; Times New Roman 8.5pt 16%; Times New Roman 9.5pt 7%; Arial 8.0pt 6% | 11.8 | 38.9 | 59 / 71 | 4 |
| `325_demat_holdings_statement` | positive (render low) | no | 6 / 74 | DejaVuSans 7.0pt 75%; DejaVuSans 7.5pt 7%; DejaVuSans 8.0pt 4%; DejaVuSans 13.0pt 4% | 12.1 | 48.6 | 82 / 84 | 5 |
| `393_spectrum_peak_table` | positive (render low) | no | 0 / 26 | DejaVuSans 7.5pt 37%; DejaVuSans 6.5pt 37%; DejaVuSans 7.0pt 17%; DejaVuSans 10.0pt 9% | 12.1 | 15.3 | 23 / 24 | 2 |
| `302_radiology_report` | positive (render low) | no | 21 / 17 | DejaVuSerif 8.5pt 47%; DejaVuSans 8.5pt 19%; DejaVuSans 6.5pt 11%; DejaVuSans 7.0pt 10% | 12.6 | 21.0 | 30 / 33 | 2 |
| `balance-sheet-two-columns-of-figures` | positive (render low) | no | 8 / 98 | Arial 7.5pt 64%; Arial 6.5pt 20%; Arial 7.0pt 9%; Times New Roman 7.0pt 3% | 13.0 | 13.6 | 90 / 94 | 5 |
| `381_incident_report_timeline` | positive (render low) | no | 12 / 50 | DejaVuSans 7.5pt 57%; DejaVuSerif 8.5pt 30%; DejaVuSans 7.0pt 5%; DejaVuSans 8.5pt 5% | 13.5 | 58.5 | 60 / 65 | 4 |
| `two-tables-stacked-with-no-gap` | positive (render low) | no | 4 / 66 | Arial 7.0pt 88%; Arial 6.5pt 5%; Times New Roman 13.0pt 4%; Arial 11.0pt 3% | 14.5 | 50.5 | 67 / 72 | 4 |
| `303_discharge_summary` | positive (render low) | no | 20 / 23 | DejaVuSerif 8.5pt 38%; DejaVuSans 8.0pt 26%; DejaVuSans 7.0pt 14%; DejaVuSans 8.5pt 13% | 15.0 | 15.6 | 37 / 45 | 3 |
| `table-with-merged-cells` | positive (render low) | no | 7 / 92 | Arial 7.0pt 51%; Arial 6.5pt 41%; Times New Roman 13.0pt 4%; Arial 11.0pt 4% | 15.5 | 20.5 | 82 / 87 | 5 |
| `marksheet-university-consolidated` | positive (render low) | no | 12 / 154 | Arial 7.0pt 60%; Arial 6.5pt 17%; Arial 7.5pt 6%; Arial 6.0pt 5% | 15.6 | 163.3 | 150 / 164 | 9 |
| `price-list-right-aligned-amounts` | positive (render low) | no | 6 / 153 | Times New Roman 8.0pt 58%; Courier New 7.0pt 15%; Times New Roman 8.5pt 13%; Arial 7.0pt 11% | 15.8 | 565.9 | 162 / 201 | 11 |
| `marksheet-subject-left-marks-right` | positive (render low) | no | 9 / 85 | Arial 7.5pt 37%; Arial 8.0pt 29%; Arial 7.0pt 18%; Arial 6.5pt 11% | 17.0 | 90.6 | 85 / 109 | 6 |
| `342_packing_list` | positive (render low) | no | 16 / 36 | DejaVuSans 7.0pt 41%; DejaVuSerif 7.0pt 20%; DejaVuSans 7.5pt 11%; DejaVuSans 8.5pt 10% | 17.4 | 18.6 | 50 / 51 | 3 |
| `301_lab_report_panel` | positive (render low) | no | 14 / 71 | DejaVuSans 8.0pt 38%; DejaVuSerif 8.5pt 15%; DejaVuSans 6.5pt 14%; DejaVuSans 7.0pt 13% | 17.6 | 68.6 | 86 / 88 | 5 |
| `320_balance_sheet_statutory` | positive (render low) | no | 7 / 81 | DejaVuSans 7.5pt 75%; DejaVuSans 7.0pt 14%; DejaVuSerif 7.5pt 3%; DejaVuSans 11.0pt 3% | 18.3 | 143.0 | 72 / 73 | 4 |
| `insurance-policy-schedule` | positive (render low) | no | 9 / 101 | Arial 7.0pt 71%; Arial 6.5pt 22%; Arial 6.0pt 5%; Arial 12.0pt 2% | 19.0 | 93.8 | 97 / 107 | 6 |
| `306_clinical_protocol_synopsis` | positive (render low) | yes | 0 / 100 | DejaVuSans 7.5pt 95%; DejaVuSans 13.0pt 3%; DejaVuSans 8.0pt 2% | 20.0 | 101.9 | 67 / 75 | 4 |
| `341_shipping_manifest` | positive (render low) | no | 4 / 301 | DejaVuSans 6.0pt 91%; DejaVuSans 7.0pt 4%; DejaVuSans 7.5pt 3%; DejaVuSans 13.0pt 2% | 20.8 | 328.3 | 274 / 304 | 16 |
| `gst-invoice-3line-items` | positive (render low) | no | 16 / 91 | Arial 6.5pt 52%; Arial 7.0pt 38%; Arial 6.0pt 7%; Arial 12.0pt 2% | 23.7 | 98.3 | 103 / 106 | 6 |
| `eway-bill` | positive (render low) | no | 7 / 122 | Arial 7.0pt 73%; Arial 6.5pt 17%; Arial 6.0pt 8%; Arial 9.0pt 2% | 27.1 | 162.1 | 124 / 129 | 7 |

## All 50 ranked by fit to the Courier New prediction

| rank | document | sign | accumulates | observed step (pt/line) | run size (pt) | predicted Courier New step (pt) | obs/pred | n_out | budget | Courier New | w:tbl |
|---:|---|---|:--:|---:|---:|---:|---:|---:|---:|:--:|:--:|
| 1 | `bus-timetable-station-left-times-right` | pos | yes | 0.03 | 8.6 | 0.148 | 0.20 | 169 | 9 | no | yes |
| 2 | `report-2col-table-spanning-both-columns` | pos | no | 0.12 | 9.0 | 0.155 | 0.81 | 19 | 5 | no | yes |
| 3 | `legal-pleading-us-01` | neg | yes | 0.17 | 10.0 | 0.172 | 0.99 | 25 | 3 | yes | yes |
| 4 | `370_offer_letter` | pos | no | 0.15 | 8.5 | 0.146 | 1.03 | 24 | 2 | no | yes |
| 5 | `402_calendar_month_grid` | pos | yes | 0.22 | 11.0 | 0.189 | 1.16 | 36 | 3 | no | yes |
| 6 | `53_single_space_body_15_headings` | neg | no | 0.22 | 10.0 | 0.172 | 1.28 | 7 | 2 | no | no |
| 7 | `balance-sheet-two-columns-of-figures` | pos | no | 0.20 | 7.8 | 0.134 | 1.49 | 90 | 5 | no | yes |
| 8 | `342_packing_list` | pos | no | 0.18 | 7.0 | 0.120 | 1.50 | 50 | 3 | no | yes |
| 9 | `price-list-right-aligned-amounts` | pos | no | 0.23 | 8.4 | 0.144 | 1.60 | 162 | 11 | yes | yes |
| 10 | `73_marksheet_subject_marks_grade` | pos | no | 0.25 | 9.0 | 0.155 | 1.61 | 58 | 4 | no | yes |
| 11 | `payslip-label-left-amount-right` | pos | no | 0.24 | 7.7 | 0.132 | 1.81 | 97 | 6 | yes | yes |
| 12 | `marksheet-subject-left-marks-right` | pos | no | 0.25 | 7.4 | 0.127 | 1.96 | 85 | 6 | no | yes |
| 13 | `27_two_column_left_short_txtpos` | neg | yes | 0.33 | 8.8 | 0.151 | 2.18 | 12 | 2 | no | yes |
| 14 | `annual-review-2col-uneven-columns` | neg | yes | 0.35 | 9.3 | 0.160 | 2.19 | 42 | 3 | no | yes |
| 15 | `61_two_col_abstract_spanning` | neg | yes | 0.35 | 8.8 | 0.151 | 2.31 | 26 | 2 | no | yes |
| 16 | `purchase-order` | pos | no | 0.32 | 7.0 | 0.120 | 2.66 | 99 | 6 | no | yes |
| 17 | `316_contract_with_schedules` | pos | no | 0.40 | 8.0 | 0.138 | 2.91 | 19 | 3 | no | yes |
| 18 | `invoice-line-items-qty-rate-amount` | pos | no | 0.42 | 7.6 | 0.131 | 3.25 | 82 | 5 | no | yes |
| 19 | `two-tables-stacked-with-no-gap` | pos | no | 0.43 | 7.4 | 0.127 | 3.34 | 67 | 4 | no | yes |
| 20 | `303_discharge_summary` | pos | no | 0.49 | 8.0 | 0.138 | 3.60 | 37 | 3 | no | yes |
| 21 | `302_radiology_report` | pos | no | 0.54 | 8.5 | 0.146 | 3.69 | 30 | 2 | no | yes |
| 22 | `335_msds_safety_data_sheet` | pos | no | 0.50 | 7.2 | 0.124 | 4.04 | 17 | 3 | no | yes |
| 23 | `41_coloured_headings_white_bg` | pos | no | 0.70 | 10.0 | 0.172 | 4.07 | 29 | 2 | no | yes |
| 24 | `29_dot_leaders_txtpos` | neg | no | 0.67 | 9.5 | 0.163 | 4.10 | 12 | 3 | no | yes |
| 25 | `insurance-policy-schedule` | pos | no | 0.50 | 7.0 | 0.120 | 4.15 | 97 | 6 | no | yes |
| 26 | `16_right_aligned_amounts_txtpos` | pos | no | 0.72 | 9.0 | 0.155 | 4.65 | 53 | 4 | no | yes |
| 27 | `374_org_chart` | pos | no | 0.52 | 6.5 | 0.112 | 4.65 | 20 | 2 | no | yes |
| 28 | `22_invoice_four_columns_txtpos` | pos | no | 0.81 | 9.0 | 0.155 | 5.23 | 59 | 4 | no | yes |
| 29 | `electricity-bill` | pos | no | 0.65 | 7.2 | 0.124 | 5.25 | 118 | 7 | no | yes |
| 30 | `301_lab_report_panel` | pos | no | 0.75 | 8.0 | 0.138 | 5.45 | 86 | 5 | no | yes |
| 31 | `landscape-page-inside-portrait-document` | pos | no | 0.75 | 7.4 | 0.127 | 5.89 | 92 | 5 | no | yes |
| 32 | `mobile-bill` | pos | no | 0.75 | 7.4 | 0.127 | 5.89 | 107 | 6 | no | yes |
| 33 | `balance-sheet-and-profit-loss` | neg | no | 0.76 | 7.2 | 0.124 | 6.14 | 168 | 5 | no | yes |
| 34 | `306_clinical_protocol_synopsis` | pos | yes | 1.00 | 7.5 | 0.129 | 7.75 | 67 | 4 | no | yes |
| 35 | `320_balance_sheet_statutory` | pos | no | 1.00 | 7.5 | 0.129 | 7.75 | 72 | 4 | no | yes |
| 36 | `393_spectrum_peak_table` | pos | no | 1.00 | 7.5 | 0.129 | 7.75 | 23 | 2 | no | yes |
| 37 | `325_demat_holdings_statement` | pos | no | 1.00 | 7.2 | 0.124 | 8.07 | 82 | 5 | no | yes |
| 38 | `365_recipe_card` | pos | no | 1.19 | 8.5 | 0.146 | 8.14 | 17 | 3 | no | yes |
| 39 | `25_signature_block_underscores_txtpos` | pos | no | 1.48 | 9.5 | 0.163 | 9.06 | 26 | 2 | no | yes |
| 40 | `salary-slip-corporate` | pos | no | 1.15 | 7.0 | 0.120 | 9.55 | 150 | 8 | no | yes |
| 41 | `table-with-no-header-row` | pos | no | 1.25 | 7.4 | 0.127 | 9.82 | 196 | 11 | no | yes |
| 42 | `table-with-merged-cells` | pos | no | 1.25 | 7.2 | 0.124 | 10.09 | 82 | 5 | no | yes |
| 43 | `marksheet-university-consolidated` | pos | no | 3.02 | 7.2 | 0.124 | 24.43 | 150 | 9 | no | yes |
| 44 | `eway-bill` | pos | no | 3.56 | 7.0 | 0.120 | 29.57 | 124 | 7 | no | yes |
| 45 | `417_rotate180_and_mirrored` | pos | no | 5.61 | 11.0 | 0.189 | 29.65 | 8 | 2 | no | no |
| 46 | `362_price_list_dense` | pos | no | 3.45 | 5.8 | 0.100 | 34.58 | 255 | 13 | no | yes |
| 47 | `381_incident_report_timeline` | pos | no | 5.60 | 7.5 | 0.129 | 43.41 | 60 | 4 | no | yes |
| 48 | `341_shipping_manifest` | pos | no | 7.72 | 6.2 | 0.107 | 72.44 | 274 | 16 | no | yes |
| 49 | `gst-invoice-3line-items` | pos | no | 8.95 | 6.6 | 0.114 | 78.84 | 103 | 6 | no | yes |
| 50 | `334_patent_document` | pos | no | 23.30 | 7.0 | 0.120 | 193.52 | 2 | 2 | no | no |

## Conclusion

Of the 50 documents that fail only `18_displacement`, **7 have a negative (render-high) median drift**
and **4 of those show the graded, evenly spaced ladder of a per-line ramp**: `legal-pleading-us-01`,
`27_two_column_left_short_txtpos`, `61_two_col_abstract_spanning` and
`annual-review-2col-uneven-columns`. **Exactly one of the four is consistent with Google laying a
Courier New line box of 1.1328 em against the engine's assumed 1.15 em**: `legal-pleading-us-01`, whose
25 displaced runs are its Courier New line numbers at 10 pt and whose drift regresses at −0.1719 pt per
line (R² = 0.999995 over lines 4–28) against a predicted −0.0172 em × 10 pt = −0.1720 pt per line — a
0.06% match; it is also the only one of the 50 whose displaced runs are Courier New runs (25 of 25).
The other three negative ramps accumulate at 0.0375–0.0398 em per line, 2.2× the
Courier New delta, which would require a 1.112 em face box that no measured face has; all three are
Times New Roman documents that contain no Courier New at all. The remaining three negative-drift
documents do not accumulate: `balance-sheet-and-profit-loss` is a mixed-sign, table-driven fault (31 of
its 40 reported runs negative, ladder 0.18), `53_single_space_body_15_headings` has only 7 displaced
runs at an irregular spacing (ladder 0.20), and `29_dot_leaders_txtpos` has a negative *median* but all
12 reported out-runs are positive, i.e. a block shift, not a negative ramp. So the Courier New
−0.0172 em hypothesis reaches **1 of the 50**, not a class: it explains `legal-pleading-us-01`
completely and nothing else in this set.
