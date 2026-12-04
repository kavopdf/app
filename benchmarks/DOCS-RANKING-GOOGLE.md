# Documents, ranked by how close they are to clean — GOOGLE's measurements

**This file is a BUILD PRODUCT.** Generated from `benchmarks/gverify/` by `docs-rank.py`. Never edit it by hand — `docs-rank.py --check` fails the moment the committed table stops matching the store, and `health.py` runs that check every pass.

Every number here is read out of the store at generation time. `docs-rank.py --verify` re-derives all of it and compares this file against that derivation line by line.

    documents in the store   244
    clean, every check       60
    failing at least one     173
    not scored (page count)  8
    on another engine        3   <- their verdict is not this engine's
    engine                   e2e92d44fae74de4

## Distance to clean

A document with one check left is finished outright by one class fix. This is the cheapest work on the board, and it is the only place a fix shows up before the clean count moves: clearing a class pushes documents down this table.

| checks left | documents |
|---:|---:|
| 1 | 30 |
| 2 | 41 |
| 3 | 20 |
| 4 | 30 |
| 5 | 17 |
| 6 | 8 |
| 7 | 12 |
| 8 | 5 |
| 9 | 4 |
| 10 | 1 |
| 11 | 2 |
| 12 | 3 |

## Every failing document, cheapest first

| document | checks left | which checks |
|---|---:|---|
| `303_discharge_summary` | **1** | `18_displacement` |
| `306_clinical_protocol_synopsis` | **1** | `18_displacement` |
| `313_power_of_attorney` | **1** | `60_text_column_right_edge` |
| `320_balance_sheet_statutory` | **1** | `18_displacement` |
| `321_auditors_report` | **1** | `60_text_column_right_edge` |
| `325_demat_holdings_statement` | **1** | `18_displacement` |
| `33_sans_nondefault_body` | **1** | `46_text_crossing_rule` |
| `341_shipping_manifest` | **1** | `18_displacement` |
| `342_packing_list` | **1** | `18_displacement` |
| `380_runbook_terminal_output` | **1** | `47_margins` |
| `392_statistical_console_output` | **1** | `47_margins` |
| `403_crossword_puzzle` | **1** | `18_displacement` |
| `407_id_card_front_back` | **1** | `32_stroke_lines` |
| `70_magazine_drop_cap_photo_caption` | **1** | `18_displacement` |
| `71_invoice_space_aligned_no_rules` | **1** | `18_displacement` |
| `72_bank_statement_no_rules_right_amounts` | **1** | `18_displacement` |
| `74_balance_sheet_indented_subitems` | **1** | `18_displacement` |
| `79_inr_indian_digit_grouping_table` | **1** | `59_shape_anchor` |
| `bus-timetable-station-left-times-right` | **1** | `18_displacement` |
| `eway-bill` | **1** | `18_displacement` |
| `gst-invoice-3line-items` | **1** | `18_displacement` |
| `invoice-line-items-qty-rate-amount` | **1** | `26_text_overlap` |
| `landscape-page-inside-portrait-document` | **1** | `18_displacement` |
| `legal-pleading-us-01` | **1** | `18_displacement` |
| `marksheet-university-consolidated` | **1** | `18_displacement` |
| `price-list-2col-dense-right-aligned` | **1** | `18_displacement` |
| `purchase-order` | **1** | `26_text_overlap` |
| `table-inside-two-column-page` | **1** | `18_displacement` |
| `table-with-no-header-row` | **1** | `18_displacement` |
| `two-tables-stacked-with-no-gap` | **1** | `18_displacement` |
| `12_stamp_across_page_break` | **2** | `05_chars_extra`, `27_text_off_page` |
| `21_form_labels_x60_values_x300_txtpos` | **2** | `43_within_10pt_x`, `47_margins` |
| `22_invoice_four_columns_txtpos` | **2** | `18_displacement`, `46_text_crossing_rule` |
| `23_timetable_grid_txtpos` | **2** | `18_displacement`, `59_shape_anchor` |
| `300_prescription_rx` | **2** | `18_displacement`, `59_shape_anchor` |
| `301_lab_report_panel` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `30_mixed_font_sizes_one_baseline_txtpos` | **2** | `18_displacement`, `59_shape_anchor` |
| `317_rti_response` | **2** | `47_margins`, `60_text_column_right_edge` |
| `335_msds_safety_data_sheet` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `340_bill_of_lading` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `343_air_waybill` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `351_omr_answer_sheet` | **2** | `18_displacement`, `59_shape_anchor` |
| `35_four_typefaces_one_page` | **2** | `18_displacement`, `59_shape_anchor` |
| `363_warranty_card` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `365_recipe_card` | **2** | `47_margins`, `60_text_column_right_edge` |
| `372_timesheet_grid` | **2** | `18_displacement`, `59_shape_anchor` |
| `393_spectrum_peak_table` | **2** | `18_displacement`, `59_shape_anchor` |
| `411_nested_xobject_transforms` | **2** | `04_chars_missing`, `17_matched_runs` |
| `412_page_labels_roman` | **2** | `18_displacement`, `27_text_off_page` |
| `416_many_tiny_pages` | **2** | `18_displacement`, `27_text_off_page` |
| `42_table_coloured_header_alternating_rows` | **2** | `18_displacement`, `59_shape_anchor` |
| `44_coloured_underlined_hyperlinks` | **2** | `40_link_targets`, `46_text_crossing_rule` |
| `52_one_cm_margin_wide_body` | **2** | `18_displacement`, `59_shape_anchor` |
| `56_table_indented_from_margin` | **2** | `18_displacement`, `59_shape_anchor` |
| `59_landscape_mixed_portrait` | **2** | `18_displacement`, `59_shape_anchor` |
| `68_journal_wide_table_spanning` | **2** | `18_displacement`, `59_shape_anchor` |
| `balance-sheet-and-profit-loss` | **2** | `18_displacement`, `27_text_off_page` |
| `balance-sheet-two-columns-of-figures` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `bank-statement-horizontal-rules-only` | **2** | `18_displacement`, `45_char_accuracy` |
| `boq-horizontal-rules-only` | **2** | `18_displacement`, `45_char_accuracy` |
| `boq-tender-bill-of-quantities` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `brochure-3col-with-sidebar-box` | **2** | `18_displacement`, `59_shape_anchor` |
| `checkbox-ticked-06` | **2** | `18_displacement`, `59_shape_anchor` |
| `gst-invoice-with-qr-code` | **2** | `26_text_overlap`, `66_table_cell_width` |
| `hand-note-mixed-03` | **2** | `45_char_accuracy`, `61_blank_not_filled` |
| `hand-note-stamp-04` | **2** | `45_char_accuracy`, `61_blank_not_filled` |
| `marksheet-subject-left-marks-right` | **2** | `18_displacement`, `46_text_crossing_rule` |
| `price-list-right-aligned-amounts` | **2** | `18_displacement`, `53_embedded_faces` |
| `question-paper-marks-right-margin` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `salary-slip-corporate` | **2** | `18_displacement`, `53_embedded_faces` |
| `table-of-contents-dot-leaders` | **2** | `47_margins`, `60_text_column_right_edge` |
| `28_value_overflows_cell_txtpos` | **3** | `43_within_10pt_x`, `47_margins`, `59_shape_anchor` |
| `310_court_judgment` | **3** | `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` |
| `324_loan_amortisation_schedule` | **3** | `18_displacement`, `27_text_off_page`, `59_shape_anchor` |
| `333_datasheet_spec_tables` | **3** | `18_displacement`, `59_shape_anchor`, `66_table_cell_width` |
| `360_restaurant_menu` | **3** | `18_displacement`, `43_within_10pt_x`, `47_margins` |
| `364_event_ticket` | **3** | `04_chars_missing`, `18_displacement`, `45_char_accuracy` |
| `374_org_chart` | **3** | `18_displacement`, `26_text_overlap`, `59_shape_anchor` |
| `38_faux_bold_italic_synthesised` | **3** | `04_chars_missing`, `46_text_crossing_rule`, `60_text_column_right_edge` |
| `390_wide_data_appendix` | **3** | `47_margins`, `59_shape_anchor`, `66_table_cell_width` |
| `39_small_caps_letter_spacing` | **3** | `26_text_overlap`, `43_within_10pt_x`, `47_margins` |
| `57_centred_title_page_left_body_pages` | **3** | `18_displacement`, `27_text_off_page`, `44_header_footer` |
| `64_newspaper_uneven_columns_ad_boxes` | **3** | `18_displacement`, `23_line_pitch`, `26_text_overlap` |
| `76_devanagari_table` | **3** | `18_displacement`, `34a_span_size_match`, `47_margins` |
| `form16-part-b` | **3** | `04_chars_missing`, `18_displacement`, `27_text_off_page` |
| `journal-2col-with-footnotes` | **3** | `18_displacement`, `26_text_overlap`, `37_super_subscript` |
| `legal-indian-court-03` | **3** | `18_displacement`, `27_text_off_page`, `44_header_footer` |
| `newsletter-3col-header-footer` | **3** | `18_displacement`, `26_text_overlap`, `59_shape_anchor` |
| `payslip-label-left-amount-right` | **3** | `18_displacement`, `46_text_crossing_rule`, `53_embedded_faces` |
| `property-tax-receipt` | **3** | `04_chars_missing`, `13_text_colours`, `18_displacement` |
| `text-held-twice-shadow-text` | **3** | `13_text_colours`, `25_invisible_text`, `60_text_column_right_edge` |
| `02_stamp_rotated_15deg_upleft` | **4** | `04_chars_missing`, `13_text_colours`, `35_rotation`, `46_text_crossing_rule` |
| `06_rect_paid_stamp_red_transparent` | **4** | `04_chars_missing`, `13_text_colours`, `35_rotation`, `46_text_crossing_rule` |
| `09_stamp_font_not_embedded` | **4** | `04_chars_missing`, `13_text_colours`, `35_rotation`, `59_shape_anchor` |
| `20_numbered_list_separate_column_txtpos` | **4** | `04_chars_missing`, `17_matched_runs`, `44_header_footer`, `45_char_accuracy` |
| `25_signature_block_underscores_txtpos` | **4** | `04_chars_missing`, `18_displacement`, `45_char_accuracy`, `60_text_column_right_edge` |
| `311_fir_police_form` | **4** | `04_chars_missing`, `18_displacement`, `45_char_accuracy`, `60_text_column_right_edge` |
| `312_affidavit_stamp_paper` | **4** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `60_text_column_right_edge` |
| `326_itr_computation` | **4** | `18_displacement`, `59_shape_anchor`, `60_text_column_right_edge`, `63_table_rows` |
| `330_cad_drawing_sheet` | **4** | `04_chars_missing`, `18_displacement`, `45_char_accuracy`, `47_margins` |
| `344_customs_declaration` | **4** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `60_text_column_right_edge` |
| `373_leave_application_form` | **4** | `18_displacement`, `23_line_pitch`, `59_shape_anchor`, `60_text_column_right_edge` |
| `375_attendance_register` | **4** | `18_displacement`, `43_within_10pt_x`, `47_margins`, `59_shape_anchor` |
| `381_incident_report_timeline` | **4** | `04_chars_missing`, `18_displacement`, `59_shape_anchor`, `60_text_column_right_edge` |
| `404_sudoku_grid` | **4** | `18_displacement`, `23_line_pitch`, `47_margins`, `59_shape_anchor` |
| `405_sheet_music_lyrics` | **4** | `18_displacement`, `45_char_accuracy`, `46_text_crossing_rule`, `60_text_column_right_edge` |
| `406_passport_mrz_page` | **4** | `18_displacement`, `26_text_overlap`, `59_shape_anchor`, `60_text_column_right_edge` |
| `40_devanagari_shaping_font` | **4** | `18_displacement`, `34a_span_size_match`, `38_list_markers`, `47_margins` |
| `417_rotate180_and_mirrored` | **4** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `27_text_off_page` |
| `43_red_stamp_over_black_text` | **4** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `35_rotation` |
| `58_header_rule_footer_rule` | **4** | `04_chars_missing`, `18_displacement`, `27_text_off_page`, `44_header_footer` |
| `602_bookmarked_annual_report` | **4** | `04_chars_missing`, `18_displacement`, `27_text_off_page`, `52_outline` |
| `75_merged_header_cell_three_columns` | **4** | `18_displacement`, `59_shape_anchor`, `64_table_span_across`, `65_table_span_down` |
| `admit-card` | **4** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `45_char_accuracy` |
| `checkbox-acroform-08` | **4** | `18_displacement`, `47_margins`, `51_field_values`, `59_shape_anchor` |
| `delivery-challan` | **4** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `26_text_overlap` |
| `legal-pleading-us-02` | **4** | `04_chars_missing`, `18_displacement`, `27_text_off_page`, `45_char_accuracy` |
| `newspaper-2col-fullwidth-headline` | **4** | `04_chars_missing`, `18_displacement`, `26_text_overlap`, `45_char_accuracy` |
| `script-malayalam-06` | **4** | `05_chars_extra`, `17_matched_runs`, `47_margins`, `60_text_column_right_edge` |
| `table-with-rotated-header` | **4** | `04_chars_missing`, `45_char_accuracy`, `47_margins`, `59_shape_anchor` |
| `very-long-single-column-table` | **4** | `04_chars_missing`, `18_displacement`, `27_text_off_page`, `44_header_footer` |
| `01_stamp_rotated_15deg_upright` | **5** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `35_rotation`, `59_shape_anchor` |
| `11_stamp_with_signature_image` | **5** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `35_rotation`, `45_char_accuracy` |
| `14_stamp_chars_positioned_td` | **5** | `04_chars_missing`, `13_text_colours`, `45_char_accuracy`, `46_text_crossing_rule`, `60_text_column_right_edge` |
| `305_vaccination_certificate` | **5** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `43_within_10pt_x`, `45_char_accuracy` |
| `314_tender_rfp_boq` | **5** | `18_displacement`, `42_justification_edges`, `59_shape_anchor`, `60_text_column_right_edge`, `63_table_rows` |
| `332_bom_on_drawing` | **5** | `18_displacement`, `26_text_overlap`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge` |
| `352_certificate_ornate_border` | **5** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `45_char_accuracy`, `60_text_column_right_edge` |
| `353_admit_card` | **5** | `04_chars_missing`, `18_displacement`, `26_text_overlap`, `44_header_footer`, `59_shape_anchor` |
| `601_fillable_admission_form` | **5** | `04_chars_missing`, `18_displacement`, `51_field_values`, `53_embedded_faces`, `59_shape_anchor` |
| `66_two_col_footnotes_bottom` | **5** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `44_header_footer`, `45_char_accuracy` |
| `bank-statement-5-pages` | **5** | `18_displacement`, `25_invisible_text`, `27_text_off_page`, `44_header_footer`, `59_shape_anchor` |
| `gst-invoice-multipage-item-table` | **5** | `18_displacement`, `25_invisible_text`, `26_text_overlap`, `27_text_off_page`, `44_header_footer` |
| `legal-lineno-table-04` | **5** | `04_chars_missing`, `17_matched_runs`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `mutual-fund-statement` | **5** | `18_displacement`, `25_invisible_text`, `27_text_off_page`, `59_shape_anchor`, `66_table_cell_width` |
| `script-bengali-02` | **5** | `05_chars_extra`, `17_matched_runs`, `18_displacement`, `43_within_10pt_x`, `47_margins` |
| `script-mixed-indian-07` | **5** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `44_header_footer` |
| `table-across-page-break-repeated-header` | **5** | `04_chars_missing`, `18_displacement`, `27_text_off_page`, `44_header_footer`, `60_text_column_right_edge` |
| `04_stamp_180deg_upside_down` | **6** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `35_rotation`, `59_shape_anchor`, `60_text_column_right_edge` |
| `08_two_overlapping_stamps` | **6** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `35_rotation`, `45_char_accuracy`, `46_text_crossing_rule` |
| `371_experience_certificate` | **6** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `383_api_docs_page` | **6** | `04_chars_missing`, `18_displacement`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge`, `66_table_cell_width` |
| `600_reviewed_invoice_with_annotations` | **6** | `05_chars_extra`, `18_displacement`, `32_stroke_lines`, `50_annotation_text`, `59_shape_anchor`, `62_table_columns` |
| `gst-invoice-horizontal-rules-only` | **6** | `04_chars_missing`, `18_displacement`, `26_text_overlap`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` |
| `script-devanagari-heavy-08` | **6** | `04_chars_missing`, `10_font_sizes`, `17_matched_runs`, `45_char_accuracy`, `47_margins`, `59_shape_anchor` |
| `script-gujarati-04` | **6** | `04_chars_missing`, `17_matched_runs`, `43_within_10pt_x`, `44_header_footer`, `47_margins`, `60_text_column_right_edge` |
| `03_stamp_vertical_90deg` | **7** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `35_rotation`, `59_shape_anchor`, `62_table_columns`, `63_table_rows` |
| `07_stamp_over_table` | **7** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `26_text_overlap`, `35_rotation`, `43_within_10pt_x`, `47_margins` |
| `13_stamp_non_english` | **7** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `35_rotation`, `45_char_accuracy`, `59_shape_anchor` |
| `323_credit_card_statement` | **7** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `45_char_accuracy`, `60_text_column_right_edge`, `66_table_cell_width` |
| `400_comic_page_speech_bubbles` | **7** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `32_stroke_lines`, `45_char_accuracy`, `59_shape_anchor` |
| `65_two_col_full_width_figure_caption` | **7** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `77_arabic_rtl_document` | **7** | `17_matched_runs`, `18_displacement`, `26_text_overlap`, `43_within_10pt_x`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge` |
| `78_mixed_english_devanagari_line` | **7** | `05_chars_extra`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` |
| `80_gstin_pan_cin_ifsc_table` | **7** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor` |
| `one-page-rotated-180-degrees` | **7** | `04_chars_missing`, `18_displacement`, `27_text_off_page`, `43_within_10pt_x`, `60_text_column_right_edge`, `62_table_columns`, `63_table_rows` |
| `script-kannada-05` | **7** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `45_char_accuracy`, `47_margins`, `59_shape_anchor` |
| `script-telugu-03` | **7** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `26_text_overlap`, `34a_span_size_match`, `43_within_10pt_x`, `47_margins` |
| `318_court_summons_form` | **8** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `322_mutual_fund_factsheet` | **8** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` |
| `69_two_col_legal_numbered_clauses` | **8** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `38_list_markers`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` |
| `academic-paper-ieee-2col-abstract` | **8** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `27_text_off_page`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `policy-2col-spanning-section-heading` | **8** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `15_stamp_on_scanned_page` | **9** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `31_pages_lost_their_text`, `35_rotation`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor` |
| `331_pid_diagram` | **9** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `32_stroke_lines`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `59_shape_anchor` |
| `eq-fraction-03` | **9** | `17_matched_runs`, `18_displacement`, `23_line_pitch`, `26_text_overlap`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` |
| `magazine-2col-pullquote-spanning` | **9** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `43_within_10pt_x`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `eq-display-02` | **10** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `eq-inline-01` | **11** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `46_text_crossing_rule`, `47_margins`, `60_text_column_right_edge` |
| `script-tamil-01` | **11** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `38_list_markers`, `43_within_10pt_x`, `47_margins`, `53_embedded_faces`, `59_shape_anchor`, `60_text_column_right_edge` |
| `eq-integral-04` | **12** | `04_chars_missing`, `05_chars_extra`, `10_font_sizes`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `eq-matrix-05` | **12** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `26_text_overlap`, `34c_span_weight_match`, `38_list_markers`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `eq-mixed-06` | **12** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `46_text_crossing_rule`, `47_margins`, `60_text_column_right_edge` |

## Clean

| document |
|---|
| `10_stamp_as_image` |
| `16_right_aligned_amounts_txtpos` |
| `17_three_column_widths_txtpos` |
| `18_centred_heading_left_body_txtpos` |
| `19_hanging_indent_txtpos` |
| `24_address_block_indents_txtpos` |
| `26_footnote_marker_bottom_note_txtpos` |
| `27_two_column_left_short_txtpos` |
| `29_dot_leaders_txtpos` |
| `304_package_insert_small_print` |
| `315_gazette_notification` |
| `31_times_body_arial_headings` |
| `32_serif_nondefault_body` |
| `334_patent_document` |
| `34_monospace_document` |
| `361_product_catalogue_grid` |
| `362_price_list_dense` |
| `36_embedded_subset_font` |
| `37_font_not_embedded_substitution` |
| `382_architecture_diagram` |
| `391_survey_questionnaire_grid` |
| `394_map_with_legend` |
| `402_calendar_month_grid` |
| `410_form_xobject_reused` |
| `413_tagged_pdf_actualtext` |
| `414_transparency_softmask` |
| `415_inline_images` |
| `41_coloured_headings_white_bg` |
| `45_coloured_callout_box` |
| `46_chart_coloured_labels_body_text` |
| `47_grey_body_black_headings` |
| `48_form_coloured_border_coloured_values` |
| `49_coloured_background_block_paragraph` |
| `50_invoice_coloured_total_row` |
| `51_two_cm_margins` |
| `53_single_space_body_15_headings` |
| `54_two_column_body_full_width_header_footer` |
| `55_sidebar_box_beside_body` |
| `61_two_col_abstract_spanning` |
| `62_two_col_newsletter_pull_quote` |
| `63_three_column_brochure` |
| `67_two_col_with_sidebar` |
| `73_marksheet_subject_marks_grade` |
| `admission-form-labels-left-boxes-right` |
| `annual-review-2col-uneven-columns` |
| `checkbox-blank-05` |
| `checkbox-mixed-07` |
| `electricity-bill` |
| `hand-note-plain-02` |
| `hand-note-ruled-01` |
| `insurance-policy-schedule` |
| `mobile-bill` |
| `product-catalogue-code-left-price-right` |
| `report-2col-table-spanning-both-columns` |
| `salary-slip-factory-wages` |
| `scan-form-clean-05` |
| `scan-form-shadow-06` |
| `scan-receipt-07` |
| `scan-tilted-08` |
| `table-with-merged-cells` |

## Not scored — the page count did not match

A refusal is a defect, not a pass. These could not be compared line by line.

| document |
|---|
| `041122-Account_Opening_Form` |
| `05_round_company_seal_curved_text` |
| `350_question_paper` |
| `401_trifold_brochure` |
| `60_page_border` |
| `Account_Opening_Form_Fillable_filled` |
| `itr-computation-with-slab-table` |
| `Prakashan_Print_Fidelity_Handbook` |

## On another engine — do not read as this engine's

| document | engine |
|---|---|
| `302_radiology_report` | `ffc0602ac3221d26` |
| `316_contract_with_schedules` | `ffc0602ac3221d26` |
| `370_offer_letter` | `ffc0602ac3221d26` |

