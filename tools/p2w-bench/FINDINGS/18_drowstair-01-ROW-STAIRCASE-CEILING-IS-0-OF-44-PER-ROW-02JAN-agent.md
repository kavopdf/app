# Is 18_displacement the Google table-row laid-height staircase?

Scope: the 44 `.docx` in `solo18.zip`, all of which fail `18_displacement` and nothing else.

## Method

**Measured (from the files):**
- every `<w:trHeight w:val>` of every `<w:tr>` in `word/document.xml` (648 rows over the 44 docs; 43 docs have at least one table row, `417_rotate180_and_mirrored` has none). Parser: `xml.etree`, recursive walk over `w:body` so nested tables and `w:sdt` are covered; row counts cross-checked against a raw regex count (648 = 648 on every doc).
- the Google laid-height law, taken as given and confirmed in the cloned repo (`DocxWriter.java:109`, `laidTw`): `laid_tw(d) = (round(d/15)+1)*15`, one 15-twip bucket above the declaration.
- per-row staircase excess `e_row = (laid_tw(d) - d)/20` pt; document total `E = sum(e_row)`.
- the stored verdicts: `displacement.out_runs[{dy,size,text}]`, `displacement.pages[{budget,n_out,runs}]`, `med_dy`, `worst_dy`.
- the pass rule, confirmed in the cloned repo (`tools/p2w-bench/verify_google.py`, the `18_displacement` block): a page fails when `n_out > budget` (`budget = max(2, ceil(0.05*n))`), or every run is out, or `max|dy|/tol > 2.0`, with `tol(size) = clamp(0.35*size, 1.5, 4.5)`.
- `out_runs` is the **top 40 by |dy|** (`_out[:40]` in that same block). 30 of the 44 docs have `n_out > 40`, so their stored run list is a sample, not the whole tail. Every "clears" number below is computed twice: optimistic (sampled runs only) and pessimistic (all unsampled out runs counted as still out). Both give the same answer.

**Modelled (not measured):**
- the staircase's contribution to a run's `dy`. Three variants:
  - `row` (primary, physically the right one): a run's modelled displacement is the cumulative excess of the table rows **above** it in document order (rows are matched to out_runs by text, 1149 of 1545 sampled runs mapped; unmapped runs get the document total). Also computed with the run's own row included (`incl`) - identical verdicts.
  - `doc`: the whole document total `E` subtracted from every run's dy.
  - `ideal`: excess 0 everywhere, i.e. the residual is the stored `dy` unchanged.
- residual `= dy - modelled_excess`; a doc clears when the count of runs with `|residual| > tol(size)` is `<= sum(budget)` and no run exceeds `2.0 * tol(size)`.

**Not computable from the stored data:**
- the true corrected `n_out`. The stored JSON only carries runs that were *out* before the correction; the dy of the runs that were inside tolerance is not stored. Subtracting a positive excess pushes runs with `dy ~ 0` upward and can push them out, so the corrected `n_out` can only be **larger** than the count computed over `out_runs`. Every "clears" below is therefore an **upper bound** on how many would clear. This makes the 0 answers safe and the 1/3 answers optimistic.
- per-page attribution: `out_runs` carries no page field, so the two-to-three-page documents are scored against the summed budget.

## Per-row excess distribution (measured)

| per-row excess (pt) | rows |
|---|---|
| 0.40 | 24 |
| 0.45 | 1 |
| 0.50 | 259 |
| 0.55 | 11 |
| 0.60 | 2 |
| 0.75 | 149 |
| 0.85 | 40 |
| 0.90 | 51 |
| 1.00 | 109 |
| 1.05 | 1 |
| 1.10 | 1 |

648 rows, 449.60 pt of excess in total. No row has zero excess. 259 rows declare `d = 15k+5` and lose 0.50 pt, 109 declare `d = 15k+10` and lose 1.00 pt - those are the rows the writer's own 10-twip `ROW_RUNG_UNDER_TW` rung has already moved, and for them the excess over the *declaration* is not the excess over the *page pitch* (a runged row can be laid exactly at the pitch and still show 0.50 pt of excess here). This is the question's own definition of excess, used as given; the over-pitch excess is at most this and is smaller on the runged rows.

## Results

| model | clears (optimistic) | clears (pessimistic) |
|---|---|---|
| staircase excess removed, cumulative row position (`row`, primary) | **0** | 0 |
| staircase excess removed, document total (`doc`) | **0** | 0 |
| ideal: excess 0, i.e. residual = stored dy | **0** | 0 |

Also computed: `doc` with the total subtracted **sign-aware** (`dy - sign(dy)*E`): 3 clear -
`73_marksheet_subject_marks_grade` (E 5.00, 0 out of 40 sampled, worst 0.97x, budget 4),
`annual-review-2col-uneven-columns` (E 2.60, 0 out, worst 0.96x, budget 3),
`report-2col-table-spanning-both-columns` (E 4.75, 0 out, worst 0.76x, budget 5). The unsigned
`doc` variant clears only `73_marksheet_subject_marks_grade`. Under the primary `row` model
none of the three clears.

The ideal model and the row-corrected model predict the same thing for the runs that are
already in tolerance, and both leave the stored `dy` as the residual on the primary reading:
**the staircase is not the reason these 44 fail.** In the primary model the worst run is still
2.19x to 199.63x its tolerance on every one of the 44 (min `annual-review-2col-uneven-columns`
2.19x, max `price-list-right-aligned-amounts` 199.63x), the count of over-tolerance runs exceeds
the budget on all 44, and the worst ratio is unchanged by the correction on 17 of the 44 -
on those the worst run is a body-paragraph run with little or no excess above it.

## How much of the displacement is the staircase

- Total staircase excess over the 44 docs: **449.6 pt**; per doc mean 10.22 pt, median 8.00 pt, max 34.20 pt (`price-list-right-aligned-amounts`, 38 rows).
- Mean |dy| of an out run: **22.75 pt**. Mean modelled staircase displacement per out run (cumulative excess of the rows above it): **8.11 pt**. So the staircase accounts for about **36%** of the mean absolute displacement of an out run across the 44 - a real share, but not the majority.
- Per doc that share ranges from 0% (`417_rotate180_and_mirrored`, no tables) to 139% (`bus-timetable-station-left-times-right`, where the modelled excess 16.47 pt per run exceeds the observed 11.82 pt - i.e. the correction over-predicts and the real doc is closer to the pitch than the excess model says).
- Total excess 449.6 pt against a summed |dy| of 35,154 pt over the 1545 sampled out runs (scaled to ~103,700 pt over all 3482 out runs): **~1.3%** (sample) of the displacement magnitude. The two figures differ because the excess is a one-directional cumulative drift while the tail is dominated by a few very large per-run errors.

## Correlation with the stored median dy (measured)

- Pearson(excess, `med_dy`) = **0.120**; Spearman = **0.423**. Weak.
- Pearson(excess, `worst_dy`) = **0.647**; Spearman = **0.763**. Moderate - but `worst_dy` is a single run.
- Pearson(excess, number of table rows) = **0.959**. The excess is essentially a function of how many rows the document has (each row contributes a fixed 0.40-1.10 pt), not of how far the page moved.
- Pearson(excess, `n_out`) = 0.725.
- median of excess/`med_dy` = 0.78 (over docs with `med_dy` > 0), but the spread is 0.00 to 5.84.

Examples:
| doc | rows | excess | med_dy | worst_dy | excess/med_dy |
|---|---|---|---|---|---|
| 306_clinical_protocol_synopsis | 20 | 20.00 | 20.00 | 101.9 | 1.00 |
| 320_balance_sheet_statutory | 21 | 18.50 | 18.30 | 143.0 | 1.01 |
| eway-bill | 24 | 16.00 | 27.10 | 162.1 | 0.59 |
| 301_lab_report_panel | 14 | 10.50 | 17.60 | 68.6 | 0.60 |
| 365_recipe_card | 12 | 6.00 | 1.20 | 17.4 | 5.00 |
| balance-sheet-and-profit-loss | 47 | 32.25 | -11.90 | 40.0 | negative (median dy is upward) |
| price-list-right-aligned-amounts | 38 | 34.20 | 15.80 | 565.9 | 2.16 |
| 417_rotate180_and_mirrored | 0 | 0.00 | 2.30 | 51.5 | 0.00 |

The two docs where excess and median dy agree almost exactly (`306_clinical_protocol_synopsis`
20.00/20.00, `320_balance_sheet_statutory` 18.50/18.30) are the ones where the staircase really
does look like the whole block shift; `365_recipe_card` (excess 6.00, med_dy 1.20) and
`balance-sheet-and-profit-loss` (excess +32.25, med_dy -11.90) are counter-examples in both
directions, and `417_rotate180_and_mirrored` has no table rows at all yet still fails on a
51.5 pt worst run.

## Top 5 by margin (primary `row` model)

`slack = min((budget - over)/budget, (2.0 - worst_ratio)/2.0)`; positive would clear. `over` is the count of runs still over tolerance after the excess is removed, from the sampled out runs; `worst_ratio` is the worst `|residual|/tol`. `wr_ideal` is the stored worst ratio.

| doc | rows | excess pt | n_out | sampled | budget | over after | worst_ratio after | worst_ratio ideal | slack |
|---|---|---|---|---|---|---|---|---|---|
| report-2col-table-spanning-both-columns | 7 | 4.75 | 19 | 19 | 5 | 19 | 2.51 | 1.84 | -2.800 |
| 365_recipe_card | 12 | 6.00 | 17 | 17 | 3 | 12 | 5.46 | 5.86 | -3.000 |
| 335_msds_safety_data_sheet | 4 | 2.00 | 17 | 17 | 3 | 17 | 4.99 | 5.87 | -4.667 |
| 316_contract_with_schedules | 5 | 2.00 | 19 | 19 | 3 | 19 | 3.20 | 3.48 | -5.333 |
| 417_rotate180_and_mirrored | 0 | 0.00 | 8 | 8 | 4 | 8 | 13.37 | 13.37 | -5.684 |

All five are negative: the best of the 44 is still 2.8x its budget in the wrong direction.
`report-2col-table-spanning-both-columns` is the nearest miss (19 runs out against a budget of 5,
worst 2.51x after the correction) and it is a document whose excess is only 4.75 pt; its tail is
19 runs displaced by 1.7 pt median - the staircase is not what is wrong with it.
`73_marksheet_subject_marks_grade` (excess 5.00, 54 out of 64 runs, budget 4, worst 2.55x) is the
one document that clears when the whole document total is subtracted from every run, and it does
not clear on the physically correct per-row model because its tail is spread over rows whose
excess has not yet accumulated.

## All 44, primary `row` model

| doc | rows | excess pt | n_out | sampled | budget | over after (row) | worst_ratio after | worst_ratio ideal | slack |
|---|---|---|---|---|---|---|---|---|---|
| price-list-right-aligned-amounts | 38 | 34.20 | 162 | 40 | 11 | 25 | 199.63 | 199.63 | -98.813 |
| balance-sheet-and-profit-loss | 47 | 32.25 | 168 | 40 | 10 | 40 | 27.53 | 15.99 | -12.766 |
| bus-timetable-station-left-times-right | 33 | 28.05 | 169 | 40 | 9 | 38 | 63.83 | 51.68 | -30.913 |
| 306_clinical_protocol_synopsis | 20 | 20.00 | 67 | 40 | 4 | 40 | 38.82 | 38.82 | -18.408 |
| 320_balance_sheet_statutory | 21 | 18.50 | 72 | 40 | 4 | 40 | 65.41 | 57.86 | -31.704 |
| table-with-no-header-row | 26 | 18.00 | 196 | 40 | 11 | 40 | 143.52 | 143.52 | -70.759 |
| salary-slip-corporate | 22 | 17.20 | 150 | 40 | 8 | 33 | 19.14 | 19.14 | -8.571 |
| mobile-bill | 24 | 16.25 | 107 | 40 | 6 | 40 | 85.32 | 78.07 | -41.661 |
| eway-bill | 24 | 16.00 | 124 | 40 | 7 | 40 | 79.50 | 72.35 | -38.748 |
| electricity-bill | 23 | 15.50 | 118 | 40 | 7 | 40 | 25.86 | 25.86 | -11.931 |
| marksheet-subject-left-marks-right | 20 | 15.00 | 85 | 40 | 6 | 40 | 33.20 | 33.20 | -15.599 |
| insurance-policy-schedule | 22 | 14.75 | 97 | 40 | 6 | 40 | 36.56 | 38.29 | -17.280 |
| payslip-label-left-amount-right | 21 | 14.55 | 97 | 40 | 6 | 13 | 44.52 | 38.40 | -21.258 |
| marksheet-university-consolidated | 21 | 14.50 | 150 | 40 | 9 | 40 | 63.99 | 64.79 | -30.996 |
| 341_shipping_manifest | 25 | 12.50 | 274 | 40 | 16 | 40 | 151.04 | 151.27 | -74.521 |
| 301_lab_report_panel | 14 | 10.50 | 86 | 40 | 5 | 40 | 24.50 | 24.50 | -11.248 |
| two-tables-stacked-with-no-gap | 13 | 9.00 | 67 | 40 | 4 | 40 | 19.48 | 19.48 | -9.000 |
| purchase-order | 13 | 8.75 | 99 | 40 | 6 | 40 | 43.01 | 43.01 | -20.504 |
| gst-invoice-3line-items | 13 | 8.25 | 103 | 40 | 6 | 40 | 42.55 | 42.55 | -20.273 |
| invoice-line-items-qty-rate-amount | 12 | 8.00 | 82 | 40 | 5 | 40 | 9.35 | 11.61 | -7.000 |
| table-with-merged-cells | 12 | 8.00 | 82 | 40 | 5 | 40 | 8.13 | 8.13 | -7.000 |
| 325_demat_holdings_statement | 12 | 8.00 | 82 | 40 | 5 | 40 | 19.27 | 19.27 | -8.637 |
| 22_invoice_four_columns_txtpos | 16 | 8.00 | 59 | 40 | 4 | 40 | 9.73 | 11.68 | -9.000 |
| 25_signature_block_underscores_txtpos | 10 | 7.25 | 26 | 26 | 2 | 26 | 19.50 | 16.91 | -12.000 |
| balance-sheet-two-columns-of-figures | 16 | 7.20 | 90 | 40 | 5 | 40 | 4.03 | 5.00 | -7.000 |
| landscape-page-inside-portrait-document | 11 | 7.00 | 92 | 40 | 7 | 40 | 35.33 | 32.47 | -16.665 |
| 16_right_aligned_amounts_txtpos | 13 | 6.50 | 53 | 40 | 4 | 40 | 8.62 | 10.37 | -9.000 |
| 365_recipe_card | 12 | 6.00 | 17 | 17 | 3 | 12 | 5.46 | 5.86 | -3.000 |
| 381_incident_report_timeline | 12 | 6.00 | 60 | 40 | 4 | 40 | 22.30 | 22.30 | -10.150 |
| 402_calendar_month_grid | 6 | 6.00 | 36 | 36 | 3 | 36 | 4.84 | 4.93 | -11.000 |
| 41_coloured_headings_white_bg | 12 | 6.00 | 29 | 29 | 2 | 27 | 2.71 | 4.28 | -12.500 |
| table-inside-two-column-page | 7 | 5.80 | 40 | 40 | 4 | 28 | 4.51 | 4.51 | -6.000 |
| 370_offer_letter | 8 | 5.50 | 24 | 24 | 2 | 20 | 3.04 | 3.59 | -9.000 |
| 73_marksheet_subject_marks_grade | 9 | 5.00 | 54 | 40 | 4 | 29 | 2.55 | 2.55 | -6.250 |
| report-2col-table-spanning-both-columns | 7 | 4.75 | 19 | 19 | 5 | 19 | 2.51 | 1.84 | -2.800 |
| 393_spectrum_peak_table | 4 | 4.00 | 23 | 23 | 2 | 23 | 5.39 | 6.74 | -10.500 |
| 374_org_chart | 3 | 3.00 | 20 | 20 | 2 | 20 | 23.41 | 24.45 | -10.704 |
| annual-review-2col-uneven-columns | 3 | 2.60 | 42 | 40 | 3 | 40 | 2.19 | 1.54 | -12.333 |
| 303_discharge_summary | 5 | 2.50 | 37 | 37 | 3 | 37 | 6.39 | 6.39 | -11.333 |
| 342_packing_list | 5 | 2.50 | 50 | 40 | 3 | 40 | 7.53 | 7.59 | -12.333 |
| 302_radiology_report | 4 | 2.25 | 30 | 30 | 2 | 30 | 8.23 | 9.22 | -14.000 |
| 335_msds_safety_data_sheet | 4 | 2.00 | 17 | 17 | 3 | 17 | 4.99 | 5.87 | -4.667 |
| 316_contract_with_schedules | 5 | 2.00 | 19 | 19 | 3 | 19 | 3.20 | 3.48 | -5.333 |
| 417_rotate180_and_mirrored | 0 | 0.00 | 8 | 8 | 4 | 8 | 13.37 | 13.37 | -5.684 |

## What this says about the fix

Choosing `w:trHeight` so that Google's laid height equals the source row pitch (the
`rowdiffuse.py` approach: declare `d = 15k - 8` so `laidTw(d) == 15k`) removes the staircase
exactly, and this model says it clears **0 of the 44**. The staircase is worth ~8 pt per out
run on average (36% of the mean 22.75 pt) and up to 34 pt per document, so it is a real
contributor and worth fixing on its own account - but after removing it the worst run is still
2.19x to 199.63x its tolerance on every one of the 44 documents, and the over-tolerance count is
still over budget on every one of the 44. The dominant displacement in
this set is elsewhere (the worst run is a body run far from any table on most of them).

Confidence: the excess, the row counts, the out_runs and the tolerances are measured. The
per-run attribution of the excess (cumulative above the run) and the pass test on the corrected
residuals are modelled, and the corrected count is an upper bound on clearing because the runs
that were inside tolerance are not in the stored JSON.
