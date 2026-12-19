# What is left after the row-pitch correction

All figures computed in code from the 244 store records and PyMuPDF spans on the three PDFs. `bad_pages` indices are 0-based (`pages[]` 1-based); all 572 page records of the 217 failing documents are bad pages, so the split covers every page.

## 1. Population split — 217 documents, 572 bad pages

One category per page, priority (a) > (b) > (c) > (d).

| class | pages | documents |
|---|---:|---:|
| (a) `every_run_out` = true | 377 | 57 |
| (b) `worst_over_tolerance` > 2.0, not (a) | 188 | 161 |
| (c) `n_out` within 2 of `budget`, not (a)/(b) | 2 | 2 |
| (d) other | 5 | 5 |
| total | 572 | 225 |

Documents sum to 225, not 217: 8 documents carry both (a) and (b) pages. Inclusive counts: (a) 377 pages/57 documents, (b) 565/210, (c) 319/15.

The population is (b)-shaped, not near-miss-shaped: 210 of 217 documents have a page whose worst run is over 2 pt out, and 57 have every run out on every bad page. Near misses are negligible: 2 pages, 2 documents (`31_times_body_arial_headings` 4 vs budget 2; `63_three_column_brochure` 4 vs 3). The 5 "other" pages sit in the middle: n_out 6–22 against budgets 2–3, `worst_over_tolerance` 1.35–1.96.

## 2. The 49 documents failing only 18_displacement

med_dy / worst_dy / n_out / pages:

`eway-bill` 33.1/151.5/127/1
`purchase-order` 32.0/164.2/101/1
`gst-invoice-3line-items` 31.3/106.0/101/1
`invoice-line-items-qty-rate-amount` 27.8/65.3/79/1
`insurance-policy-schedule` 24.9/143.8/105/1
`marksheet-subject-left-marks-right` 20.2/131.1/91/1
`303_discharge_summary` 19.2/23.6/43/1
`electricity-bill` 18.1/71.7/120/1
`341_shipping_manifest` 16.4/323.9/287/1
`mobile-bill` 16.4/164.3/104/1
`362_price_list_dense` 16.2/16.2/254/1
`413_tagged_pdf_actualtext` 15.8/21.8/2/1
`414_transparency_softmask` 15.8/21.8/2/1
`415_inline_images` 15.8/21.8/2/1
`table-with-merged-cells` 15.5/20.5/84/1
`74_balance_sheet_indented_subitems` 14.7/26.1/45/1
`320_balance_sheet_statutory` 14.5/146.7/70/1
`two-tables-stacked-with-no-gap` 14.5/50.5/69/1
`325_demat_holdings_statement` 14.0/52.9/81/1
`402_calendar_month_grid` 14.0/23.6/43/1
`370_offer_letter` 12.3/15.3/25/1
`22_invoice_four_columns_txtpos` 12.1/39.2/59/1
`table-with-no-header-row` 11.1/371.7/196/1
`marksheet-university-consolidated` 11.0/158.7/156/1
`bus-timetable-station-left-times-right` 10.1/536.8/174/1
`landscape-page-inside-portrait-document` 9.7/76.6/90/3
`25_signature_block_underscores_txtpos` 9.0/42.5/26/1
`16_right_aligned_amounts_txtpos` 8.9/33.0/53/1
`41_coloured_headings_white_bg` 7.8/12.8/28/1
`report-2col-table-spanning-both-columns` 7.8/8.3/58/1
`316_contract_with_schedules` 7.4/34.0/30/1
`315_gazette_notification` 6.0/11.8/32/1
`321_auditors_report` 5.9/13.3/23/1
`73_marksheet_subject_marks_grade` 5.8/9.7/57/1
`313_power_of_attorney` 5.6/12.8/19/1
`310_court_judgment` 4.7/11.6/16/1
`checkbox-mixed-07` 2.5/6.5/14/1
`417_rotate180_and_mirrored` 2.3/51.5/8/2
`63_three_column_brochure` 1.4/4.9/4/1
`71_invoice_space_aligned_no_rules` 0.9/11.0/27/1
`334_patent_document` 0.6/17.4/18/1
`31_times_body_arial_headings` 0.2/4.0/4/1
`403_crossword_puzzle` -0.0/46.2/21/1
`legal-pleading-us-01` -2.4/7.7/25/2
`27_two_column_left_short_txtpos` -2.5/5.3/12/1
`53_single_space_body_15_headings` -3.0/5.7/9/1
`61_two_col_abstract_spanning` -4.4/8.6/26/1
`annual-review-2col-uneven-columns` -6.6/13.1/41/1
`46_chart_coloured_labels_body_text` -11.1/14.4/40/1

Total n_out: 3101. Three are multi-page (`landscape-page-inside-portrait-document` 3 pp, `legal-pleading-us-01` and `417_rotate180_and_mirrored` 2); the rest one page.

**Table rows implied: not determinable from this data.** `displacement` holds no table structure (only `med_dx`, `med_dy`, `worst_dy`, `n_out`, `bad_pages`, `pages[]`, `out_runs[]`), so the ratio med_dy ÷ rows cannot be computed for any of the 49. med_dy ÷ 0.75 gives implied row charges at the median run — a model quantity, not a row count, and the ratio against it is 0.375 by construction. The only row count in hand, `table-with-no-header-row`, is stated twice inconsistently in finding.md: 40 rows in the drift arithmetic, 26 in the arm table — 11.1/40 = 0.28 pt per row, or 11.1/26 = 0.43. `worst_dy`/0.75 is no proxy: `bus-timetable-station-left-times-right` yields 716 implied rows on one page.

## 3. The residual on `table-with-no-header-row`

215 non-blank spans in source.pdf, 217 per render; matched on identical text, same page, one-to-one and order-preserving along y (mandatory — `Chakan` repeats 26 times down a column), pairs over 400 pt apart dropped. 215 pairs each.

| | HEAD `g.pdf` | nil-borders `nb.pdf` |
|---|---:|---:|
| within 1.5 pt | 0 | 1 |
| within 3 pt | 3 | 29 |
| within 5 pt | 3 | 189 |
| beyond 5 pt | 212 | 26 |
| median abs(dy) | 14.41 | 3.91 |
| p90 abs(dy) | 20.91 | 5.16 |

**The residual is a CONSTANT OFFSET, not a scatter.** In nb, 213 of 215 pairs lie between +2.91 and +5.16 (signed median +3.91) — a 2.25 pt spread across the page. Median dy by 100 pt band of source y: 5.16, 4.91, 4.41, 3.91, 3.41, 2.91, largest at the top and decaying, so nothing accumulates. HEAD is the opposite: dy climbs 5.91 → 22.16 down the page, 212 of 215 runs past 5 pt — an accumulation its median hid.

The offset starts at the table's top edge: the prose above it is already right in nb (`VASUDHA TRADERS` −1.84, heading −1.91) while the first table row jumps to +5.16 — a +7.07 pt step from the last pre-table baseline, decaying to +4.8 by the last row.

Large abs(dy) runs: 24 pairs at exactly +5.16, the first three rows (source y 97.1, 115.5, 133.9 — `01-10-2026`, `Chakan`, `Bhiwandi`, `148`, `Diesel`). And 2 pairs at −207.09, source y 816.4 → render y 609.3: `Vehicle log sheet · MH-12-KT-4471 · October 2026` and `Page 1 of 1`. The running foot is not a page footer in Google's export; it is flowed into the body 207 pt too high (HEAD: 629.5, −186.84).

## 4. Conclusion

`n_out` rose 196 → 210 because the fix swapped a y-dependent accumulation for a constant one: a scatter leaves a few runs accidentally near their source baseline, a uniform offset puts every run out at once, so a smaller median dy yields a larger n_out. What is left is one step at the top of the table (≈7 pt against the heading, ≈5 pt on the page) plus the running foot's separate 207 pt move. The single next thing to measure is that first-row step — the baseline distance from the last pre-table paragraph to the first table row in the nb export against the source (7.07 pt vs 0.0), decomposed into the first cell paragraph's space-before and the first row's height. It accounts for ~208 of the 210 out-runs; the foot for 2.
