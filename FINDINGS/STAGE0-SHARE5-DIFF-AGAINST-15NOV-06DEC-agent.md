# Stage 0 — share5 difference: current corpus vs 15 Nov baseline

**Scope.** Read-only comparison of `RANKING.csv` (current, 244 rows) against `RANKING-BASELINE.csv` (15 Nov baseline, 244 rows). Joined on `document`. Every number below is computed from those two files only; no external data, no web.

**Metric.** `share5` = fraction of text pixels sitting more than 5 pt from where the source document put them, in percent. Delta = `share5_current − share5_baseline`; **positive = worse** (more displaced text). Deltas are formed from the 2-decimal values as published, so they are exact 2-decimal differences.

**Exclusion.** `416_many_tiny_pages` carries no measurement on either side (current: `share5` empty, problem `exempt`; baseline: `share5` empty, signature `MEASURE-ERROR`, problem `unmeasured`). It is in both files but is excluded from every mean, count and sum below. All delta statistics therefore rest on **243 measured pairs**.

**Metadata caveat.** `signature` / `problem` are *not* stable between the two files: 89 of 244 documents carry a different `signature` and 95 a different `problem`. Section 5 groups by the **current** file's labels (the recorded signature of the corpus as measured now), with the baseline labels shown as a cross-check. `chars_missing` and `pages` in the tables are taken from the current file.

---

## 1. Counts

| Measure | Count |
|---|---|
| Documents in both files | 244 |
| Only in current | 0 |
| Only in baseline | 0 |
| Measured pairs (share5 present on both sides) | 243 |
| **Worse** (delta > 0) | **84** |
| **Better** (delta < 0) | **56** |
| **Unchanged at 2 decimals** (delta = 0.00) | **103** |

## 2. Mean share5

| | Baseline (15 Nov) | Current | Change |
|---|---|---|---|
| Mean share5 over the 243 measured documents | 6.7140 | 7.6515 | +0.9375 pts |
| Documents averaged | 243 | 243 | — |

Percentage change in mean share5: **+13.96%**. The same figures result if the exempt document is left in the file as a missing value, so the exclusion of `416_many_tiny_pages` does not move the means. Median share5 moved from 0.61 to 1.36.

Gross movement behind that net figure: **+575.18 pts** summed across the 84 worsened documents, **-347.37 pts** summed across the 56 improved ones, net **+227.81 pts**. The net rise is a residue of two much larger opposing flows.

## 3. Every worsened document (delta > 0)

84 documents got worse. The 60 worst are listed; the remaining **24** are summarised in section 3b.

| # | document | baseline share5 | current share5 | delta | signature | problem | chars_missing | pages |
|---|---|---:|---:|---:|---|---|---:|---:|
| 1 | `table-with-no-header-row` | 0.61 | 46.58 | **+45.97** | displacement | content-present-wholly-displaced | 0 | 1 |
| 2 | `boq-tender-bill-of-quantities` | 7.10 | 41.48 | **+34.38** | mixed | content-partly-lost-and-displaced | 0 | 1 |
| 3 | `very-long-single-column-table` | 6.87 | 38.84 | **+31.97** | displacement | content-present-wholly-displaced | 0 | 3 |
| 4 | `balance-sheet-and-profit-loss` | 6.20 | 36.69 | **+30.49** | mixed | content-partly-lost-and-displaced | 2 | 2 |
| 5 | `price-list-2col-dense-right-aligned` | 2.69 | 27.89 | **+25.20** | displacement | content-present-wholly-displaced | 0 | 1 |
| 6 | `table-across-page-break-repeated-header` | 9.41 | 33.52 | **+24.11** | displacement | content-present-wholly-displaced | 0 | 3 |
| 7 | `electricity-bill` | 16.24 | 36.78 | **+20.54** | displacement | content-present-wholly-displaced | 0 | 1 |
| 8 | `salary-slip-factory-wages` | 18.09 | 35.15 | **+17.06** | displacement | content-present-wholly-displaced | 0 | 1 |
| 9 | `property-tax-receipt` | 10.78 | 27.45 | **+16.67** | displacement | content-present-wholly-displaced | 0 | 1 |
| 10 | `360_restaurant_menu` | 34.43 | 50.18 | **+15.75** | content-loss | content-missing-partly-replaced | 0 | 1 |
| 11 | `mutual-fund-statement` | 12.05 | 27.80 | **+15.75** | displacement | content-present-wholly-displaced | 0 | 2 |
| 12 | `41_coloured_headings_white_bg` | 0.00 | 14.14 | **+14.14** | displacement | content-present-wholly-displaced | 0 | 1 |
| 13 | `form16-part-b` | 12.32 | 26.45 | **+14.13** | displacement | content-present-wholly-displaced | 0 | 2 |
| 14 | `365_recipe_card` | 0.02 | 13.84 | **+13.82** | displacement | content-present-wholly-displaced | 0 | 1 |
| 15 | `mobile-bill` | 18.48 | 30.09 | **+11.61** | displacement | content-present-wholly-displaced | 0 | 1 |
| 16 | `bus-timetable-station-left-times-right` | 0.27 | 11.40 | **+11.13** | displacement | content-present-wholly-displaced | 0 | 1 |
| 17 | `bank-statement-5-pages` | 3.09 | 13.97 | **+10.88** | displacement | content-present-wholly-displaced | 0 | 5 |
| 18 | `price-list-right-aligned-amounts` | 1.79 | 12.37 | **+10.58** | displacement | content-present-partly-displaced | 0 | 1 |
| 19 | `06_rect_paid_stamp_red_transparent` | 0.00 | 10.54 | **+10.54** | displacement | content-present-wholly-displaced | 0 | 1 |
| 20 | `marksheet-university-consolidated` | 16.78 | 27.14 | **+10.36** | displacement | content-present-wholly-displaced | 0 | 1 |
| 21 | `insurance-policy-schedule` | 13.29 | 22.66 | **+9.37** | displacement | content-present-wholly-displaced | 0 | 1 |
| 22 | `purchase-order` | 5.30 | 14.34 | **+9.04** | displacement | content-present-wholly-displaced | 0 | 1 |
| 23 | `73_marksheet_subject_marks_grade` | 0.00 | 7.95 | **+7.95** | displacement | content-present-wholly-displaced | 0 | 1 |
| 24 | `56_table_indented_from_margin` | 0.00 | 7.82 | **+7.82** | displacement | content-present-wholly-displaced | 0 | 1 |
| 25 | `invoice-line-items-qty-rate-amount` | 4.90 | 12.06 | **+7.16** | displacement | content-present-wholly-displaced | 0 | 1 |
| 26 | `79_inr_indian_digit_grouping_table` | 0.74 | 7.77 | **+7.03** | displacement | content-missing-partly-replaced | 15 | 1 |
| 27 | `35_four_typefaces_one_page` | 2.19 | 9.10 | **+6.91** | displacement | content-present-wholly-displaced | 0 | 1 |
| 28 | `03_stamp_vertical_90deg` | 16.98 | 23.28 | **+6.30** | displacement | content-present-wholly-displaced | 0 | 1 |
| 29 | `33_sans_nondefault_body` | 4.49 | 10.73 | **+6.24** | displacement | content-present-partly-displaced | 0 | 1 |
| 30 | `marksheet-subject-left-marks-right` | 4.55 | 10.71 | **+6.16** | displacement | content-present-wholly-displaced | 0 | 1 |
| 31 | `10_stamp_as_image` | 0.00 | 5.90 | **+5.90** | displacement | content-present-partly-displaced | 0 | 1 |
| 32 | `311_fir_police_form` | 0.00 | 5.59 | **+5.59** | displacement | content-present-partly-displaced | 0 | 1 |
| 33 | `eq-display-02` | 4.35 | 9.54 | **+5.19** | mixed | content-missing-partly-replaced | 1 | 1 |
| 34 | `36_embedded_subset_font` | 0.00 | 4.91 | **+4.91** | displacement | content-present-wholly-displaced | 0 | 1 |
| 35 | `payslip-label-left-amount-right` | 5.59 | 10.47 | **+4.88** | displacement | content-present-wholly-displaced | 0 | 1 |
| 36 | `74_balance_sheet_indented_subitems` | 0.03 | 4.80 | **+4.77** | displacement | content-present-wholly-displaced | 0 | 1 |
| 37 | `two-tables-stacked-with-no-gap` | 17.20 | 21.93 | **+4.73** | displacement | content-present-wholly-displaced | 0 | 1 |
| 38 | `80_gstin_pan_cin_ifsc_table` | 2.01 | 6.45 | **+4.44** | displacement | content-present-wholly-displaced | 0 | 1 |
| 39 | `370_offer_letter` | 3.47 | 7.63 | **+4.16** | displacement | single-element-far-out | 0 | 1 |
| 40 | `301_lab_report_panel` | 0.02 | 3.96 | **+3.94** | displacement | content-present-wholly-displaced | 0 | 1 |
| 41 | `16_right_aligned_amounts_txtpos` | 0.00 | 3.83 | **+3.83** | displacement | content-present-wholly-displaced | 0 | 1 |
| 42 | `02_stamp_rotated_15deg_upleft` | 0.00 | 3.68 | **+3.68** | displacement | content-present-partly-displaced | 0 | 1 |
| 43 | `404_sudoku_grid` | 0.27 | 3.63 | **+3.36** | displacement | content-present-partly-displaced | 0 | 1 |
| 44 | `390_wide_data_appendix` | 0.03 | 3.23 | **+3.20** | displacement | content-present-partly-displaced | 0 | 1 |
| 45 | `eway-bill` | 0.91 | 4.08 | **+3.17** | displacement | content-present-wholly-displaced | 0 | 1 |
| 46 | `table-with-rotated-header` | 6.42 | 9.56 | **+3.14** | displacement | content-present-wholly-displaced | 0 | 1 |
| 47 | `13_stamp_non_english` | 0.01 | 3.00 | **+2.99** | displacement | content-present-partly-displaced | 0 | 1 |
| 48 | `374_org_chart` | 5.92 | 8.84 | **+2.92** | displacement | content-present-wholly-displaced | 0 | 1 |
| 49 | `332_bom_on_drawing` | 0.00 | 2.83 | **+2.83** | mixed | content-partly-lost-and-displaced | 0 | 1 |
| 50 | `eq-inline-01` | 3.36 | 6.16 | **+2.80** | mixed | content-missing-partly-replaced | 30 | 1 |
| 51 | `330_cad_drawing_sheet` | 4.91 | 7.63 | **+2.72** | displacement | content-present-partly-displaced | 0 | 1 |
| 52 | `363_warranty_card` | 10.58 | 13.29 | **+2.71** | displacement | content-present-wholly-displaced | 0 | 1 |
| 53 | `314_tender_rfp_boq` | 0.00 | 2.53 | **+2.53** | displacement | content-present-partly-displaced | 0 | 1 |
| 54 | `42_table_coloured_header_alternating_rows` | 0.00 | 2.39 | **+2.39** | displacement | content-present-wholly-displaced | 0 | 1 |
| 55 | `22_invoice_four_columns_txtpos` | 0.00 | 2.27 | **+2.27** | displacement | content-present-partly-displaced | 0 | 1 |
| 56 | `381_incident_report_timeline` | 0.00 | 1.79 | **+1.79** | displacement | content-present-partly-displaced | 0 | 1 |
| 57 | `326_itr_computation` | 0.63 | 2.38 | **+1.75** | displacement | content-present-partly-displaced | 0 | 1 |
| 58 | `52_one_cm_margin_wide_body` | 0.00 | 1.59 | **+1.59** | displacement | content-present-partly-displaced | 0 | 1 |
| 59 | `72_bank_statement_no_rules_right_amounts` | 0.00 | 1.57 | **+1.57** | displacement | content-present-wholly-displaced | 0 | 1 |
| 60 | `364_event_ticket` | 0.25 | 1.64 | **+1.39** | displacement | content-present-wholly-displaced | 0 | 1 |

### 3b. The remaining 24 worsened documents

Delta range 0.01 to 1.36, summing to +14.98 pts (2.6% of the gross worsening).

| document | baseline share5 | current share5 | delta | signature | problem | chars_missing | pages |
|---|---:|---:|---:|---|---|---:|---:|
| `302_radiology_report` | 0.00 | 1.36 | +1.36 | displacement | content-present-wholly-displaced | 0 | 1 |
| `01_stamp_rotated_15deg_upright` | 0.00 | 1.27 | +1.27 | displacement | content-present-partly-displaced | 0 | 1 |
| `14_stamp_chars_positioned_td` | 3.89 | 5.08 | +1.19 | mixed | content-partly-lost-and-displaced | 0 | 1 |
| `333_datasheet_spec_tables` | 0.07 | 1.23 | +1.16 | displacement | content-present-partly-displaced | 0 | 1 |
| `gst-invoice-multipage-item-table` | 10.44 | 11.56 | +1.12 | displacement | content-present-partly-displaced | 0 | 4 |
| `306_clinical_protocol_synopsis` | 0.00 | 1.11 | +1.11 | displacement | content-present-partly-displaced | 0 | 1 |
| `375_attendance_register` | 0.01 | 1.07 | +1.06 | displacement | content-present-partly-displaced | 0 | 1 |
| `balance-sheet-two-columns-of-figures` | 0.57 | 1.61 | +1.04 | displacement | content-present-partly-displaced | 1 | 1 |
| `07_stamp_over_table` | 1.82 | 2.66 | +0.84 | mixed | content-partly-lost-and-displaced | 0 | 1 |
| `362_price_list_dense` | 0.03 | 0.82 | +0.79 | clean | none | 0 | 1 |
| `50_invoice_coloured_total_row` | 0.00 | 0.75 | +0.75 | clean | none | 0 | 1 |
| `325_demat_holdings_statement` | 0.00 | 0.53 | +0.53 | clean | none | 0 | 1 |
| `383_api_docs_page` | 0.30 | 0.80 | +0.50 | clean | none | 0 | 1 |
| `23_timetable_grid_txtpos` | 5.16 | 5.58 | +0.42 | content-loss | content-missing-partly-replaced | 0 | 1 |
| `403_crossword_puzzle` | 0.00 | 0.38 | +0.38 | clean | none | 0 | 1 |
| `344_customs_declaration` | 0.61 | 0.98 | +0.37 | clean | none | 0 | 1 |
| `300_prescription_rx` | 0.06 | 0.35 | +0.29 | clean | none | 0 | 1 |
| `372_timesheet_grid` | 0.00 | 0.22 | +0.22 | clean | none | 0 | 1 |
| `76_devanagari_table` | 7.91 | 8.10 | +0.19 | mixed | content-partly-lost | 0 | 1 |
| `question-paper-marks-right-margin` | 0.44 | 0.62 | +0.18 | clean | none | 0 | 1 |
| `eq-fraction-03` | 31.73 | 31.83 | +0.10 | content-loss | content-missing-partly-replaced | 0 | 1 |
| `323_credit_card_statement` | 0.00 | 0.09 | +0.09 | clean | none | 0 | 1 |
| `351_omr_answer_sheet` | 0.00 | 0.01 | +0.01 | clean | none | 0 | 1 |
| `59_landscape_mixed_portrait` | 0.00 | 0.01 | +0.01 | clean | none | 0 | 2 |

## 4. The 20 biggest improvements (delta < 0)

56 documents improved, summing to -347.37 pts. The 20 largest improvements:

| # | document | baseline share5 | current share5 | delta | signature | problem | chars_missing | pages |
|---|---|---:|---:|---:|---|---|---:|---:|
| 1 | `415_inline_images` | 89.04 | 0.00 | **-89.04** | clean | none | 0 | 1 |
| 2 | `411_nested_xobject_transforms` | 31.05 | 0.00 | **-31.05** | clean | none | 0 | 1 |
| 3 | `itr-computation-with-slab-table` | 68.82 | 38.48 | **-30.34** | mixed | content-partly-lost-and-displaced | 0 | 1 |
| 4 | `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | **-21.40** | displacement | content-present-wholly-displaced | 0 | 1 |
| 5 | `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | **-12.56** | displacement | content-present-wholly-displaced | 0 | 1 |
| 6 | `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | **-11.83** | mixed | content-partly-lost-and-displaced | 0 | 1 |
| 7 | `78_mixed_english_devanagari_line` | 13.51 | 1.73 | **-11.78** | displacement | content-present-partly-displaced | 0 | 1 |
| 8 | `table-inside-two-column-page` | 42.00 | 30.72 | **-11.28** | displacement | content-present-wholly-displaced | 0 | 1 |
| 9 | `66_two_col_footnotes_bottom` | 13.03 | 2.92 | **-10.11** | displacement | content-present-partly-displaced | 0 | 1 |
| 10 | `eq-matrix-05` | 33.92 | 25.80 | **-8.12** | mixed | content-missing-partly-replaced | 10 | 1 |
| 11 | `68_journal_wide_table_spanning` | 12.83 | 5.29 | **-7.54** | displacement | content-present-wholly-displaced | 0 | 1 |
| 12 | `delivery-challan` | 10.26 | 3.20 | **-7.06** | displacement | content-present-partly-displaced | 0 | 1 |
| 13 | `bank-statement-horizontal-rules-only` | 6.89 | 0.10 | **-6.79** | clean | none | 0 | 1 |
| 14 | `gst-invoice-horizontal-rules-only` | 6.72 | 0.38 | **-6.34** | clean | none | 0 | 1 |
| 15 | `64_newspaper_uneven_columns_ad_boxes` | 9.11 | 3.00 | **-6.11** | displacement | content-present-partly-displaced | 0 | 1 |
| 16 | `gst-invoice-3line-items` | 7.15 | 1.12 | **-6.03** | displacement | content-present-partly-displaced | 0 | 1 |
| 17 | `landscape-page-inside-portrait-document` | 13.08 | 7.15 | **-5.93** | displacement | content-present-partly-displaced | 0 | 3 |
| 18 | `table-of-contents-dot-leaders` | 10.72 | 4.97 | **-5.75** | displacement | content-present-partly-displaced | 0 | 1 |
| 19 | `text-held-twice-shadow-text` | 34.33 | 29.15 | **-5.18** | content-loss | content-missing-partly-replaced | 0 | 1 |
| 20 | `academic-paper-ieee-2col-abstract` | 10.39 | 5.92 | **-4.47** | displacement | content-present-partly-displaced | 0 | 2 |

These 20 account for -298.71 pts of the -347.37 pts of total improvement (86.0%).

## 5. Grouping of the worsened documents

### 5a. By recorded signature (current file)

| signature | worsened docs | summed delta | mean delta | docs with this signature in corpus | share of corpus worsened |
|---|---:|---:|---:|---:|---:|
| displacement | 61 | +476.88 | +7.82 | 101 | 60% |
| mixed | 8 | +77.91 | +9.74 | 16 | 50% |
| content-loss | 3 | +16.27 | +5.42 | 17 | 18% |
| clean | 12 | +4.12 | +0.34 | 109 | 11% |
| **total** | **84** | **+575.18** | | 243 | |

### 5b. By recorded problem (current file)

| problem | worsened docs | summed delta | mean delta |
|---|---:|---:|---:|
| content-present-wholly-displaced | 39 | +404.74 | +10.38 |
| content-partly-lost-and-displaced | 5 | +69.73 | +13.95 |
| content-present-partly-displaced | 20 | +60.95 | +3.05 |
| content-missing-partly-replaced | 6 | +31.29 | +5.21 |
| single-element-far-out | 1 | +4.16 | +4.16 |
| none | 12 | +4.12 | +0.34 |
| content-partly-lost | 1 | +0.19 | +0.19 |
| **total** | **84** | **+575.18** | |

### 5c. Cross-check on the baseline's own labels

Because 89 signatures were relabelled between the two runs, the same worsened set looks different under the baseline labels. Shown for diagnosis, not as the primary grouping.

| baseline signature | worsened docs | summed delta |
|---|---:|---:|
| content-loss | 24 | +274.88 |
| clean | 46 | +192.97 |
| displacement | 9 | +63.30 |
| mixed | 5 | +44.03 |

| baseline problem | worsened docs | summed delta |
|---|---:|---:|
| content-missing-nothing-in-its-place | 21 | +254.87 |
| none | 46 | +192.97 |
| content-partly-lost | 4 | +42.84 |
| content-present-partly-displaced | 3 | +38.50 |
| content-missing-partly-replaced | 5 | +28.00 |
| content-present-wholly-displaced | 4 | +16.81 |
| content-partly-lost-and-displaced | 1 | +1.19 |

## 6. Concentrated or diffuse?

| Threshold | Documents | Summed delta | Share of gross worsening |
|---|---:|---:|---:|
| delta > 5 | 33 | +475.74 | 82.7% |
| delta > 1 | 68 | +569.51 | 99.0% |
| delta > 0.1 | 80 | +574.97 | 100.0% |
| delta ≤ 0.1 (still > 0) | 4 | +0.21 | 0.0% |
| **all worsened** | **84** | **+575.18** | **100%** |

- Sum of delta contributed by the **top 10** worsened documents: **+262.14 pts** = **45.6%** of the gross worsening, and 115% of the net +227.81 pts rise — the top ten alone exceed the net, because the rest of the corpus nets negative.
- Top 5: +168.01 pts (29.2%). Top 20: +385.08 pts (66.9%).
- Single worst document: `table-with-no-header-row`, delta +45.97 pts (0.61 → 46.58).
- Documents unchanged at 2 decimals: 103 of 243 (42%). Median delta: 0.00. Mean delta: +0.9375.

---

## Reading the distribution

The rise is **carried by a minority of documents but is not a single-document artefact**. Of 243 measured pairs, 103 are unchanged and 56 improved, so the mean's +13.96% is not a general drift; it is the net of +575.18 pts of worsening spread over 84 documents against -347.37 pts of improvement spread over 56. Within the worsening, magnitude is concentrated at the top — the 10 worst contribute +262.14 pts, 46% of the gross rise, and the 33 documents above +5 pts contribute 83% — while the long tail below +1 pt is nearly weightless (5.67 pts, 1.0%). So: many documents moved a little, but the size of the move lives in roughly three dozen documents, and the top ten are dominated by tabular and grid-structured forms — `table-with-no-header-row` (+45.97), `boq-tender-bill-of-quantities` (+34.38), `very-long-single-column-table` (+31.97), `balance-sheet-and-profit-loss` (+30.49), `price-list-2col-dense-right-aligned` (+25.20), `table-across-page-break-repeated-header` (+24.11), with `electricity-bill` (+20.54), `salary-slip-factory-wages` (+17.06) and `property-tax-receipt` (+16.67) also being ruled-grid forms — which points at a mechanism specific to tabular layout rather than at a global registration shift. Grouping sharpens this: 61 of the 84 worsened documents carry the current signature `displacement` and contribute +476.88 pts (83% of the gross rise), and under `problem`, `content-present-wholly-displaced` alone accounts for +404.74 pts across 39 documents. The baseline-label cross-check in 5c adds a second, distinct signal: 46 of the worsened documents were labelled `clean` in the baseline and 24 were labelled `content-loss` (mostly `content-missing-nothing-in-its-place`, +254.87 pts), i.e. a large part of the apparent regression is text that the baseline recorded as *missing* and the current run records as *present but displaced* — a change in what the pipeline emitted, not necessarily in what the document contains. Those two readings — a real tabular-layout regression and a reclassification of lost content into displaced content — should be separated before Stage 1 attributes the rise to any single cause.
