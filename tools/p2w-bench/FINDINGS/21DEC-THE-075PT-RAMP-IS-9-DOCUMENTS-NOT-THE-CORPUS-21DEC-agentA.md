# Google 0.75 pt row-height bucket: corpus-wide mechanism or one document?

Source: all 244 records in `benchmarks/gverify/*.json` of kavopdf/app (read-only clone, no builds,
no Drive calls, no rendering). Every figure below is computed from the stored `displacement.out_runs`
arrays: `text`, `dy` (signed, pt), `size`. Nothing was re-measured.

## How a ramp was detected

1. Runs are sorted by `dy` and clustered into lines/rows: consecutive runs whose `dy` differs by
   <= 0.12 pt become one level (this is what makes a table row — several cells at one height —
   one data point).
2. Consecutive levels give the gap series `dy[i+1] - dy[i]`.
3. A ramp is the longest run of at least 3 consecutive gaps that agree with their own median to
   within 0.06 pt. 3 gaps = 4 levels = 4 rows; that is the minimum block size reported.
4. The step is the median of those gaps; amplitude = step x number of gaps.

**Caveat that makes every count a lower bound.** `out_runs` stores only the 40 runs with the largest
`|dy|` (all 244 files are sorted that way; 114 of 244 have `n_out` > 40 and are therefore truncated).
A ramp whose rows sit below the top-40 cut is invisible to this scan. Counts are "at least".

## 1. Documents with a ~0.75 pt constant step

| document | step (pt) | rows in ramp | runs in ramp | amplitude | passed/total | checks failed |
|---|---|---|---|---|---|---|
| 07_stamp_over_table | 0.75 | 4 | 28 | 2.25 pt | 35/42 | 04_chars_missing, 13_text_colours, 18_displacement, 35_rotation, 43_within_10pt_x, 47_margins, 59_shape_anchor |
| 10_stamp_as_image | 0.75 | 4 | 24 | 2.25 pt | 40/42 | 18_displacement, 59_shape_anchor |
| 14_stamp_chars_positioned_td | 0.75 | 5 | 30 | 3.00 pt | 36/42 | 04_chars_missing, 13_text_colours, 18_displacement, 45_char_accuracy, 59_shape_anchor, 60_text_column_right_edge |
| 301_lab_report_panel | 0.75 | 7 | 24 | 4.50 pt | 45/47 | 18_displacement, 60_text_column_right_edge |
| 30_mixed_font_sizes_one_baseline_txtpos | 0.75 | 4 | 10 | 2.25 pt | 40/42 | 18_displacement, 59_shape_anchor |
| 314_tender_rfp_boq | 0.75 | 5 | 26 | 3.00 pt | 44/47 | 18_displacement, 42_justification_edges, 63_table_rows |
| 391_survey_questionnaire_grid | 0.76 | 10 | 10 | 6.84 pt | 39/42 | 18_displacement, 45_char_accuracy, 59_shape_anchor |
| 56_table_indented_from_margin | 0.75 | 4 | 12 | 2.25 pt | 40/42 | 18_displacement, 59_shape_anchor |
| 59_landscape_mixed_portrait | 0.75 | 4 | 25 | 2.25 pt | 40/42 | 18_displacement, 59_shape_anchor |

Gap sequences measured (pt):

- `07_stamp_over_table`: [0.75, 0.75, 0.7] — spread 0.05 pt, span 9.94 -> 12.14 pt
- `10_stamp_as_image`: [0.75, 0.75, 0.75] — spread 0.00 pt, span 7.93 -> 10.18 pt
- `14_stamp_chars_positioned_td`: [0.75, 0.75, 0.75, 0.75] — spread 0.00 pt, span 5.27 -> 8.27 pt
- `301_lab_report_panel`: [0.75, 0.75, 0.75, 0.75, 0.75, 0.75] — spread 0.00 pt, span 28.97 -> 33.47 pt
- `30_mixed_font_sizes_one_baseline_txtpos`: [0.75, 0.75, 0.75] — spread 0.00 pt, span 9.49 -> 11.74 pt
- `314_tender_rfp_boq`: [0.75, 0.75, 0.75, 0.75] — spread 0.00 pt, span 13.8 -> 16.8 pt
- `391_survey_questionnaire_grid`: [0.77, 0.76, 0.77, 0.76, 0.77, 0.76, 0.77, 0.72, 0.73] — spread 0.05 pt, span 4.89 -> 11.7 pt
- `56_table_indented_from_margin`: [0.75, 0.75, 0.75] — spread 0.00 pt, span 13.26 -> 15.51 pt
- `59_landscape_mixed_portrait`: [0.75, 0.75, 0.75] — spread 0.00 pt, span 6.13 -> 8.38 pt

Eight of the nine measure a step of 0.75 (spread 0.00 in seven of them); `391_survey_questionnaire_grid`
measures 0.76 and `07_stamp_over_table` has one gap at 0.70, which is the same step read through
clustering of two nearly-coincident rows (12.09 and 12.19). All nine have >= 2 runs at every ramp
level except `391`, whose grid rows each carry a single text run.

Robustness: re-running the scan with the cluster tolerance at 0.08 and 0.18 pt and the constancy
tolerance at 0.03 and 0.10 pt gives 8, 9, 8 and 10 documents. Eight names are in every variant
(10, 14, 301, 30, 314, 391, 56, 59); `07_stamp_over_table` enters as soon as the constancy tolerance
reaches 0.05 (its one 0.70 gap), and `41_coloured_headings_white_bg` only at the loosest setting.

## 2. Distribution across all 244 documents

| class | documents | what the step is |
|---|---|---|
| ~0.75 pt ramp | 9 | 0.75 in 8 docs, 0.76 in 1 |
| other constant step, inside the bucket range 0.375-1.125 pt | 22 | 0.4 (2), 0.41 (2), 0.45 (1), 0.46 (2), 0.47 (3), 0.5 (4), 0.7 (1), 0.85 (1), 0.96 (1), 1.0 (3), 1.02 (1), 1.07 (1) |
| constant step below the bucket range (< 0.375 pt) | 32 | 0.13 (1), 0.15 (1), 0.16 (1), 0.17 (1), 0.18 (1), 0.19 (1), 0.2 (2), 0.22 (1), 0.23 (1), 0.25 (12), 0.26 (1), 0.27 (1), 0.29 (2), 0.3 (1), 0.33 (2), 0.35 (3) |
| constant step above the bucket range (> 1.125 pt) | 44 | 1.25 (1), 1.27 (1), 1.43 (1), 1.45 (1), 1.69 (2), 1.7 (1), 1.92 (1), 1.93 (1), 2.48 (2), 3.02 (1), 3.03 (1), 3.08 (2), 4.22 (1), 4.76 (1), 5.21 (1), 5.22 (2), 5.67 (1), 5.82 (1), 5.91 (1), 6.02 (1), 6.12 (1), 6.28 (1), 6.56 (2), 6.84 (2), 7.45 (1), 8.35 (1), 8.6 (1), 8.65 (1), 9.15 (1), 9.75 (1), 10.85 (1), 11.35 (1), 12.43 (1), 12.78 (2), 13.15 (1), 13.69 (1), 16.88 (1) |
| no ramp at all | 137 | 23 have no `out_runs` at all; the other 114 have displaced runs but no 3 consecutive constant gaps |
| **total** | **244** | |

The bucket range is not a guess. If Google lays a declared `w:trHeight` of h at
`(round(h/0.75)+1)*0.75`, the per-row excess is `(round(h/0.75)+1)*0.75 - h`, which is 0.75 when h
is already on the 0.75 grid and otherwise lies in the half-open interval (0.375, 1.125]. So 0.75 is
the *on-grid* case of the mechanism, and the 22 documents at 0.40-1.07 are the same mechanism at
declared heights that are off the grid. Steps below 0.375 pt cannot come from that formula, so the
32 sub-bucket documents (12 of them at 0.25) are a different, finer quantisation, not this bucket.
Steps above 1.125 pt (44 documents, 1.25 up to 16.88) are ordinary row or line pitch showing up as
a steady per-row offset, not a sub-point bucket effect.

## 3. What the ramp costs each ramp document

| document | passed/total | 18_displacement | 43_within_10pt_x | other fails |
|---|---|---|---|---|
| 07_stamp_over_table | 35/42 | fail | fail | 04_chars_missing, 13_text_colours, 35_rotation, 47_margins, 59_shape_anchor |
| 10_stamp_as_image | 40/42 | fail | pass | 59_shape_anchor |
| 14_stamp_chars_positioned_td | 36/42 | fail | pass | 04_chars_missing, 13_text_colours, 45_char_accuracy, 59_shape_anchor, 60_text_column_right_edge |
| 301_lab_report_panel | 45/47 | fail | pass | 60_text_column_right_edge |
| 30_mixed_font_sizes_one_baseline_txtpos | 40/42 | fail | pass | 59_shape_anchor |
| 314_tender_rfp_boq | 44/47 | fail | pass | 42_justification_edges, 63_table_rows |
| 391_survey_questionnaire_grid | 39/42 | fail | pass | 45_char_accuracy, 59_shape_anchor |
| 56_table_indented_from_margin | 40/42 | fail | pass | 59_shape_anchor |
| 59_landscape_mixed_portrait | 40/42 | fail | pass | 59_shape_anchor |

Read this against the corpus base rates: `18_displacement` fails in 217 of 244 documents, so it is
not evidence of anything on its own. `43_within_10pt_x` fails in 32 of 244, and among the nine ramp
documents only `07_stamp_over_table` fails it. The records do not contain the threshold or the
aggregation behind that check, so the reason cannot be settled from this JSON alone; what is visible
is that 07 is the only one of the nine whose whole page is off (median displacement 9.9 pt, worst
240 pt, 70 runs out of tolerance of which only the top 40 are stored), so the ramp sits on top of a
page that is already at the limit. The other eight ramps are 2.25-6.84 pt deep in total.
`14_stamp_chars_positioned_td` (36/42) loses
`04_chars_missing`, `13_text_colours` and `45_char_accuracy`, and `314_tender_rfp_boq` (44/47) loses
`63_table_rows` — table-structure damage that a row-height fix would plausibly touch, but neither
record proves causation, only co-occurrence.

Pass rate by class, weighted over checks: ~0.75 ramps 92.5% (9 docs, 29 checks lost), bucket-range
others 95.5% (22 docs, 44 lost), sub-bucket 93.8% (32 docs, 85 lost), above-range 87.9% (44 docs,
233 lost), no ramp 92.3% (137 docs, 462 lost). The corpus as a whole is 92.0%. So documents carrying
a 0.75 pt ramp pass at or above the corpus rate; the ramp is not, on these numbers, what is costing
the corpus its checks.

## 4. Conclusion

The 0.75 pt step is **not specific to `07_stamp_over_table`, but it is not corpus-wide either**: it
appears in 9 of 244 documents (3.7%), at a measured step of 0.75 pt in eight and 0.76 pt in one, and
it is one value of a wider mechanism (constant sub-point row drift in the 0.375-1.125 pt bucket
range) that shows up in 31 documents (12.7%). The number of documents a 0.75 pt row-height fix could
help is therefore at most 9 (3.7% of the corpus, and a lower bound because `out_runs` is truncated at 40 runs),
of which only `07_stamp_over_table` shows the multi-check cascade — the other eight lose one to three
checks each and are within tolerance on horizontal alignment.

