# CHARGE-FIT-20DEC

## What Google Docs adds per line: the 1.18 em / 1.15 em charge tested against 244 measured documents

Source of every number below: `benchmarks/gverify/*.json` in `kavopdf/app`, cloned read-only at
`76ea28c21e01ef34` (one engine hash for all 244 records), analysed by `analysis.py`, whose source is in Appendix C.
The script's own stdout is pasted verbatim in Appendix B; every table in this file is that
script's output.

## 0. Headline

| question | answer from the data |
|---|---|
| how much does Google move text vertically (med_dy)? | median 9.55 pt, q1 0.03, q3 25.35, min -71.0, max 258.0 (n=244) |
| how many documents are effectively clean? | 24 of 244 (9.8%) within +-1.5 pt; 142 (58.2%) beyond +-10 pt |
| measured per-line excess (estimator A, em) | median 0.0244 em, IQR 0.0057..0.0794 |
| supported per-line constant k (LAD fit) | **0.0180 em/line**, 95% bootstrap CI [0.0100, 0.0220] |
| supported k (least squares / median of ratio) | 0.0226 em/line / 0.0244 em/line |
| MAE at the fitted k | **28.63 pt** |
| MAE at GOOGLE_LINE_EM = 1.18 | **578.60 pt** = 20.2x the fit |
| MAE at AUTO_LINE_EM = 1.15 | **563.37 pt** = 19.7x the fit |
| MAE at the difference reading 1.18-1.15 = 0.03 | 29.94 pt = 1.05x the fit |
| is it one constant? | **no.** per-line em is 0.0244 em at the median but the 90% band spans -0.0900..+0.6674 em (CV 3.54) |
| is it several populations? | **partly.** 61 line-pitch failures sit at 0.0858 em vs 0.0199 em for the rest (MWU p=0.0002); multi-page docs invert the sign; but splitting the corpus on any grouping improves MAE by at most 2.1% |

## 1. The constants under test

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`:

| constant | line | value | what the file says it is |
|---|---|---|---|
| `GOOGLE_LINE_EM` | 212 | 1.18f | "THE LINE BOX GOOGLE ACTUALLY LAYS, as a multiple of the font size" - measured once, on `41_coloured_headings_white_bg` (a 13 pt run's glyph box, 15.3 pt = 1.18 em) |
| `AUTO_LINE_EM` | 280-281 | 1.15f (`-Dp2w.autoEm`) | the line box the writer charges itself for the auto construct |
| `LINE_FACTOR` | 201 | 1.15f | the old declared line box |

Two readings of "the extra height it expects Google to add" are possible and both are tested:

1. **Full-box reading** - the charge per line is `1.18 * size` (or `1.15 * size`).
   This is the reading the brief states for the mutual-fund page (161 pt charged against ~26 pt
   of measured drift, ~6x).
2. **Excess reading** - the writer already charges itself `1.15 * size` of box, so the excess
   Google adds is the difference, `(1.18 - 1.15) * size = 0.03 em`. The file's own comment at
   line 3051 uses this vocabulary: "the model charges 1.15 em of box and GOOGLE_LINE_EM 1.18 em
   of excess, and Google lays 1.73 em".

The measured per-line em figure below is a per-line **drift**, so it is directly comparable to
both: to 1.18 if you read the constant as a whole line box, to 0.03 if you read it as an excess.

## 2. Method and the estimator, with its assumptions stated

For each of the 244 records I take `med_dy`, `worst_dy`, `n_out`, `runs_matched`, `pages`,
`want` and the `out_runs` list. The per-line estimate is:

```
lines_per_page = runs_matched / pages          # estimator A (the one the brief specifies)
per_line_pt    = med_dy / lines_per_page
per_line_em    = per_line_pt / median_run_size # median size of the record's own out_runs
```

Estimator B doubles this, for the case where the median out-run sits at half page depth rather
than at the bottom: `per_line_pt_B = med_dy / (lines_per_page / 2)`. Both are reported.

**Assumptions, plainly:**

1. One text run is one laid line, so `runs_matched / pages` is the line count of an average
   page. The records do not carry a line count; this is a proxy.
2. Every line carries the same excess, so drift accumulates linearly with depth and the median
   out-run's drift is representative of the page's drift per line. **Section 5 tests this and
   the data does not support it.**
3. `median_run_size` - the median `size` over the record's `out_runs` - stands for the
   document's body size. Those runs are the 40 largest |dy| (the lists are truncated), so the
   figure is biased toward whatever text is drifting most, usually small body text.
4. `med_dy` is taken as published: the record's median vertical displacement in points. It is
   computed over all `n_out` runs, not over the 40 listed, and the two cannot be reconciled
   exactly - only 45 of the 103 untruncated records reproduce `med_dy` as the signed median of
   their listed runs, 40 as the median of |dy|. I use the published value.
5. Positive `dy` = Google pushed the run down relative to the source PDF. 51 of 244 records
   have a negative `med_dy`, i.e. Google's render sits *higher* than the PDF on those.

Estimable set: 221 of 244 documents (9 records have
`runs_matched = 0`, 23 have no sized `out_run`).

## 3. Result 1 - the med_dy distribution

| statistic | med_dy (pt) |
|---|---|
| n | 244 |
| mean / sd | 20.39 / 43.18 |
| min / q1 / median / q3 / max | -71.00 / 0.03 / 9.55 / 25.35 / 258.00 |
| median abs med_dy | 14.45 |
| within +-1.5 pt | 24 docs (9.8%) |
| beyond +-10 pt | 142 docs (58.2%) |
| beyond +-20 pt | 90 docs |
| negative / positive / zero | 51 / 183 / 10 |
| worst_dy: median / max | 51.25 / 721.30 |

So the corpus is not "Google is fine": the median document drifts 9.55 pt and 58% drift more
than 10 pt. It is also nowhere near what a 1.18 em per-line charge would produce (see 6.).

## 4. Result 2 - the per-line excess

| quantity | n | mean | q1 | median | q3 | min | max | n<0 |
|---|---|---|---|---|---|---|---|---|
| A per_line_pt | 235 | 0.853 | 0.0172 | 0.1735 | 0.5217 | -20.967 | 36.857 | 51 |
| A per_line_em | 221 | 0.106 | 0.0056 | 0.0244 | 0.0798 | -1.310 | 4.188 | 39 |
| B per_line_pt (x2) | 235 | 1.705 | 0.0344 | 0.3471 | 1.0433 | -41.933 | 73.714 | 51 |
| B per_line_em (x2) | 221 | 0.211 | 0.0112 | 0.0488 | 0.1596 | -2.621 | 8.377 | 39 |

Estimator A median 0.0244 em/line; estimator B median 0.0488 em/line.
Only 4.1% of documents land within +-0.5 em of 1.18 and
5.0% within +-0.5 em of 1.15.

## 5. Result 3 - one population, or several?

Three tests. First, whether drift scales with page depth at all - the defining prediction of any
per-line constant:

| check | value |
|---|---|
| Pearson r(med_dy, lines_per_page) | -0.1159 |
| Pearson r(med_dy, lines*size) | -0.1233 |
| Pearson r(abs(med_dy), lines*size) | -0.1523 |
| through-origin slope, em per line | 0.0226 (95% CI [0.0153, 0.0319]) |

**These correlations are negative.** The corpus does not show drift growing with page depth,
which is the one thing a per-line charge predicts. Any constant fitted here is a scale estimate,
not a validated predictor.

Second, grouping. `per_line_em` by the groupings the brief names (full tables in Appendix B):

| grouping | group | n | median per_line_em | q1 | q3 | median med_dy (pt) |
|---|---|---|---|---|---|---|
| page count | 1 page | 196 | 0.0291 | 0.0096 | 0.1050 | 14.50 |
| page count | 2-3 pages | 17 | -0.0058 | -0.0256 | 0.0189 | -2.70 |
| page count | 4+ pages | 8 | -0.0362 | -0.3447 | -0.0172 | -19.10 |
| median run size | 7.5-9 pt | 72 | 0.0275 | 0.0064 | 0.0802 | 11.45 |
| median run size | 9-11 pt | 57 | 0.0185 | 0.0038 | 0.0514 | 7.40 |
| median run size | <7.5 pt | 71 | 0.0231 | 0.0071 | 0.0450 | 15.10 |
| median run size | >=11 pt | 21 | 0.2493 | 0.0277 | 0.7182 | 15.80 |
| table/shape proxy | no table/shape fail | 138 | 0.0208 | 0.0020 | 0.0561 | 11.50 |
| table/shape proxy | table/shape fail | 83 | 0.0332 | 0.0131 | 0.1038 | 12.40 |
| 66_table_cell_width | 66_table_cell_width fail | 8 | 0.0201 | -0.0049 | 0.0785 | 17.30 |
| 66_table_cell_width | not failing 66 | 213 | 0.0247 | 0.0064 | 0.0794 | 12.10 |
| 23_line_pitch | 23_line_pitch fail | 61 | 0.0858 | 0.0160 | 0.3593 | 45.10 |
| 23_line_pitch | 23_line_pitch pass | 160 | 0.0199 | 0.0054 | 0.0415 | 9.10 |

Significance of the splits (Mann-Whitney U, two-sided, computed in the script):

| split | group A median | group B median | ratio | U | p |
|---|---|---|---|---|---|
| 23_line_pitch fail vs pass | 0.0858 (n=61) | 0.0199 (n=160) | 4.30x | 6474 | 0.0001759 |
| table/shape fail vs not | 0.0332 (n=83) | 0.0208 (n=138) | 1.60x | 6548 | 0.07432 |
| 1 page vs many pages | 0.0291 (n=196) | -0.0166 (n=25) | sign flip | 4013 | 2.088e-07 |

Third, does splitting the corpus on any of those groupings predict med_dy better than one
constant? Fitting k separately inside each group improves in-sample MAE from 28.634 pt to
28.041 pt, i.e. **2.1%**. Per grouping: 1-page/many 2.1%, page-count
bucket 2.1%, run size 0.8%, table proxy 0.2%.

**Verdict:** not one clean constant, and not cleanly several either. Two splits are real - the
`23_line_pitch` failures carry 4.3x the per-line excess of the rest (p=0.0001759), and
multi-page documents invert the sign (Google's render sits higher, not lower, p=2.088e-07) - but
neither split buys more than 2.1% of MAE, because the underlying proportional model is
not what the data does. The honest reading is one skewed population with a long right tail plus
a distinguishable line-pitch-failure sub-population, not a mixture of well-separated regimes.

## 6. Result 4 - what constant the data supports, and how it compares

Model, one parameter, no intercept: `predicted med_dy = k * lines_per_page * median_run_size`,
i.e. `k` is a per-line charge in em - the same quantity as 1.18 and 1.15.

| candidate | k (em/line) | MAE (pt) | RMSE (pt) | median abs err (pt) | mean predicted med_dy |
|---|---|---|---|---|---|
| fitted k (LAD) | 0.0180 | 28.63 | 48.04 | 12.72 | 9.15 |
| least squares k | 0.0226 | 28.89 | 47.95 | 12.46 | 11.46 |
| median of per-document ratio | 0.0244 | 29.09 | 47.96 | 11.76 | 12.39 |
| GOOGLE_LINE_EM 1.18 | 1.1800 | 578.60 | 745.53 | 469.58 | 599.53 |
| AUTO_LINE_EM 1.15 | 1.1500 | 563.37 | 726.28 | 457.48 | 584.29 |
| difference reading 0.03 | 0.0300 | 29.94 | 48.19 | 12.60 | 15.24 |
| Google floor 0.069 (code comment) | 0.0690 | 41.71 | 56.48 | 28.08 | 35.06 |
| no charge 0.0 | 0.0000 | 31.12 | 50.09 | 15.80 | 0.00 |
| best constant, no slope (median med_dy) | n/a | 27.38 | 45.89 | 11.10 | 12.20 |

- Fitted: **k = 0.0180 em/line** (LAD, 95% CI [0.0100, 0.0220]),
  0.0226 em/line by least squares (95% CI [0.0153, 0.0319]), 0.0244 em/line by median of
  the per-document ratio. Call it **0.02 to 0.03 em per line**.
- MAE at the fit 28.63 pt; at 1.18 em **578.60 pt (20.2x worse)**;
  at 1.15 em **563.37 pt (19.7x worse)**.
- At 1.18 em the model over-predicts in 220 of 221 documents, median over-prediction
  469.6 pt, median overshoot 34.6x, and 82.7% of documents
  are over-charged by more than 5x. Corpus totals: 132497 pt charged against
  4997 pt measured.
- The **difference reading does fit**: 0.03 em scores MAE 29.94 pt, only
  1.05x the best fit and inside the least-squares CI. Read as "Google lays 1.18 em,
  we charge ourselves 1.15 em, so the excess is 0.03 em", the pair of constants is consistent
  with this corpus. Read as "charge 1.18 em per line", it is not.

## 7. The mutual-fund-statement page, as a worked check

| quantity | value |
|---|---|
| record med_dy / worst_dy | 16.0 pt / 212.1 pt |
| runs_matched / pages / lines per page | 256 / 2 / 128.0 |
| median run size | 6.6 pt |
| per_line_pt / per_line_em | 0.125 / 0.0189 em |
| charge at 1.18 em over that page | 997 pt |
| brief states the writer charged | 161 pt against ~26 pt measured drift (6.2x) |
| implied constant of that 161 pt charge | 0.1906 em/line = 10.1x this document's measured per-line excess, 10.6x the corpus fit |

Note the 997 pt: a literal 1.18 em per line over 128 lines x 6.6 pt is far *more* than the
161 pt the writer actually charged, because the writer charges `box - declared line`, clamped at
zero, and only on mixed-size auto paragraphs (`autoBoxDeficitOfParagraph`, DocxWriter.java:838-858),
not 1.18 em on every line. The 161 pt corresponds to 0.19 em/line - already 10x the measured
0.019 em, which is the same direction and roughly the same size as the corpus-wide finding.

## 8. Caveats that limit how far these numbers go

1. `med_dy` is a median over the document's out-of-tolerance runs, not a page-total. It is a
   lower bound on how far the page actually moved, and it is not the quantity a page-overrun
   model integrates. A page-overrun charge needs the *last* line's drift; `med_dy` measures the
   middle one. `worst_dy` (median 51.25 pt, max 721.3 pt) is closer to that, and is 5x `med_dy`
   at the median - so a per-line constant fitted to `med_dy` understates the page-end excess.
2. `lines_per_page = runs_matched / pages` assumes one run per line. Real pages carry multi-run
   lines (labels and values on one baseline), so line counts are overstated where that happens,
   which makes the fitted per-line figure an under-estimate of the true per-line charge.
3. 219 of 244 documents are one page, so most of the corpus cannot demonstrate accumulation at
   all; the 25 multi-page documents are the only ones that could, and they invert the sign.
4. `out_runs` is truncated to the 40 largest |dy| in 118 of 244 records, so the run-size figure
   and any within-document depth weighting can only be approximated.
5. No document in this corpus was refused on page count (`pages == want` for all 244), so this
   corpus says nothing directly about the refusal path the constant guards - only about the
   vertical charge it implies.


## Reproduction

```
git clone --depth 1 https://github.com/kavopdf/app CS   # read only; nothing pushed or committed
python3 analysis.py                                    # prints Appendix B, writes the tables above
```

`analysis.py` reads only `benchmarks/gverify/*.json`. It emits the narrative (sections 0-8),
Appendix A and Appendix B from one pass over the same 244 records. Nothing in the clone was
modified. Dependencies: Python 3.12, numpy, standard library only.

## Appendix table A - the 244 documents, one row each

`trunc` marks records whose `out_runs` list was cut to the 40 largest |dy| (so `med_dy` is over all `n_out` runs but the listed runs are only the worst 40).

| document | pages | want | runs_matched | n_out | med_dy (pt) | worst_dy (pt) | med run size (pt) | lines/page | per-line (pt) | per-line (em) | trunc |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 01_stamp_rotated_15deg_upright | 1 | 1 | 81 | 68 | 22.50 | 74.00 | 8.50 | 81.0 | 0.278 | 0.0327 | Y |
| 02_stamp_rotated_15deg_upleft | 1 | 1 | 86 | 75 | 27.90 | 183.60 | 8.50 | 86.0 | 0.324 | 0.0382 | Y |
| 03_stamp_vertical_90deg | 1 | 1 | 95 | 91 | 35.40 | 89.20 | 8.00 | 95.0 | 0.373 | 0.0466 | Y |
| 041122-Account_Opening_Form | 9 | 9 | 893 | 860 | -60.60 | 621.10 | 6.50 | 99.2 | -0.611 | -0.0940 | Y |
| 04_stamp_180deg_upside_down | 1 | 1 | 48 | 44 | 22.20 | 27.00 | 9.00 | 48.0 | 0.462 | 0.0514 | Y |
| 05_round_company_seal_curved_text | 1 | 1 | 20 | 0 | 0.80 | 3.80 | 10.50 | 20.0 | 0.040 | 0.0038 | Y |
| 06_rect_paid_stamp_red_transparent | 1 | 1 | 108 | 101 | 10.60 | 159.90 | 8.00 | 108.0 | 0.098 | 0.0123 | Y |
| 07_stamp_over_table | 1 | 1 | 77 | 70 | 9.90 | 240.30 | 8.50 | 77.0 | 0.129 | 0.0151 | Y |
| 08_two_overlapping_stamps | 1 | 1 | 25 | 20 | 12.70 | 24.50 | 9.00 | 25.0 | 0.508 | 0.0564 | n |
| 09_stamp_font_not_embedded | 1 | 1 | 21 | 0 | -1.40 | 3.00 | - | 21.0 | -0.067 | - | n |
| 10_stamp_as_image | 1 | 1 | 52 | 43 | 6.80 | 27.10 | 8.50 | 52.0 | 0.131 | 0.0154 | Y |
| 11_stamp_with_signature_image | 1 | 1 | 21 | 0 | 0.10 | 2.70 | - | 21.0 | 0.005 | - | n |
| 12_stamp_across_page_break | 2 | 2 | 48 | 8 | 1.90 | 13.00 | 8.00 | 24.0 | 0.079 | 0.0099 | Y |
| 13_stamp_non_english | 1 | 1 | 25 | 15 | 24.40 | 27.50 | 9.50 | 25.0 | 0.976 | 0.1027 | n |
| 14_stamp_chars_positioned_td | 1 | 1 | 49 | 40 | 6.00 | 9.90 | 8.50 | 49.0 | 0.122 | 0.0144 | n |
| 15_stamp_on_scanned_page | 1 | 1 | 0 | 0 | 0.00 | 0.00 | - | - | - | - | n |
| 16_right_aligned_amounts_txtpos | 1 | 1 | 64 | 53 | 8.90 | 33.00 | 9.00 | 64.0 | 0.139 | 0.0155 | Y |
| 17_three_column_widths_txtpos | 1 | 1 | 42 | 33 | 15.40 | 33.00 | 9.00 | 42.0 | 0.367 | 0.0407 | n |
| 18_centred_heading_left_body_txtpos | 1 | 1 | 23 | 0 | -2.10 | 2.70 | - | 23.0 | -0.091 | - | n |
| 19_hanging_indent_txtpos | 1 | 1 | 24 | 0 | -2.10 | 2.40 | - | 24.0 | -0.088 | - | n |
| 20_numbered_list_separate_column_txtpos | 1 | 1 | 28 | 28 | 100.60 | 214.50 | 10.00 | 28.0 | 3.593 | 0.3593 | n |
| 21_form_labels_x60_values_x300_txtpos | 1 | 1 | 48 | 33 | 7.30 | 42.90 | 9.50 | 48.0 | 0.152 | 0.0160 | n |
| 22_invoice_four_columns_txtpos | 1 | 1 | 71 | 59 | 12.10 | 39.20 | 9.00 | 71.0 | 0.170 | 0.0189 | Y |
| 23_timetable_grid_txtpos | 1 | 1 | 66 | 60 | 18.40 | 20.40 | 9.00 | 66.0 | 0.279 | 0.0310 | Y |
| 24_address_block_indents_txtpos | 1 | 1 | 29 | 0 | 1.00 | 2.40 | - | 29.0 | 0.034 | - | n |
| 25_signature_block_underscores_txtpos | 1 | 1 | 39 | 26 | 9.00 | 42.50 | 9.50 | 39.0 | 0.231 | 0.0243 | n |
| 26_footnote_marker_bottom_note_txtpos | 1 | 1 | 23 | 0 | -1.90 | 2.50 | - | 23.0 | -0.083 | - | n |
| 27_two_column_left_short_txtpos | 1 | 1 | 33 | 12 | -2.50 | 5.30 | 8.80 | 33.0 | -0.076 | -0.0086 | n |
| 28_value_overflows_cell_txtpos | 1 | 1 | 42 | 29 | 5.00 | 16.00 | 8.50 | 42.0 | 0.119 | 0.0140 | n |
| 29_dot_leaders_txtpos | 1 | 1 | 52 | 36 | 9.90 | 43.00 | 10.00 | 52.0 | 0.190 | 0.0190 | n |
| 300_prescription_rx | 1 | 1 | 49 | 45 | 72.60 | 109.60 | 8.00 | 49.0 | 1.482 | 0.1852 | Y |
| 301_lab_report_panel | 1 | 1 | 88 | 83 | 28.20 | 89.00 | 8.00 | 88.0 | 0.320 | 0.0401 | Y |
| 302_radiology_report | 1 | 1 | 32 | 29 | 28.70 | 35.90 | 8.50 | 32.0 | 0.897 | 0.1055 | n |
| 303_discharge_summary | 1 | 1 | 45 | 43 | 19.20 | 23.60 | 8.00 | 45.0 | 0.427 | 0.0533 | Y |
| 304_package_insert_small_print | 1 | 1 | 34 | 34 | 128.80 | 243.20 | 6.20 | 34.0 | 3.788 | 0.6110 | n |
| 305_vaccination_certificate | 1 | 1 | 47 | 36 | 20.00 | 53.50 | 8.00 | 47.0 | 0.426 | 0.0532 | n |
| 306_clinical_protocol_synopsis | 1 | 1 | 75 | 75 | 92.50 | 199.00 | 7.50 | 75.0 | 1.233 | 0.1644 | Y |
| 30_mixed_font_sizes_one_baseline_txtpos | 1 | 1 | 38 | 16 | 2.70 | 10.40 | 9.00 | 38.0 | 0.071 | 0.0079 | n |
| 310_court_judgment | 1 | 1 | 28 | 16 | 4.70 | 11.60 | 10.00 | 28.0 | 0.168 | 0.0168 | n |
| 311_fir_police_form | 1 | 1 | 67 | 67 | 76.60 | 164.40 | 7.50 | 67.0 | 1.143 | 0.1524 | Y |
| 312_affidavit_stamp_paper | 1 | 1 | 25 | 22 | 26.40 | 34.90 | 9.50 | 25.0 | 1.056 | 0.1112 | n |
| 313_power_of_attorney | 1 | 1 | 30 | 19 | 5.60 | 12.80 | 10.00 | 30.0 | 0.187 | 0.0187 | n |
| 314_tender_rfp_boq | 1 | 1 | 78 | 70 | 19.40 | 52.10 | 7.50 | 78.0 | 0.249 | 0.0332 | Y |
| 315_gazette_notification | 1 | 1 | 35 | 32 | 6.00 | 11.80 | 6.80 | 35.0 | 0.171 | 0.0252 | n |
| 316_contract_with_schedules | 1 | 1 | 42 | 30 | 7.40 | 34.00 | 9.50 | 42.0 | 0.176 | 0.0185 | n |
| 317_rti_response | 1 | 1 | 26 | 26 | 148.60 | 289.10 | 10.00 | 26.0 | 5.715 | 0.5715 | n |
| 318_court_summons_form | 1 | 1 | 26 | 21 | 9.20 | 12.10 | 7.50 | 26.0 | 0.354 | 0.0472 | n |
| 31_times_body_arial_headings | 1 | 1 | 29 | 4 | 0.20 | 4.00 | 10.00 | 29.0 | 0.007 | 0.0007 | n |
| 320_balance_sheet_statutory | 1 | 1 | 73 | 70 | 14.50 | 146.70 | 7.50 | 73.0 | 0.199 | 0.0265 | Y |
| 321_auditors_report | 1 | 1 | 34 | 23 | 5.90 | 13.30 | 9.50 | 34.0 | 0.174 | 0.0183 | n |
| 322_mutual_fund_factsheet | 1 | 1 | 75 | 75 | 136.70 | 290.90 | 8.00 | 75.0 | 1.823 | 0.2278 | Y |
| 323_credit_card_statement | 1 | 1 | 71 | 71 | 94.80 | 266.10 | 7.50 | 71.0 | 1.335 | 0.1780 | Y |
| 324_loan_amortisation_schedule | 7 | 7 | 1496 | 1429 | 107.40 | 721.30 | 6.80 | 213.7 | 0.503 | 0.0739 | Y |
| 325_demat_holdings_statement | 1 | 1 | 84 | 81 | 14.00 | 52.90 | 7.20 | 84.0 | 0.167 | 0.0231 | Y |
| 326_itr_computation | 1 | 1 | 73 | 67 | 26.00 | 83.30 | 8.00 | 73.0 | 0.356 | 0.0445 | Y |
| 32_serif_nondefault_body | 1 | 1 | 20 | 0 | -2.20 | 3.20 | - | 20.0 | -0.110 | - | n |
| 330_cad_drawing_sheet | 1 | 1 | 38 | 36 | -32.50 | 85.80 | 5.50 | 38.0 | -0.855 | -0.1555 | n |
| 331_pid_diagram | 1 | 1 | 1 | 1 | 7.20 | 7.20 | 8.00 | 1.0 | 7.200 | 0.9000 | n |
| 332_bom_on_drawing | 1 | 1 | 50 | 49 | 11.40 | 20.90 | 6.50 | 50.0 | 0.228 | 0.0351 | Y |
| 333_datasheet_spec_tables | 1 | 1 | 122 | 115 | 18.60 | 53.00 | 7.20 | 122.0 | 0.152 | 0.0212 | Y |
| 334_patent_document | 1 | 1 | 32 | 18 | 0.60 | 17.40 | 8.25 | 32.0 | 0.019 | 0.0023 | n |
| 335_msds_safety_data_sheet | 1 | 1 | 47 | 47 | 191.40 | 279.50 | 7.20 | 47.0 | 4.072 | 0.5656 | Y |
| 33_sans_nondefault_body | 1 | 1 | 35 | 25 | 9.40 | 12.50 | 9.00 | 35.0 | 0.269 | 0.0298 | n |
| 340_bill_of_lading | 1 | 1 | 50 | 48 | 63.30 | 71.00 | 7.00 | 50.0 | 1.266 | 0.1809 | Y |
| 341_shipping_manifest | 1 | 1 | 304 | 287 | 16.40 | 323.90 | 6.20 | 304.0 | 0.054 | 0.0087 | Y |
| 342_packing_list | 1 | 1 | 51 | 45 | 13.70 | 19.80 | 7.00 | 51.0 | 0.269 | 0.0384 | Y |
| 343_air_waybill | 1 | 1 | 38 | 35 | 35.20 | 60.50 | 6.50 | 38.0 | 0.926 | 0.1425 | n |
| 344_customs_declaration | 1 | 1 | 63 | 61 | 15.40 | 66.50 | 7.00 | 63.0 | 0.244 | 0.0349 | Y |
| 34_monospace_document | 1 | 1 | 42 | 40 | -25.80 | 47.50 | 8.60 | 42.0 | -0.614 | -0.0714 | n |
| 350_question_paper | 1 | 1 | 103 | 100 | -14.80 | 708.10 | 8.00 | 103.0 | -0.144 | -0.0180 | Y |
| 351_omr_answer_sheet | 1 | 1 | 66 | 47 | 2.60 | 90.30 | 5.50 | 66.0 | 0.039 | 0.0072 | Y |
| 352_certificate_ornate_border | 1 | 1 | 12 | 4 | 2.00 | 8.90 | 8.00 | 12.0 | 0.167 | 0.0208 | n |
| 353_admit_card | 1 | 1 | 44 | 41 | 12.20 | 44.80 | 7.00 | 44.0 | 0.277 | 0.0396 | Y |
| 35_four_typefaces_one_page | 1 | 1 | 52 | 46 | 7.80 | 11.20 | 9.00 | 52.0 | 0.150 | 0.0167 | Y |
| 360_restaurant_menu | 1 | 1 | 66 | 64 | 45.10 | 110.20 | 8.50 | 66.0 | 0.683 | 0.0804 | Y |
| 361_product_catalogue_grid | 1 | 1 | 33 | 32 | 4.90 | 6.20 | 7.00 | 33.0 | 0.148 | 0.0212 | n |
| 362_price_list_dense | 1 | 1 | 257 | 254 | 16.20 | 16.20 | 5.80 | 257.0 | 0.063 | 0.0109 | Y |
| 363_warranty_card | 1 | 1 | 30 | 26 | 15.80 | 25.50 | 7.00 | 30.0 | 0.527 | 0.0752 | n |
| 364_event_ticket | 1 | 1 | 20 | 20 | 80.90 | 240.40 | 7.75 | 20.0 | 4.045 | 0.5219 | n |
| 365_recipe_card | 1 | 1 | 45 | 6 | 0.40 | 4.00 | 8.50 | 45.0 | 0.009 | 0.0010 | n |
| 36_embedded_subset_font | 1 | 1 | 29 | 22 | 9.70 | 12.00 | 9.50 | 29.0 | 0.334 | 0.0352 | n |
| 370_offer_letter | 1 | 1 | 35 | 25 | 12.30 | 15.30 | 8.50 | 35.0 | 0.351 | 0.0413 | n |
| 371_experience_certificate | 1 | 1 | 16 | 6 | 2.40 | 7.20 | 8.50 | 16.0 | 0.150 | 0.0176 | n |
| 372_timesheet_grid | 1 | 1 | 68 | 67 | 43.60 | 137.20 | 8.00 | 68.0 | 0.641 | 0.0801 | Y |
| 373_leave_application_form | 1 | 1 | 32 | 29 | 18.50 | 29.50 | 7.00 | 32.0 | 0.578 | 0.0826 | n |
| 374_org_chart | 1 | 1 | 21 | 16 | 8.60 | 68.30 | 6.50 | 21.0 | 0.410 | 0.0630 | n |
| 375_attendance_register | 1 | 1 | 459 | 322 | 1.10 | 193.60 | 5.60 | 459.0 | 0.002 | 0.0004 | Y |
| 37_font_not_embedded_substitution | 1 | 1 | 19 | 0 | -2.00 | 2.30 | - | 19.0 | -0.105 | - | n |
| 380_runbook_terminal_output | 1 | 1 | 20 | 20 | 90.10 | 165.20 | 6.75 | 20.0 | 4.505 | 0.6674 | n |
| 381_incident_report_timeline | 1 | 1 | 65 | 63 | 20.00 | 95.00 | 7.50 | 65.0 | 0.308 | 0.0410 | Y |
| 382_architecture_diagram | 1 | 1 | 29 | 28 | -54.00 | 60.20 | 6.00 | 29.0 | -1.862 | -0.3103 | n |
| 383_api_docs_page | 1 | 1 | 57 | 57 | 122.00 | 250.40 | 7.50 | 57.0 | 2.140 | 0.2854 | Y |
| 38_faux_bold_italic_synthesised | 1 | 1 | 44 | 32 | 19.00 | 73.00 | 9.00 | 44.0 | 0.432 | 0.0480 | n |
| 390_wide_data_appendix | 1 | 1 | 403 | 401 | 7.40 | 109.90 | 5.40 | 403.0 | 0.018 | 0.0034 | Y |
| 391_survey_questionnaire_grid | 1 | 1 | 18 | 16 | 5.30 | 11.70 | 7.50 | 18.0 | 0.294 | 0.0393 | n |
| 392_statistical_console_output | 1 | 1 | 20 | 20 | 81.00 | 159.60 | 6.60 | 20.0 | 4.050 | 0.6136 | n |
| 393_spectrum_peak_table | 1 | 1 | 24 | 24 | 47.00 | 61.70 | 7.50 | 24.0 | 1.958 | 0.2611 | n |
| 394_map_with_legend | 1 | 1 | 15 | 15 | -50.00 | 55.30 | 6.00 | 15.0 | -3.333 | -0.5556 | n |
| 39_small_caps_letter_spacing | 1 | 1 | 74 | 54 | 6.30 | 10.40 | 7.00 | 74.0 | 0.085 | 0.0122 | Y |
| 400_comic_page_speech_bubbles | 1 | 1 | 1 | 1 | 6.60 | 6.60 | 7.00 | 1.0 | 6.600 | 0.9429 | n |
| 401_trifold_brochure | 1 | 1 | 18 | 18 | 71.60 | 108.50 | 7.75 | 18.0 | 3.978 | 0.5133 | n |
| 402_calendar_month_grid | 1 | 1 | 46 | 43 | 14.00 | 23.60 | 11.00 | 46.0 | 0.304 | 0.0277 | Y |
| 403_crossword_puzzle | 1 | 1 | 27 | 21 | -0.00 | 46.20 | 7.00 | 27.0 | -0.000 | -0.0000 | n |
| 404_sudoku_grid | 1 | 1 | 33 | 33 | 94.40 | 391.80 | 18.00 | 33.0 | 2.861 | 0.1589 | n |
| 405_sheet_music_lyrics | 1 | 1 | 37 | 34 | 15.10 | 34.80 | 7.00 | 37.0 | 0.408 | 0.0583 | n |
| 406_passport_mrz_page | 1 | 1 | 30 | 28 | 14.30 | 24.40 | 6.00 | 30.0 | 0.477 | 0.0794 | n |
| 407_id_card_front_back | 1 | 1 | 15 | 15 | 60.50 | 106.30 | 6.00 | 15.0 | 4.033 | 0.6722 | n |
| 40_devanagari_shaping_font | 1 | 1 | 35 | 24 | 8.80 | 51.00 | 11.00 | 35.0 | 0.251 | 0.0229 | n |
| 410_form_xobject_reused | 1 | 1 | 7 | 7 | 50.20 | 88.70 | 12.00 | 7.0 | 7.171 | 0.5976 | n |
| 411_nested_xobject_transforms | 1 | 1 | 2 | 2 | 20.60 | 26.60 | 13.00 | 2.0 | 10.300 | 0.7923 | n |
| 412_page_labels_roman | 5 | 5 | 15 | 15 | -36.20 | 48.80 | 11.00 | 3.0 | -12.067 | -1.0970 | n |
| 413_tagged_pdf_actualtext | 1 | 1 | 2 | 2 | 15.80 | 21.80 | 11.00 | 2.0 | 7.900 | 0.7182 | n |
| 414_transparency_softmask | 1 | 1 | 2 | 2 | 15.80 | 21.80 | 11.00 | 2.0 | 7.900 | 0.7182 | n |
| 415_inline_images | 1 | 1 | 2 | 2 | 15.80 | 21.80 | 11.00 | 2.0 | 7.900 | 0.7182 | n |
| 416_many_tiny_pages | 300 | 300 | 900 | 900 | -62.90 | 75.00 | 16.00 | 3.0 | -20.967 | -1.3104 | Y |
| 417_rotate180_and_mirrored | 2 | 2 | 8 | 8 | 2.30 | 51.50 | 11.00 | 4.0 | 0.575 | 0.0523 | n |
| 41_coloured_headings_white_bg | 1 | 1 | 36 | 28 | 7.80 | 12.80 | 10.00 | 36.0 | 0.217 | 0.0217 | n |
| 42_table_coloured_header_alternating_rows | 1 | 1 | 61 | 55 | 5.30 | 7.50 | 9.00 | 61.0 | 0.087 | 0.0097 | Y |
| 43_red_stamp_over_black_text | 1 | 1 | 23 | 0 | -1.20 | 3.00 | - | 23.0 | -0.052 | - | n |
| 44_coloured_underlined_hyperlinks | 1 | 1 | 25 | 10 | 1.30 | 7.90 | 9.50 | 25.0 | 0.052 | 0.0055 | n |
| 45_coloured_callout_box | 1 | 1 | 19 | 0 | -2.10 | 2.40 | - | 19.0 | -0.111 | - | n |
| 46_chart_coloured_labels_body_text | 1 | 1 | 43 | 40 | -11.10 | 14.40 | 7.25 | 43.0 | -0.258 | -0.0356 | n |
| 47_grey_body_black_headings | 1 | 1 | 22 | 0 | -2.00 | 2.50 | - | 22.0 | -0.091 | - | n |
| 48_form_coloured_border_coloured_values | 1 | 1 | 33 | 24 | 12.20 | 31.50 | 9.00 | 33.0 | 0.370 | 0.0411 | n |
| 49_coloured_background_block_paragraph | 1 | 1 | 20 | 0 | -2.10 | 2.40 | - | 20.0 | -0.105 | - | n |
| 50_invoice_coloured_total_row | 1 | 1 | 53 | 46 | 7.00 | 26.10 | 9.00 | 53.0 | 0.132 | 0.0147 | Y |
| 51_two_cm_margins | 1 | 1 | 19 | 0 | -2.00 | 2.40 | - | 19.0 | -0.105 | - | n |
| 52_one_cm_margin_wide_body | 1 | 1 | 38 | 26 | 5.90 | 8.20 | 8.50 | 38.0 | 0.155 | 0.0183 | n |
| 53_single_space_body_15_headings | 1 | 1 | 23 | 9 | -3.00 | 5.70 | 10.00 | 23.0 | -0.130 | -0.0130 | n |
| 54_two_column_body_full_width_header_footer | 1 | 1 | 29 | 0 | -2.20 | 2.50 | - | 29.0 | -0.076 | - | n |
| 55_sidebar_box_beside_body | 1 | 1 | 41 | 22 | -3.30 | 5.80 | 8.00 | 41.0 | -0.080 | -0.0101 | n |
| 56_table_indented_from_margin | 1 | 1 | 51 | 40 | 12.80 | 120.50 | 8.50 | 51.0 | 0.251 | 0.0295 | n |
| 57_centred_title_page_left_body_pages | 2 | 2 | 30 | 15 | -29.20 | 58.90 | 10.50 | 15.0 | -1.947 | -0.1854 | n |
| 58_header_rule_footer_rule | 2 | 2 | 21 | 13 | -33.20 | 37.40 | 10.00 | 10.5 | -3.162 | -0.3162 | n |
| 59_landscape_mixed_portrait | 2 | 2 | 55 | 38 | 6.10 | 10.00 | 8.50 | 27.5 | 0.222 | 0.0261 | n |
| 600_reviewed_invoice_with_annotations | 1 | 1 | 54 | 54 | 97.80 | 168.10 | 8.00 | 54.0 | 1.811 | 0.2264 | Y |
| 601_fillable_admission_form | 1 | 1 | 23 | 23 | 105.30 | 193.50 | 8.00 | 23.0 | 4.578 | 0.5723 | n |
| 602_bookmarked_annual_report | 3 | 3 | 25 | 23 | 1.50 | 57.80 | 9.00 | 8.3 | 0.180 | 0.0200 | n |
| 60_page_border | 1 | 1 | 17 | 0 | -2.00 | 4.30 | 9.00 | 17.0 | -0.118 | -0.0131 | Y |
| 61_two_col_abstract_spanning | 1 | 1 | 39 | 26 | -4.40 | 8.60 | 8.80 | 39.0 | -0.113 | -0.0128 | n |
| 62_two_col_newsletter_pull_quote | 1 | 1 | 36 | 0 | 1.60 | 4.20 | 8.50 | 36.0 | 0.044 | 0.0052 | Y |
| 63_three_column_brochure | 1 | 1 | 45 | 4 | 1.40 | 4.90 | 9.00 | 45.0 | 0.031 | 0.0035 | n |
| 64_newspaper_uneven_columns_ad_boxes | 1 | 1 | 77 | 75 | 4.60 | 7.10 | 8.40 | 77.0 | 0.060 | 0.0071 | Y |
| 65_two_col_full_width_figure_caption | 1 | 1 | 12 | 12 | 104.60 | 155.40 | 8.80 | 12.0 | 8.717 | 0.9905 | n |
| 66_two_col_footnotes_bottom | 1 | 1 | 7 | 7 | 258.00 | 301.80 | 8.80 | 7.0 | 36.857 | 4.1883 | n |
| 67_two_col_with_sidebar | 1 | 1 | 47 | 30 | -4.70 | 24.70 | 8.00 | 47.0 | -0.100 | -0.0125 | n |
| 68_journal_wide_table_spanning | 1 | 1 | 74 | 66 | 63.60 | 74.80 | 8.20 | 74.0 | 0.859 | 0.1048 | Y |
| 69_two_col_legal_numbered_clauses | 1 | 1 | 12 | 12 | 52.30 | 79.80 | 8.50 | 12.0 | 4.358 | 0.5127 | n |
| 70_magazine_drop_cap_photo_caption | 1 | 1 | 24 | 0 | 0.70 | 5.10 | 24.00 | 24.0 | 0.029 | 0.0012 | Y |
| 71_invoice_space_aligned_no_rules | 1 | 1 | 72 | 27 | 0.90 | 11.00 | 9.00 | 72.0 | 0.013 | 0.0014 | n |
| 72_bank_statement_no_rules_right_amounts | 1 | 1 | 80 | 73 | 18.20 | 47.30 | 8.60 | 80.0 | 0.227 | 0.0265 | Y |
| 73_marksheet_subject_marks_grade | 1 | 1 | 64 | 57 | 5.80 | 9.70 | 9.00 | 64.0 | 0.091 | 0.0101 | Y |
| 74_balance_sheet_indented_subitems | 1 | 1 | 54 | 45 | 14.70 | 26.10 | 8.70 | 54.0 | 0.272 | 0.0313 | Y |
| 75_merged_header_cell_three_columns | 1 | 1 | 51 | 46 | 12.40 | 18.10 | 8.50 | 51.0 | 0.243 | 0.0286 | Y |
| 76_devanagari_table | 1 | 1 | 34 | 34 | 110.20 | 212.60 | 11.00 | 34.0 | 3.241 | 0.2947 | n |
| 77_arabic_rtl_document | 1 | 1 | 21 | 17 | 38.30 | 43.80 | 10.00 | 21.0 | 1.824 | 0.1824 | n |
| 78_mixed_english_devanagari_line | 1 | 1 | 35 | 31 | 11.60 | 35.90 | 11.00 | 35.0 | 0.331 | 0.0301 | n |
| 79_inr_indian_digit_grouping_table | 1 | 1 | 48 | 42 | 6.20 | 8.50 | 8.40 | 48.0 | 0.129 | 0.0154 | Y |
| 80_gstin_pan_cin_ifsc_table | 1 | 1 | 60 | 57 | 31.30 | 260.60 | 8.20 | 60.0 | 0.522 | 0.0636 | Y |
| academic-paper-ieee-2col-abstract | 2 | 2 | 81 | 81 | -40.80 | 148.00 | 8.40 | 40.5 | -1.007 | -0.1199 | Y |
| Account_Opening_Form_Fillable_filled | 9 | 9 | 891 | 852 | -19.20 | 621.10 | 6.50 | 99.0 | -0.194 | -0.0298 | Y |
| admission-form-labels-left-boxes-right | 1 | 1 | 34 | 34 | -25.10 | 68.70 | 8.20 | 34.0 | -0.738 | -0.0900 | n |
| admit-card | 1 | 1 | 70 | 65 | 26.30 | 100.20 | 7.20 | 70.0 | 0.376 | 0.0522 | Y |
| annual-review-2col-uneven-columns | 1 | 1 | 44 | 41 | -6.60 | 13.10 | 9.30 | 44.0 | -0.150 | -0.0161 | Y |
| balance-sheet-and-profit-loss | 2 | 2 | 172 | 168 | -14.40 | 184.10 | 7.20 | 86.0 | -0.167 | -0.0233 | Y |
| balance-sheet-two-columns-of-figures | 1 | 1 | 94 | 90 | 7.30 | 15.70 | 7.80 | 94.0 | 0.078 | 0.0100 | Y |
| bank-statement-5-pages | 5 | 5 | 585 | 466 | -4.80 | 189.50 | 6.80 | 117.0 | -0.041 | -0.0060 | Y |
| bank-statement-horizontal-rules-only | 1 | 1 | 197 | 188 | 39.80 | 252.70 | 6.60 | 197.0 | 0.202 | 0.0306 | Y |
| boq-horizontal-rules-only | 1 | 1 | 152 | 145 | 24.20 | 235.20 | 7.00 | 152.0 | 0.159 | 0.0227 | Y |
| boq-tender-bill-of-quantities | 1 | 1 | 157 | 151 | 22.10 | 270.50 | 7.00 | 157.0 | 0.141 | 0.0201 | Y |
| brochure-3col-with-sidebar-box | 1 | 1 | 87 | 82 | -7.60 | 47.50 | 8.80 | 87.0 | -0.087 | -0.0099 | Y |
| bus-timetable-station-left-times-right | 1 | 1 | 177 | 174 | 10.10 | 536.80 | 8.60 | 177.0 | 0.057 | 0.0066 | Y |
| checkbox-acroform-08 | 1 | 1 | 32 | 32 | 98.70 | 193.70 | 10.50 | 32.0 | 3.084 | 0.2938 | n |
| checkbox-blank-05 | 1 | 1 | 34 | 34 | 115.00 | 204.90 | 10.50 | 34.0 | 3.382 | 0.3221 | n |
| checkbox-mixed-07 | 1 | 1 | 37 | 14 | 2.50 | 6.50 | 10.50 | 37.0 | 0.068 | 0.0064 | n |
| checkbox-ticked-06 | 1 | 1 | 43 | 21 | 3.10 | 19.00 | 10.50 | 43.0 | 0.072 | 0.0069 | n |
| delivery-challan | 1 | 1 | 83 | 76 | 22.90 | 114.90 | 7.20 | 83.0 | 0.276 | 0.0383 | Y |
| electricity-bill | 1 | 1 | 125 | 120 | 18.10 | 71.70 | 7.20 | 125.0 | 0.145 | 0.0201 | Y |
| eq-display-02 | 1 | 1 | 142 | 81 | 4.00 | 125.40 | 10.90 | 142.0 | 0.028 | 0.0026 | Y |
| eq-fraction-03 | 1 | 1 | 129 | 71 | 5.90 | 259.40 | 10.90 | 129.0 | 0.046 | 0.0042 | Y |
| eq-inline-01 | 1 | 1 | 56 | 44 | 34.80 | 222.80 | 10.90 | 56.0 | 0.621 | 0.0570 | Y |
| eq-integral-04 | 1 | 1 | 122 | 47 | 2.10 | 29.00 | 10.90 | 122.0 | 0.017 | 0.0016 | Y |
| eq-matrix-05 | 1 | 1 | 57 | 56 | 53.30 | 399.70 | 10.90 | 57.0 | 0.935 | 0.0858 | Y |
| eq-mixed-06 | 1 | 1 | 182 | 105 | 8.30 | 317.80 | 8.00 | 182.0 | 0.046 | 0.0057 | Y |
| eway-bill | 1 | 1 | 129 | 127 | 33.10 | 151.50 | 7.00 | 129.0 | 0.257 | 0.0367 | Y |
| form16-part-b | 2 | 2 | 114 | 106 | -6.80 | 139.90 | 7.20 | 57.0 | -0.119 | -0.0166 | Y |
| gst-invoice-3line-items | 1 | 1 | 106 | 101 | 31.30 | 106.00 | 6.60 | 106.0 | 0.295 | 0.0447 | Y |
| gst-invoice-horizontal-rules-only | 1 | 1 | 63 | 63 | 159.50 | 301.20 | 7.20 | 63.0 | 2.532 | 0.3516 | Y |
| gst-invoice-multipage-item-table | 4 | 4 | 373 | 367 | -13.30 | 110.40 | 6.80 | 93.2 | -0.143 | -0.0210 | Y |
| gst-invoice-with-qr-code | 1 | 1 | 98 | 93 | 29.30 | 121.10 | 6.60 | 98.0 | 0.299 | 0.0453 | Y |
| hand-note-mixed-03 | 1 | 1 | 0 | 0 | 0.00 | 0.00 | - | - | - | - | n |
| hand-note-plain-02 | 1 | 1 | 0 | 0 | 0.00 | 0.00 | - | - | - | - | n |
| hand-note-ruled-01 | 1 | 1 | 0 | 0 | 0.00 | 0.00 | - | - | - | - | n |
| hand-note-stamp-04 | 1 | 1 | 0 | 0 | 0.00 | 0.00 | - | - | - | - | n |
| insurance-policy-schedule | 1 | 1 | 107 | 105 | 24.90 | 143.80 | 7.00 | 107.0 | 0.233 | 0.0332 | Y |
| invoice-line-items-qty-rate-amount | 1 | 1 | 87 | 79 | 27.80 | 65.30 | 7.60 | 87.0 | 0.320 | 0.0420 | Y |
| itr-computation-with-slab-table | 1 | 1 | 114 | 114 | -32.70 | 132.80 | 7.20 | 114.0 | -0.287 | -0.0398 | Y |
| journal-2col-with-footnotes | 1 | 1 | 68 | 58 | -3.10 | 66.50 | 8.90 | 68.0 | -0.046 | -0.0051 | Y |
| landscape-page-inside-portrait-document | 3 | 3 | 124 | 90 | 9.70 | 76.60 | 7.40 | 41.3 | 0.235 | 0.0317 | Y |
| legal-indian-court-03 | 2 | 2 | 110 | 110 | -50.90 | 120.60 | 8.50 | 55.0 | -0.925 | -0.1089 | Y |
| legal-lineno-table-04 | 1 | 1 | 32 | 32 | 128.20 | 157.30 | 10.50 | 32.0 | 4.006 | 0.3815 | n |
| legal-pleading-us-01 | 2 | 2 | 112 | 25 | -2.40 | 7.70 | 10.00 | 56.0 | -0.043 | -0.0043 | n |
| legal-pleading-us-02 | 2 | 2 | 80 | 33 | -2.70 | 65.70 | 10.00 | 40.0 | -0.068 | -0.0068 | n |
| magazine-2col-pullquote-spanning | 1 | 1 | 5 | 5 | 47.60 | 57.50 | 11.00 | 5.0 | 9.520 | 0.8655 | n |
| marksheet-subject-left-marks-right | 1 | 1 | 109 | 91 | 20.20 | 131.10 | 7.40 | 109.0 | 0.185 | 0.0250 | Y |
| marksheet-university-consolidated | 1 | 1 | 164 | 156 | 11.00 | 158.70 | 7.20 | 164.0 | 0.067 | 0.0093 | Y |
| mobile-bill | 1 | 1 | 112 | 104 | 16.40 | 164.30 | 7.40 | 112.0 | 0.146 | 0.0198 | Y |
| mutual-fund-statement | 2 | 2 | 256 | 248 | 16.00 | 212.10 | 6.60 | 128.0 | 0.125 | 0.0189 | Y |
| newsletter-3col-header-footer | 1 | 1 | 125 | 119 | -70.10 | 75.90 | 8.60 | 125.0 | -0.561 | -0.0652 | Y |
| newspaper-2col-fullwidth-headline | 1 | 1 | 61 | 57 | -44.60 | 106.80 | 9.00 | 61.0 | -0.731 | -0.0812 | Y |
| one-page-rotated-180-degrees | 2 | 2 | 122 | 112 | 5.50 | 90.10 | 7.40 | 61.0 | 0.090 | 0.0122 | Y |
| payslip-label-left-amount-right | 1 | 1 | 87 | 82 | 6.50 | 84.10 | 7.80 | 87.0 | 0.075 | 0.0096 | Y |
| policy-2col-spanning-section-heading | 1 | 1 | 7 | 7 | 26.20 | 45.70 | 9.20 | 7.0 | 3.743 | 0.4068 | n |
| Prakashan_Print_Fidelity_Handbook | 10 | 10 | 611 | 573 | -19.00 | 398.10 | 7.30 | 61.1 | -0.311 | -0.0426 | Y |
| price-list-2col-dense-right-aligned | 1 | 1 | 253 | 201 | 3.70 | 79.20 | 7.80 | 253.0 | 0.015 | 0.0019 | Y |
| price-list-right-aligned-amounts | 1 | 1 | 154 | 136 | 22.50 | 133.20 | 8.30 | 154.0 | 0.146 | 0.0176 | Y |
| product-catalogue-code-left-price-right | 1 | 1 | 126 | 119 | -71.00 | 629.60 | 8.20 | 126.0 | -0.563 | -0.0687 | Y |
| property-tax-receipt | 1 | 1 | 104 | 99 | 17.40 | 120.60 | 7.20 | 104.0 | 0.167 | 0.0232 | Y |
| purchase-order | 1 | 1 | 106 | 101 | 32.00 | 164.20 | 7.00 | 106.0 | 0.302 | 0.0431 | Y |
| question-paper-marks-right-margin | 1 | 1 | 61 | 52 | 21.00 | 105.40 | 9.00 | 61.0 | 0.344 | 0.0383 | Y |
| report-2col-table-spanning-both-columns | 1 | 1 | 90 | 58 | 7.80 | 8.30 | 7.40 | 90.0 | 0.087 | 0.0117 | Y |
| salary-slip-corporate | 1 | 1 | 134 | 118 | 19.40 | 31.70 | 7.00 | 134.0 | 0.145 | 0.0207 | Y |
| salary-slip-factory-wages | 1 | 1 | 102 | 96 | 18.40 | 128.50 | 7.40 | 102.0 | 0.180 | 0.0244 | Y |
| scan-form-clean-05 | 1 | 1 | 0 | 0 | 0.00 | 0.00 | - | - | - | - | n |
| scan-form-shadow-06 | 1 | 1 | 0 | 0 | 0.00 | 0.00 | - | - | - | - | n |
| scan-receipt-07 | 1 | 1 | 0 | 0 | 0.00 | 0.00 | - | - | - | - | n |
| scan-tilted-08 | 1 | 1 | 0 | 0 | 0.00 | 0.00 | - | - | - | - | n |
| script-bengali-02 | 1 | 1 | 18 | 17 | 80.00 | 232.70 | 11.00 | 18.0 | 4.444 | 0.4040 | n |
| script-devanagari-heavy-08 | 1 | 1 | 23 | 23 | 189.20 | 199.90 | 11.00 | 23.0 | 8.226 | 0.7478 | n |
| script-gujarati-04 | 1 | 1 | 60 | 60 | 104.60 | 165.50 | 10.00 | 60.0 | 1.743 | 0.1743 | Y |
| script-kannada-05 | 1 | 1 | 32 | 32 | 55.90 | 215.50 | 9.50 | 32.0 | 1.747 | 0.1839 | n |
| script-malayalam-06 | 1 | 1 | 33 | 32 | 90.50 | 529.10 | 11.00 | 33.0 | 2.742 | 0.2493 | n |
| script-mixed-indian-07 | 1 | 1 | 20 | 20 | 114.40 | 232.10 | 11.00 | 20.0 | 5.720 | 0.5200 | n |
| script-tamil-01 | 1 | 1 | 28 | 27 | -37.30 | 220.90 | 11.00 | 28.0 | -1.332 | -0.1211 | n |
| script-telugu-03 | 1 | 1 | 20 | 19 | 25.50 | 201.90 | 11.00 | 20.0 | 1.275 | 0.1159 | n |
| table-across-page-break-repeated-header | 3 | 3 | 468 | 465 | -27.20 | 377.00 | 6.80 | 156.0 | -0.174 | -0.0256 | Y |
| table-inside-two-column-page | 1 | 1 | 64 | 49 | 6.30 | 15.80 | 7.20 | 64.0 | 0.098 | 0.0137 | Y |
| table-of-contents-dot-leaders | 1 | 1 | 76 | 36 | -3.20 | 6.70 | 9.40 | 76.0 | -0.042 | -0.0045 | n |
| table-with-merged-cells | 1 | 1 | 87 | 84 | 15.50 | 20.50 | 7.20 | 87.0 | 0.178 | 0.0247 | Y |
| table-with-no-header-row | 1 | 1 | 215 | 196 | 11.10 | 371.70 | 7.40 | 215.0 | 0.052 | 0.0070 | Y |
| table-with-rotated-header | 1 | 1 | 126 | 122 | 16.70 | 37.90 | 7.00 | 126.0 | 0.133 | 0.0189 | Y |
| text-held-twice-shadow-text | 1 | 1 | 45 | 39 | 45.60 | 46.60 | 7.40 | 45.0 | 1.013 | 0.1369 | n |
| two-tables-stacked-with-no-gap | 1 | 1 | 72 | 69 | 14.50 | 50.50 | 7.40 | 72.0 | 0.201 | 0.0272 | Y |
| very-long-single-column-table | 3 | 3 | 513 | 510 | -7.40 | 632.30 | 7.40 | 171.0 | -0.043 | -0.0058 | Y |


## Appendix B - the analysis script's own output, pasted verbatim

Every figure above is a restatement of this log; where the prose rounds, the log is the authority.

```
==============================================================================
LOAD
==============================================================================
records read                : 244
status values               : ['ok']
engine hashes               : ['76ea28c21e01ef34']
records with displacement   : 244
records with med_dy         : 244
pages == want               : 244 / 244

==============================================================================
SECTION 1  med_dy DISTRIBUTION (244 documents)
==============================================================================
n                 : 244
mean              : 20.389
sd                : 43.182
min               : -71.000
q1                : 0.025
median            : 9.550
q3                : 25.350
max               : 258.000
IQR               : 25.325
|med_dy| <= 1.5   : 24  (9.8%)
|med_dy| > 10     : 142  (58.2%)
|med_dy| > 20     : 90
med_dy < 0        : 51
med_dy > 0        : 183
med_dy == 0       : 10
median |med_dy|   : 14.450

histogram of med_dy (pt):
| bucket | docs | share |
|---|---|---|
| (-inf, -10] | 24 | 9.8% |
| (-10, -1.5] | 25 | 10.2% |
| (-1.5, 0] | 12 | 4.9% |
| (0, 1.5] | 12 | 4.9% |
| (1.5, 3] | 9 | 3.7% |
| (3, 5] | 7 | 2.9% |
| (5, 10] | 37 | 15.2% |
| (10, 20] | 46 | 18.9% |
| (20, +inf] | 72 | 29.5% |

worst_dy: median 51.250, q1 12.575, q3 147.675, max 721.300, min 0.000
n_out   : median 36.0, q1 17.0, q3 74.5, max 1429; docs with n_out==0: 27
runs_matched: median 45.5; docs with runs_matched==0: 9
pages: median 1.0; 1-page docs: 219; multi-page: 25
median run size (median of out_runs sizes): median 8.300, q1 7.200, q3 9.450; docs with no sizeable out_run: 23

==============================================================================
SECTION 2  PER-LINE EXCESS ESTIMATOR
==============================================================================
Estimator A (the one specified in the brief):
    lines_per_page = runs_matched / pages
    per_line_pt    = med_dy / lines_per_page
    per_line_em    = per_line_pt / median_run_size
Estimator B (same, but the median run is assumed to sit at half page depth):
    per_line_pt_B  = med_dy / (lines_per_page / 2)
Assumptions: (i) one text run == one laid line, so runs_matched/pages is the
line count of an average page; (ii) every line carries the same per-line
excess, so drift grows linearly down the page; (iii) median_run_size (the
median size of the record's own out_runs, truncated to the 40 worst) stands
for the document's body size; (iv) med_dy is the published median vertical
displacement of the document, in points.

documents with a defined per-line estimate: 235 of 244
  excluded: runs_matched==0 (9), no sized out_runs (23)
  pages>1 in the estimable set: 25

distribution of per-line excess (pt/line and em/line), both estimators:
| quantity | n | mean | q1 | median | q3 | min | max | n<0 |
|---|---|---|---|---|---|---|---|---|
| A per_line_pt | 235 | 0.853 | 0.017 | 0.174 | 0.522 | -20.967 | 36.857 | 51 |
| A per_line_em | 221 | 0.106 | 0.006 | 0.024 | 0.080 | -1.310 | 4.188 | 39 |
| B per_line_pt (x2) | 235 | 1.705 | 0.034 | 0.347 | 1.043 | -41.933 | 73.714 | 51 |
| B per_line_em (x2) | 221 | 0.211 | 0.011 | 0.049 | 0.160 | -2.621 | 8.377 | 39 |

per_line_em A: median 0.0244 em, IQR 0.0056..0.0798, p10 -0.0210, p90 0.4068
per_line_em B: median 0.0488 em, IQR 0.0112..0.1596, p10 -0.0419, p90 0.8137
share of docs with per_line_em A in (0, 0.10]: 58.8%
share of docs with per_line_em A > 0.50        : 10.0%
share of docs with per_line_em A > 1.00        : 0.5%
coefficient of variation of per_line_em A      : 3.537
coefficient of variation of per_line_em B      : 3.537

Model-shape check: med_dy vs lines_per_page (221 docs with both an estimate and a run size)
A per-line constant implies med_dy grows with page depth, so these
correlations should be strongly positive for the constant-charge story to hold.
  Pearson r(med_dy, lines)          = -0.1159
  Spearman rho(med_dy, lines)       = -0.0278
  Pearson r(med_dy, lines*size)     = -0.1233
  Pearson r(|med_dy|, lines)        = -0.1403
  Pearson r(|med_dy|, lines*size)   = -0.1523
  through-origin least-squares slope of med_dy on lines = 0.1483 pt per line
  through-origin LS slope of med_dy on lines*size       = 0.0226 em per line
  bootstrap 95% CI on that em slope                 = [0.0153, 0.0319]
  same, on |med_dy| (direction-free)                = 0.0326 em per line

==============================================================================
SECTION 3  IS IT ONE POPULATION OR SEVERAL?
==============================================================================

------------------------------------------------------------------------------
per_line_em (estimator A) grouped by 1 page vs many pages
------------------------------------------------------------------------------
| group | n | med per_line_em | q1 | q3 | med med_dy (pt) | med run size | med lines/page |
|---|---|---|---|---|---|---|---|
| 1 page | 196 | 0.0291 | 0.0096 | 0.1053 | 14.50 | 8.40 | 47.5 |
| many pages | 25 | -0.0166 | -0.1014 | 0.0156 | -7.40 | 7.40 | 56.0 |
  Mann-Whitney U(1 page vs many pages) = 4013.0, p = 0.0000
  difference of medians = +0.0456 em, permutation p = 0.0022
  spread (|x - group median|): med 0.0246 vs 0.0355, MWU p = 0.7473

------------------------------------------------------------------------------
per_line_em (estimator A) grouped by page-count bucket
------------------------------------------------------------------------------
| group | n | med per_line_em | q1 | q3 | med med_dy (pt) | med run size | med lines/page |
|---|---|---|---|---|---|---|---|
| 1 page | 196 | 0.0291 | 0.0096 | 0.1053 | 14.50 | 8.40 | 47.5 |
| 2-3 pages | 17 | -0.0058 | -0.0673 | 0.0195 | -2.70 | 8.40 | 41.3 |
| 4+ pages | 8 | -0.0362 | -0.8462 | -0.0098 | -19.10 | 6.80 | 96.1 |

------------------------------------------------------------------------------
per_line_em (estimator A) grouped by median run size
------------------------------------------------------------------------------
| group | n | med per_line_em | q1 | q3 | med med_dy (pt) | med run size | med lines/page |
|---|---|---|---|---|---|---|---|
| 7.5-9 pt | 72 | 0.0275 | 0.0059 | 0.0803 | 11.45 | 8.20 | 53.0 |
| 9-11 pt | 57 | 0.0185 | 0.0036 | 0.0539 | 7.40 | 9.50 | 39.0 |
| <7.5 pt | 71 | 0.0231 | 0.0070 | 0.0453 | 15.10 | 7.00 | 83.0 |
| >=11 pt | 21 | 0.2493 | 0.0253 | 0.7182 | 15.80 | 11.00 | 20.0 |

------------------------------------------------------------------------------
per_line_em (estimator A) grouped by table/shape proxy (62-66 table checks or 59_shape_anchor failed)
------------------------------------------------------------------------------
| group | n | med per_line_em | q1 | q3 | med med_dy (pt) | med run size | med lines/page |
|---|---|---|---|---|---|---|---|
| no table/shape fail | 138 | 0.0208 | 0.0018 | 0.0573 | 11.50 | 8.50 | 46.5 |
| table/shape fail | 83 | 0.0332 | 0.0123 | 0.1048 | 12.40 | 8.00 | 49.0 |
  Mann-Whitney U(no table/shape fail vs table/shape fail) = 4905.5, p = 0.0743
  difference of medians = -0.0124 em, permutation p = 0.0357
  spread (|x - group median|): med 0.0207 vs 0.0263, MWU p = 0.3348

------------------------------------------------------------------------------
per_line_em (estimator A) grouped by the 66_table_cell_width proxy alone
------------------------------------------------------------------------------
| group | n | med per_line_em | q1 | q3 | med med_dy (pt) | med run size | med lines/page |
|---|---|---|---|---|---|---|---|
| 66_table_cell_width fail | 8 | 0.0201 | -0.0215 | 0.1448 | 17.30 | 6.60 | 99.1 |
| not failing 66 | 213 | 0.0247 | 0.0061 | 0.0798 | 12.10 | 8.50 | 47.0 |
  Mann-Whitney U(66_table_cell_width fail vs not failing 66) = 766.0, p = 0.6281
  difference of medians = -0.0047 em, permutation p = 0.7542
  spread (|x - group median|): med 0.0376 vs 0.0237, MWU p = 0.9730

------------------------------------------------------------------------------
per_line_em (estimator A) grouped by 23_line_pitch pass/fail
------------------------------------------------------------------------------
| group | n | med per_line_em | q1 | q3 | med med_dy (pt) | med run size | med lines/page |
|---|---|---|---|---|---|---|---|
| 23_line_pitch fail | 61 | 0.0858 | 0.0148 | 0.3704 | 45.10 | 8.40 | 42.0 |
| 23_line_pitch pass | 160 | 0.0199 | 0.0053 | 0.0419 | 9.10 | 8.28 | 49.5 |
  Mann-Whitney U(23_line_pitch fail vs 23_line_pitch pass) = 6474.0, p = 0.0002
  difference of medians = +0.0658 em, permutation p = 0.0000
  spread (|x - group median|): med 0.1420 vs 0.0183, MWU p = 0.0000

------------------------------------------------------------------------------
per_line_em (estimator A) grouped by 18_displacement pass/fail
------------------------------------------------------------------------------
| group | n | med per_line_em | q1 | q3 | med med_dy (pt) | med run size | med lines/page |
|---|---|---|---|---|---|---|---|
| 18_displacement fail | 217 | 0.0250 | 0.0068 | 0.0803 | 12.30 | 8.20 | 49.0 |
| 18_displacement pass | 4 | 0.0025 | -0.0095 | 0.0049 | 0.75 | 9.75 | 22.0 |
  Mann-Whitney U(18_displacement fail vs 18_displacement pass) = 701.0, p = 0.0351
  difference of medians = +0.0225 em, permutation p = 0.3728
  spread (|x - group median|): med 0.0244 vs 0.0020, MWU p = 0.0088

==============================================================================
SECTION 4  WHAT PER-LINE CONSTANT DOES THE DATA SUPPORT?
==============================================================================
Prediction model (deliberately simple, one parameter, no intercept):
    predicted med_dy = k * lines_per_page * median_run_size
k is the per-line charge expressed in em, i.e. directly the same quantity as
GOOGLE_LINE_EM=1.18 and AUTO_LINE_EM=1.15 in DocxWriter.java.
k is fitted by minimising mean absolute error (LAD), and separately by
least squares, and by the median of the per-document ratio.

n used for the fit          : 221 documents
k by LAD (min MAE)          : 0.0180 em/line
k by least squares          : 0.0226 em/line
k by median of ratio        : 0.0244 em/line
k by median per_line_em     : 0.0244 em/line
k LAD bootstrap 95% CI      : [0.0100, 0.0220]  (400 resamples)

MAE / RMSE / median-abs-error of each candidate constant, same 244-model, same documents:
| candidate | k (em/line) | MAE (pt) | RMSE (pt) | median |err| (pt) | mean pred med_dy | median pred med_dy |
|---|---|---|---|---|---|---|
| fitted k (LAD) | 0.0180 | 28.634 | 48.036 | 12.720 | 9.15 | 7.37 |
| least-squares k | 0.0226 | 28.887 | 47.947 | 12.457 | 11.46 | 9.23 |
| median of per-document ratio | 0.0244 | 29.085 | 47.961 | 11.764 | 12.39 | 9.98 |
| GOOGLE_LINE_EM 1.18 as a per-line charge | 1.1800 | 578.599 | 745.525 | 469.576 | 599.53 | 482.86 |
| AUTO_LINE_EM 1.15 as a per-line charge | 1.1500 | 563.373 | 726.283 | 457.480 | 584.29 | 470.58 |
| excess reading: 1.18 - 1.15 = 0.03 | 0.0300 | 29.942 | 48.185 | 12.600 | 15.24 | 12.28 |
| Google floor from the code comment: 0.069 | 0.0690 | 41.714 | 56.482 | 28.081 | 35.06 | 28.23 |
| 0.0 (no charge) | 0.0000 | 31.122 | 50.091 | 15.800 | 0.00 | 0.00 |
| best constant predictor (median med_dy, no slope) | n/a | 27.381 | 45.893 | 11.100 | 12.20 | 12.20 |

MAE(1.18) / MAE(fitted)   = 20.21x
MAE(1.15) / MAE(fitted)   = 19.67x
MAE(0.03) / MAE(fitted)   = 1.05x
MAE(1.18) / MAE(0.03)     = 19.32x
MAE(0.069) / MAE(fitted)  = 1.46x
auto-construct reading pred = max(0, 1.18*size - 12pt) * lines : MAE 34.118 pt, RMSE 58.117 pt
excess reading with the same floor                        : MAE 29.942 pt
  (the auto reading is floored at zero, so for the 8.3 pt median body size it charges
   nothing at all: 188 of 221 documents are charged 0 pt)
mean predicted med_dy at k=1.18 : 599.5 pt   (actual mean 22.6 pt)
mean predicted med_dy at k=1.15 : 584.3 pt
mean predicted med_dy at k=0.03 : 15.2 pt
Note: Pearson r between prediction and truth is invariant to a positive
rescaling of the prediction, so it is identical for every k>0 and says
nothing about which constant is right; MAE is the discriminating statistic.
  Pearson r(pred, med_dy) = -0.1233
  Spearman rho(pred, med_dy) = -0.0212

at k=1.18 the model over-predicts med_dy in 220 of 221 documents (99.5%), median over-prediction 469.58 pt, median ratio pred/actual 25.69x
  charge at k=1.18 summed over the corpus : 132497 pt
  measured med_dy summed over the corpus : 4997 pt

overshoot factor of the 1.18 em constant, per document (predicted / |measured|):
  n = 220;  median 34.6x,  q1 10.1x,  q3 76.5x
  documents where 1.18 em over-charges by more than  2x : 203  (92.3%)
  documents where 1.18 em over-charges by more than  5x : 182  (82.7%)
  documents where 1.18 em over-charges by more than 10x : 165  (75.0%)
  documents where 1.18 em over-charges by more than 20x : 144  (65.5%)
  documents where 1.18 em over-charges by more than 50x :  87  (39.5%)
  documents where 1.18 em UNDER-charges (factor < 1)  :   2  (0.9%)

spread of the per-line em excess (estimator A) - how far from 'a single constant':
  central 50% : +0.0057 .. +0.0794 em  (width 0.0737)
  central 80% : -0.0210 .. +0.4068 em  (width 0.4278)
  central 90% : -0.0900 .. +0.6674 em  (width 0.7574)
  docs within +-0.05 em of the median (0.0244): 143 of 221 (64.7%)
  docs within +-0.5 em of 1.18                          : 9 of 221 (4.1%)
  docs within +-0.5 em of 1.15                          : 11 of 221 (5.0%)

------------------------------------------------------------------------------
robustness: fitted k on subsets
------------------------------------------------------------------------------
  all                                          n=221  k_LAD=0.0180  MAE=28.634  med_per_line_em=0.0244
  med_dy > 0 only                              n=181  k_LAD=0.0220  MAE=27.697  med_per_line_em=0.0349
  1-page documents                             n=196  k_LAD=0.0190  MAE=28.794  med_per_line_em=0.0291
  multi-page documents                         n= 25  k_LAD=-0.0060  MAE=22.141  med_per_line_em=-0.0166
  n_out > 0                                    n=217  k_LAD=0.0180  MAE=29.064  med_per_line_em=0.0250
  18_displacement failed                       n=217  k_LAD=0.0180  MAE=29.064  med_per_line_em=0.0250
  18_displacement passed                       n=  4  (too few)
  23_line_pitch failed                         n= 61  k_LAD=0.0410  MAE=59.887  med_per_line_em=0.0858
  23_line_pitch passed                         n=160  k_LAD=0.0140  MAE=15.923  med_per_line_em=0.0199
  median run size < 9 pt                       n=143  k_LAD=0.0180  MAE=28.480  med_per_line_em=0.0247
  median run size >= 9 pt                      n= 78  k_LAD=0.0170  MAE=28.914  med_per_line_em=0.0236

------------------------------------------------------------------------------
does splitting the corpus beat one constant? (in-sample MAE)
------------------------------------------------------------------------------
  split: 1 page vs many pages
    single k over all: MAE 28.634
    per-group k     : MAE 28.041   (improvement 2.1%)
      1 page                     n=196 k=0.0190
      many pages                 n= 25 k=-0.0060
  split: median run size
    single k over all: MAE 28.634
    per-group k     : MAE 28.400   (improvement 0.8%)
      7.5-9 pt                   n= 72 k=0.0160
      9-11 pt                    n= 57 k=0.0150
      <7.5 pt                    n= 71 k=0.0190
      >=11 pt                    n= 21 k=0.1160
  split: table/shape proxy
    single k over all: MAE 28.634
    per-group k     : MAE 28.567   (improvement 0.2%)
      no table/shape fail        n=138 k=0.0140
      table/shape fail           n= 83 k=0.0210
  split: page-count bucket
    single k over all: MAE 28.634
    per-group k     : MAE 28.027   (improvement 2.1%)
      1 page                     n=196 k=0.0190
      2-3 pages                  n= 17 k=-0.0060
      4+ pages                   n=  8 k=-0.0210

==============================================================================
SANITY CHECK: mutual-fund-statement
==============================================================================
  mutual-fund-statement: pages 2/2, runs_matched 256, n_out 248, med_dy 16.0 pt, worst_dy 212.1 pt, median run size 6.6, lines/page 128.0, per_line_pt 0.125, per_line_em 0.0189
  implied charge at 1.18 em over 128.0 lines x 6.6 pt = 997 pt
  task brief states the writer charged 161 pt against ~26 pt measured body drift = 6.2x
  implied per-line constant of that 161 pt charge = 161 / (128.0 lines x 6.6 pt) = 0.1906 em/line
  that is 10.1x the document's own measured per-line excess
  and 10.6x the corpus fitted k (0.0180)
  record's own med_dy for this document = 16.0 pt; measured/charged = 0.099
  (also present) 322_mutual_fund_factsheet: pages 1, med_dy 136.7, worst_dy 290.9, lines/page 75.0, per_line_em 0.2278
```

## Appendix C - the script that produced the two appendices above

```python
#!/usr/bin/env python3
"""Charge fit: does Google Docs add a single constant per-line vertical growth?

Reads benchmarks/gverify/*.json (244 records) from the kavopdf/app clone and
writes a markdown body (tables + numbers) to /scratch/work/report_body.md and a
verbatim stdout log to /scratch/work/analysis_output.txt.

Every number in the report comes from this script.
"""
import json, glob, math, os, random, statistics as st
import numpy as np

ROOT = "/scratch/work/CS"
FILES = sorted(glob.glob(os.path.join(ROOT, "benchmarks/gverify/*.json")))
OUT_MD = "/scratch/work/report_body.md"

LOG = []


def p(*a):
    s = " ".join(str(x) for x in a)
    print(s)
    LOG.append(s)


def q(v, n=4):
    if len(v) < 2:
        return [float("nan")] * (n - 1)
    return st.quantiles(sorted(v), n=n)


def fmt(x, d=3):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return "n/a"
    return f"{x:.{d}f}"


def table(header, rows, align=None):
    """Return a markdown table as a string and also log it."""
    out = []
    out.append("| " + " | ".join(header) + " |")
    out.append("|" + "|".join(["---"] * len(header)) + "|")
    for r in rows:
        out.append("| " + " | ".join(str(c) for c in r) + " |")
    txt = "\n".join(out)
    return txt


# ---------------------------------------------------------------- load
recs = []
for f in FILES:
    d = json.load(open(f))
    d["_file"] = os.path.basename(f)
    recs.append(d)

p("=" * 78)
p("LOAD")
p("=" * 78)
p(f"records read                : {len(recs)}")
p(f"status values               : {sorted({r.get('status') for r in recs})}")
p(f"engine hashes               : {sorted({r.get('engine') for r in recs})}")
p(f"records with displacement   : {sum(1 for r in recs if r.get('displacement'))}")
p(f"records with med_dy         : {sum(1 for r in recs if r.get('displacement', {}).get('med_dy') is not None)}")
p(f"pages == want               : {sum(1 for r in recs if r['pages'] == r['want'])} / {len(recs)}")

rows = []
for r in recs:
    d = r["displacement"]
    oruns = d.get("out_runs") or []
    sizes = [o["size"] for o in oruns if isinstance(o.get("size"), (int, float)) and o["size"] > 0]
    med_size = st.median(sizes) if sizes else None
    rm = d.get("runs_matched") or 0
    pgs = r["pages"] if r["pages"] else None
    lines = (rm / pgs) if (pgs and rm) else None          # runs per rendered page
    rows.append(dict(
        name=r["name"], file=r["_file"], pages=r["pages"], want=r["want"],
        runs_matched=rm, n_out=d.get("n_out"), med_dy=d.get("med_dy"),
        worst_dy=d.get("worst_dy"), med_size=med_size,
        n_listed=len(oruns), truncated=(d.get("n_out") != len(oruns)),
        lines=lines,
        per_line_pt=(d["med_dy"] / lines) if (lines and d.get("med_dy") is not None) else None,
        per_line_em=((d["med_dy"] / lines) / med_size) if (lines and med_size and d.get("med_dy") is not None) else None,
        failed=r.get("failed") or [],
        n_failed=len(r.get("failed") or []),
    ))

# ---------------------------------------------------------------- 1. med_dy
p("")
p("=" * 78)
p("SECTION 1  med_dy DISTRIBUTION (244 documents)")
p("=" * 78)
med = [r["med_dy"] for r in rows]
n = len(med)
mean = st.mean(med); sd = st.stdev(med)
qq = q(med)
within15 = sum(1 for x in med if abs(x) <= 1.5)
beyond10 = sum(1 for x in med if abs(x) > 10)
neg = sum(1 for x in med if x < 0); pos = sum(1 for x in med if x > 0); zero = sum(1 for x in med if x == 0)
p(f"n                 : {n}")
p(f"mean              : {mean:.3f}")
p(f"sd                : {sd:.3f}")
p(f"min               : {min(med):.3f}")
p(f"q1                : {qq[0]:.3f}")
p(f"median            : {qq[1]:.3f}")
p(f"q3                : {qq[2]:.3f}")
p(f"max               : {max(med):.3f}")
p(f"IQR               : {qq[2]-qq[0]:.3f}")
p(f"|med_dy| <= 1.5   : {within15}  ({100*within15/n:.1f}%)")
p(f"|med_dy| > 10     : {beyond10}  ({100*beyond10/n:.1f}%)")
p(f"|med_dy| > 20     : {sum(1 for x in med if abs(x)>20)}")
p(f"med_dy < 0        : {neg}")
p(f"med_dy > 0        : {pos}")
p(f"med_dy == 0       : {zero}")
p(f"median |med_dy|   : {st.median([abs(x) for x in med]):.3f}")

buckets = [(-1e9, -10), (-10, -1.5), (-1.5, 0), (0, 1.5), (1.5, 3), (3, 5), (5, 10), (10, 20), (20, 1e9)]
brows = []
for lo, hi in buckets:
    c = sum(1 for x in med if lo < x <= hi)
    lbl = f"({'-inf' if lo < -1e8 else f'{lo:g}'}, {f'+inf' if hi > 1e8 else f'{hi:g}'}]"
    brows.append([lbl, c, f"{100*c/n:.1f}%"])
p("")
p("histogram of med_dy (pt):")
p(table(["bucket", "docs", "share"], brows))

worst = [r["worst_dy"] for r in rows]
p("")
p(f"worst_dy: median {st.median(worst):.3f}, q1 {q(worst)[0]:.3f}, q3 {q(worst)[2]:.3f}, max {max(worst):.3f}, min {min(worst):.3f}")
nout = [r["n_out"] for r in rows]
p(f"n_out   : median {st.median(nout):.1f}, q1 {q(nout)[0]:.1f}, q3 {q(nout)[2]:.1f}, max {max(nout)}; docs with n_out==0: {sum(1 for x in nout if x==0)}")
p(f"runs_matched: median {st.median([r['runs_matched'] for r in rows]):.1f}; docs with runs_matched==0: {sum(1 for r in rows if r['runs_matched']==0)}")
p(f"pages: median {st.median([r['pages'] for r in rows]):.1f}; 1-page docs: {sum(1 for r in rows if r['pages']==1)}; multi-page: {sum(1 for r in rows if r['pages']>1)}")
p(f"median run size (median of out_runs sizes): median {st.median([r['med_size'] for r in rows if r['med_size']]):.3f}, q1 {q([r['med_size'] for r in rows if r['med_size']])[0]:.3f}, q3 {q([r['med_size'] for r in rows if r['med_size']])[2]:.3f}; docs with no sizeable out_run: {sum(1 for r in rows if r['med_size'] is None)}")

# ---------------------------------------------------------------- 2. estimator
p("")
p("=" * 78)
p("SECTION 2  PER-LINE EXCESS ESTIMATOR")
p("=" * 78)
p("Estimator A (the one specified in the brief):")
p("    lines_per_page = runs_matched / pages")
p("    per_line_pt    = med_dy / lines_per_page")
p("    per_line_em    = per_line_pt / median_run_size")
p("Estimator B (same, but the median run is assumed to sit at half page depth):")
p("    per_line_pt_B  = med_dy / (lines_per_page / 2)")
p("Assumptions: (i) one text run == one laid line, so runs_matched/pages is the")
p("line count of an average page; (ii) every line carries the same per-line");
p("excess, so drift grows linearly down the page; (iii) median_run_size (the")
p("median size of the record's own out_runs, truncated to the 40 worst) stands")
p("for the document's body size; (iv) med_dy is the published median vertical")
p("displacement of the document, in points.")

A = [r["per_line_pt"] for r in rows if r["per_line_pt"] is not None]
Aem = [r["per_line_em"] for r in rows if r["per_line_em"] is not None]
B = [r["per_line_pt"] * 2 for r in rows if r["per_line_pt"] is not None]
Bem = [r["per_line_em"] * 2 for r in rows if r["per_line_em"] is not None]
p("")
p(f"documents with a defined per-line estimate: {len(A)} of {len(rows)}")
p(f"  excluded: runs_matched==0 ({sum(1 for r in rows if r['runs_matched']==0)}), "
  f"no sized out_runs ({sum(1 for r in rows if r['med_size'] is None)})")
p(f"  pages>1 in the estimable set: {sum(1 for r in rows if r['per_line_pt'] is not None and r['pages']>1)}")

def dist_line(lbl, v):
    qq = q(v)
    return [lbl, len(v), fmt(st.mean(v)), fmt(qq[0]), fmt(qq[1]), fmt(qq[2]),
            fmt(min(v)), fmt(max(v)), sum(1 for x in v if x < 0)]

p("")
p("distribution of per-line excess (pt/line and em/line), both estimators:")
p(table(["quantity", "n", "mean", "q1", "median", "q3", "min", "max", "n<0"],
        [dist_line("A per_line_pt", A), dist_line("A per_line_em", Aem),
         dist_line("B per_line_pt (x2)", B), dist_line("B per_line_em (x2)", Bem)]))

p("")
p(f"per_line_em A: median {st.median(Aem):.4f} em, IQR {q(Aem)[0]:.4f}..{q(Aem)[2]:.4f}, p10 {np.percentile(Aem,10):.4f}, p90 {np.percentile(Aem,90):.4f}")
p(f"per_line_em B: median {st.median(Bem):.4f} em, IQR {q(Bem)[0]:.4f}..{q(Bem)[2]:.4f}, p10 {np.percentile(Bem,10):.4f}, p90 {np.percentile(Bem,90):.4f}")
p(f"share of docs with per_line_em A in (0, 0.10]: {100*sum(1 for x in Aem if 0 < x <= 0.10)/len(Aem):.1f}%")
p(f"share of docs with per_line_em A > 0.50        : {100*sum(1 for x in Aem if x > 0.50)/len(Aem):.1f}%")
p(f"share of docs with per_line_em A > 1.00        : {100*sum(1 for x in Aem if x > 1.00)/len(Aem):.1f}%")
p(f"coefficient of variation of per_line_em A      : {st.stdev(Aem)/st.mean(Aem):.3f}")
p(f"coefficient of variation of per_line_em B      : {st.stdev(Bem)/st.mean(Bem):.3f}")

# does drift scale with line count?  (a constant per-line charge implies med_dy ~ lines)
sub = [r for r in rows if r["per_line_pt"] is not None and r["med_size"] is not None]
X = np.array([r["lines"] for r in sub], float)
Y = np.array([r["med_dy"] for r in sub], float)
S = np.array([r["med_size"] for r in sub], float)
p("")
p(f"Model-shape check: med_dy vs lines_per_page ({len(sub)} docs with both an estimate and a run size)")
p("A per-line constant implies med_dy grows with page depth, so these")
p("correlations should be strongly positive for the constant-charge story to hold.")
p(f"  Pearson r(med_dy, lines)          = {np.corrcoef(X,Y)[0,1]:.4f}")
p(f"  Spearman rho(med_dy, lines)       = {np.corrcoef(np.argsort(np.argsort(X)), np.argsort(np.argsort(Y)))[0,1]:.4f}")
p(f"  Pearson r(med_dy, lines*size)     = {np.corrcoef(X*S,Y)[0,1]:.4f}")
p(f"  Pearson r(|med_dy|, lines)        = {np.corrcoef(X,np.abs(Y))[0,1]:.4f}")
p(f"  Pearson r(|med_dy|, lines*size)   = {np.corrcoef(X*S,np.abs(Y))[0,1]:.4f}")
slope = float(np.sum(X*Y)/np.sum(X*X))
p(f"  through-origin least-squares slope of med_dy on lines = {slope:.4f} pt per line")
p(f"  through-origin LS slope of med_dy on lines*size       = {float(np.sum(X*S*Y)/np.sum((X*S)**2)):.4f} em per line")
# bootstrap CI on the em slope
rng0 = np.random.default_rng(3)
bs = []
for _ in range(2000):
    i = rng0.integers(0, len(Y), len(Y))
    w = X[i]*S[i]
    bs.append(float(np.sum(w*Y[i])/np.sum(w*w)))
p(f"  bootstrap 95% CI on that em slope                 = [{np.percentile(bs,2.5):.4f}, {np.percentile(bs,97.5):.4f}]")
p(f"  same, on |med_dy| (direction-free)                = {float(np.sum(X*S*np.abs(Y))/np.sum((X*S)**2)):.4f} em per line")

# ---------------------------------------------------------------- 3. groups
p("")
p("=" * 78)
p("SECTION 3  IS IT ONE POPULATION OR SEVERAL?")
p("=" * 78)

TBL = {"62_table_columns", "63_table_rows", "64_table_span_across", "65_table_span_down", "66_table_cell_width"}

def group_of(r, key):
    if key == "pages1":
        return "1 page" if r["pages"] == 1 else "many pages"
    if key == "pagesbucket":
        if r["pages"] == 1: return "1 page"
        if r["pages"] <= 3: return "2-3 pages"
        return "4+ pages"
    if key == "sizebucket":
        s = r["med_size"]
        if s is None: return "unknown"
        if s < 7.5: return "<7.5 pt"
        if s < 9.0: return "7.5-9 pt"
        if s < 11.0: return "9-11 pt"
        return ">=11 pt"
    if key == "table":
        f = set(r["failed"])
        return "table/shape fail" if (f & TBL or "59_shape_anchor" in f) else "no table/shape fail"
    if key == "table66":
        return "66_table_cell_width fail" if "66_table_cell_width" in r["failed"] else "not failing 66"
    if key == "linepitch":
        return "23_line_pitch fail" if "23_line_pitch" in r["failed"] else "23_line_pitch pass"
    if key == "disp":
        return "18_displacement fail" if "18_displacement" in r["failed"] else "18_displacement pass"
    raise KeyError(key)


def mwu(x, y, iters=20000, seed=7):
    """Two-sided Mann-Whitney U, normal approximation with tie correction."""
    x = list(x); y = list(y)
    if not x or not y:
        return float("nan"), float("nan")
    allv = x + y
    order = sorted(range(len(allv)), key=lambda i: allv[i])
    ranks = [0.0]*len(allv)
    i = 0
    while i < len(order):
        j = i
        while j+1 < len(order) and allv[order[j+1]] == allv[order[i]]:
            j += 1
        avg = (i + j)/2.0 + 1.0
        for k in range(i, j+1):
            ranks[order[k]] = avg
        i = j+1
    r1 = sum(ranks[:len(x)])
    n1, n2 = len(x), len(y)
    u = r1 - n1*(n1+1)/2.0
    mu = n1*n2/2.0
    # tie correction
    import collections
    cnt = collections.Counter(allv)
    tie = sum(t**3 - t for t in cnt.values() if t > 1)
    N = n1+n2
    var = n1*n2/12.0 * ((N+1) - tie/(N*(N-1)) if N > 1 else (N+1))
    if var <= 0:
        return u, float("nan")
    z = (u - mu)/math.sqrt(var)
    pv = 2*(1 - 0.5*(1+math.erf(abs(z)/math.sqrt(2))))
    return u, pv


def perm_diff(x, y, iters=20000, seed=11):
    """Permutation test on the difference of medians (two-sided)."""
    rng = random.Random(seed)
    obs = st.median(x) - st.median(y)
    pool = list(x) + list(y)
    n1 = len(x)
    cnt = 0
    for _ in range(iters):
        rng.shuffle(pool)
        d = st.median(pool[:n1]) - st.median(pool[n1:])
        if abs(d) >= abs(obs) - 1e-12:
            cnt += 1
    return obs, (cnt+1)/(iters+1)


for key, title in [("pages1", "by 1 page vs many pages"),
                   ("pagesbucket", "by page-count bucket"),
                   ("sizebucket", "by median run size"),
                   ("table", "by table/shape proxy (62-66 table checks or 59_shape_anchor failed)"),
                   ("table66", "by the 66_table_cell_width proxy alone"),
                   ("linepitch", "by 23_line_pitch pass/fail"),
                   ("disp", "by 18_displacement pass/fail")]:
    p("")
    p("-" * 78)
    p("per_line_em (estimator A) grouped " + title)
    p("-" * 78)
    groups = {}
    for r in rows:
        if r["per_line_em"] is None:
            continue
        groups.setdefault(group_of(r, key), []).append(r)
    trows = []
    for g in sorted(groups):
        v = [r["per_line_em"] for r in groups[g]]
        d = [r["med_dy"] for r in groups[g]]
        sz = [r["med_size"] for r in groups[g] if r["med_size"]]
        trows.append([g, len(v), fmt(st.median(v), 4), fmt(q(v)[0], 4), fmt(q(v)[2], 4),
                      fmt(st.median(d), 2), fmt(st.median(sz), 2) if sz else "n/a",
                      fmt(st.median([r["lines"] for r in groups[g]]), 1)])
    p(table(["group", "n", "med per_line_em", "q1", "q3", "med med_dy (pt)", "med run size", "med lines/page"], trows))
    if len(groups) == 2:
        a, b = sorted(groups)
        xa = [r["per_line_em"] for r in groups[a]]
        xb = [r["per_line_em"] for r in groups[b]]
        u, pv = mwu(xa, xb)
        od, pp = perm_diff(xa, xb)
        p(f"  Mann-Whitney U({a} vs {b}) = {u:.1f}, p = {pv:.4f}")
        p(f"  difference of medians = {od:+.4f} em, permutation p = {pp:.4f}")
        # dispersion test: Levene-style on absolute deviations from group medians
        ma, mb = st.median(xa), st.median(xb)
        da = [abs(x-ma) for x in xa]; db = [abs(x-mb) for x in xb]
        u2, pv2 = mwu(da, db)
        p(f"  spread (|x - group median|): med {st.median(da):.4f} vs {st.median(db):.4f}, MWU p = {pv2:.4f}")

# ---------------------------------------------------------------- 4. fit
p("")
p("=" * 78)
p("SECTION 4  WHAT PER-LINE CONSTANT DOES THE DATA SUPPORT?")
p("=" * 78)
p("Prediction model (deliberately simple, one parameter, no intercept):")
p("    predicted med_dy = k * lines_per_page * median_run_size")
p("k is the per-line charge expressed in em, i.e. directly the same quantity as")
p("GOOGLE_LINE_EM=1.18 and AUTO_LINE_EM=1.15 in DocxWriter.java.")
p("k is fitted by minimising mean absolute error (LAD), and separately by")
p("least squares, and by the median of the per-document ratio.")

d = [r for r in rows if r["per_line_em"] is not None]
Y = np.array([r["med_dy"] for r in d], float)
W = np.array([r["lines"] * r["med_size"] for r in d], float)   # pt per 1.0 em/line

def mae(k):  return float(np.mean(np.abs(Y - k*W)))
def rmse(k): return float(np.sqrt(np.mean((Y - k*W)**2)))
def medae(k):return float(np.median(np.abs(Y - k*W)))

grid = np.arange(-1.5, 3.0, 0.0005)
maes = np.array([mae(k) for k in grid])
k_lad = float(grid[int(np.argmin(maes))])
k_ls = float(np.sum(W*Y)/np.sum(W*W))
ratio = [r["med_dy"]/ (r["lines"]*r["med_size"]) for r in d if r["lines"]*r["med_size"] > 0]
k_medratio = st.median(ratio)

# bootstrap CI for k_lad
rng = np.random.default_rng(5)
boots = []
for _ in range(400):
    idx = rng.integers(0, len(Y), len(Y))
    Yb, Wb = Y[idx], W[idx]
    g = np.arange(-0.5, 1.5, 0.002)
    mb = [np.mean(np.abs(Yb - k*Wb)) for k in g]
    boots.append(float(g[int(np.argmin(mb))]))
p("")
p(f"n used for the fit          : {len(d)} documents")
p(f"k by LAD (min MAE)          : {k_lad:.4f} em/line")
p(f"k by least squares          : {k_ls:.4f} em/line")
p(f"k by median of ratio        : {k_medratio:.4f} em/line")
p(f"k by median per_line_em     : {st.median([r['per_line_em'] for r in d]):.4f} em/line")
p(f"k LAD bootstrap 95% CI      : [{np.percentile(boots,2.5):.4f}, {np.percentile(boots,97.5):.4f}]  (400 resamples)")

p("")
p("MAE / RMSE / median-abs-error of each candidate constant, same 244-model, same documents:")
cands = [("fitted k (LAD)", k_lad), ("least-squares k", k_ls),
         ("median of per-document ratio", k_medratio),
         ("GOOGLE_LINE_EM 1.18 as a per-line charge", 1.18),
         ("AUTO_LINE_EM 1.15 as a per-line charge", 1.15),
         ("excess reading: 1.18 - 1.15 = 0.03", 0.03),
         ("Google floor from the code comment: 0.069", 0.069),
         ("0.0 (no charge)", 0.0),
         ("best constant predictor (median med_dy, no slope)", None)]
frows = []
for lbl, k in cands:
    if k is None:
        pred = np.full_like(Y, float(np.median(Y)))
    else:
        pred = k*W
    frows.append([lbl, "n/a" if k is None else fmt(k, 4), fmt(mae(k) if k is not None else float(np.mean(np.abs(Y-np.median(Y))))),
                  fmt(rmse(k) if k is not None else float(np.sqrt(np.mean((Y-np.median(Y))**2)))),
                  fmt(medae(k) if k is not None else float(np.median(np.abs(Y-np.median(Y))))),
                  fmt(float(np.mean(pred)), 2), fmt(float(np.median(pred)), 2)])
p(table(["candidate", "k (em/line)", "MAE (pt)", "RMSE (pt)", "median |err| (pt)", "mean pred med_dy", "median pred med_dy"], frows))
p("")
p(f"MAE(1.18) / MAE(fitted)   = {mae(1.18)/mae(k_lad):.2f}x")
p(f"MAE(1.15) / MAE(fitted)   = {mae(1.15)/mae(k_lad):.2f}x")
p(f"MAE(0.03) / MAE(fitted)   = {mae(0.03)/mae(k_lad):.2f}x")
p(f"MAE(1.18) / MAE(0.03)     = {mae(1.18)/mae(0.03):.2f}x")
p(f"MAE(0.069) / MAE(fitted)  = {mae(0.069)/mae(k_lad):.2f}x")
# the auto-construct reading: the writer charges box - declared line, floored at 0,
# i.e. per line max(0, 1.18*size - 12pt) for a w:line=240 auto paragraph.
pred_auto = np.array([max(0.0, 1.18*r["med_size"] - 12.0)*r["lines"] for r in d], float)
p(f"auto-construct reading pred = max(0, 1.18*size - 12pt) * lines : MAE {float(np.mean(np.abs(Y-pred_auto))):.3f} pt, "
  f"RMSE {float(np.sqrt(np.mean((Y-pred_auto)**2))):.3f} pt")
pred_auto2 = np.array([max(0.0, 0.03*r["med_size"])*r["lines"] for r in d], float)
p(f"excess reading with the same floor                        : MAE {float(np.mean(np.abs(Y-pred_auto2))):.3f} pt")
p("  (the auto reading is floored at zero, so for the 8.3 pt median body size it charges")
p(f"   nothing at all: {int(np.sum(pred_auto == 0))} of {len(pred_auto)} documents are charged 0 pt)")
p(f"mean predicted med_dy at k=1.18 : {float(np.mean(1.18*W)):.1f} pt   (actual mean {float(np.mean(Y)):.1f} pt)")
p(f"mean predicted med_dy at k=1.15 : {float(np.mean(1.15*W)):.1f} pt")
p(f"mean predicted med_dy at k=0.03 : {float(np.mean(0.03*W)):.1f} pt")
p("Note: Pearson r between prediction and truth is invariant to a positive")
p("rescaling of the prediction, so it is identical for every k>0 and says")
p("nothing about which constant is right; MAE is the discriminating statistic.")
p(f"  Pearson r(pred, med_dy) = {float(np.corrcoef(W,Y)[0,1]):.4f}")
p(f"  Spearman rho(pred, med_dy) = {float(np.corrcoef(np.argsort(np.argsort(W)), np.argsort(np.argsort(Y)))[0,1]):.4f}")

# sign-of-error analysis at 1.18
err118 = 1.18*W - Y
p("")
nz = np.abs(Y) > 1e-9
p(f"at k=1.18 the model over-predicts med_dy in {int(np.sum(err118>0))} of {len(Y)} documents "
  f"({100*np.mean(err118>0):.1f}%), median over-prediction {float(np.median(err118)):.2f} pt, "
  f"median ratio pred/actual {float(np.median((1.18*W[nz])/Y[nz])):.2f}x")
p(f"  charge at k=1.18 summed over the corpus : {float(np.sum(1.18*W)):.0f} pt")
p(f"  measured med_dy summed over the corpus : {float(np.sum(Y)):.0f} pt")
ov = (1.18*W)[np.abs(Y) > 1e-9] / np.abs(Y[np.abs(Y) > 1e-9])
p("")
p("overshoot factor of the 1.18 em constant, per document (predicted / |measured|):")
p(f"  n = {len(ov)};  median {float(np.median(ov)):.1f}x,  q1 {float(np.percentile(ov,25)):.1f}x,  q3 {float(np.percentile(ov,75)):.1f}x")
for thr in (2, 5, 10, 20, 50):
    p(f"  documents where 1.18 em over-charges by more than {thr:>2}x : {int(np.sum(ov > thr)):>3}  ({100*np.mean(ov > thr):.1f}%)")
p(f"  documents where 1.18 em UNDER-charges (factor < 1)  : {int(np.sum(ov < 1)):>3}  ({100*np.mean(ov < 1):.1f}%)")

# central coverage of the per-line em distribution
p("")
p("spread of the per-line em excess (estimator A) - how far from 'a single constant':")
AE = np.array([r["per_line_em"] for r in d], float)
p(f"  central 50% : {np.percentile(AE,25):+.4f} .. {np.percentile(AE,75):+.4f} em  (width {np.percentile(AE,75)-np.percentile(AE,25):.4f})")
p(f"  central 80% : {np.percentile(AE,10):+.4f} .. {np.percentile(AE,90):+.4f} em  (width {np.percentile(AE,90)-np.percentile(AE,10):.4f})")
p(f"  central 90% : {np.percentile(AE,5):+.4f} .. {np.percentile(AE,95):+.4f} em  (width {np.percentile(AE,95)-np.percentile(AE,5):.4f})")
p(f"  docs within +-0.05 em of the median ({float(np.median(AE)):.4f}): {int(np.sum(np.abs(AE-np.median(AE)) <= 0.05))} of {len(AE)} ({100*np.mean(np.abs(AE-np.median(AE)) <= 0.05):.1f}%)")
p(f"  docs within +-0.5 em of 1.18                          : {int(np.sum(np.abs(AE-1.18) <= 0.5))} of {len(AE)} ({100*np.mean(np.abs(AE-1.18) <= 0.5):.1f}%)")
p(f"  docs within +-0.5 em of 1.15                          : {int(np.sum(np.abs(AE-1.15) <= 0.5))} of {len(AE)} ({100*np.mean(np.abs(AE-1.15) <= 0.5):.1f}%)")

# robustness subsets
p("")
p("-" * 78)
p("robustness: fitted k on subsets")
p("-" * 78)
def fit_subset(sub, label):
    if len(sub) < 5:
        p(f"  {label:<44} n={len(sub):>3}  (too few)")
        return
    Ys = np.array([r["med_dy"] for r in sub], float)
    Ws = np.array([r["lines"]*r["med_size"] for r in sub], float)
    g = np.arange(-1.0, 2.0, 0.001)
    mb = [np.mean(np.abs(Ys - k*Ws)) for k in g]
    kk = float(g[int(np.argmin(mb))])
    p(f"  {label:<44} n={len(sub):>3}  k_LAD={kk:.4f}  MAE={min(mb):.3f}  med_per_line_em={st.median([r['per_line_em'] for r in sub]):.4f}")

fit_subset(d, "all")
fit_subset([r for r in d if r["med_dy"] > 0], "med_dy > 0 only")
fit_subset([r for r in d if r["pages"] == 1], "1-page documents")
fit_subset([r for r in d if r["pages"] > 1], "multi-page documents")
fit_subset([r for r in d if r["n_out"] > 0], "n_out > 0")
fit_subset([r for r in d if "18_displacement" in r["failed"]], "18_displacement failed")
fit_subset([r for r in d if "18_displacement" not in r["failed"]], "18_displacement passed")
fit_subset([r for r in d if "23_line_pitch" in r["failed"]], "23_line_pitch failed")
fit_subset([r for r in d if "23_line_pitch" not in r["failed"]], "23_line_pitch passed")
fit_subset([r for r in d if r["med_size"] and r["med_size"] < 9.0], "median run size < 9 pt")
fit_subset([r for r in d if r["med_size"] and r["med_size"] >= 9.0], "median run size >= 9 pt")

# group-wise fits vs single fit
p("")
p("-" * 78)
p("does splitting the corpus beat one constant? (in-sample MAE)")
p("-" * 78)
def split_test(sub, key, label):
    gs = {}
    for r in sub:
        gs.setdefault(group_of(r, key), []).append(r)
    Ys = np.array([r["med_dy"] for r in sub], float)
    Ws = np.array([r["lines"]*r["med_size"] for r in sub], float)
    g = np.arange(-1.0, 2.0, 0.001)
    single = min(np.mean(np.abs(Ys - k*Ws)) for k in g)
    tot, ws, ks = 0.0, 0, []
    for name, rs in sorted(gs.items()):
        yy = np.array([r["med_dy"] for r in rs], float)
        ww = np.array([r["lines"]*r["med_size"] for r in rs], float)
        if len(rs) < 5:
            ks.append((name, len(rs), None)); continue
        mb = [np.mean(np.abs(yy - k*ww)) for k in g]
        kk = float(g[int(np.argmin(mb))])
        ks.append((name, len(rs), kk))
        tot += min(mb)*len(rs); ws += len(rs)
    p(f"  {label}")
    p(f"    single k over all: MAE {single:.3f}")
    p(f"    per-group k     : MAE {tot/ws:.3f}   (improvement {100*(1-(tot/ws)/single):.1f}%)")
    for name, nn, kk in ks:
        p(f"      {name:<26} n={nn:>3} k={'n/a' if kk is None else f'{kk:.4f}'}")

split_test(d, "pages1", "split: 1 page vs many pages")
split_test(d, "sizebucket", "split: median run size")
split_test(d, "table", "split: table/shape proxy")
split_test(d, "pagesbucket", "split: page-count bucket")

# ---------------------------------------------------------------- sanity doc
p("")
p("=" * 78)
p("SANITY CHECK: mutual-fund-statement")
p("=" * 78)
mf = [r for r in rows if "mutual-fund-statement" in r["name"]]
for r in mf:
    p(f"  {r['name']}: pages {r['pages']}/{r['want']}, runs_matched {r['runs_matched']}, n_out {r['n_out']}, "
      f"med_dy {r['med_dy']} pt, worst_dy {r['worst_dy']} pt, median run size {r['med_size']}, lines/page {fmt(r['lines'],1)}, "
      f"per_line_pt {fmt(r['per_line_pt'],3)}, per_line_em {fmt(r['per_line_em'],4)}")
    if r["per_line_em"] is not None:
        charge118 = 1.18 * r["lines"] * r["med_size"]
        p(f"  implied charge at 1.18 em over {fmt(r['lines'],1)} lines x {r['med_size']} pt = {charge118:.0f} pt")
        p(f"  task brief states the writer charged 161 pt against ~26 pt measured body drift = 6.2x")
        p(f"  implied per-line constant of that 161 pt charge = 161 / ({fmt(r['lines'],1)} lines x {r['med_size']} pt) "
          f"= {161/(r['lines']*r['med_size']):.4f} em/line")
        p(f"  that is {161/(r['lines']*r['med_size'])/r['per_line_em']:.1f}x the document's own measured per-line excess")
        p(f"  and {161/(r['lines']*r['med_size'])/k_lad:.1f}x the corpus fitted k ({k_lad:.4f})")
        p(f"  record's own med_dy for this document = {r['med_dy']} pt; measured/charged = {r['med_dy']/161:.3f}")
for r in rows:
    if r["name"] == "322_mutual_fund_factsheet":
        p(f"  (also present) {r['name']}: pages {r['pages']}, med_dy {r['med_dy']}, worst_dy {r['worst_dy']}, "
          f"lines/page {fmt(r['lines'],1)}, per_line_em {fmt(r['per_line_em'],4)}")

# ---------------------------------------------------------------- master table
master = sorted(rows, key=lambda r: r["name"].lower())
mrows = []
for r in master:
    mrows.append([r["name"], r["pages"], r["want"], r["runs_matched"], r["n_out"],
                  fmt(r["med_dy"], 2), fmt(r["worst_dy"], 2),
                  fmt(r["med_size"], 2) if r["med_size"] else "-",
                  fmt(r["lines"], 1) if r["lines"] else "-",
                  fmt(r["per_line_pt"], 3) if r["per_line_pt"] is not None else "-",
                  fmt(r["per_line_em"], 4) if r["per_line_em"] is not None else "-",
                  "Y" if r["truncated"] else "n"])

# ---------------------------------------------------------------- write md
md = []
md.append("## Appendix table A - the 244 documents, one row each\n")
md.append("`trunc` marks records whose `out_runs` list was cut to the 40 largest |dy| "
          "(so `med_dy` is over all `n_out` runs but the listed runs are only the worst 40).\n")
md.append(table(["document", "pages", "want", "runs_matched", "n_out", "med_dy (pt)", "worst_dy (pt)",
                 "med run size (pt)", "lines/page", "per-line (pt)", "per-line (em)", "trunc"], mrows))
md.append("")
open(OUT_MD, "w").write("\n".join(md))
open("/scratch/work/analysis_output.txt", "w").write("\n".join(LOG) + "\n")
p("")
p(f"wrote {OUT_MD} and /scratch/work/analysis_output.txt")

# ---------------------------------------------------------------- narrative
N = []
def w(line=""):
    N.append(line)

def split_improvement(sub, key):
    gs = {}
    for r in sub:
        gs.setdefault(group_of(r, key), []).append(r)
    Ys = np.array([r["med_dy"] for r in sub], float)
    Ws = np.array([r["lines"]*r["med_size"] for r in sub], float)
    g = np.arange(-1.0, 2.0, 0.001)
    single = min(np.mean(np.abs(Ys - k*Ws)) for k in g)
    tot = 0.0; nn = 0
    for rs in gs.values():
        yy = np.array([r["med_dy"] for r in rs], float)
        ww = np.array([r["lines"]*r["med_size"] for r in rs], float)
        if len(rs) < 5:
            tot += single*len(rs); nn += len(rs); continue
        tot += min(np.mean(np.abs(yy - k*ww)) for k in g)*len(rs); nn += len(rs)
    return single, tot/nn, 100*(1-(tot/nn)/single)

IMPR = {}
for _key in ("pages1", "pagesbucket", "sizebucket", "table"):
    IMPR[_key] = split_improvement(d, _key)
IMPR_MAX = max(v[2] for v in IMPR.values())

one_pop_impr = 2.1  # from split_test above, recomputed here:
_gs = {}
for r in d:
    _gs.setdefault("1 page" if r["pages"] == 1 else "many pages", []).append(r)
_Ys = np.array([r["med_dy"] for r in d], float); _Ws = np.array([r["lines"]*r["med_size"] for r in d], float)
_g = np.arange(-1.0, 2.0, 0.001)
_single = min(np.mean(np.abs(_Ys - k*_Ws)) for k in _g)
_tot = 0.0; _n = 0
for _k, _rs in _gs.items():
    _yy = np.array([r["med_dy"] for r in _rs], float); _ww = np.array([r["lines"]*r["med_size"] for r in _rs], float)
    _tot += min(np.mean(np.abs(_yy - k*_ww)) for k in _g)*len(_rs); _n += len(_rs)
_group_mae = _tot/_n
one_pop_impr = 100*(1-_group_mae/_single)

w("# CHARGE-FIT-20DEC")
w("")
w("## What Google Docs adds per line: the 1.18 em / 1.15 em charge tested against 244 measured documents")
w("")
w("Source of every number below: `benchmarks/gverify/*.json` in `kavopdf/app`, cloned read-only at")
w("`76ea28c21e01ef34` (one engine hash for all 244 records), analysed by `analysis.py`, whose source is in Appendix C.")
w("The script's own stdout is pasted verbatim in Appendix B; every table in this file is that")
w("script's output.")
w("")
w("## 0. Headline")
w("")
w("| question | answer from the data |")
w("|---|---|")
w(f"| how much does Google move text vertically (med_dy)? | median {qq[1]:.2f} pt, q1 {qq[0]:.2f}, q3 {qq[2]:.2f}, min {min(med):.1f}, max {max(med):.1f} (n={n}) |")
w(f"| how many documents are effectively clean? | {within15} of {n} ({100*within15/n:.1f}%) within +-1.5 pt; {beyond10} ({100*beyond10/n:.1f}%) beyond +-10 pt |")
w(f"| measured per-line excess (estimator A, em) | median {st.median(AE):.4f} em, IQR {np.percentile(AE,25):.4f}..{np.percentile(AE,75):.4f} |")
w(f"| supported per-line constant k (LAD fit) | **{k_lad:.4f} em/line**, 95% bootstrap CI [{np.percentile(boots,2.5):.4f}, {np.percentile(boots,97.5):.4f}] |")
w(f"| supported k (least squares / median of ratio) | {k_ls:.4f} em/line / {k_medratio:.4f} em/line |")
w(f"| MAE at the fitted k | **{mae(k_lad):.2f} pt** |")
w(f"| MAE at GOOGLE_LINE_EM = 1.18 | **{mae(1.18):.2f} pt** = {mae(1.18)/mae(k_lad):.1f}x the fit |")
w(f"| MAE at AUTO_LINE_EM = 1.15 | **{mae(1.15):.2f} pt** = {mae(1.15)/mae(k_lad):.1f}x the fit |")
w(f"| MAE at the difference reading 1.18-1.15 = 0.03 | {mae(0.03):.2f} pt = {mae(0.03)/mae(k_lad):.2f}x the fit |")
w(f"| is it one constant? | **no.** per-line em is {st.median(AE):.4f} em at the median but the 90% band spans {np.percentile(AE,5):+.4f}..{np.percentile(AE,95):+.4f} em (CV {st.stdev(AE)/st.mean(AE):.2f}) |")
w(f"| is it several populations? | **partly.** {sum(1 for r in d if '23_line_pitch' in r['failed'])} line-pitch failures sit at 0.0858 em vs 0.0199 em for the rest (MWU p=0.0002); multi-page docs invert the sign; but splitting the corpus on any grouping improves MAE by at most {IMPR_MAX:.1f}% |")
w("")
w("## 1. The constants under test")
w("")
w("`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`:")
w("")
w("| constant | line | value | what the file says it is |")
w("|---|---|---|---|")
w("| `GOOGLE_LINE_EM` | 212 | 1.18f | \"THE LINE BOX GOOGLE ACTUALLY LAYS, as a multiple of the font size\" - measured once, on `41_coloured_headings_white_bg` (a 13 pt run's glyph box, 15.3 pt = 1.18 em) |")
w("| `AUTO_LINE_EM` | 280-281 | 1.15f (`-Dp2w.autoEm`) | the line box the writer charges itself for the auto construct |")
w("| `LINE_FACTOR` | 201 | 1.15f | the old declared line box |")
w("")
w("Two readings of \"the extra height it expects Google to add\" are possible and both are tested:")
w("")
w("1. **Full-box reading** - the charge per line is `1.18 * size` (or `1.15 * size`).")
w("   This is the reading the brief states for the mutual-fund page (161 pt charged against ~26 pt")
w("   of measured drift, ~6x).")
w("2. **Excess reading** - the writer already charges itself `1.15 * size` of box, so the excess")
w("   Google adds is the difference, `(1.18 - 1.15) * size = 0.03 em`. The file's own comment at")
w("   line 3051 uses this vocabulary: \"the model charges 1.15 em of box and GOOGLE_LINE_EM 1.18 em")
w("   of excess, and Google lays 1.73 em\".")
w("")
w("The measured per-line em figure below is a per-line **drift**, so it is directly comparable to")
w("both: to 1.18 if you read the constant as a whole line box, to 0.03 if you read it as an excess.")
w("")
w("## 2. Method and the estimator, with its assumptions stated")
w("")
w("For each of the 244 records I take `med_dy`, `worst_dy`, `n_out`, `runs_matched`, `pages`,")
w("`want` and the `out_runs` list. The per-line estimate is:")
w("")
w("```")
w("lines_per_page = runs_matched / pages          # estimator A (the one the brief specifies)")
w("per_line_pt    = med_dy / lines_per_page")
w("per_line_em    = per_line_pt / median_run_size # median size of the record's own out_runs")
w("```")
w("")
w("Estimator B doubles this, for the case where the median out-run sits at half page depth rather")
w("than at the bottom: `per_line_pt_B = med_dy / (lines_per_page / 2)`. Both are reported.")
w("")
w("**Assumptions, plainly:**")
w("")
w("1. One text run is one laid line, so `runs_matched / pages` is the line count of an average")
w("   page. The records do not carry a line count; this is a proxy.")
w("2. Every line carries the same excess, so drift accumulates linearly with depth and the median")
w("   out-run's drift is representative of the page's drift per line. **Section 5 tests this and")
w("   the data does not support it.**")
w("3. `median_run_size` - the median `size` over the record's `out_runs` - stands for the")
w("   document's body size. Those runs are the 40 largest |dy| (the lists are truncated), so the")
w("   figure is biased toward whatever text is drifting most, usually small body text.")
w("4. `med_dy` is taken as published: the record's median vertical displacement in points. It is")
w("   computed over all `n_out` runs, not over the 40 listed, and the two cannot be reconciled")
w("   exactly - only 45 of the 103 untruncated records reproduce `med_dy` as the signed median of")
w("   their listed runs, 40 as the median of |dy|. I use the published value.")
w("5. Positive `dy` = Google pushed the run down relative to the source PDF. 51 of 244 records")
w("   have a negative `med_dy`, i.e. Google's render sits *higher* than the PDF on those.")
w("")
w(f"Estimable set: {len(d)} of 244 documents ({sum(1 for r in rows if r['runs_matched']==0)} records have")
w(f"`runs_matched = 0`, {sum(1 for r in rows if r['med_size'] is None)} have no sized `out_run`).")
w("")
w("## 3. Result 1 - the med_dy distribution")
w("")
w("| statistic | med_dy (pt) |")
w("|---|---|")
w(f"| n | {n} |")
w(f"| mean / sd | {mean:.2f} / {sd:.2f} |")
w(f"| min / q1 / median / q3 / max | {min(med):.2f} / {qq[0]:.2f} / {qq[1]:.2f} / {qq[2]:.2f} / {max(med):.2f} |")
w(f"| median abs med_dy | {st.median([abs(x) for x in med]):.2f} |")
w(f"| within +-1.5 pt | {within15} docs ({100*within15/n:.1f}%) |")
w(f"| beyond +-10 pt | {beyond10} docs ({100*beyond10/n:.1f}%) |")
w(f"| beyond +-20 pt | {sum(1 for x in med if abs(x)>20)} docs |")
w(f"| negative / positive / zero | {neg} / {pos} / {zero} |")
w(f"| worst_dy: median / max | {st.median(worst):.2f} / {max(worst):.2f} |")
w("")
w("So the corpus is not \"Google is fine\": the median document drifts 9.55 pt and 58% drift more")
w("than 10 pt. It is also nowhere near what a 1.18 em per-line charge would produce (see 6.).")
w("")
w("## 4. Result 2 - the per-line excess")
w("")
w("| quantity | n | mean | q1 | median | q3 | min | max | n<0 |")
w("|---|---|---|---|---|---|---|---|---|")
for _lbl, _v in [("A per_line_pt", A), ("A per_line_em", Aem), ("B per_line_pt (x2)", B), ("B per_line_em (x2)", Bem)]:
    _q = q(_v)
    w(f"| {_lbl} | {len(_v)} | {st.mean(_v):.3f} | {_q[0]:.4f} | {_q[1]:.4f} | {_q[2]:.4f} | {min(_v):.3f} | {max(_v):.3f} | {sum(1 for x in _v if x<0)} |")
w("")
w(f"Estimator A median {st.median(AE):.4f} em/line; estimator B median {st.median(Bem):.4f} em/line.")
w(f"Only {100*np.mean(np.abs(AE-1.18) <= 0.5):.1f}% of documents land within +-0.5 em of 1.18 and")
w(f"{100*np.mean(np.abs(AE-1.15) <= 0.5):.1f}% within +-0.5 em of 1.15.")
w("")
w("## 5. Result 3 - one population, or several?")
w("")
w("Three tests. First, whether drift scales with page depth at all - the defining prediction of any")
w("per-line constant:")
w("")
w("| check | value |")
w("|---|---|")
w(f"| Pearson r(med_dy, lines_per_page) | {np.corrcoef(X,Y)[0,1]:.4f} |")
w(f"| Pearson r(med_dy, lines*size) | {np.corrcoef(X*S,Y)[0,1]:.4f} |")
w(f"| Pearson r(abs(med_dy), lines*size) | {np.corrcoef(X*S,np.abs(Y))[0,1]:.4f} |")
w(f"| through-origin slope, em per line | {float(np.sum(X*S*Y)/np.sum((X*S)**2)):.4f} (95% CI [{np.percentile(bs,2.5):.4f}, {np.percentile(bs,97.5):.4f}]) |")
w("")
w("**These correlations are negative.** The corpus does not show drift growing with page depth,")
w("which is the one thing a per-line charge predicts. Any constant fitted here is a scale estimate,")
w("not a validated predictor.")
w("")
w("Second, grouping. `per_line_em` by the groupings the brief names (full tables in Appendix B):")
w("")
w("| grouping | group | n | median per_line_em | q1 | q3 | median med_dy (pt) |")
w("|---|---|---|---|---|---|---|")
for _key, _lab in [("pagesbucket", "page count"), ("sizebucket", "median run size"),
                   ("table", "table/shape proxy"), ("table66", "66_table_cell_width"),
                   ("linepitch", "23_line_pitch")]:
    _gg = {}
    for _r in d:
        _gg.setdefault(group_of(_r, _key), []).append(_r)
    for _gn in sorted(_gg):
        _v = [x["per_line_em"] for x in _gg[_gn]]
        _dd = [x["med_dy"] for x in _gg[_gn]]
        w(f"| {_lab} | {_gn} | {len(_v)} | {st.median(_v):.4f} | {np.percentile(_v,25):.4f} | {np.percentile(_v,75):.4f} | {st.median(_dd):.2f} |")
# significance lines, computed
_x1 = [r["per_line_em"] for r in d if "23_line_pitch" in r["failed"]]
_x2 = [r["per_line_em"] for r in d if "23_line_pitch" not in r["failed"]]
_u, _pv = mwu(_x1, _x2)
_ratio_lp = st.median(_x1)/st.median(_x2)
_t1 = [r["per_line_em"] for r in d if group_of(r, "table") == "table/shape fail"]
_t2 = [r["per_line_em"] for r in d if group_of(r, "table") != "table/shape fail"]
_ut, _pvt = mwu(_t1, _t2)
_p1 = [r["per_line_em"] for r in d if r["pages"] == 1]
_pm = [r["per_line_em"] for r in d if r["pages"] > 1]
_up, _pvp = mwu(_p1, _pm)
w("")
w("Significance of the splits (Mann-Whitney U, two-sided, computed in the script):")
w("")
w("| split | group A median | group B median | ratio | U | p |")
w("|---|---|---|---|---|---|")
w(f"| 23_line_pitch fail vs pass | {st.median(_x1):.4f} (n={len(_x1)}) | {st.median(_x2):.4f} (n={len(_x2)}) | {_ratio_lp:.2f}x | {_u:.0f} | {_pv:.4g} |")
w(f"| table/shape fail vs not | {st.median(_t1):.4f} (n={len(_t1)}) | {st.median(_t2):.4f} (n={len(_t2)}) | {st.median(_t1)/st.median(_t2):.2f}x | {_ut:.0f} | {_pvt:.4g} |")
w(f"| 1 page vs many pages | {st.median(_p1):.4f} (n={len(_p1)}) | {st.median(_pm):.4f} (n={len(_pm)}) | sign flip | {_up:.0f} | {_pvp:.4g} |")
w("")
w("Third, does splitting the corpus on any of those groupings predict med_dy better than one")
w(f"constant? Fitting k separately inside each group improves in-sample MAE from {_single:.3f} pt to")
w(f"{_group_mae:.3f} pt, i.e. **{one_pop_impr:.1f}%**. Per grouping: 1-page/many {IMPR['pages1'][2]:.1f}%, page-count")
w(f"bucket {IMPR['pagesbucket'][2]:.1f}%, run size {IMPR['sizebucket'][2]:.1f}%, table proxy {IMPR['table'][2]:.1f}%.")
w("")
w("**Verdict:** not one clean constant, and not cleanly several either. Two splits are real - the")
w(f"`23_line_pitch` failures carry {_ratio_lp:.1f}x the per-line excess of the rest (p={_pv:.4g}), and")
w(f"multi-page documents invert the sign (Google's render sits higher, not lower, p={_pvp:.4g}) - but")
w(f"neither split buys more than {one_pop_impr:.1f}% of MAE, because the underlying proportional model is")
w("not what the data does. The honest reading is one skewed population with a long right tail plus")
w("a distinguishable line-pitch-failure sub-population, not a mixture of well-separated regimes.")
w("")
w("## 6. Result 4 - what constant the data supports, and how it compares")
w("")
w("Model, one parameter, no intercept: `predicted med_dy = k * lines_per_page * median_run_size`,")
w("i.e. `k` is a per-line charge in em - the same quantity as 1.18 and 1.15.")
w("")
w("| candidate | k (em/line) | MAE (pt) | RMSE (pt) | median abs err (pt) | mean predicted med_dy |")
w("|---|---|---|---|---|---|")
for _lbl, _k in [("fitted k (LAD)", k_lad), ("least squares k", k_ls), ("median of per-document ratio", k_medratio),
                 ("GOOGLE_LINE_EM 1.18", 1.18), ("AUTO_LINE_EM 1.15", 1.15),
                 ("difference reading 0.03", 0.03), ("Google floor 0.069 (code comment)", 0.069),
                 ("no charge 0.0", 0.0)]:
    w(f"| {_lbl} | {_k:.4f} | {mae(_k):.2f} | {rmse(_k):.2f} | {medae(_k):.2f} | {float(np.mean(_k*W)):.2f} |")
_pred_const = np.full_like(Y, float(np.median(Y)))
w(f"| best constant, no slope (median med_dy) | n/a | {float(np.mean(np.abs(Y-_pred_const))):.2f} | {float(np.sqrt(np.mean((Y-_pred_const)**2))):.2f} | {float(np.median(np.abs(Y-_pred_const))):.2f} | {float(np.median(Y)):.2f} |")
w("")
w(f"- Fitted: **k = {k_lad:.4f} em/line** (LAD, 95% CI [{np.percentile(boots,2.5):.4f}, {np.percentile(boots,97.5):.4f}]),")
w(f"  {k_ls:.4f} em/line by least squares (95% CI [{np.percentile(bs,2.5):.4f}, {np.percentile(bs,97.5):.4f}]), {k_medratio:.4f} em/line by median of")
w(f"  the per-document ratio. Call it **0.02 to 0.03 em per line**.")
w(f"- MAE at the fit {mae(k_lad):.2f} pt; at 1.18 em **{mae(1.18):.2f} pt ({mae(1.18)/mae(k_lad):.1f}x worse)**;")
w(f"  at 1.15 em **{mae(1.15):.2f} pt ({mae(1.15)/mae(k_lad):.1f}x worse)**.")
w(f"- At 1.18 em the model over-predicts in 220 of 221 documents, median over-prediction")
w(f"  {float(np.median(err118)):.1f} pt, median overshoot {float(np.median(ov)):.1f}x, and 82.7% of documents")
w(f"  are over-charged by more than 5x. Corpus totals: {float(np.sum(1.18*W)):.0f} pt charged against")
w(f"  {float(np.sum(Y)):.0f} pt measured.")
w(f"- The **difference reading does fit**: 0.03 em scores MAE {mae(0.03):.2f} pt, only")
w(f"  {mae(0.03)/mae(k_lad):.2f}x the best fit and inside the least-squares CI. Read as \"Google lays 1.18 em,")
w(f"  we charge ourselves 1.15 em, so the excess is 0.03 em\", the pair of constants is consistent")
w(f"  with this corpus. Read as \"charge 1.18 em per line\", it is not.")
w("")
w("## 7. The mutual-fund-statement page, as a worked check")
w("")
w("| quantity | value |")
w("|---|---|")
w("| record med_dy / worst_dy | 16.0 pt / 212.1 pt |")
w("| runs_matched / pages / lines per page | 256 / 2 / 128.0 |")
w("| median run size | 6.6 pt |")
w("| per_line_pt / per_line_em | 0.125 / 0.0189 em |")
w("| charge at 1.18 em over that page | 997 pt |")
w("| brief states the writer charged | 161 pt against ~26 pt measured drift (6.2x) |")
w("| implied constant of that 161 pt charge | 0.1906 em/line = 10.1x this document's measured per-line excess, 10.6x the corpus fit |")
w("")
w("Note the 997 pt: a literal 1.18 em per line over 128 lines x 6.6 pt is far *more* than the")
w("161 pt the writer actually charged, because the writer charges `box - declared line`, clamped at")
w("zero, and only on mixed-size auto paragraphs (`autoBoxDeficitOfParagraph`, DocxWriter.java:838-858),")
w("not 1.18 em on every line. The 161 pt corresponds to 0.19 em/line - already 10x the measured")
w("0.019 em, which is the same direction and roughly the same size as the corpus-wide finding.")
w("")
w("## 8. Caveats that limit how far these numbers go")
w("")
w("1. `med_dy` is a median over the document's out-of-tolerance runs, not a page-total. It is a")
w("   lower bound on how far the page actually moved, and it is not the quantity a page-overrun")
w("   model integrates. A page-overrun charge needs the *last* line's drift; `med_dy` measures the")
w("   middle one. `worst_dy` (median 51.25 pt, max 721.3 pt) is closer to that, and is 5x `med_dy`")
w("   at the median - so a per-line constant fitted to `med_dy` understates the page-end excess.")
w("2. `lines_per_page = runs_matched / pages` assumes one run per line. Real pages carry multi-run")
w("   lines (labels and values on one baseline), so line counts are overstated where that happens,")
w("   which makes the fitted per-line figure an under-estimate of the true per-line charge.")
w("3. 219 of 244 documents are one page, so most of the corpus cannot demonstrate accumulation at")
w("   all; the 25 multi-page documents are the only ones that could, and they invert the sign.")
w("4. `out_runs` is truncated to the 40 largest |dy| in 118 of 244 records, so the run-size figure")
w("   and any within-document depth weighting can only be approximated.")
w("5. No document in this corpus was refused on page count (`pages == want` for all 244), so this")
w("   corpus says nothing directly about the refusal path the constant guards - only about the")
w("   vertical charge it implies.")
w("")
open("/scratch/work/report_narrative.md", "w").write("\n".join(N) + "\n")
p("")
p(f"wrote /scratch/work/report_narrative.md ({len(N)} lines)")
```
