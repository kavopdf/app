# 02 JAN — the page-top ascent reserve as a construct for solo-18_displacement

**Answer: no. The reserve is not a real construct, and the number 0.773 em is an artefact of one document.**

## What was measured

- Verdicts: `benchmarks/gverify/*.json` (244 documents) in the clone at `/scratch/work/CS`.
  `failed == []` → **48 clean**; `failed == ["18_displacement"]` → **44 solo**. Both counts confirmed by counting the store.
- Built .docx: `/scratch/work/p2w/out/<name>.docx`, `word/document.xml` — `w:pgMar/@w:top` (twips ÷ 20) and the max `w:sz` (half-points ÷ 2) of the **first `w:p` in `w:body`**, the same paragraph `foldTopGapIntoMargin` (DocxWriter.java:4653) folds into the margin. No document had a table before the first paragraph, so the fold applied to all 92.
- Source PDFs: `/scratch/work/p2w/corpus/<name>.pdf`, page 1, PyMuPDF `rawdict`: the **topmost upright span** (`|dir_y| ≤ 0.02`, `dir_x > 0`, i.e. the reading frame `runs()` uses) and its `origin` y = the source's first baseline, plus that span's own `size`.
- Rule under test: `verify_google.py` ~6500-6560 — `tol(sz)=min(max(0.35·sz,1.5),4.5)`, `budget=max(2, ceil(0.05·runs))`, page fails if `n_out>budget` or `n_out==runs` or `max|dy|/tol > 2.0`.
- 8 clean documents are scans with no text layer (`hand-note-mixed-03, hand-note-plain-02, hand-note-ruled-01, hand-note-stamp-04, scan-form-clean-05, scan-form-shadow-06, scan-receipt-07, scan-tilted-08`); they cannot be measured and are listed as such.

## 1. The constant: the data fits 1.14 em, not 0.773 em

Define the source's own ascent `a = source first baseline − pgMar top`, and `k = a / (first-paragraph max w:sz)`.

| population | n | k median | k IQR | k min / max | OLS k through origin (outliers k>1.3 dropped) |
|---|---:|---:|---|---|---|
| solo 18_displacement | 44 | **1.138** | 1.138–1.143 | 1.077 / 5.032 | **1.1426** |
| clean (48, 40 measurable) | 40 | **1.137** | 1.137–1.144 | 0.903 / 6.333 | **1.1321** |

The engine's own model — `pgMar top + 1.15 em` — reproduces the source's first baseline to within 0.4 pt on 33/44 solo and 29/40 clean documents (median residual -0.14 pt solo, -0.15 pt clean). **The reserve the engine assumes is the source's own reserve.** There is no room for a 0.773 em ascent to be "right" and 1.15 em to be wrong: on both populations the source baseline sits 1.14 em below the margin, identically.

Outliers with k>1.3 (4 solo: 417_rotate180_and_mirrored, landscape-page-inside-portrait-document, balance-sheet-and-profit-loss, table-inside-two-column-page; 1 clean: legal-pleading-us-01) are documents where the engine did not put the margin where the source's top line is — they are the genuine page-top defects, and they are a handful, not a class.

### 0.773 is excluded, not merely unfitted

For every document whose topmost source run is **not** among the stored `out_runs` (and whose `out_runs` list is complete, i.e. `n_out ≤ 40`), that run satisfies `|dy| ≤ tol(size)`, so Google's ascent is at least `a − tol`. That lower bound already exceeds `0.773·sz` on **12/12 boundable solo** and **36/38 boundable clean** documents (median lower bound 0.787 em). The same bound never excludes 1.15 (0 documents on either side).

The five documents where the topmost run *is* out give Google's ascent directly:

| document | class | 1st-para sz | top run sz | top run dy | Google ascent | k_google |
|---|---|---:|---:|---:|---:|---:|
| 417_rotate180_and_mirrored | solo18 | 16.0 | 16.0 | +14.42 | 76.31 | 4.769 |
| 63_three_column_brochure | clean | 20.0 | 20.0 | -4.54 | 18.31 | 0.916 |
| 70_magazine_drop_cap_photo_caption | clean | 24.0 | 24.0 | -5.09 | 22.36 | 0.932 |
| balance-sheet-and-profit-loss | solo18 | 12.0 | 12.0 | -37.04 | 15.48 | 1.290 |
| table-inside-two-column-page | solo18 | 7.0 | 7.0 | -2.99 | 6.51 | 0.931 |

Three of them (7 pt, 20 pt, 24 pt) agree on **≈0.92–0.93 em**; none supports 0.773. The one document the hypothesis rests on, `report-2col-table-spanning-both-columns`, is the one where the 20 pt title was divided by the 12 pt *first-paragraph* size: 9.28 pt / 20 pt = 0.46, 9.28 / 12 = 0.773. The 0.773 is `1.20 − 5.09/12` — the document's own 5.09 pt displacement divided by its first-paragraph size. **It is that document's defect restated as a font metric.**

## 2. delta does not separate solo from clean

`delta = (source first baseline − pgMar top) − 0.773·(w:sz/2)`:

| population | n | median | IQR | min | max | sd |
|---|---:|---:|---|---:|---:|---:|
| solo 18_displacement | 44 | 4.40 | 4.37–4.79 | 3.80 | 49.52 | 10.61 |
| clean | 40 | 4.37 | 4.04–5.13 | 1.95 | 66.72 | 9.77 |

The two populations are the same number. A quantity that is identical on the 48 documents that pass and the 44 that fail cannot be the reason the 44 fail. The spread within the solo class (3.80–49.52 pt, sd 10.61) is driven entirely by the 4 outlier documents and by `sz` — delta is ≈ `0.377·sz`, a function of the font size, not an independent measurement of anything.

And it points the wrong way: **42 of 44 solo documents have a positive `med_dy`** (median **+10.95 pt**), i.e. Google's render sits *below* the source. The model's delta is `+4.40` meaning the render sits *above* the source. On 42 of 44 documents the model predicts a whole-page shift with the opposite sign to the shift that was measured.

## 3. Does shifting down by delta clear the solo documents? No — 43 of 44 provably fail after the shift

Method exactly as prescribed: `dy' = dy + delta` on every stored `out_run`, then `n_out` recounted against `budget`, plus the `n_out == runs` and `max|dy|/tol > 2.0` clauses. Two independent reasons a document is marked FAILS: (a) the recounted out-runs alone exceed the budget/tail; (b) the median bound — at least half the runs sit at or below `med_dy`, and every `tol ≤ 4.5`, so `med_dy + delta > 4.5` puts at least `ceil(runs/2)` runs out, far above `budget = max(2, ceil(0.05·runs))`.

| verdict after moving the page down by delta | solo (44) | clean (40) |
|---|---:|---:|
| **FAILS** (provable) | 43 | 15 |
| provably SAFE | 0 | 1 |
| undetermined from stored data | 1 | 24 |

The one solo document decided by the median bound (`report-2col-table-spanning-both-columns`, `med_dy` +1.70, delta +5.09) is single-page, so the doc-level median is a page-level median there. The four multi-page documents in the corpus (3 solo, 1 clean) are all decided by their recounted out-runs, not by the median bound.

**0 of 44 solo documents clear.** A uniform-shift scan (0.1 pt steps, ±60 pt, on the 14 solo documents whose `out_runs` list is not capped) finds only 4 documents clearable by *any* uniform shift, and they need **upward** shifts of −6.6 to −10.0 pt (`316_contract_with_schedules` −6.6, `335_msds_safety_data_sheet` −10.0, `370_offer_letter` −7.7, `report-2col-table-spanning-both-columns` +0.9). Not one needs the +4.4 pt downward move the reserve prescribes. The remaining 30 solo documents cannot be decided from the stored 40-run cap at all — another reason the construct cannot be validated from this store.

## 4. And it is unsafe: 15 of the 40 measurable clean documents would gain a failing check

Clean documents currently hold `n_out ≤ budget` with `med_dy ≈ -1.10` and `worst_dy ≈ 2.40`. Moving every run down by delta ≈ 4.37 pushes the median run to about +3.49 pt against `tol(12 pt) = 4.2` and `budget ≈ 2`. 28 of 40 clean documents have `delta > tol(12 pt)` and 14 have `med_dy + delta > 4.2`. Only 1 of 40 is provably safe (`checkbox-acroform-08`, delta 1.99, worst_dy 2.40 ≤ 4.5−1.99).

Directly: the model's own claim is contradicted by the clean set. It predicts a whole-page offset of delta; on **36 of 40** clean documents, delta is *larger than the largest displacement of any run in the document*. A predicted page-top error bigger than every measured displacement in the file is not an error.

The failure is not marginal. Two of the 15 clean documents that break do so by arithmetic alone: `63_three_column_brochure` (first line −4.54 pt at 20 pt, delta 7.39) and `70_magazine_drop_cap_photo_caption` (first line −5.09 pt at 24 pt, delta 8.90) already carry a ~5 pt top-line displacement, sit inside tolerance and inside budget, and are clean today.

## 5. Verdict

**The construct is wrong and should not be built.** Three independent reasons:

1. **The constant is a misreading of one document.** Google's first-baseline ascent is ≈0.92–0.93 em on the three documents where it can be read directly and is bounded above 0.79 em on 48 more; 0.773 em is excluded on 12+36 documents. The 1.15 em the engine reserves is what the *source* reserves (median residual −0.14 pt), so there is nothing to correct.
2. **It has no discriminating power.** delta is 4.40 pt median on the failing set and 4.37 pt on the clean set. It is `0.377·sz`, a font-size identity.
3. **It makes things worse in both directions.** 0 of 44 solo documents clear; 15 of 40 clean documents would fail; and the sign is wrong on 42 of 44 solo documents, whose content sits *below* the source, not above.

**Scope predicate — what to build instead (if anything):** nothing keyed on the page-top ascent. The class is not a page-top class: 42/44 solo documents have `med_dy > 0` (median +10.95 pt) and 34/44 have `|med_dy| ≥ delta`, i.e. the displacement is a body/table drift below the top of the page. Any scope predicate should be restricted to the handful of documents where the engine's margin genuinely misses the source's top line — the only cases in this corpus where the reserve question has content are the ones where `k = (src baseline − pgMar top)/sz` departs from 1.14 by more than the 0.4 pt the rest of the corpus holds to: **417_rotate180_and_mirrored, landscape-page-inside-portrait-document, balance-sheet-and-profit-loss, table-inside-two-column-page** (solo) and **legal-pleading-us-01** (clean), 5 documents in total. Everything else has `|ascent − 1.15·sz| ≤ 0.4 pt` and no page-top term to fix.

## 6. Tables

### 6.1 All 44 solo 18_displacement documents (sorted by delta, descending)

| document | src 1st baseline (pt) | pgMar top (pt) | 1st-para max w:sz (pt) | reserve 1.15 em (pt) | src ascent = baseline−top (pt) | k = ascent/sz | delta = ascent − 0.773·sz (pt) | med_dy | worst_dy | n_out | budget | after shift: n_out | verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| 417_rotate180_and_mirrored | 61.89 | 0.00 | 16.0 | 18.40 | 61.89 | 3.868 | 49.52 | +2.3 | 51.5 | 8 | 2 | 7 | FAILS |
| landscape-page-inside-portrait-document | 55.35 | 0.00 | 11.0 | 12.65 | 55.35 | 5.032 | 46.85 | +6.3 | 80.0 | 92 | 7 | 40 | FAILS |
| balance-sheet-and-profit-loss | 52.52 | 0.00 | 12.0 | 13.80 | 52.52 | 4.377 | 43.24 | -11.9 | 40.0 | 168 | 5 | 40 | FAILS |
| 365_recipe_card | 50.00 | 27.15 | 20.0 | 23.00 | 22.85 | 1.143 | 7.39 | +1.2 | 17.4 | 17 | 3 | 17 | FAILS |
| 402_calendar_month_grid | 60.00 | 37.15 | 20.0 | 23.00 | 22.85 | 1.143 | 7.39 | +9.1 | 18.6 | 36 | 3 | 36 | FAILS |
| 306_clinical_protocol_synopsis | 16.00 | 0.35 | 13.0 | 14.95 | 15.65 | 1.204 | 5.60 | +20.0 | 101.9 | 67 | 4 | 40 | FAILS |
| 335_msds_safety_data_sheet | 18.00 | 2.35 | 13.0 | 14.95 | 15.65 | 1.204 | 5.60 | +2.3 | 13.3 | 17 | 3 | 17 | FAILS |
| eway-bill | 54.52 | 38.55 | 14.0 | 16.10 | 15.97 | 1.141 | 5.15 | +27.1 | 162.1 | 124 | 7 | 40 | FAILS |
| report-2col-table-spanning-both-columns | 52.52 | 38.15 | 12.0 | 13.80 | 14.37 | 1.197 | 5.09 | +1.7 | 5.1 | 19 | 5 | 0 | FAILS-med |
| 316_contract_with_schedules | 63.02 | 48.75 | 12.0 | 13.80 | 14.27 | 1.189 | 5.00 | +1.1 | 9.8 | 19 | 3 | 19 | FAILS |
| marksheet-university-consolidated | 49.69 | 34.85 | 13.0 | 14.95 | 14.84 | 1.141 | 4.79 | +15.6 | 163.3 | 150 | 9 | 40 | FAILS |
| invoice-line-items-qty-rate-amount | 54.52 | 39.70 | 13.0 | 14.95 | 14.82 | 1.140 | 4.77 | +8.0 | 30.9 | 82 | 5 | 40 | FAILS |
| mobile-bill | 52.52 | 37.70 | 13.0 | 14.95 | 14.82 | 1.140 | 4.77 | +10.4 | 174.9 | 107 | 6 | 40 | FAILS |
| 301_lab_report_panel | 22.00 | 7.20 | 13.0 | 14.95 | 14.80 | 1.138 | 4.75 | +17.6 | 68.6 | 86 | 5 | 40 | FAILS |
| 303_discharge_summary | 22.00 | 7.20 | 13.0 | 14.95 | 14.80 | 1.138 | 4.75 | +15.0 | 15.6 | 37 | 3 | 37 | FAILS |
| 325_demat_holdings_statement | 18.00 | 3.20 | 13.0 | 14.95 | 14.80 | 1.138 | 4.75 | +12.1 | 48.6 | 82 | 5 | 40 | FAILS |
| 342_packing_list | 16.00 | 1.20 | 13.0 | 14.95 | 14.80 | 1.138 | 4.75 | +17.4 | 18.6 | 50 | 3 | 40 | FAILS |
| 41_coloured_headings_white_bg | 62.00 | 47.20 | 13.0 | 14.95 | 14.80 | 1.138 | 4.75 | +10.0 | 15.0 | 29 | 2 | 29 | FAILS |
| 73_marksheet_subject_marks_grade | 60.00 | 45.20 | 13.0 | 14.95 | 14.80 | 1.138 | 4.75 | +4.1 | 8.0 | 54 | 4 | 40 | FAILS |
| gst-invoice-3line-items | 51.69 | 38.00 | 12.0 | 13.80 | 13.69 | 1.140 | 4.41 | +23.7 | 98.3 | 103 | 6 | 40 | FAILS |
| price-list-right-aligned-amounts | 63.02 | 49.35 | 12.0 | 13.80 | 13.67 | 1.139 | 4.40 | +15.8 | 565.9 | 162 | 11 | 40 | FAILS |
| 370_offer_letter | 63.02 | 49.35 | 12.0 | 13.80 | 13.67 | 1.139 | 4.40 | +9.1 | 10.7 | 24 | 2 | 24 | FAILS |
| insurance-policy-schedule | 52.52 | 38.85 | 12.0 | 13.80 | 13.67 | 1.139 | 4.39 | +19.0 | 93.8 | 97 | 6 | 40 | FAILS |
| purchase-order | 54.52 | 40.85 | 12.0 | 13.80 | 13.67 | 1.139 | 4.39 | +9.6 | 105.4 | 99 | 6 | 40 | FAILS |
| annual-review-2col-uneven-columns | 57.35 | 43.70 | 12.0 | 13.80 | 13.65 | 1.138 | 4.38 | -4.2 | 6.9 | 42 | 3 | 0 | UNDET |
| balance-sheet-two-columns-of-figures | 53.35 | 39.70 | 12.0 | 13.80 | 13.65 | 1.138 | 4.38 | +13.0 | 13.6 | 90 | 5 | 40 | FAILS |
| marksheet-subject-left-marks-right | 57.35 | 43.70 | 12.0 | 13.80 | 13.65 | 1.138 | 4.38 | +17.0 | 90.6 | 85 | 6 | 40 | FAILS |
| payslip-label-left-amount-right | 57.35 | 43.70 | 12.0 | 13.80 | 13.65 | 1.138 | 4.38 | +7.3 | 91.4 | 97 | 6 | 40 | FAILS |
| salary-slip-corporate | 57.35 | 43.70 | 12.0 | 13.80 | 13.65 | 1.138 | 4.38 | +10.8 | 49.6 | 150 | 8 | 40 | FAILS |
| 16_right_aligned_amounts_txtpos | 60.00 | 46.35 | 12.0 | 13.80 | 13.65 | 1.137 | 4.37 | +8.2 | 32.7 | 53 | 4 | 40 | FAILS |
| 22_invoice_four_columns_txtpos | 60.00 | 46.35 | 12.0 | 13.80 | 13.65 | 1.137 | 4.37 | +11.8 | 38.9 | 59 | 4 | 40 | FAILS |
| 25_signature_block_underscores_txtpos | 60.00 | 46.35 | 12.0 | 13.80 | 13.65 | 1.137 | 4.37 | +9.8 | 47.4 | 26 | 2 | 26 | FAILS |
| 302_radiology_report | 40.00 | 26.35 | 12.0 | 13.80 | 13.65 | 1.137 | 4.37 | +12.6 | 21.0 | 30 | 2 | 30 | FAILS |
| 393_spectrum_peak_table | 40.00 | 28.00 | 10.0 | 11.50 | 12.00 | 1.200 | 4.27 | +12.1 | 15.3 | 23 | 2 | 23 | FAILS |
| table-inside-two-column-page | 55.35 | 45.85 | 7.0 | 8.05 | 9.50 | 1.358 | 4.09 | +2.5 | 10.7 | 40 | 4 | 28 | FAILS |
| bus-timetable-station-left-times-right | 50.52 | 38.00 | 11.0 | 12.65 | 12.52 | 1.138 | 4.02 | +4.8 | 119.4 | 169 | 9 | 40 | FAILS |
| table-with-merged-cells | 52.52 | 40.00 | 11.0 | 12.65 | 12.52 | 1.138 | 4.02 | +15.5 | 20.5 | 82 | 5 | 40 | FAILS |
| table-with-no-header-row | 52.52 | 40.00 | 11.0 | 12.65 | 12.52 | 1.138 | 4.02 | +11.1 | 371.7 | 196 | 11 | 40 | FAILS |
| two-tables-stacked-with-no-gap | 52.52 | 40.00 | 11.0 | 12.65 | 12.52 | 1.138 | 4.02 | +14.5 | 50.5 | 67 | 4 | 40 | FAILS |
| 320_balance_sheet_statutory | 40.00 | 27.50 | 11.0 | 12.65 | 12.50 | 1.136 | 4.00 | +18.3 | 143.0 | 72 | 4 | 40 | FAILS |
| 374_org_chart | 40.00 | 27.50 | 11.0 | 12.65 | 12.50 | 1.136 | 4.00 | +4.5 | 52.2 | 20 | 2 | 20 | FAILS |
| 341_shipping_manifest | 14.00 | 0.00 | 13.0 | 14.95 | 14.00 | 1.077 | 3.95 | +20.8 | 328.3 | 274 | 16 | 40 | FAILS |
| 381_incident_report_timeline | 14.00 | 0.00 | 13.0 | 14.95 | 14.00 | 1.077 | 3.95 | +13.5 | 58.5 | 60 | 4 | 40 | FAILS |
| electricity-bill | 53.52 | 41.60 | 10.5 | 12.07 | 11.92 | 1.135 | 3.80 | +11.5 | 65.2 | 118 | 7 | 40 | FAILS |

### 6.2 All 48 clean documents (40 measurable, sorted by delta, descending)

| document | src 1st baseline (pt) | pgMar top (pt) | 1st-para max w:sz (pt) | reserve 1.15 em (pt) | src ascent = baseline−top (pt) | k = ascent/sz | delta = ascent − 0.773·sz (pt) | med_dy | worst_dy | n_out | budget | after shift: n_out | verdict |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|
| legal-pleading-us-01 | 76.00 | 0.00 | 12.0 | 13.80 | 76.00 | 6.333 | 66.72 | -1.2 | 4.7 | 0 | 6 | 1 | FAILS |
| 70_magazine_drop_cap_photo_caption | 52.00 | 24.55 | 24.0 | 27.60 | 27.45 | 1.144 | 8.90 | +0.7 | 5.1 | 0 | 2 | 0 | FAILS-med |
| 62_two_col_newsletter_pull_quote | 44.00 | 21.15 | 20.0 | 23.00 | 22.85 | 1.143 | 7.39 | -2.0 | 4.2 | 0 | 2 | 1 | FAILS-med |
| 63_three_column_brochure | 38.00 | 15.15 | 20.0 | 23.00 | 22.85 | 1.143 | 7.39 | -2.2 | 4.5 | 0 | 3 | 0 | FAILS-med |
| 315_gazette_notification | 30.00 | 13.35 | 14.0 | 16.10 | 16.65 | 1.189 | 5.83 | +0.1 | 3.3 | 0 | 2 | 0 | FAILS-med |
| checkbox-blank-05 | 41.89 | 24.75 | 15.0 | 17.25 | 17.14 | 1.143 | 5.54 | -1.7 | 3.1 | 0 | 2 | 0 | UNDET |
| checkbox-mixed-07 | 41.89 | 24.75 | 15.0 | 17.25 | 17.14 | 1.143 | 5.54 | -0.4 | 3.1 | 0 | 2 | 0 | FAILS-med |
| 32_serif_nondefault_body | 62.00 | 44.90 | 15.0 | 17.25 | 17.10 | 1.140 | 5.51 | -1.9 | 3.2 | 0 | 2 | 0 | UNDET |
| 313_power_of_attorney | 64.02 | 48.55 | 13.0 | 14.95 | 15.47 | 1.190 | 5.42 | -0.1 | 3.1 | 0 | 2 | 0 | FAILS-med |
| 27_two_column_left_short_txtpos | 58.00 | 42.05 | 14.0 | 16.10 | 15.95 | 1.139 | 5.13 | -1.8 | 2.9 | 0 | 2 | 0 | UNDET |
| 18_centred_heading_left_body_txtpos | 70.00 | 55.20 | 13.0 | 14.95 | 14.80 | 1.138 | 4.75 | +0.0 | 1.3 | 0 | 2 | 0 | FAILS-med |
| 310_court_judgment | 62.02 | 48.95 | 11.0 | 12.65 | 13.07 | 1.189 | 4.57 | +0.8 | 3.8 | 0 | 2 | 2 | FAILS |
| 317_rti_response | 62.02 | 48.95 | 11.0 | 12.65 | 13.07 | 1.189 | 4.57 | -2.3 | 2.6 | 0 | 2 | 0 | UNDET |
| 321_auditors_report | 62.02 | 48.95 | 11.0 | 12.65 | 13.07 | 1.189 | 4.57 | +0.4 | 2.9 | 0 | 2 | 0 | FAILS-med |
| 410_form_xobject_reused | 172.00 | 158.35 | 12.0 | 13.80 | 13.65 | 1.138 | 4.37 | -2.4 | 2.4 | 0 | 2 | 0 | UNDET |
| 17_three_column_widths_txtpos | 60.00 | 46.35 | 12.0 | 13.80 | 13.65 | 1.137 | 4.37 | +1.5 | 1.7 | 0 | 3 | 0 | FAILS-med |
| 19_hanging_indent_txtpos | 60.00 | 46.35 | 12.0 | 13.80 | 13.65 | 1.137 | 4.37 | -1.3 | 2.1 | 0 | 2 | 0 | UNDET |
| 24_address_block_indents_txtpos | 60.00 | 46.35 | 12.0 | 13.80 | 13.65 | 1.137 | 4.37 | -1.1 | 2.1 | 0 | 2 | 0 | UNDET |
| 29_dot_leaders_txtpos | 60.00 | 46.35 | 12.0 | 13.80 | 13.65 | 1.137 | 4.37 | -1.2 | 5.8 | 0 | 3 | 2 | FAILS |
| 31_times_body_arial_headings | 62.00 | 48.35 | 12.0 | 13.80 | 13.65 | 1.137 | 4.37 | -1.1 | 2.2 | 0 | 2 | 0 | UNDET |
| 44_coloured_underlined_hyperlinks | 60.00 | 46.35 | 12.0 | 13.80 | 13.65 | 1.137 | 4.37 | -1.1 | 2.1 | 0 | 2 | 0 | UNDET |
| 47_grey_body_black_headings | 62.00 | 48.35 | 12.0 | 13.80 | 13.65 | 1.137 | 4.37 | -1.2 | 2.1 | 0 | 2 | 0 | UNDET |
| 48_form_coloured_border_coloured_values | 60.00 | 46.35 | 12.0 | 13.80 | 13.65 | 1.137 | 4.37 | +1.1 | 1.7 | 0 | 2 | 0 | FAILS-med |
| 49_coloured_background_block_paragraph | 62.00 | 48.35 | 12.0 | 13.80 | 13.65 | 1.137 | 4.37 | -1.3 | 2.1 | 0 | 2 | 0 | UNDET |
| 53_single_space_body_15_headings | 60.00 | 46.35 | 12.0 | 13.80 | 13.65 | 1.137 | 4.37 | -1.0 | 2.1 | 0 | 2 | 0 | UNDET |
| 61_two_col_abstract_spanning | 66.00 | 52.35 | 12.0 | 13.80 | 13.65 | 1.137 | 4.37 | -1.6 | 2.7 | 0 | 2 | 0 | UNDET |
| 304_package_insert_small_print | 24.00 | 12.00 | 10.0 | 11.50 | 12.00 | 1.200 | 4.27 | -1.5 | 2.0 | 0 | 2 | 0 | UNDET |
| 392_statistical_console_output | 40.00 | 28.00 | 10.0 | 11.50 | 12.00 | 1.200 | 4.27 | -1.4 | 2.0 | 0 | 2 | 0 | UNDET |
| 26_footnote_marker_bottom_note_txtpos | 58.00 | 44.95 | 11.5 | 13.22 | 13.05 | 1.135 | 4.16 | -0.5 | 1.4 | 0 | 2 | 0 | UNDET |
| 51_two_cm_margins | 62.69 | 50.15 | 11.0 | 12.65 | 12.54 | 1.140 | 4.04 | +0.0 | 1.2 | 0 | 2 | 0 | UNDET |
| 334_patent_document | 40.00 | 29.80 | 8.0 | 9.20 | 10.20 | 1.275 | 4.02 | +1.6 | 2.9 | 0 | 2 | 1 | FAILS |
| 362_price_list_dense | 40.00 | 27.50 | 11.0 | 12.65 | 12.50 | 1.136 | 4.00 | +0.7 | 4.1 | 0 | 13 | 3 | FAILS |
| 37_font_not_embedded_substitution | 60.00 | 47.50 | 11.0 | 12.65 | 12.50 | 1.136 | 4.00 | -0.0 | 1.3 | 0 | 2 | 0 | UNDET |
| 413_tagged_pdf_actualtext | 102.00 | 89.50 | 11.0 | 12.65 | 12.50 | 1.136 | 4.00 | -2.2 | 2.2 | 0 | 2 | 0 | UNDET |
| 414_transparency_softmask | 282.00 | 269.50 | 11.0 | 12.65 | 12.50 | 1.136 | 4.00 | -2.2 | 2.2 | 0 | 2 | 0 | UNDET |
| 415_inline_images | 262.00 | 249.50 | 11.0 | 12.65 | 12.50 | 1.136 | 4.00 | -2.2 | 2.2 | 0 | 2 | 0 | UNDET |
| 45_coloured_callout_box | 60.00 | 47.50 | 11.0 | 12.65 | 12.50 | 1.136 | 4.00 | -0.1 | 1.3 | 0 | 2 | 0 | UNDET |
| 54_two_column_body_full_width_header_footer | 30.00 | 17.50 | 11.0 | 12.65 | 12.50 | 1.136 | 4.00 | -1.8 | 2.5 | 0 | 2 | 0 | UNDET |
| checkbox-acroform-08 | 41.89 | 28.30 | 15.0 | 17.25 | 13.59 | 0.906 | 1.99 | -0.8 | 2.4 | 0 | 2 | 0 | SAFE |
| 601_fillable_admission_form | 62.00 | 48.45 | 15.0 | 17.25 | 13.55 | 0.903 | 1.95 | +1.3 | 3.6 | 0 | 2 | 1 | UNDET |
| hand-note-mixed-03 | — | — | — | — | — | — | — | — | — | — | — | — | not measurable (no text layer) |
| hand-note-plain-02 | — | — | — | — | — | — | — | — | — | — | — | — | not measurable (no text layer) |
| hand-note-ruled-01 | — | — | — | — | — | — | — | — | — | — | — | — | not measurable (no text layer) |
| hand-note-stamp-04 | — | — | — | — | — | — | — | — | — | — | — | — | not measurable (no text layer) |
| scan-form-clean-05 | — | — | — | — | — | — | — | — | — | — | — | — | not measurable (no text layer) |
| scan-form-shadow-06 | — | — | — | — | — | — | — | — | — | — | — | — | not measurable (no text layer) |
| scan-receipt-07 | — | — | — | — | — | — | — | — | — | — | — | — | not measurable (no text layer) |
| scan-tilted-08 | — | — | — | — | — | — | — | — | — | — | — | — | not measurable (no text layer) |

`verdict` = outcome of applying the shift `dy' = dy + delta` to the stored `out_runs` and re-testing against `budget`, the `n_out == runs` clause and the `max|dy|/tol ≤ 2.0` tail clause; `FAILS-med` is the median bound (§3); `SAFE` is `worst_dy ≤ 4.5 − delta`; `UNDET` is a solo document whose `out_runs` list is capped at 40 so `n_out` cannot be recounted.

Machine-readable copies: `02JAN-TOPGAP-ASCENT-RESERVE-solo44.csv`, `02JAN-TOPGAP-ASCENT-RESERVE-clean48.csv`.

## 7. Files read

- `benchmarks/gverify/<name>.json` — all 244 (verdicts, `displacement.med_dy/worst_dy/runs_matched/pages[]/out_runs[]`).
- `/scratch/work/p2w/out/<name>.docx` → `word/document.xml` (92 documents) — `w:pgMar/@w:top`, first `w:p` max `w:sz`.
- `/scratch/work/p2w/corpus/<name>.pdf` (92 documents, page 1) — first upright span `origin` y and `size`.
- `tools/p2w-bench/verify_google.py` (reading_frame/rproj/runs ~118-330; 18_displacement ~6490-6600) — the rule and the reading-space convention.
- `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` — `foldTopGapIntoMargin` (~4653).
- `tools/p2w-bench/pod-prep.sh`, `tools/install-gate.sh`, `tools/p2w-bench/corpus-convert.py` — corpus build. Repo left unmodified; no commits.

## Open questions

- The 30 solo documents whose `out_runs` list is capped at 40 cannot be recounted from the store; confirming them would need a re-run of `verify_google.py` with the run cap lifted (read-only), which the stored JSON does not allow.
- Google's first-baseline ascent can only be read directly on 5 documents (those whose top line happens to be out). A firm constant would need a per-run Google dump, which the store does not carry.
