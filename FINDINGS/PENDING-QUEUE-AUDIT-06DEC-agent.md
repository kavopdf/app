# PENDING-06DEC — audit of the queue against the findings archive

Source queue: `PENDING-06DEC.txt` (410 lines, 101 numbered rows). Archive read: `findings.zip` (FINDINGS/ and tools/p2w-bench/FINDINGS/, 305 + 668 markdown findings, plus ATTEMPTS.json, STRUCTURE-LAST.json and the gverify per-document records). Nothing was built, converted or re-measured: every verdict below is what a finding already measured.

**Scope note.** The queue itself splits into 48 work rows (1-39, 93-100, 101) and 53 rows it declares "closed by a measurement (regression-proxy, listed below, not work)" (40-92). All 101 numbered rows are classified below so the two sets can be read side by side.

## 1. Counts

| verdict | all 101 rows | of the 48 work rows |
|:--|--:|--:|
| ALREADY-LANDED | 4 | 4 |
| REFUTED-BY-MEASUREMENT | 63 | 10 |
| STILL-OPEN | 34 | 34 |
| **total** | **101** | **48** |

Closable today by measurement instead of re-work: **67 of 101** (14 of the 48 work rows, plus all 53 proxy rows the queue had already closed).

## 2. The audit

| row | kind | who | verdict | evidence file | decisive quote |
|--:|:--|:--|:--|:--|:--|
| 1 | unlanded-finding — `18-WHOLE-ROW-CHARGE-0CXE2G04878RY9AA-05DEC-agent.md` | fixer | **REFUTED-BY-MEASUREMENT** | `18-WHOLE-ROW-CHARGE-REFUTED-IN-GOOGLE-05DEC-fixer.md` | One document becomes clean, one becomes broken: **net zero clean, and a Google regression.** |
| 2 | unlanded-finding — `18-WHOLE-ROW-CHARGE-MEASURED-EIGHT-IMPROVED-FOUR-DID-NOT-FIRE-05DEC-fixer.md` | agent | **REFUTED-BY-MEASUREMENT** | `18-WHOLE-ROW-CHARGE-CORPUS-MEASURED-AND-REFUTED-06DEC-agent.md` | the whole-row-charge patch measured on all 243 documents - it fixes 8 and regresses 6 |
| 3 | unlanded-finding — `18-WHOLE-ROW-CHARGE-PATCH-VERIFIED-AND-THE-SCORE-STORE-MIXES-ENGINES-06DEC-relay.md` | relay | **REFUTED-BY-MEASUREMENT** | `18-WHOLE-ROW-CHARGE-CORPUS-PASS-235-OF-243-REFUTED-06DEC-relay.md` | the whole-row-charge patch measured on 235 of 243 documents - 42 improve, 6 get worse, REFUTED |
| 4 | unlanded-finding — `TXT-COLUMN-GUARD-G545-FOUND-05DEC-agent.md` | agent | **ALREADY-LANDED** | `TXT-COLUMN-GUARD-G545-FOUND-05DEC-agent.md` | This finding stayed on `pending.py` as "land this before taking a new class". It is already landed. |
| 5 | unlanded-finding — `TXT-COLUMN-PROSE-GUARD-05DEC-agent.md` | agent | **ALREADY-LANDED** | `TXT-COLUMN-PROSE-GUARD-05DEC-agent.md` | This finding stayed on `pending.py` as "land this before taking a new class". It is already landed. |
| 6 | unlanded-finding — `TXT-COLUMN-REORDER-FIXED-05DEC-agent.md` | agent | **ALREADY-LANDED** | `TXT-COLUMN-REORDER-FIXED-05DEC-agent.md` | This finding stayed on `pending.py` as "land this before taking a new class". It is already landed. |
| 7 | unlanded-finding — `TXT-INDIC-CLUSTER-SPLIT-IS-A-ZERO-ADVANCE-MARK-04DEC-fixer.md` | fixer | **REFUTED-BY-MEASUREMENT** | `TXT-INDIC-CLUSTER-SPLIT-IS-A-ZERO-ADVANCE-MARK-04DEC-fixer.md` | A first version of this patch measured 60.5 -> 59.7 and was reverted as a refutation. |
| 8 | unlanded-finding — `TXT-MISSING-ROWS-4-PATCHES-04DEC-agent.md` | fixer | **ALREADY-LANDED** | `TXT-T12-TICK-IS-A-ZAPFDINGBATS-CODE-5DEC-fixer.md` | The engine (`5f025c38`) reads that appearance stream, as it should, and writes the code point it finds |
| 9 | regression — `very-long-single-column-table` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 4: `04_chars_missing`, `18_displacement`, `27_text_off_page`, `44_header_footer` |
| 10 | regression — `balance-sheet-and-profit-loss` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 2: `18_displacement`, `27_text_off_page` |
| 11 | regression — `table-across-page-break-repeated-header` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 5: `04_chars_missing`, `18_displacement`, `27_text_off_page`, `44_header_footer`, `60_text_column_right_edge` |
| 12 | regression — `mutual-fund-statement` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 5: `18_displacement`, `25_invisible_text`, `27_text_off_page`, `59_shape_anchor`, `66_table_cell_width` |
| 13 | regression — `41_coloured_headings_white_bg` | bench (gverify store) | **STILL-OPEN** | `41_coloured_headings_white_bg.json` | "passed": 41 … "total": 42 … "failed": "18_displacement" |
| 14 | regression — `form16-part-b` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 3: `04_chars_missing`, `18_displacement`, `27_text_off_page` |
| 15 | regression — `365_recipe_card` | bench (gverify store) | **STILL-OPEN** | `365_recipe_card.json` | "passed": 39 … "total": 42 … "failed": "18_displacement", "47_margins", "60_text_column_right_edge" |
| 16 | regression — `bank-statement-5-pages` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 5: `18_displacement`, `25_invisible_text`, `27_text_off_page`, `44_header_footer`, `59_shape_anchor` |
| 17 | regression — `06_rect_paid_stamp_red_transparent` | bench (gverify store) | **STILL-OPEN** | `06_rect_paid_stamp_red_transparent.json` | "passed": 37 … "total": 42 … "failed": "04_chars_missing", "13_text_colours", "18_displacement", "35_rotation", "59_shape_anchor" |
| 18 | regression — `79_inr_indian_digit_grouping_table` | fixer | **STILL-OPEN** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | The 3 disagreements (`balance-sheet-and-profit-loss`, `79_inr_indian_digit_grouping_table`, `payslip-label-left-amount-right`) are all mine-says-worse / theirs-says-neutral |
| 19 | regression — `35_four_typefaces_one_page` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 2: `18_displacement`, `59_shape_anchor` |
| 20 | regression — `33_sans_nondefault_body` | bench (gverify store) | **STILL-OPEN** | `33_sans_nondefault_body.json` | "passed": 41 … "total": 42 … "failed": "46_text_crossing_rule" |
| 21 | regression — `10_stamp_as_image` | bench (gverify store) | **STILL-OPEN** | `10_stamp_as_image.json` | "passed": 40 … "total": 42 … "failed": "18_displacement", "59_shape_anchor" |
| 22 | regression — `eq-display-02` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 10: `04_chars_missing`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| 23 | regression — `payslip-label-left-amount-right` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 3: `18_displacement`, `46_text_crossing_rule`, `53_embedded_faces` |
| 24 | regression — `80_gstin_pan_cin_ifsc_table` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 7: `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor` |
| 25 | regression — `02_stamp_rotated_15deg_upleft` | fixer | **STILL-OPEN** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | 38 of the 67 "regressions" have lost nothing in Google - measured, and the work list is now 52, not 90 |
| 26 | regression — `374_org_chart` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 3: `18_displacement`, `26_text_overlap`, `59_shape_anchor` |
| 27 | regression — `332_bom_on_drawing` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 5: `18_displacement`, `26_text_overlap`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge` |
| 28 | regression — `eq-inline-01` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 11: `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `46_text_crossing_rule`, `47_margins`, `60_text_column_right_edge` |
| 29 | regression — `22_invoice_four_columns_txtpos` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 2: `18_displacement`, `46_text_crossing_rule` |
| 30 | regression — `52_one_cm_margin_wide_body` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 2: `18_displacement`, `59_shape_anchor` |
| 31 | regression — `364_event_ticket` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 3: `04_chars_missing`, `18_displacement`, `45_char_accuracy` |
| 32 | regression — `14_stamp_chars_positioned_td` | bench (gverify store) | **STILL-OPEN** | `14_stamp_chars_positioned_td.json` | "passed": 36 … "total": 42 … "failed": "04_chars_missing", "13_text_colours", "18_displacement", "45_char_accuracy", "59_shape_anchor", "60_text_column_right_edge" |
| 33 | regression — `333_datasheet_spec_tables` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 3: `18_displacement`, `59_shape_anchor`, `66_table_cell_width` |
| 34 | regression — `gst-invoice-multipage-item-table` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 5: `18_displacement`, `25_invisible_text`, `26_text_overlap`, `27_text_off_page`, `44_header_footer` |
| 35 | regression — `balance-sheet-two-columns-of-figures` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 2: `18_displacement`, `60_text_column_right_edge` |
| 36 | regression — `07_stamp_over_table` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 7: `04_chars_missing`, `13_text_colours`, `18_displacement`, `26_text_overlap`, `35_rotation`, `43_within_10pt_x`, `47_margins` |
| 37 | regression — `eq-fraction-03` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 9: `17_matched_runs`, `18_displacement`, `23_line_pitch`, `26_text_overlap`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` |
| 38 | regression — `351_omr_answer_sheet` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 2: `18_displacement`, `59_shape_anchor` |
| 39 | regression — `59_landscape_mixed_portrait` | agent | **STILL-OPEN** | `18-FAILING-DOCUMENTS-CENSUS-119-04DEC-agent.md` | 2: `18_displacement`, `59_shape_anchor` |
| 40 | regression-proxy — `table-with-no-header-row` | fixer | **REFUTED-BY-MEASUREMENT** | `04DEC-REGRESSION-LIST-IS-A-LIBREOFFICE-ARTIFACT-ELECTRICITY-BILL-47-47-1446-fixer.md` | 5 were already **CLEAN in Google** on this engine (`table-with-no-header-row` - the list's #1 item at +45.97 - `salary-slip-factory-wages`, `36_embedded_subset_font`, `370_offer_letter`, `302_radiology_report`); |
| 41 | regression-proxy — `electricity-bill` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 42 | regression-proxy — `salary-slip-factory-wages` | fixer | **REFUTED-BY-MEASUREMENT** | `04DEC-REGRESSION-LIST-IS-A-LIBREOFFICE-ARTIFACT-ELECTRICITY-BILL-47-47-1446-fixer.md` | 5 were already **CLEAN in Google** on this engine (`table-with-no-header-row` - the list's #1 item at +45.97 - `salary-slip-factory-wages`, `36_embedded_subset_font`, `370_offer_letter`, `302_radiology_report`); |
| 43 | regression-proxy — `mobile-bill` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 44 | regression-proxy — `insurance-policy-schedule` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 45 | regression-proxy — `purchase-order` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 46 | regression-proxy — `73_marksheet_subject_marks_grade` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 47 | regression-proxy — `invoice-line-items-qty-rate-amount` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 48 | regression-proxy — `36_embedded_subset_font` | fixer | **REFUTED-BY-MEASUREMENT** | `04DEC-REGRESSION-LIST-IS-A-LIBREOFFICE-ARTIFACT-ELECTRICITY-BILL-47-47-1446-fixer.md` | 5 were already **CLEAN in Google** on this engine (`table-with-no-header-row` - the list's #1 item at +45.97 - `salary-slip-factory-wages`, `36_embedded_subset_font`, `370_offer_letter`, `302_radiology_report`); |
| 49 | regression-proxy — `370_offer_letter` | fixer | **REFUTED-BY-MEASUREMENT** | `04DEC-REGRESSION-LIST-IS-A-LIBREOFFICE-ARTIFACT-ELECTRICITY-BILL-47-47-1446-fixer.md` | 5 were already **CLEAN in Google** on this engine (`table-with-no-header-row` - the list's #1 item at +45.97 - `salary-slip-factory-wages`, `36_embedded_subset_font`, `370_offer_letter`, `302_radiology_report`); |
| 50 | regression-proxy — `16_right_aligned_amounts_txtpos` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 51 | regression-proxy — `302_radiology_report` | fixer | **REFUTED-BY-MEASUREMENT** | `04DEC-REGRESSION-LIST-IS-A-LIBREOFFICE-ARTIFACT-ELECTRICITY-BILL-47-47-1446-fixer.md` | 5 were already **CLEAN in Google** on this engine (`table-with-no-header-row` - the list's #1 item at +45.97 - `salary-slip-factory-wages`, `36_embedded_subset_font`, `370_offer_letter`, `302_radiology_report`); |
| 52 | regression-proxy — `362_price_list_dense` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 53 | regression-proxy — `50_invoice_coloured_total_row` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 54 | regression-proxy — `325_demat_holdings_statement` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 55 | regression-proxy — `boq-tender-bill-of-quantities` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 56 | regression-proxy — `price-list-2col-dense-right-aligned` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 57 | regression-proxy — `property-tax-receipt` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 58 | regression-proxy — `360_restaurant_menu` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 59 | regression-proxy — `bus-timetable-station-left-times-right` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 60 | regression-proxy — `price-list-right-aligned-amounts` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 61 | regression-proxy — `marksheet-university-consolidated` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 62 | regression-proxy — `56_table_indented_from_margin` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 63 | regression-proxy — `03_stamp_vertical_90deg` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 64 | regression-proxy — `marksheet-subject-left-marks-right` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 65 | regression-proxy — `311_fir_police_form` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 66 | regression-proxy — `74_balance_sheet_indented_subitems` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 67 | regression-proxy — `two-tables-stacked-with-no-gap` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 68 | regression-proxy — `301_lab_report_panel` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 69 | regression-proxy — `404_sudoku_grid` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 70 | regression-proxy — `390_wide_data_appendix` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 71 | regression-proxy — `eway-bill` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 72 | regression-proxy — `table-with-rotated-header` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 73 | regression-proxy — `13_stamp_non_english` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 74 | regression-proxy — `330_cad_drawing_sheet` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 75 | regression-proxy — `363_warranty_card` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 76 | regression-proxy — `314_tender_rfp_boq` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 77 | regression-proxy — `42_table_coloured_header_alternating_rows` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 78 | regression-proxy — `381_incident_report_timeline` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 79 | regression-proxy — `326_itr_computation` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 80 | regression-proxy — `72_bank_statement_no_rules_right_amounts` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 81 | regression-proxy — `01_stamp_rotated_15deg_upright` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 82 | regression-proxy — `306_clinical_protocol_synopsis` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 83 | regression-proxy — `375_attendance_register` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 84 | regression-proxy — `383_api_docs_page` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 85 | regression-proxy — `23_timetable_grid_txtpos` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 86 | regression-proxy — `403_crossword_puzzle` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 87 | regression-proxy — `344_customs_declaration` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 88 | regression-proxy — `300_prescription_rx` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 89 | regression-proxy — `372_timesheet_grid` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 90 | regression-proxy — `76_devanagari_table` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 91 | regression-proxy — `question-paper-marks-right-margin` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 92 | regression-proxy — `323_credit_card_statement` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | the document's current failing set contains nothing that was not already failing at that reference |
| 93 | page-count — `Prakashan_Print_Fidelity_Handbook` | fixer | **STILL-OPEN** | `ROW-RUNG-IS-THE-15NOV-REGRESSION-06DEC-fixer.md` | This is a pre-existing page-count mismatch that makes `rank.py` refuse at 239/243 |
| 94 | page-count — `itr-computation-with-slab-table` | fixer | **REFUTED-BY-MEASUREMENT** | `PAGE-COUNT-REFUSED-VERDICTS-PREDATE-THE-MERGE-03DEC-fixer.md` | Five of the eight now draw the source page count. They were refused on a `.docx` this code never touched. |
| 95 | page-count — `Account_Opening_Form_Fillable_filled` | fixer | **STILL-OPEN** | `ROW-RUNG-IS-THE-15NOV-REGRESSION-06DEC-fixer.md` | This is a pre-existing page-count mismatch that makes `rank.py` refuse at 239/243 |
| 96 | page-count — `041122-Account_Opening_Form` | fixer | **STILL-OPEN** | `ROW-RUNG-IS-THE-15NOV-REGRESSION-06DEC-fixer.md` | This is a pre-existing page-count mismatch that makes `rank.py` refuse at 239/243 |
| 97 | page-count — `05_round_company_seal_curved_text` | fixer | **REFUTED-BY-MEASUREMENT** | `PAGE-COUNT-REFUSED-VERDICTS-PREDATE-THE-MERGE-03DEC-fixer.md` | Five of the eight now draw the source page count. They were refused on a `.docx` this code never touched. |
| 98 | page-count — `350_question_paper` | fixer | **REFUTED-BY-MEASUREMENT** | `PAGE-COUNT-REFUSED-VERDICTS-PREDATE-THE-MERGE-03DEC-fixer.md` | Five of the eight now draw the source page count. They were refused on a `.docx` this code never touched. |
| 99 | page-count — `401_trifold_brochure` | fixer | **REFUTED-BY-MEASUREMENT** | `PAGE-COUNT-REFUSED-VERDICTS-PREDATE-THE-MERGE-03DEC-fixer.md` | Five of the eight now draw the source page count. They were refused on a `.docx` this code never touched. |
| 100 | page-count — `60_page_border` | fixer | **REFUTED-BY-MEASUREMENT** | `PAGE-COUNT-REFUSED-VERDICTS-PREDATE-THE-MERGE-03DEC-fixer.md` | Five of the eight now draw the source page count. They were refused on a `.docx` this code never touched. |
| 101 | carry-over — `the last run` | fixer | **REFUTED-BY-MEASUREMENT** | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` | 38 of the 67 "regressions" have lost nothing in Google - measured, and the work list is now 52, not 90 |

## 3. What closes each ALREADY-LANDED / REFUTED row — the single measurement

### ALREADY-LANDED (4 rows)

| row | the one measurement that closes it |
|--:|:--|
| 4, 5, 6 | The 06 Dec LANDED check inside each of the three named findings: the code is at HEAD (`TxtWriter.java:910-912` rightLines<10 floor + 0.25 ratio + `rightIsProse()`, gutter rule at `:769`), commit `627669db`, and the store shows `journal-2col-with-footnotes` 9/9, `66_two_col_footnotes_bottom` 9/9, `09_stamp_font_not_embedded` 9/9, 0 failed. Independently re-confirmed on 06 Dec by `ROW-RUNG-IS-THE-15NOV-REGRESSION-06DEC-fixer.md`: "The column fix in the prompt's queue is ALREADY in HEAD (`627669db`)". |
| 8 | The widget-appearance read (patch P1) is in the engine: `TXT-T12-TICK-IS-A-ZAPFDINGBATS-CODE-5DEC-fixer.md` measures engine `5f025c38` reading `/ZaDb 9 Tf (3) Tj` and writing the tick into the `.txt`, so the "words genuinely gone" defect is closed. Caveat: the archive states nothing about P2/P3/P4, and the residual `t01`/`t12` failure it produces is an instrument-policy conflict that belongs to the 04_chars_missing class. |

### REFUTED-BY-MEASUREMENT (63 rows)

| row(s) | the one measurement that closes it |
|:--|:--|
| 1 | `18-WHOLE-ROW-CHARGE-REFUTED-IN-GOOGLE-05DEC-fixer.md` — both arms of the charge diff built and measured in Google on the 15 documents the instrumented engine named: one clean, one broken, net zero. |
| 2 | `18-WHOLE-ROW-CHARGE-CORPUS-MEASURED-AND-REFUTED-06DEC-agent.md` — all 243 documents scored on engine `a2d2f9e350011f02`: 8 fixed, 6 regressed, `rank.py` published "REGRESSION: 1 document worse than baseline". |
| 3 | `18-WHOLE-ROW-CHARGE-CORPUS-PASS-235-OF-243-REFUTED-06DEC-relay.md` — 235-document pass: 42 improve, 6 worse (`marksheet-subject-left-marks-right` 10.71 to 17.93); engine reverted to `ef0f3dc7`. |
| 7 | `TXT-INDIC-CLUSTER-SPLIT-IS-A-ZERO-ADVANCE-MARK-04DEC-fixer.md` — the first version of the cluster-split patch measured 60.5 to 59.7 and was reverted as a refutation; the sibling finding shows the cut is a TxtWriter line break, not a `toLines` cut. |
| 40, 42, 48, 49, 51 | `04DEC-REGRESSION-LIST-IS-A-LIBREOFFICE-ARTIFACT-ELECTRICITY-BILL-47-47-1446-fixer.md` — these five were already CLEAN in Google on this engine (`electricity-bill` 47/47 at share5 36.78; `table-with-no-header-row` 47/47 at 46.58). A share5 rise of 20.5 points is compatible with 47/47. |
| 41, 43-47, 50, 52-92 (48 rows) | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` — `pending.py` gained `_google_before_rung()` and moved a row to the proxy list, not deleted it, when its current failing set contains nothing that was not already failing before the 27 Nov rung. 45 of 73 lost no Google check. |
| 94, 97, 98, 99, 100 | `PAGE-COUNT-REFUSED-VERDICTS-PREDATE-THE-MERGE-03DEC-fixer.md` — with the carrier merge in the corpus path, these five draw the source page count in LibreOffice (1/1 for the four one-pagers, `itr-computation` 1/1); every stored refusal predates the merge, so a gverify re-measure closes them. |
| 101 | `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` — the carry-over's "84 regressions are real work" is refuted for the 45 that lost no Google check. |

## 4. Where the archive contradicts itself

1. **Is the 15 Nov share5 rise real or an artefact?** `04DEC-REGRESSION-LIST-IS-A-LIBREOFFICE-ARTIFACT-...md` and `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` call it a proxy reading that closes the row; `ROW-RUNG-IS-THE-15NOV-REGRESSION-06DEC-fixer.md` (06 Dec) reproduces the baseline CSV exactly on this pod and says "the 84-document rise is a real engine regression, not a measurement artefact". Both are corpus measurements on the same tree, two days apart, and they answer different questions (renderer vs instrument). Rows 40-92 and row 101 depend on which reading governs.

2. **`table-with-no-header-row`: 47/47 or 46/47?** The 04 Dec artifact finding scores it 47/47 CLEAN; the same-day `18_displacement-THE-21-SOLO-DOCUMENTS-MEASURED-IN-GOOGLE-04DEC-fixer.md` records it at 46/47. One clean check is the difference between "closed" and "one away".

3. **Why the 8 page-count documents are refused.** `00_pA-01-PAGECOUNT-8-FOUR-MECHANISMS-01DEC.md` says the cause is a renderer limit ("a fit-reserve patch priced at 8.0 documents delivered 0") and that the extra page of `041122-Account_Opening_Form` carries 579 words; `00-page-count-ONE-CARRIER-PER-PAGE-PROVEN-ON-TWO-GOOGLE-RENDERS-03DEC-fixer.md` says the extra page is blank and the cause is the per-shape carrier paragraph, with the fix measured in Google. `PAGE-COUNT-REFUSALS-ONE-CAUSE-ZERO-BOTTOM-MARGIN-03DEC-agent.md` gives a third cause (zero bottom margin). Three mechanisms, one document set.

4. **Row 18 / row 23.** `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md` records that its own count-based cross-check calls `79_inr_indian_digit_grouping_table`, `payslip-label-left-amount-right` and `balance-sheet-and-profit-loss` neutral rather than worse, and that the shipped rule "errs toward keeping work". Row 18 is therefore held open by a decision, not by a measurement.

## 5. Rows the archive does not settle

Rows 18 and 25 are the only two rows with no per-document measurement anywhere in the archive (no gverify record, no census line); they are marked STILL-OPEN on the strength of the class-level rule in `REGRESSION-LIST-62PCT-IS-PROXY-04DEC-fixer.md`, not on a measurement of the document itself.
