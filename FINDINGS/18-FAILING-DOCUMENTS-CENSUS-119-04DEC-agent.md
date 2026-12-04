# Documents whose latest gverify verdict fails `18_displacement`

Read from `benchmarks/gverify/*.json` (one record per document, 244 records). `n_out/budget` and `worst pt` are per the first failing page; `median pt` is the document-level `med_dy`. Engine `ffc0602ac3221d26` is the tree at HEAD; `e2e92d44fae74de4` is older.

| document | checks failed | n_out/budget | worst pt | median pt | engine |
|---|---|---:|---:|---:|---|
| `303_discharge_summary` | 1: `18_displacement` | 4/3 | 3.1 | 0.9 | `ffc0602ac3221d26` |
| `306_clinical_protocol_synopsis` | 1: `18_displacement` | 36/4 | 6.6 | -0.4 | `ffc0602ac3221d26` |
| `320_balance_sheet_statutory` | 1: `18_displacement` | 54/4 | 16.2 | 7.2 | `ffc0602ac3221d26` |
| `325_demat_holdings_statement` | 1: `18_displacement` | 40/5 | 7.9 | 2.2 | `ffc0602ac3221d26` |
| `335_msds_safety_data_sheet` | 1: `18_displacement` | 8/3 | 3.1 | 0.5 | `ffc0602ac3221d26` |
| `340_bill_of_lading` | 1: `18_displacement` | 33/3 | 5.6 | -4.2 | `ffc0602ac3221d26` |
| `341_shipping_manifest` | 1: `18_displacement` | 194/16 | 21.4 | 2.4 | `ffc0602ac3221d26` |
| `342_packing_list` | 1: `18_displacement` | 10/3 | 3.0 | 0.4 | `ffc0602ac3221d26` |
| `343_air_waybill` | 1: `18_displacement` | 8/2 | 3.2 | 0.5 | `ffc0602ac3221d26` |
| `363_warranty_card` | 1: `18_displacement` | 11/2 | 3.4 | 0.4 | `ffc0602ac3221d26` |
| `403_crossword_puzzle` | 1: `18_displacement` | 14/2 | 10.6 | -7.7 | `ffc0602ac3221d26` |
| `70_magazine_drop_cap_photo_caption` | 1: `18_displacement` | 6/2 | 3.1 | 2.9 | `ffc0602ac3221d26` |
| `71_invoice_space_aligned_no_rules` | 1: `18_displacement` | 34/4 | 26.3 | 2.9 | `ffc0602ac3221d26` |
| `72_bank_statement_no_rules_right_amounts` | 1: `18_displacement` | 7/4 | 3.5 | -1.0 | `ffc0602ac3221d26` |
| `74_balance_sheet_indented_subitems` | 1: `18_displacement` | 15/3 | 4.6 | 1.5 | `ffc0602ac3221d26` |
| `bus-timetable-station-left-times-right` | 1: `18_displacement` | 155/9 | 5.9 | 4.2 | `ffc0602ac3221d26` |
| `eway-bill` | 1: `18_displacement` | 67/7 | 4.7 | -2.7 | `ffc0602ac3221d26` |
| `gst-invoice-3line-items` | 1: `18_displacement` | 53/6 | 2.9 | -1.9 | `ffc0602ac3221d26` |
| `landscape-page-inside-portrait-document` | 1: `18_displacement` | 24/5 | 3.1 | -1.6 | `ffc0602ac3221d26` |
| `legal-pleading-us-01` | 1: `18_displacement` | 12/3 | 5.4 | 2.0 | `ffc0602ac3221d26` |
| `marksheet-university-consolidated` | 1: `18_displacement` | 16/9 | 2.6 | -0.6 | `ffc0602ac3221d26` |
| `price-list-2col-dense-right-aligned` | 1: `18_displacement` | 218/13 | 8.8 | 5.8 | `ffc0602ac3221d26` |
| `table-inside-two-column-page` | 1: `18_displacement` | 46/4 | 69.2 | 8.0 | `ffc0602ac3221d26` |
| `two-tables-stacked-with-no-gap` | 1: `18_displacement` | 5/4 | 2.9 | -1.2 | `ffc0602ac3221d26` |
| `22_invoice_four_columns_txtpos` | 2: `18_displacement`, `46_text_crossing_rule` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `23_timetable_grid_txtpos` | 2: `18_displacement`, `59_shape_anchor` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `300_prescription_rx` | 2: `18_displacement`, `59_shape_anchor` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `301_lab_report_panel` | 2: `18_displacement`, `60_text_column_right_edge` | 37/5 | 8.8 | 1.6 | `ffc0602ac3221d26` |
| `30_mixed_font_sizes_one_baseline_txtpos` | 2: `18_displacement`, `59_shape_anchor` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `351_omr_answer_sheet` | 2: `18_displacement`, `59_shape_anchor` | 63/4 | 5.6 | 3.7 | `ffc0602ac3221d26` |
| `35_four_typefaces_one_page` | 2: `18_displacement`, `59_shape_anchor` | 5/3 | 3.3 | 1.8 | `ffc0602ac3221d26` |
| `372_timesheet_grid` | 2: `18_displacement`, `59_shape_anchor` | 36/4 | 3.6 | -2.9 | `ffc0602ac3221d26` |
| `393_spectrum_peak_table` | 2: `18_displacement`, `59_shape_anchor` | 5/2 | 3.3 | -1.3 | `ffc0602ac3221d26` |
| `412_page_labels_roman` | 2: `18_displacement`, `27_text_off_page` | 12/2 | 61.1 | -61.0 | `ffc0602ac3221d26` |
| `416_many_tiny_pages` | 2: `18_displacement`, `27_text_off_page` | not stated | 89.1 | -89.0 | `e2e92d44fae74de4` |
| `42_table_coloured_header_alternating_rows` | 2: `18_displacement`, `59_shape_anchor` | 6/4 | 4.1 | 2.1 | `ffc0602ac3221d26` |
| `52_one_cm_margin_wide_body` | 2: `18_displacement`, `59_shape_anchor` | 3/2 | 3.4 | 0.4 | `ffc0602ac3221d26` |
| `56_table_indented_from_margin` | 2: `18_displacement`, `59_shape_anchor` | 45/3 | 9.9 | -7.0 | `ffc0602ac3221d26` |
| `59_landscape_mixed_portrait` | 2: `18_displacement`, `59_shape_anchor` | 13/2 | 4.2 | -1.3 | `ffc0602ac3221d26` |
| `68_journal_wide_table_spanning` | 2: `18_displacement`, `59_shape_anchor` | 61/4 | 35.5 | -32.6 | `ffc0602ac3221d26` |
| `balance-sheet-and-profit-loss` | 2: `18_displacement`, `27_text_off_page` | 87/5 | 160.0 | -15.9 | `ffc0602ac3221d26` |
| `balance-sheet-two-columns-of-figures` | 2: `18_displacement`, `60_text_column_right_edge` | 10/5 | 4.0 | -0.5 | `ffc0602ac3221d26` |
| `bank-statement-horizontal-rules-only` | 2: `18_displacement`, `45_char_accuracy` | 172/10 | 107.3 | 9.3 | `ffc0602ac3221d26` |
| `boq-horizontal-rules-only` | 2: `18_displacement`, `45_char_accuracy` | 114/8 | 8.9 | 4.4 | `ffc0602ac3221d26` |
| `brochure-3col-with-sidebar-box` | 2: `18_displacement`, `59_shape_anchor` | 13/5 | 4.1 | 0.9 | `ffc0602ac3221d26` |
| `checkbox-ticked-06` | 2: `18_displacement`, `59_shape_anchor` | 10/3 | 6.6 | 2.2 | `ffc0602ac3221d26` |
| `marksheet-subject-left-marks-right` | 2: `18_displacement`, `46_text_crossing_rule` | 91/6 | 4.8 | -3.2 | `ffc0602ac3221d26` |
| `price-list-right-aligned-amounts` | 2: `18_displacement`, `53_embedded_faces` | not stated | 8.1 | 4.3 | `e2e92d44fae74de4` |
| `question-paper-marks-right-margin` | 2: `18_displacement`, `60_text_column_right_edge` | not stated | 4.9 | 2.6 | `e2e92d44fae74de4` |
| `salary-slip-corporate` | 2: `18_displacement`, `53_embedded_faces` | 16/8 | 5.0 | 0.5 | `ffc0602ac3221d26` |
| `333_datasheet_spec_tables` | 3: `18_displacement`, `59_shape_anchor`, `66_table_cell_width` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `360_restaurant_menu` | 3: `18_displacement`, `43_within_10pt_x`, `47_margins` | 62/4 | 29.1 | -4.1 | `ffc0602ac3221d26` |
| `364_event_ticket` | 3: `04_chars_missing`, `18_displacement`, `45_char_accuracy` | 4/2 | 3.2 | -1.3 | `ffc0602ac3221d26` |
| `374_org_chart` | 3: `18_displacement`, `26_text_overlap`, `59_shape_anchor` | 10/2 | 11.0 | 0.1 | `ffc0602ac3221d26` |
| `381_incident_report_timeline` | 3: `04_chars_missing`, `18_displacement`, `59_shape_anchor` | 36/4 | 8.0 | 3.5 | `ffc0602ac3221d26` |
| `57_centred_title_page_left_body_pages` | 3: `18_displacement`, `27_text_off_page`, `44_header_footer` | 15/2 | 69.4 | -34.0 | `ffc0602ac3221d26` |
| `64_newspaper_uneven_columns_ad_boxes` | 3: `18_displacement`, `23_line_pitch`, `26_text_overlap` | 68/4 | 58.6 | -23.7 | `ffc0602ac3221d26` |
| `76_devanagari_table` | 3: `18_displacement`, `34a_span_size_match`, `47_margins` | 42/4 | 10.2 | 7.4 | `ffc0602ac3221d26` |
| `form16-part-b` | 3: `04_chars_missing`, `18_displacement`, `27_text_off_page` | 59/3 | 160.0 | -0.7 | `ffc0602ac3221d26` |
| `journal-2col-with-footnotes` | 3: `18_displacement`, `26_text_overlap`, `37_super_subscript` | 5/4 | 2.8 | 2.6 | `ffc0602ac3221d26` |
| `legal-indian-court-03` | 3: `18_displacement`, `27_text_off_page`, `44_header_footer` | 59/4 | 41.2 | 0.8 | `ffc0602ac3221d26` |
| `newsletter-3col-header-footer` | 3: `18_displacement`, `26_text_overlap`, `59_shape_anchor` | 18/7 | 26.5 | 1.2 | `ffc0602ac3221d26` |
| `payslip-label-left-amount-right` | 3: `18_displacement`, `46_text_crossing_rule`, `53_embedded_faces` | not stated | 3.0 | -0.4 | `e2e92d44fae74de4` |
| `property-tax-receipt` | 3: `04_chars_missing`, `13_text_colours`, `18_displacement` | 8/6 | 2.9 | 0.1 | `ffc0602ac3221d26` |
| `25_signature_block_underscores_txtpos` | 4: `04_chars_missing`, `18_displacement`, `45_char_accuracy`, `60_text_column_right_edge` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `311_fir_police_form` | 4: `04_chars_missing`, `18_displacement`, `45_char_accuracy`, `60_text_column_right_edge` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `314_tender_rfp_boq` | 4: `18_displacement`, `42_justification_edges`, `59_shape_anchor`, `63_table_rows` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `324_loan_amortisation_schedule` | 4: `18_displacement`, `27_text_off_page`, `59_shape_anchor`, `61_blank_not_filled` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `326_itr_computation` | 4: `18_displacement`, `59_shape_anchor`, `60_text_column_right_edge`, `63_table_rows` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `330_cad_drawing_sheet` | 4: `04_chars_missing`, `18_displacement`, `45_char_accuracy`, `47_margins` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `344_customs_declaration` | 4: `04_chars_missing`, `13_text_colours`, `18_displacement`, `60_text_column_right_edge` | 61/4 | 4.4 | -3.8 | `ffc0602ac3221d26` |
| `373_leave_application_form` | 4: `18_displacement`, `23_line_pitch`, `59_shape_anchor`, `60_text_column_right_edge` | 30/2 | 11.3 | -8.4 | `ffc0602ac3221d26` |
| `375_attendance_register` | 4: `18_displacement`, `43_within_10pt_x`, `47_margins`, `59_shape_anchor` | 177/23 | 4.0 | -0.2 | `ffc0602ac3221d26` |
| `404_sudoku_grid` | 4: `18_displacement`, `23_line_pitch`, `47_margins`, `59_shape_anchor` | 15/2 | 8.9 | -0.0 | `ffc0602ac3221d26` |
| `405_sheet_music_lyrics` | 4: `18_displacement`, `45_char_accuracy`, `46_text_crossing_rule`, `60_text_column_right_edge` | 17/2 | 5.7 | 2.3 | `ffc0602ac3221d26` |
| `406_passport_mrz_page` | 4: `18_displacement`, `26_text_overlap`, `59_shape_anchor`, `60_text_column_right_edge` | 24/2 | 8.9 | -5.9 | `ffc0602ac3221d26` |
| `40_devanagari_shaping_font` | 4: `18_displacement`, `34a_span_size_match`, `38_list_markers`, `47_margins` | 15/3 | 5.0 | 0.8 | `ffc0602ac3221d26` |
| `417_rotate180_and_mirrored` | 4: `04_chars_missing`, `17_matched_runs`, `18_displacement`, `27_text_off_page` | 3/2 | 60.9 | 0.3 | `ffc0602ac3221d26` |
| `58_header_rule_footer_rule` | 4: `04_chars_missing`, `18_displacement`, `27_text_off_page`, `44_header_footer` | 9/2 | 47.2 | 0.1 | `ffc0602ac3221d26` |
| `602_bookmarked_annual_report` | 4: `04_chars_missing`, `18_displacement`, `27_text_off_page`, `52_outline` | 20/2 | 144.1 | -69.2 | `ffc0602ac3221d26` |
| `75_merged_header_cell_three_columns` | 4: `18_displacement`, `59_shape_anchor`, `64_table_span_across`, `65_table_span_down` | 37/3 | 7.2 | 4.2 | `ffc0602ac3221d26` |
| `checkbox-acroform-08` | 4: `18_displacement`, `47_margins`, `51_field_values`, `59_shape_anchor` | 32/2 | 124.2 | 33.7 | `ffc0602ac3221d26` |
| `delivery-challan` | 4: `04_chars_missing`, `13_text_colours`, `18_displacement`, `26_text_overlap` | 6/5 | 2.8 | 0.7 | `ffc0602ac3221d26` |
| `legal-pleading-us-02` | 4: `04_chars_missing`, `18_displacement`, `27_text_off_page`, `45_char_accuracy` | 43/3 | 75.3 | 0.9 | `ffc0602ac3221d26` |
| `newspaper-2col-fullwidth-headline` | 4: `04_chars_missing`, `18_displacement`, `26_text_overlap`, `45_char_accuracy` | 55/4 | 5.1 | 4.6 | `ffc0602ac3221d26` |
| `very-long-single-column-table` | 4: `04_chars_missing`, `18_displacement`, `27_text_off_page`, `44_header_footer` | not stated | 650.5 | -3.0 | `e2e92d44fae74de4` |
| `01_stamp_rotated_15deg_upright` | 5: `04_chars_missing`, `13_text_colours`, `18_displacement`, `35_rotation`, `59_shape_anchor` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `332_bom_on_drawing` | 5: `18_displacement`, `26_text_overlap`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `353_admit_card` | 5: `04_chars_missing`, `18_displacement`, `26_text_overlap`, `44_header_footer`, `59_shape_anchor` | 23/3 | 5.6 | -3.5 | `ffc0602ac3221d26` |
| `601_fillable_admission_form` | 5: `04_chars_missing`, `18_displacement`, `51_field_values`, `53_embedded_faces`, `59_shape_anchor` | 21/2 | 238.3 | 25.9 | `ffc0602ac3221d26` |
| `bank-statement-5-pages` | 5: `18_displacement`, `25_invisible_text`, `27_text_off_page`, `44_header_footer`, `59_shape_anchor` | 460/6 | 350.0 | -54.6 | `ffc0602ac3221d26` |
| `gst-invoice-multipage-item-table` | 5: `18_displacement`, `25_invisible_text`, `26_text_overlap`, `27_text_off_page`, `44_header_footer` | 256/6 | 164.6 | -52.2 | `ffc0602ac3221d26` |
| `mutual-fund-statement` | 5: `18_displacement`, `25_invisible_text`, `27_text_off_page`, `59_shape_anchor`, `66_table_cell_width` | 138/9 | 123.0 | 0.2 | `ffc0602ac3221d26` |
| `script-bengali-02` | 5: `05_chars_extra`, `17_matched_runs`, `18_displacement`, `43_within_10pt_x`, `47_margins` | not stated | 5.7 | 2.3 | `e2e92d44fae74de4` |
| `script-mixed-indian-07` | 5: `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `44_header_footer` | not stated | 6.1 | 4.7 | `e2e92d44fae74de4` |
| `table-across-page-break-repeated-header` | 5: `04_chars_missing`, `18_displacement`, `27_text_off_page`, `44_header_footer`, `60_text_column_right_edge` | not stated | 399.6 | -38.4 | `e2e92d44fae74de4` |
| `04_stamp_180deg_upside_down` | 6: `04_chars_missing`, `13_text_colours`, `18_displacement`, `35_rotation`, `59_shape_anchor`, `60_text_column_right_edge` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `383_api_docs_page` | 6: `04_chars_missing`, `18_displacement`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge`, `66_table_cell_width` | 24/3 | 5.4 | 2.3 | `ffc0602ac3221d26` |
| `600_reviewed_invoice_with_annotations` | 6: `05_chars_extra`, `18_displacement`, `32_stroke_lines`, `50_annotation_text`, `59_shape_anchor`, `62_table_columns` | 56/3 | 61.1 | 37.6 | `ffc0602ac3221d26` |
| `gst-invoice-horizontal-rules-only` | 6: `04_chars_missing`, `18_displacement`, `26_text_overlap`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` | 58/4 | 6.9 | 4.3 | `ffc0602ac3221d26` |
| `03_stamp_vertical_90deg` | 7: `04_chars_missing`, `13_text_colours`, `18_displacement`, `35_rotation`, `59_shape_anchor`, `62_table_columns`, `63_table_rows` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `07_stamp_over_table` | 7: `04_chars_missing`, `13_text_colours`, `18_displacement`, `26_text_overlap`, `35_rotation`, `43_within_10pt_x`, `47_margins` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `13_stamp_non_english` | 7: `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `35_rotation`, `45_char_accuracy`, `59_shape_anchor` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `323_credit_card_statement` | 7: `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `45_char_accuracy`, `60_text_column_right_edge`, `66_table_cell_width` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `77_arabic_rtl_document` | 7: `17_matched_runs`, `18_displacement`, `26_text_overlap`, `43_within_10pt_x`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge` | 12/2 | 34.3 | 11.1 | `ffc0602ac3221d26` |
| `78_mixed_english_devanagari_line` | 7: `05_chars_extra`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` | 20/2 | 8.0 | 4.2 | `ffc0602ac3221d26` |
| `80_gstin_pan_cin_ifsc_table` | 7: `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor` | 54/4 | 24.6 | -12.3 | `ffc0602ac3221d26` |
| `one-page-rotated-180-degrees` | 7: `04_chars_missing`, `18_displacement`, `27_text_off_page`, `43_within_10pt_x`, `60_text_column_right_edge`, `62_table_columns`, `63_table_rows` | not stated | 201.2 | -1.1 | `e2e92d44fae74de4` |
| `script-kannada-05` | 7: `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `45_char_accuracy`, `47_margins`, `59_shape_anchor` | not stated | 4.9 | 0.9 | `e2e92d44fae74de4` |
| `318_court_summons_form` | 8: `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `322_mutual_fund_factsheet` | 8: `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` | not stated | not stated | not stated | `ffc0602ac3221d26` |
| `academic-paper-ieee-2col-abstract` | 8: `04_chars_missing`, `17_matched_runs`, `18_displacement`, `27_text_off_page`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` | 62/4 | 60.0 | -58.4 | `ffc0602ac3221d26` |
| `eq-fraction-03` | 9: `17_matched_runs`, `18_displacement`, `23_line_pitch`, `26_text_overlap`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` | 37/7 | 65.1 | 2.3 | `ffc0602ac3221d26` |
| `eq-display-02` | 10: `04_chars_missing`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` | 29/7 | 78.2 | 1.7 | `ffc0602ac3221d26` |
| `eq-inline-01` | 11: `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `46_text_crossing_rule`, `47_margins`, `60_text_column_right_edge` | 41/11 | 9.7 | 2.6 | `ffc0602ac3221d26` |
| `script-tamil-01` | 11: `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `38_list_markers`, `43_within_10pt_x`, `47_margins`, `53_embedded_faces`, `59_shape_anchor`, `60_text_column_right_edge` | not stated | 288.9 | 9.3 | `e2e92d44fae74de4` |
| `eq-integral-04` | 12: `04_chars_missing`, `05_chars_extra`, `10_font_sizes`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` | 67/9 | 5.8 | 3.1 | `ffc0602ac3221d26` |
| `eq-matrix-05` | 12: `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `26_text_overlap`, `34c_span_weight_match`, `38_list_markers`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` | 82/7 | 302.0 | 5.6 | `ffc0602ac3221d26` |
| `eq-mixed-06` | 12: `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `46_text_crossing_rule`, `47_margins`, `60_text_column_right_edge` | 89/10 | 309.2 | 3.1 | `ffc0602ac3221d26` |

Total 119 documents.