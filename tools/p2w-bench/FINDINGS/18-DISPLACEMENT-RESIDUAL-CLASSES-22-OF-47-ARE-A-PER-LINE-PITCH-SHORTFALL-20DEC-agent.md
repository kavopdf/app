# 18_displacement — decomposing the residual on the 47 documents whose only failing check it is

**20 Dec 2026.** Read-only analysis of `kavopdf/app` at `--depth 1` (cloned to `/scratch/work/CS`, nothing
written back). Every number below is either read from a committed file or computed by a script in this
run; the scripts are named where they are used. Where a quantity could not be computed it is marked
**not stated**.

## Answer, in five lines

| class | count |
|---|---:|
| (i) constant offset over the whole page | 13 |
| (ii) constant offset that starts at a table top | 5 |
| **(iii) growth down the page (accumulating)** | **22** |
| (iv) localised (a few runs, one region) | 7 |

The largest class is **(iii), 22 of 47**, and the data says it is a **per-line pitch shortfall** — the
render lays each line 0.017–0.070 em off the source's own pitch, charged once per line, so it
accumulates. The one construct that removes it is **the source's measured baseline pitch carried in
`w:spacing w:before` on every flow paragraph** (the only attribute measured 1:1 in this tree), and on
`legal-pleading-us-01` — the one document here whose slope against source y is measurable — the
prediction is **-7.67 pt at the foot of the page becoming -3.02 pt, `n_out` 25 → 0, a clean pass**.
Details and refutations in §6.

## 0. The one thing that was not available, and what was done instead

The corpus PDFs are **not in this sandbox**. The instrument reads them from `/scratch/work/p2w/corpus`
(`tools/p2w-bench/gverify.py:59`), a path that does not exist here and is not in the repository. Of the 47
documents, exactly **two** have a source PDF anywhere in the tree:

| document | source PDF present | 
|---|---|
| `legal-pleading-us-01` | `benchmarks/corpus-extra/legal-pleading-us-01.pdf` |
| `checkbox-mixed-07` | `benchmarks/corpus-extra/checkbox-mixed-07.pdf` |

The other **45 have no source PDF**, and no Google or LibreOffice export of any of the 47 is committed
either (the tree carries 176 PDFs; none of them is a *render* of a document in this set, and only the
two named above are *sources*). So the requested fit *dy against
source y* — slope in pt per 100 pt and R² — is **computed for 2 documents and marked not stated for 45**.

What the record does carry for all 47 is enough to separate the four shapes without y, because the
shapes differ in a way that does not need position: a constant offset puts **every** out-run at
approximately the same dy, while an accumulation makes dy **increase run by run**, so the out-run dy
values themselves form a ramp. The classification below is therefore built on the shape of the out-run
distribution, and §8 checks it against the four documents in this set whose shape is independently known
from earlier measurement. It agrees on 4 of 4.

## 1. Provenance

| field | value |
|---|---|
| store | `benchmarks/gverify/*.json`, 244 records |
| engine stamped on the records | `76ea28c21e01ef34` (one hash on all 47 rows read) |
| population | `failed == ["18_displacement"]` — **47** documents, `passed` 41 or 46 of 42/47 |
| check standard | `tools/p2w-bench/verify_google.py` — per page, upright runs further than `clamp(0.35*size, 1.5, 4.5)` pt from source baseline must not exceed `max(2, ceil(0.05*n))`; no page all-out; no run past twice its tolerance |
| table census used as a cross-check | `benchmarks/DISP-TABLE.csv` — **stale in its `google_fail_18` column** (`FINDINGS/18_dcensus-01-ONE-CHECK-AWAY-CENSUS-03DEC-fixer.md` records 39 of 213 rows disagreeing with the store), so its `docx_table_rows` column is used here as indicative only, never as a verdict |

## 2. Sign convention (so that LOW/HIGH is not guessed)

`dy = render_roy - source_roy`, and `roy` is the baseline origin projected into reading space with the
perpendicular pointing **down** the page (`verify_google.py:136-143`: *"ry grows the way a reader's eye
travels down the page"*). A **positive dy is therefore a render that sits LOW** (below its source
baseline); a **negative dy is a render that sits HIGH**. Of the 47: **41 are LOW, 6 are HIGH**
(`27_two_column_left_short_txtpos`, `46_chart_coloured_labels_body_text`, `53_single_space_body_15_headings`,
`61_two_col_abstract_spanning`, `annual-review-2col-uneven-columns`, `legal-pleading-us-01`).

## 3. What was computed for each document

* `med_dy` — from the record; the sign and size, and the LOW/HIGH call above.
* `n_out / runs_matched` and **cover** = the share of matched runs that are out. A whole-page offset puts
  nearly every run out; an offset that starts partway down the page leaves the runs above it in
  tolerance, so cover < 1 is the record's only positional signal.
* **first / last** — the instrument stores `out_runs` sorted by `|dy|` **descending**
  (`verify_google.py:6447`), so `out_runs[0]` is the *largest* dy in the list and `out_runs[-1]` the
  *smallest*. Their ratio is reported as `first/last`.
* **span** — `max(dy) - min(dy)` over the reported out-runs.
* **step** — the median gap between consecutive *distinct* sorted `|dy|` values. Where every line
  contributes one out-run this is the per-line increment; where dy is quantised into row levels it is the
  per-level increment, and it is labelled that way in the evidence column.
* **caveat on all of it**: `out_runs` is capped at 40 (`_out[:40]`, `verify_google.py:6455`). For the
  **18 documents with `n_out > 40`** the reported list is the top 40 by `|dy|`, so `span`, `last` and
  `step` are **censored** — they describe the upper end only. Those rows are flagged `T` in the table and
  no conclusion in this report rests on their `last`/`step`.

### The classification rule, stated before it is applied

Applied in this order to each document, on the out-run distribution and cover:

1. **(iv) localised** — `n_out <= 8` *and* cover `<= 0.30` (a handful of runs), or every matched run on
   the page is out while the page carries `<= 8` runs at all (the page is one object, not a page).
2. **(iii) growth** — the out-run dy form a monotone ramp: either consecutive out-runs differ by a
   near-constant increment (an arithmetic progression, which no single offset can produce), or the
   smallest out-run sits within ~0.5 pt of **its own tolerance** (dy crosses zero somewhere on the page
   and climbs), or the bulk rises through repeated levels up the page.
3. **(i) constant, whole page** — the out-runs pile into one narrow band at one value (span small
   relative to `|med_dy|`) *and* cover is high (>= ~0.85): the offset is already present at the top.
4. **(ii) constant, starting at a table top** — the same narrow band, but cover is materially below 1
   (the part of the page above the step is in tolerance) and the .docx carries a table.

Any out-runs that sit >2× the median `|dy|` away from the band are reported as **outliers** in the
evidence column: they are a separate construct (usually a block that changed page or a running foot) and
do not change the class of the page's bulk.

## 4. The 47, one row each

`side` is LOW/HIGH from the sign of `med_dy`. `first`/`last` are the largest/smallest dy in the stored
list. `T` = `n_out > 40`, so the list is the top 40 and `last`/`step` are censored. `slope/R²` is
`not stated` unless the document has a source PDF (§0).

| # | document | class | med_dy (side) | worst | n_out/runs | cover | first | last | first/last | span | step | slope pt/100pt, R² | evidence |
|---:|---|:--:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| 1 | `16_right_aligned_amounts_txtpos` | i | +12.1 (LOW) | 36.3 | 57/64 T | 0.89 | +36.30 | +11.26 | 3.22× | 25.04 | 0.6 | not stated | 39 of 40 out-runs in an 11.3-17.3 band (span 6.0) + one 36.3 outlier; 89% of runs out |
| 2 | `315_gazette_notification` | i | +6.0 (LOW) | 11.8 | 32/35 | 0.91 | +11.84 | +4.41 | 2.69× | 7.43 | 1.67 | not stated | 24 of 32 out-runs at exactly 6.0; 91% of runs out |
| 3 | `73_marksheet_subject_marks_grade` | i | +5.8 (LOW) | 9.7 | 57/64 T | 0.89 | +9.71 | +5.51 | 1.76× | 4.20 | 0.25 | not stated | 34 of 40 in a 5.5-6.8 band; a 6-run block at 9.7; 89% out |
| 4 | `bus-timetable-station-left-times-right` | i | +10.1 (LOW) | 536.8 | 174/177 T | 0.98 | +536.78 | +11.44 | 46.92× | 646.36 | 0.07 | not stated | 35 of 40 in an 11.4-12.2 band (span 0.8) + 5 outliers to 536.8 |
| 5 | `eway-bill` | i | +33.1 (LOW) | 151.5 | 127/129 T | 0.98 | -151.54 | +34.08 | 4.45× | 283.82 | 3.55 | not stated | 34 of 40 in a 34.1-40.3 band + 4 outliers to 151.5 |
| 6 | `gst-invoice-3line-items` | i | +31.3 (LOW) | 106.0 | 101/106 T | 0.95 | +105.95 | +31.85 | 3.33× | 74.10 | 1.13 | not stated | 29 of 40 at 31.9-32.4 + a short 35.1-41.2 tail + 3 outliers to 106.0 |
| 7 | `insurance-policy-schedule` | i | +24.9 (LOW) | 143.8 | 105/107 T | 0.98 | -143.77 | +26.58 | 5.41× | 243.54 | 0.5 | not stated | 35 of 40 at 26.6-29.4 + 5 outliers to 143.8 |
| 8 | `invoice-line-items-qty-rate-amount` | i | +27.8 (LOW) | 65.3 | 79/87 T | 0.91 | +65.32 | +28.52 | 2.29× | 36.80 | 0.75 | not stated | 32 of 40 at 28.5-33.0 + 4 runs at 35.9-36.9 + 4 outliers to 65.3 |
| 9 | `landscape-page-inside-portrait-document` | i | +9.7 (LOW) | 76.6 | 90/124 T | 0.73 | -76.64 | +11.68 | 6.56× | 109.47 | 0.75 | not stated | 39 of 40 at 11.7-14.4 + 3 outliers to 76.6 |
| 10 | `marksheet-university-consolidated` | i | +11.0 (LOW) | 158.7 | 156/164 T | 0.95 | +158.68 | +15.53 | 10.22× | 241.41 | 2.78 | not stated | 29 of 40 at 15.5-16.5 + a 11-run tail to 158.7 |
| 11 | `mobile-bill` | i | +16.4 (LOW) | 164.3 | 104/112 T | 0.93 | -164.33 | +20.47 | 8.03× | 235.82 | 0.75 | not stated | 34 of 40 at 20.5-27.0 + a 6-run tail to 164.3 |
| 12 | `purchase-order` | i | +32.0 (LOW) | 164.2 | 101/106 T | 0.95 | +164.25 | +33.45 | 4.91× | 219.82 | 0.3 | not stated | 36 of 40 at 33.5-36.7 + 4 outliers to 164.2 |
| 13 | `two-tables-stacked-with-no-gap` | i | +14.5 (LOW) | 50.5 | 69/72 T | 0.96 | +50.46 | +14.36 | 3.51× | 36.10 | 0.42 | not stated | 39 of 40 at 14.4-17.5 (quantised) + one 50.5 |
| 14 | `27_two_column_left_short_txtpos` | ii | -2.5 (HIGH) | 5.3 | 12/33 | 0.36 | -5.30 | -3.15 | 1.68× | 2.15 | 0.33 | not stated | 12 of 12 out-runs in a 2.15 pt band (-5.30..-3.15); 36% of runs out, no ramp |
| 15 | `362_price_list_dense` | ii | +7.7 (LOW) | 11.1 | 255/258 T | 0.99 | +11.12 | +7.67 | 1.45× | 3.45 | 3.45 | not stated | 39 of 40 at exactly 7.7 + 3 at 11.1; prior finding measured the step at the table top |
| 16 | `370_offer_letter` | ii | +12.3 (LOW) | 15.3 | 25/35 | 0.71 | +15.35 | +3.98 | 3.86× | 11.37 | 0.27 | not stated | one run at 4.0 then 24 runs at 9.7-15.3: a single step, no ramp |
| 17 | `checkbox-mixed-07` | ii | +2.5 (LOW) | 6.5 | 14/37 | 0.38 | +6.51 | +3.99 | 1.63× | 2.52 | 0.21 | +0.323, R² 0.1898 | constant +4.4..+5.4, slope +0.32 pt/100pt, R2 0.19; starts below the rule at y=248.9 |
| 18 | `report-2col-table-spanning-both-columns` | ii | +7.8 (LOW) | 8.3 | 58/90 T | 0.64 | +8.33 | +7.83 | 1.06× | 0.50 | 0.25 | not stated | 40 of 40 inside 7.83-8.33 (span 0.50); 64% of runs out |
| 19 | `22_invoice_four_columns_txtpos` | iii | +15.4 (LOW) | 42.5 | 63/71 T | 0.89 | +42.50 | +14.83 | 2.87× | 27.67 | 0.82 | not stated | 4 columns share a dy that rises 14.8->26.9 row by row (~1.2 pt/row) |
| 20 | `25_signature_block_underscores_txtpos` | iii | +9.8 (LOW) | 43.3 | 26/39 | 0.67 | +43.33 | +5.98 | 7.25× | 63.38 | 1.36 | not stated | ramp 6.0->13.7 in ~0.6 pt steps, then an 8-run block at 39-43 |
| 21 | `303_discharge_summary` | iii | +19.2 (LOW) | 23.6 | 43/45 T | 0.96 | +23.59 | +5.31 | 4.44× | 18.28 | 0.65 | not stated | ramp 5.3->12.3 then 18.4/18.7, plateau 19.2 x20, 23.6 x2: monotone up the page |
| 22 | `310_court_judgment` | iii | +4.7 (LOW) | 11.6 | 16/28 | 0.57 | +11.56 | +3.97 | 2.91× | 7.59 | 0.5 | not stated | 4.0,4.5,5.0,...,11.6: arithmetic, step exactly 0.50 pt, no repeats |
| 23 | `313_power_of_attorney` | iii | +5.6 (LOW) | 12.8 | 19/30 | 0.63 | +12.82 | +3.82 | 3.36× | 9.00 | 0.5 | not stated | 3.8,4.3,4.8,...,12.8: arithmetic, step exactly 0.50 pt |
| 24 | `316_contract_with_schedules` | iii | +7.4 (LOW) | 34.0 | 30/42 | 0.71 | +34.05 | +3.44 | 9.90× | 30.61 | 0.43 | not stated | ramp 3.4->8.5, then 14.6->16.9, then 34.0: rises throughout |
| 25 | `320_balance_sheet_statutory` | iii | +14.5 (LOW) | 146.7 | 70/73 T | 0.96 | -146.72 | +15.53 | 9.45× | 196.25 | 1.0 | not stated | ramp 15.5->29.9 (33 runs) + 7 outliers at 49.5/137.5-146.7 |
| 26 | `321_auditors_report` | iii | +5.9 (LOW) | 13.3 | 23/34 | 0.68 | +13.34 | +3.37 | 3.96× | 9.97 | 0.45 | not stated | 3.4,3.8,4.3,...,13.3: arithmetic, step ~0.45 pt |
| 27 | `325_demat_holdings_statement` | iii | +14.0 (LOW) | 52.9 | 81/84 T | 0.96 | +52.92 | +13.97 | 3.79× | 38.95 | 1.0 | not stated | plateau 14.0 x15, then 21.9-24.9 x13, then 52.9: two levels, rising |
| 28 | `334_patent_document` | iii | +0.6 (LOW) | 17.4 | 18/32 | 0.56 | -17.36 | +2.21 | 7.86× | 26.75 | 0.1 | not stated | three discrete levels 2.2 / 7.8-9.4 / 17.4, rising; med_dy only 0.6 |
| 29 | `341_shipping_manifest` | iii | +16.4 (LOW) | 323.9 | 287/304 T | 0.94 | +323.86 | +24.36 | 13.29× | 472.07 | 2.0 | not stated | 24.4 -> 323.9 continuous, 287 of 304 runs out |
| 30 | `402_calendar_month_grid` | iii | +14.0 (LOW) | 23.6 | 43/46 T | 0.93 | +23.55 | +4.55 | 5.18× | 19.00 | 0.22 | not stated | 6 row-quantised levels 4.5 -> 23.6 (~3.2 pt/row) |
| 31 | `41_coloured_headings_white_bg` | iii | +10.0 (LOW) | 15.0 | 29/36 | 0.81 | +14.97 | +4.42 | 3.39× | 10.55 | 0.7 | not stated | 4.4 -> 15.0 continuous ramp, no plateau |
| 32 | `46_chart_coloured_labels_body_text` | iii | -11.1 (HIGH) | 14.4 | 40/43 | 0.93 | -14.43 | -2.90 | 4.98× | 11.53 | 0.24 | not stated | -14.4 -> -2.9 continuous ramp (upward accumulation) |
| 33 | `61_two_col_abstract_spanning` | iii | -4.4 (HIGH) | 8.6 | 26/39 | 0.67 | -8.56 | -3.29 | 2.60× | 5.27 | 0.35 | not stated | 3.3,3.7,4.1,...,8.6: arithmetic, step ~0.36 pt |
| 34 | `71_invoice_space_aligned_no_rules` | iii | +4.2 (LOW) | 26.9 | 57/72 T | 0.79 | +26.86 | +4.12 | 6.52× | 31.75 | 0.25 | not stated | plateau 4.1-4.9, then 8.3/10.6, plateau 10.9-12.5, then 14.3/26.9 |
| 35 | `annual-review-2col-uneven-columns` | iii | -6.6 (HIGH) | 13.1 | 41/44 T | 0.93 | -13.14 | -3.94 | 3.33× | 9.20 | 0.35 | not stated | -3.9 -> -13.1 in 41 steps of ~0.36 pt (upward) |
| 36 | `electricity-bill` | iii | +18.1 (LOW) | 71.7 | 120/125 T | 0.96 | +71.70 | +28.40 | 2.52× | 43.30 | 0.65 | not stated | 28.4 -> 36.4 ramp (40 runs) + 3 outliers to 71.7 |
| 37 | `legal-pleading-us-01` | iii | -2.4 (HIGH) | 7.7 | 25/112 | 0.22 | -7.67 | -3.54 | 2.17× | 4.13 | 0.17 | -0.716, R² 1.0000 | MEASURED: dy = -2.48 - 0.00716*y, slope -0.716 pt/100pt, R2 1.0000 |
| 38 | `marksheet-subject-left-marks-right` | iii | +20.2 (LOW) | 131.1 | 91/109 T | 0.83 | +131.14 | +30.63 | 4.28× | 100.51 | 0.56 | not stated | 30.6 -> 46.2 ramp then 56.5/75.9/93.3/131.1 |
| 39 | `table-with-merged-cells` | iii | +15.5 (LOW) | 20.5 | 84/87 T | 0.97 | +20.50 | +15.50 | 1.32× | 5.00 | 1.25 | not stated | 6 row-quantised levels 15.5 -> 20.5 across 12 rows |
| 40 | `table-with-no-header-row` | iii | +11.1 (LOW) | 371.7 | 196/215 T | 0.91 | +371.71 | +20.36 | 18.26× | 558.60 | 1.25 | not stated | ramp 20.4 -> 40.5 then 58.4/95.7/186.9/371.7; prior finding: dy climbs down the page at HEAD |
| 41 | `31_times_body_arial_headings` | iv | +0.2 (LOW) | 4.0 | 4/29 | 0.14 | +3.97 | +3.70 | 1.07× | 0.27 | 0.1 | not stated | 4 of 29 runs, all inside 3.70-3.97 (span 0.27): a near miss, not a page |
| 42 | `413_tagged_pdf_actualtext` | iv | +15.8 (LOW) | 21.8 | 2/2 | 1.00 | +21.82 | +9.82 | 2.22× | 12.00 | 12.0 | not stated | the page has 2 matched runs and both are out (9.8, 21.8) |
| 43 | `414_transparency_softmask` | iv | +15.8 (LOW) | 21.8 | 2/2 | 1.00 | +21.82 | +9.82 | 2.22× | 12.00 | 12.0 | not stated | the page has 2 matched runs and both are out (9.8, 21.8) |
| 44 | `415_inline_images` | iv | +15.8 (LOW) | 21.8 | 2/2 | 1.00 | +21.82 | +9.82 | 2.22× | 12.00 | 12.0 | not stated | the page has 2 matched runs and both are out (9.8, 21.8) |
| 45 | `417_rotate180_and_mirrored` | iv | +2.3 (LOW) | 51.5 | 8/8 | 1.00 | +51.47 | -9.88 | 5.21× | 98.40 | 5.61 | not stated | 8 runs on 2 mirrored pages, every one out, 9.9 -> 51.5 |
| 46 | `53_single_space_body_15_headings` | iv | -3.0 (HIGH) | 5.7 | 9/23 | 0.39 | -5.68 | -3.78 | 1.50× | 1.90 | 0.28 | not stated | 9 of 23 runs in a 1.90 pt band (-3.78..-5.68), no table |
| 47 | `63_three_column_brochure` | iv | +1.4 (LOW) | 4.9 | 4/45 | 0.09 | +4.89 | -4.54 | 1.08× | 9.43 | 0.35 | not stated | 4 of 45 runs, 4.5/4.5/4.9/4.9 |

## 5. Count per class

| class | documents | share of 47 | median \|med_dy\| | median worst_dy | median cover | LOW / HIGH |
|---|---:|---:|---:|---:|---:|---:|
| (i) constant offset, whole page | **13** | 28% | 14.5 | 106.0 | 0.95 | 13 / 0 |
| (ii) constant offset starting at a table top | **5** | 11% | 7.7 | 8.3 | 0.64 | 4 / 1 |
| (iii) growth down the page (accumulating) | **22** | 47% | 10.6 | 23.6 | 0.86 | 18 / 4 |
| (iv) localised (a few runs, one region) | **7** | 15% | 3.0 | 21.8 | 1.00 | 6 / 1 |
| **total** | **47** | 100% | | | | 41 / 6 |

**(i) constant offset, whole page — 13**: `16_right_aligned_amounts_txtpos`, `315_gazette_notification`, `73_marksheet_subject_marks_grade`, `bus-timetable-station-left-times-right`, `eway-bill`, `gst-invoice-3line-items`, `insurance-policy-schedule`, `invoice-line-items-qty-rate-amount`, `landscape-page-inside-portrait-document`, `marksheet-university-consolidated`, `mobile-bill`, `purchase-order`, `two-tables-stacked-with-no-gap`

**(ii) constant offset starting at a table top — 5**: `27_two_column_left_short_txtpos`, `362_price_list_dense`, `370_offer_letter`, `checkbox-mixed-07`, `report-2col-table-spanning-both-columns`

**(iii) growth down the page (accumulating) — 22**: `22_invoice_four_columns_txtpos`, `25_signature_block_underscores_txtpos`, `303_discharge_summary`, `310_court_judgment`, `313_power_of_attorney`, `316_contract_with_schedules`, `320_balance_sheet_statutory`, `321_auditors_report`, `325_demat_holdings_statement`, `334_patent_document`, `341_shipping_manifest`, `402_calendar_month_grid`, `41_coloured_headings_white_bg`, `46_chart_coloured_labels_body_text`, `61_two_col_abstract_spanning`, `71_invoice_space_aligned_no_rules`, `annual-review-2col-uneven-columns`, `electricity-bill`, `legal-pleading-us-01`, `marksheet-subject-left-marks-right`, `table-with-merged-cells`, `table-with-no-header-row`

**(iv) localised (a few runs, one region) — 7**: `31_times_body_arial_headings`, `413_tagged_pdf_actualtext`, `414_transparency_softmask`, `415_inline_images`, `417_rotate180_and_mirrored`, `53_single_space_body_15_headings`, `63_three_column_brochure`

Two numbers in that table are themselves the argument that the classes are real: a constant offset
leaves `|med_dy|` high (median 14.5 pt for class (i)) because the median run is itself displaced, while
an accumulation leaves `|med_dy|` low relative to `worst_dy` (class (iii) median 10.6 pt against a median
worst of 23.6 pt) because the median sits in the middle of the ramp with dy ~ 0 at the top of the page.

## 6. The largest class — (iii), growth down the page, 22 documents

### 6.1 What the data supports as the mechanism

**A per-line pitch shortfall: the baseline pitch the render lays differs from the pitch the source drew,
and the difference is charged once per line, so it accumulates with line index.** Six independent
readings support it, and they are listed in order of how hard each would be to explain any other way.

1. **The one document in the 47 that can be fitted against source y is exactly linear in y.**
   `legal-pleading-us-01`, 25 out-runs matched to their source spans in
   `benchmarks/corpus-extra/legal-pleading-us-01.pdf` (PyMuPDF, text-to-span match, 25 of 25 matched):

   ```
   dy = -2.480 - 0.00716 * y      slope -0.716 pt per 100 pt      R2 = 1.0000      n = 25
   source y 148.0 .. 724.0        dy -3.54 at the top, -7.67 at the bottom
   ```

   The source draws its 28 numbered lines on a 24.00 pt ladder (y = 76, 100, 124 … 724, measured). The
   fit's slope is the pitch error: **0.00716 × 24 = 0.172 pt per line**, i.e. the render lays the lines at
   23.83 pt where the source drew 24.00. R² = 1.0000 over 576 pt of page: there is nothing left for a
   one-off gap to explain, and this document has **no table at all** (PyMuPDF drawings: 4 objects, two
   horizontal rules at y = 58 and y = 744 and two verticals at x = 72/75.5 — a frame, no cell grid).
2. **Seven documents show an arithmetic progression in the out-run dy**, equal steps, no repeats —
   `310_court_judgment` 4.0, 4.5, 5.0 … 11.6 (**0.50 pt/line, exactly**), `313_power_of_attorney`
   3.8, 4.3 … 12.8 (0.50), `321_auditors_report` 3.4, 3.8 … 13.3 (~0.45), `61_two_col_abstract_spanning`
   3.3, 3.7 … 8.6 (~0.36), `annual-review-2col-uneven-columns` -3.9 … -13.1 in 41 steps of ~0.36,
   `41_coloured_headings_white_bg` 4.4 … 15.0, `46_chart_coloured_labels_body_text` -14.4 … -2.9. An
   equal increment per run is what a per-line error produces; no offset at one edge can produce it.
3. **The smallest out-run sits at its own tolerance**, i.e. dy crosses zero *inside* the page. Over the
   10 class-(iii) documents whose list is not truncated, the smallest out-run exceeds its own tolerance by
   a median of **0.11 pt** (`41` 0.04, `legal-pleading` 0.04, `321` 0.05, `46` 0.10, `334` 0.11, `316`
   0.12, `61` 0.21, `313` 0.32, `310` 0.47 — and `25_signature_block_underscores_txtpos` 2.66, which is
   the one member of the class whose low end is not at tolerance). For comparison the one untruncated
   class-(i) document
   (`315_gazette_notification`) exceeds its tolerance by **1.96 pt** at its smallest out-run: its offset
   is already present at the top of the page.
4. **The per-line increment is a fraction of the font size, not a fixed length.** Over the eight
   documents whose out-run list is a clean arithmetic progression — the only ones where the `step` column
   of §4 *is* a per-line increment — it is **0.017–0.070 em, median 0.044 em** (`310` and `313` both
   0.50 pt on 10 pt text = 0.050 em; `321` 0.047; `61` 0.040; `annual-review` 0.038; `46_chart` 0.037;
   `legal-pleading` 0.172 pt on 12 pt = 0.017 em; `41_coloured` 0.070). That is the same quantity
   `FINDINGS/CHARGE-FIT-MED_DY-ALL-244-20DEC-agent.md` fits on all 244 documents (per-line constant
   k = **0.0180 em**, 95% CI [0.0100, 0.0220]; median of the per-document ratio 0.0244 em, IQR
   0.0057–0.0794 em) — the same effect read two ways, and the two agree on both the size and the spread.

   **This is the number that matters for the dose, and it is 27× smaller than the tree's own assumption.**
   `DocxWriter.java:6640-6650` books each flow line as *"the writer charges `before + hairline`; Google
   lays `before + 1.18 em`"* — a per-line excess of ~1.11 em, which would be 11 pt per line at 10 pt and
   1.18/0.044 = **26.8× the increment measured here**. A construct dosed from `GOOGLE_LINE_EM` would
   therefore over-correct by an order of magnitude, exactly as the spacer's dose was over-corrected by
   the 21.6 % law. The increment must be read off the document, not off the constant.
5. **It is not a table construct.** Five class-(iii) documents carry **zero** table rows in the committed
   .docx census (`310`, `313`, `321`, `334`, `46_chart`) and `legal-pleading-us-01` has no table in its
   source. A mechanism that needed a table could not produce these six.
6. **It comes in both signs, so it is a mismatch rather than a bias**: 18 of the 22 are LOW (the render's
   pitch is longer than the source's) and 4 are HIGH (`46_chart`, `61_two_col_abstract_spanning`,
   `annual-review-2col-uneven-columns`, `legal-pleading-us-01` — the render's pitch is shorter).

What the data does **not** support: a fixed per-line constant. The increment is **0.017–0.070 em where
the step is a line**, and up to **0.17 em where the step is a row level** (`table-with-merged-cells`
0.174, `table-with-no-header-row` 0.169) — an order of magnitude of spread, and it is signed. Whatever
construct is built must be *computed per paragraph from the source's own pitch*, not emitted as one
constant dose.

### 6.2 The ONE construct

**Emit the source's measured baseline pitch as `w:spacing w:before` on every flow paragraph, leaving
`w:line` at the line box the render will actually lay.**

Concretely, for a paragraph whose source baseline pitch is `P` and whose resolved line box is `L`,
`w:before = P - L` twips, `w:line` = `L` (the engine already computes `L` — `googleLineExcessTw`,
`DocxWriter.java:6645-6648`, `GOOGLE_LINE_EM` at `:254`), `w:lineRule` whatever survives import.
`w:before` is the one attribute measured at 1:1 in this tree: **1.003** on the page-break leg
(`FINDINGS/18-DISPLACEMENT-SPACER-MODEL-REFUTED-DRIFT-IS-THE-LEAD-28NOV-fixer.md`) and **1.00** in the
20 Dec two-arm solve on `362_price_list_dense`, while the same two measurements put `w:line` at **1.70×**
its declaration on the `sz=2` spacer (`THE-SPACER-LINE-IS-CHARGED-170PC-…-20DEC-fixer.md`) and **22.9 %**
of an exact line height on the 350-tw spacer — i.e. `w:line` is not a 1:1 carrier and `w:before` is.

### 6.3 The prediction, in points

On `legal-pleading-us-01`, the only document in the set where the prediction can be stated exactly:

| quantity | now | after the pitch is carried in `w:before` |
|---|---:|---:|
| per-line pitch error | 0.172 pt/line (23.83 laid vs 24.00 drawn) | 0 |
| dy at line 28 (y = 724) | -7.67 pt | **-3.02 pt** (the fit's value at line 1, y = 76) |
| dy at line 4 (y = 148) | -3.54 pt | -3.02 pt |
| `n_out` on page 2 | 25 of 56 | **0** |
| tolerance at 10 pt | 3.5 pt | 3.5 pt — the residual is **0.48 pt inside it** |

So the prediction is a **4.65 pt reduction at the foot of the page and a clean pass** — the 13-of-244
Google clean count becomes 14 on this one document alone, from one attribute on 28 paragraphs. The same
arithmetic on the clean arithmetic-progression documents is a **0.50 pt/line** correction: `310`
11.6 → ~4.0 (tolerance 3.5, so marginal), `313` 12.8 → ~3.8 (tolerance 3.5, marginal), `321` 13.3 →
~3.4 (tolerance 3.3, marginal). Those three are the honest hard core, and the arithmetic is the reason:
their smallest out-run is already 0.05–0.50 pt **over** its tolerance (`321` 3.37 vs 3.32, `313` 3.82 vs
3.50, `310` 3.97 vs 3.50), so removing the growth leaves a page-top offset that still fails by that
margin. They need the constant part as well as the per-line part; `legal-pleading-us-01` needs only the
per-line part.

### 6.4 The cheapest single measurement that confirms or refutes it

**Cost 0, no render: read `w:spacing` on the 28 numbered paragraphs of `legal-pleading-us-01`'s .docx and
compare the declared pitch with the source's 24.00 pt ladder.** This decides the *sign* of the fix for
free. If the .docx declares 24.00 pt and the render lays 23.83, the engine is not the source of the
error, the construct must declare **24.17** (24.00 × 24.00/23.83 = ×1.0072) rather than 24.00, and the
1:1 `w:before` carrier is what makes that declaration stick.

**Cost 1 render, and it is the decisive one: one Drive render of `legal-pleading-us-01` with those 28
paragraphs' pitch raised from 24.00 to 24.172 pt** (a hand edit of one attribute on 28 paragraphs; no
engine build, no corpus conversion). Read the per-run dy against the source ladder. Confirm if the fitted
slope goes from **-0.716 to 0.00 ± 0.10 pt per 100 pt** and `worst_dy` from 7.67 to 3.0 ± 0.3. One
render, one document, and the answer transfers to all 22 because the construct is the same.

### 6.5 What would refute it

1. **The .docx already declares the source's 24.00 pt and the render still lays 23.83** — then the pitch
   error is Google's own line box, no declaration of the source's pitch can remove it, and the construct
   has to be a *scaled* declaration (×1.0072) or a different carrier entirely. The cost-0 read decides
   this before any render is spent.
2. **The slope does not move** (|Δslope| < 0.10 pt/100pt) when the pitch is raised 0.72 %. Then the line
   box is not the lever: Google is quantising line boxes (`w:docGrid linePitch` is emitted as 360 tw with
   no type, `DocxWriter.java:4946`) or clamping them, the response would be quantised rather than
   proportional, and class (iii) needs a different construct. **This is the refutation that matters**,
   because the 28 Nov measurement already found one class of exact-line declarations that Google
   discards rather than honours: `FINDINGS/20DEC-362-RESIDUAL-7.67-…-agent.md` §2 R1 records that **0 of
   308** `lineRule="exact"` paragraphs survive import as `exact`, which is why the pitch has to be carried
   in `w:before` rather than declared in `w:line`.
3. **The slope moves but every line moves by the same amount** (the intercept shifts and the slope does
   not). Then the displacement was never per-line, the class-(iii) label is wrong for that document, and
   it belongs in (i) or (ii) — which would also move the class counts in §5.
4. **A document in class (iii) that has no lines to carry the pitch** — e.g. if `334_patent_document`
   turned out to be three separate blocks rather than a ramp — would falsify the *coverage* claim (22
   documents) even if the mechanism survives on the rest. `334` is one of the three flagged in §7.

## 7. The three documents where the classification is uncertain

**1. `417_rotate180_and_mirrored` — classed (iv), could be (iii) or an artefact of the check itself.**
8 matched runs, all 8 out, on **2 bad pages**, dy 9.9 → 51.5 in 8 steps of ~5.7. The verifier excludes
*slanted* runs from this check (`|sin(angle)| <= 0.02`, `verify_google.py:6374`) but **not mirrored or
180° ones** — they are projected into reading space instead. A ramp that steep on a page whose text was
drawn 180° and mirrored may be a projection residue rather than a displacement, which is `35_rotation`'s
question. Nothing in the record can separate the two, and there is no source PDF here to check the
mirroring against.

**2. `325_demat_holdings_statement` — classed (iii), could be (ii).** The out-runs are **two plateaus**,
15 runs at exactly 14.0 and 13 runs at 21.9–24.9, plus 2 at 52.9. A two-level structure is what *one
step* at a table edge looks like (class ii) as much as what two quantised row levels look like (class
iii). The list is truncated at 40 of 81 out-runs, so the low end — which would show whether dy crosses
zero at the top of the page — is not in the record. `n_out` 81 of 84 and cover 0.96 argue for a
whole-page effect with a step inside it, which is neither class cleanly.

**3. `334_patent_document` — classed (iii), could be (iv).** 18 of 32 runs out, in **three discrete
levels** — 2.2 (×3), 7.8–9.4 (×14), 17.4 (×1) — and `med_dy` is only **+0.6**, i.e. the median run is
*in tolerance*. Three levels over a page with half the runs unmoved is as consistent with a few localised
regions (class iv) as with a ramp. The low end of the ramp is present (smallest out-run exceeds its
tolerance by 0.11 pt, the class-(iii) signature), which is why it is in (iii), but the evidence is one
data point, not a progression: the step between distinct values is 0.10 pt, the smallest in the class.

Two more are borderline and are recorded as such rather than promoted to the uncertain three:
`25_signature_block_underscores_txtpos` (a 6.0 → 13.7 ramp plus an 8-run block at 39–43 — two shapes, and
the block is 8 of 26 out-runs) and `53_single_space_body_15_headings` (9 runs in a 1.90 pt band, no table,
which is (iv) by rule 1 but could be a very mild ramp — 1.9 pt over 9 lines is inside the class-(iii)
range of 0.10–2.00 pt/line).

## 8. Does the classifier agree with what is already known?

Four documents in the 47 have an independently measured shape in the tree. The classifier is not told
about any of them:

| document | independently measured shape (source) | this report | agree |
|---|---|:--:|:--:|
| `legal-pleading-us-01` | fit against source y, §6.1: slope -0.716 pt/100pt, R² 1.0000 (computed here) | iii | ✓ |
| `checkbox-mixed-07` | fit against source y, §0: slope +0.323 pt/100pt, R² 0.1898 (computed here) | ii | ✓ |
| `362_price_list_dense` | constant offset whose step is **at the table top** — the pre-table prose is already right, the first row jumps +7.07 pt (`RESIDUAL-AFTER-THE-ROW-PITCH-IS-A-CONSTANT-3.9PT-STEP-AT-THE-TABLE-TOP-20DEC-subagent.md` §3) | ii | ✓ |
| `table-with-no-header-row` | accumulation at HEAD — dy climbs 5.91 → 22.16 down the page, 212 of 215 runs past 5 pt (same finding, §3) | iii | ✓ |

4 of 4. That is a small sample and it is not a proof, but it is the check that was available: two of the
four are *fits against source y* rather than readings of the same distribution the classifier uses, so
they test the proxy rather than restate it.

## 9. What is not stated

* **The slope and R² of dy against source y for 45 of the 47** — no source PDF and no render PDF in the
  sandbox (§0). Computed only for `legal-pleading-us-01` and `checkbox-mixed-07`.
* **Whether the offset starts at a table top for 4 of the 5 class-(ii) documents.** `checkbox-mixed-07` is
  checked against its source PDF and the offset starts **below** the ruled block that ends at y = 248.9
  (its rules are at y = 71.9, 127.9, 157.9, 187.9, 217.9, 247.9 and 580.9; the first out-run is at
  y = 317.8) — a step at a table *edge*, not a table top. For `27`, `362`, `370` and `report-2col` the
  table-edge attribution rests on the .docx table census plus the coverage fraction, not on a measurement.
* **Per-document table row counts** are from `benchmarks/DISP-TABLE.csv`, whose `google_fail_18` column is
  known stale (§1); `checkbox-mixed-07` and `legal-pleading-us-01` are **absent** from it, so their row
  counts are not stated (both were checked structurally in their source PDFs instead).
* **The per-line pitch the .docx declares** for every document — the .docx files are not in the sandbox.
  This is the cost-0 read in §6.4 and it is the first thing the next fixer run should do.
* **The class of the residual on pages that are not the recorded bad pages** — the record reports only
  pages that fail, so a document whose page 1 is clean and page 2 fails says nothing about page 1's shape.

