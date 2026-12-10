# Documents, ranked by how close they are to clean — GOOGLE's measurements

**This file is a BUILD PRODUCT.** Generated from `benchmarks/gverify/` by `docs-rank.py`. Never edit it by hand — `docs-rank.py --check` fails the moment the committed table stops matching the store, and `health.py` runs that check every pass.

Every number here is read out of the store at generation time. `docs-rank.py --verify` re-derives all of it and compares this file against that derivation line by line.

    documents in the store   244
    clean, every check       13
    failing at least one     209
    not scored (page count)  21
    on another engine        1   <- their verdict is not this engine's
    engine                   077d6e8750ab51e4

## Distance to clean

A document with one check left is finished outright by one class fix. This is the cheapest work on the board, and it is the only place a fix shows up before the clean count moves: clearing a class pushes documents down this table.

| checks left | documents |
|---:|---:|
| 1 | 33 |
| 2 | 35 |
| 3 | 53 |
| 4 | 21 |
| 5 | 21 |
| 6 | 10 |
| 7 | 7 |
| 8 | 10 |
| 9 | 8 |
| 10 | 3 |
| 11 | 2 |
| 12 | 2 |
| 13 | 1 |
| 22 | 2 |
| 24 | 1 |

## Every failing document, cheapest first

| document | checks left | which checks |
|---|---:|---|
| `16_right_aligned_amounts_txtpos` | **1** | `18_displacement` |
| `22_invoice_four_columns_txtpos` | **1** | `18_displacement` |
| `27_two_column_left_short_txtpos` | **1** | `18_displacement` |
| `310_court_judgment` | **1** | `18_displacement` |
| `313_power_of_attorney` | **1** | `18_displacement` |
| `315_gazette_notification` | **1** | `18_displacement` |
| `316_contract_with_schedules` | **1** | `18_displacement` |
| `31_times_body_arial_headings` | **1** | `18_displacement` |
| `321_auditors_report` | **1** | `18_displacement` |
| `374_org_chart` | **1** | `18_displacement` |
| `402_calendar_month_grid` | **1** | `18_displacement` |
| `413_tagged_pdf_actualtext` | **1** | `18_displacement` |
| `414_transparency_softmask` | **1** | `18_displacement` |
| `415_inline_images` | **1** | `18_displacement` |
| `417_rotate180_and_mirrored` | **1** | `18_displacement` |
| `41_coloured_headings_white_bg` | **1** | `18_displacement` |
| `46_chart_coloured_labels_body_text` | **1** | `18_displacement` |
| `53_single_space_body_15_headings` | **1** | `18_displacement` |
| `61_two_col_abstract_spanning` | **1** | `18_displacement` |
| `63_three_column_brochure` | **1** | `18_displacement` |
| `71_invoice_space_aligned_no_rules` | **1** | `18_displacement` |
| `annual-review-2col-uneven-columns` | **1** | `18_displacement` |
| `checkbox-mixed-07` | **1** | `18_displacement` |
| `electricity-bill` | **1** | `18_displacement` |
| `gst-invoice-3line-items` | **1** | `18_displacement` |
| `insurance-policy-schedule` | **1** | `18_displacement` |
| `landscape-page-inside-portrait-document` | **1** | `18_displacement` |
| `legal-pleading-us-01` | **1** | `18_displacement` |
| `purchase-order` | **1** | `18_displacement` |
| `report-2col-table-spanning-both-columns` | **1** | `18_displacement` |
| `table-with-merged-cells` | **1** | `18_displacement` |
| `table-with-no-header-row` | **1** | `18_displacement` |
| `two-tables-stacked-with-no-gap` | **1** | `18_displacement` |
| `17_three_column_widths_txtpos` | **2** | `18_displacement`, `23_line_pitch` |
| `23_timetable_grid_txtpos` | **2** | `18_displacement`, `59_shape_anchor` |
| `25_signature_block_underscores_txtpos` | **2** | `18_displacement`, `23_line_pitch` |
| `29_dot_leaders_txtpos` | **2** | `18_displacement`, `23_line_pitch` |
| `303_discharge_summary` | **2** | `18_displacement`, `23_line_pitch` |
| `304_package_insert_small_print` | **2** | `18_displacement`, `23_line_pitch` |
| `334_patent_document` | **2** | `18_displacement`, `59_shape_anchor` |
| `342_packing_list` | **2** | `18_displacement`, `23_line_pitch` |
| `34_monospace_document` | **2** | `18_displacement`, `23_line_pitch` |
| `361_product_catalogue_grid` | **2** | `18_displacement`, `59_shape_anchor` |
| `362_price_list_dense` | **2** | `18_displacement`, `23_line_pitch` |
| `373_leave_application_form` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `393_spectrum_peak_table` | **2** | `18_displacement`, `23_line_pitch` |
| `394_map_with_legend` | **2** | `18_displacement`, `59_shape_anchor` |
| `410_form_xobject_reused` | **2** | `18_displacement`, `23_line_pitch` |
| `55_sidebar_box_beside_body` | **2** | `18_displacement`, `59_shape_anchor` |
| `57_centred_title_page_left_body_pages` | **2** | `18_displacement`, `44_header_footer` |
| `58_header_rule_footer_rule` | **2** | `18_displacement`, `44_header_footer` |
| `64_newspaper_uneven_columns_ad_boxes` | **2** | `18_displacement`, `59_shape_anchor` |
| `72_bank_statement_no_rules_right_amounts` | **2** | `18_displacement`, `23_line_pitch` |
| `73_marksheet_subject_marks_grade` | **2** | `18_displacement`, `23_line_pitch` |
| `74_balance_sheet_indented_subitems` | **2** | `18_displacement`, `23_line_pitch` |
| `balance-sheet-and-profit-loss` | **2** | `18_displacement`, `44_header_footer` |
| `boq-tender-bill-of-quantities` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `checkbox-acroform-08` | **2** | `18_displacement`, `51_field_values` |
| `checkbox-ticked-06` | **2** | `18_displacement`, `59_shape_anchor` |
| `eway-bill` | **2** | `18_displacement`, `25_invisible_text` |
| `form16-part-b` | **2** | `18_displacement`, `44_header_footer` |
| `invoice-line-items-qty-rate-amount` | **2** | `18_displacement`, `23_line_pitch` |
| `legal-indian-court-03` | **2** | `18_displacement`, `44_header_footer` |
| `marksheet-subject-left-marks-right` | **2** | `18_displacement`, `23_line_pitch` |
| `marksheet-university-consolidated` | **2** | `18_displacement`, `59_shape_anchor` |
| `mobile-bill` | **2** | `18_displacement`, `59_shape_anchor` |
| `salary-slip-factory-wages` | **2** | `18_displacement`, `59_shape_anchor` |
| `table-inside-two-column-page` | **2** | `18_displacement`, `23_line_pitch` |
| `10_stamp_as_image` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `12_stamp_across_page_break` | **3** | `05_chars_extra`, `18_displacement`, `27_text_off_page` |
| `28_value_overflows_cell_txtpos` | **3** | `18_displacement`, `47_margins`, `59_shape_anchor` |
| `302_radiology_report` | **3** | `18_displacement`, `23_line_pitch`, `60_text_column_right_edge` |
| `306_clinical_protocol_synopsis` | **3** | `18_displacement`, `23_line_pitch`, `25_invisible_text` |
| `30_mixed_font_sizes_one_baseline_txtpos` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `317_rti_response` | **3** | `18_displacement`, `23_line_pitch`, `60_text_column_right_edge` |
| `33_sans_nondefault_body` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `350_question_paper` | **3** | `18_displacement`, `23_line_pitch`, `60_text_column_right_edge` |
| `351_omr_answer_sheet` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `35_four_typefaces_one_page` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `36_embedded_subset_font` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `372_timesheet_grid` | **3** | `18_displacement`, `23_line_pitch`, `25_invisible_text` |
| `375_attendance_register` | **3** | `18_displacement`, `43_within_10pt_x`, `47_margins` |
| `382_architecture_diagram` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `391_survey_questionnaire_grid` | **3** | `18_displacement`, `45_char_accuracy`, `59_shape_anchor` |
| `392_statistical_console_output` | **3** | `18_displacement`, `23_line_pitch`, `47_margins` |
| `403_crossword_puzzle` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `407_id_card_front_back` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `411_nested_xobject_transforms` | **3** | `04_chars_missing`, `17_matched_runs`, `18_displacement` |
| `412_page_labels_roman` | **3** | `18_displacement`, `23_line_pitch`, `44_header_footer` |
| `416_many_tiny_pages` | **3** | `18_displacement`, `23_line_pitch`, `44_header_footer` |
| `42_table_coloured_header_alternating_rows` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `44_coloured_underlined_hyperlinks` | **3** | `18_displacement`, `36_underline_rules`, `40_link_targets` |
| `48_form_coloured_border_coloured_values` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `56_table_indented_from_margin` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `601_fillable_admission_form` | **3** | `18_displacement`, `23_line_pitch`, `51_field_values` |
| `602_bookmarked_annual_report` | **3** | `18_displacement`, `23_line_pitch`, `52_outline` |
| `67_two_col_with_sidebar` | **3** | `18_displacement`, `26_text_overlap`, `59_shape_anchor` |
| `68_journal_wide_table_spanning` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `76_devanagari_table` | **3** | `17_matched_runs`, `18_displacement`, `23_line_pitch` |
| `79_inr_indian_digit_grouping_table` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `admission-form-labels-left-boxes-right` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `balance-sheet-two-columns-of-figures` | **3** | `18_displacement`, `23_line_pitch`, `60_text_column_right_edge` |
| `bank-statement-horizontal-rules-only` | **3** | `18_displacement`, `23_line_pitch`, `45_char_accuracy` |
| `boq-horizontal-rules-only` | **3** | `18_displacement`, `23_line_pitch`, `45_char_accuracy` |
| `brochure-3col-with-sidebar-box` | **3** | `18_displacement`, `26_text_overlap`, `59_shape_anchor` |
| `checkbox-blank-05` | **3** | `18_displacement`, `23_line_pitch`, `47_margins` |
| `delivery-challan` | **3** | `04_chars_missing`, `13_text_colours`, `18_displacement` |
| `hand-note-mixed-03` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `hand-note-plain-02` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `hand-note-ruled-01` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `hand-note-stamp-04` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `journal-2col-with-footnotes` | **3** | `18_displacement`, `23_line_pitch`, `37_super_subscript` |
| `legal-pleading-us-02` | **3** | `04_chars_missing`, `18_displacement`, `45_char_accuracy` |
| `question-paper-marks-right-margin` | **3** | `18_displacement`, `23_line_pitch`, `60_text_column_right_edge` |
| `scan-form-clean-05` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `scan-form-shadow-06` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `scan-receipt-07` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `scan-tilted-08` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `table-across-page-break-repeated-header` | **3** | `18_displacement`, `44_header_footer`, `59_shape_anchor` |
| `table-of-contents-dot-leaders` | **3** | `18_displacement`, `47_margins`, `60_text_column_right_edge` |
| `very-long-single-column-table` | **3** | `18_displacement`, `44_header_footer`, `59_shape_anchor` |
| `09_stamp_font_not_embedded` | **4** | `04_chars_missing`, `13_text_colours`, `35_rotation`, `59_shape_anchor` |
| `324_loan_amortisation_schedule` | **4** | `18_displacement`, `23_line_pitch`, `25_invisible_text`, `44_header_footer` |
| `325_demat_holdings_statement` | **4** | `18_displacement`, `23_line_pitch`, `25_invisible_text`, `47_margins` |
| `326_itr_computation` | **4** | `18_displacement`, `23_line_pitch`, `60_text_column_right_edge`, `63_table_rows` |
| `332_bom_on_drawing` | **4** | `18_displacement`, `23_line_pitch`, `47_margins`, `60_text_column_right_edge` |
| `333_datasheet_spec_tables` | **4** | `18_displacement`, `23_line_pitch`, `25_invisible_text`, `66_table_cell_width` |
| `340_bill_of_lading` | **4** | `18_displacement`, `23_line_pitch`, `59_shape_anchor`, `60_text_column_right_edge` |
| `343_air_waybill` | **4** | `18_displacement`, `23_line_pitch`, `59_shape_anchor`, `60_text_column_right_edge` |
| `365_recipe_card` | **4** | `18_displacement`, `23_line_pitch`, `47_margins`, `60_text_column_right_edge` |
| `381_incident_report_timeline` | **4** | `18_displacement`, `23_line_pitch`, `25_invisible_text`, `60_text_column_right_edge` |
| `404_sudoku_grid` | **4** | `18_displacement`, `23_line_pitch`, `43_within_10pt_x`, `47_margins` |
| `405_sheet_music_lyrics` | **4** | `18_displacement`, `45_char_accuracy`, `46_text_crossing_rule`, `60_text_column_right_edge` |
| `43_red_stamp_over_black_text` | **4** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `35_rotation` |
| `50_invoice_coloured_total_row` | **4** | `18_displacement`, `23_line_pitch`, `25_invisible_text`, `59_shape_anchor` |
| `600_reviewed_invoice_with_annotations` | **4** | `18_displacement`, `23_line_pitch`, `50_annotation_text`, `62_table_columns` |
| `bank-statement-5-pages` | **4** | `18_displacement`, `25_invisible_text`, `44_header_footer`, `59_shape_anchor` |
| `gst-invoice-multipage-item-table` | **4** | `18_displacement`, `25_invisible_text`, `44_header_footer`, `59_shape_anchor` |
| `gst-invoice-with-qr-code` | **4** | `18_displacement`, `26_text_overlap`, `59_shape_anchor`, `66_table_cell_width` |
| `product-catalogue-code-left-price-right` | **4** | `18_displacement`, `23_line_pitch`, `26_text_overlap`, `47_margins` |
| `property-tax-receipt` | **4** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `59_shape_anchor` |
| `salary-slip-corporate` | **4** | `17_matched_runs`, `18_displacement`, `47_margins`, `53_embedded_faces` |
| `11_stamp_with_signature_image` | **5** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `35_rotation`, `45_char_accuracy` |
| `21_form_labels_x60_values_x300_txtpos` | **5** | `17_matched_runs`, `18_displacement`, `23_line_pitch`, `43_within_10pt_x`, `47_margins` |
| `311_fir_police_form` | **5** | `04_chars_missing`, `18_displacement`, `23_line_pitch`, `45_char_accuracy`, `60_text_column_right_edge` |
| `312_affidavit_stamp_paper` | **5** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `60_text_column_right_edge` |
| `314_tender_rfp_boq` | **5** | `18_displacement`, `23_line_pitch`, `42_justification_edges`, `60_text_column_right_edge`, `63_table_rows` |
| `335_msds_safety_data_sheet` | **5** | `18_displacement`, `23_line_pitch`, `25_invisible_text`, `59_shape_anchor`, `60_text_column_right_edge` |
| `352_certificate_ornate_border` | **5** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `45_char_accuracy` |
| `364_event_ticket` | **5** | `04_chars_missing`, `18_displacement`, `23_line_pitch`, `45_char_accuracy`, `59_shape_anchor` |
| `380_runbook_terminal_output` | **5** | `18_displacement`, `23_line_pitch`, `25_invisible_text`, `47_margins`, `59_shape_anchor` |
| `38_faux_bold_italic_synthesised` | **5** | `04_chars_missing`, `18_displacement`, `23_line_pitch`, `59_shape_anchor`, `60_text_column_right_edge` |
| `39_small_caps_letter_spacing` | **5** | `18_displacement`, `25_invisible_text`, `26_text_overlap`, `43_within_10pt_x`, `47_margins` |
| `40_devanagari_shaping_font` | **5** | `17_matched_runs`, `18_displacement`, `23_line_pitch`, `38_list_markers`, `47_margins` |
| `60_page_border` | **5** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `45_char_accuracy`, `59_shape_anchor` |
| `75_merged_header_cell_three_columns` | **5** | `18_displacement`, `23_line_pitch`, `59_shape_anchor`, `64_table_span_across`, `65_table_span_down` |
| `admit-card` | **5** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `45_char_accuracy`, `59_shape_anchor` |
| `mutual-fund-statement` | **5** | `18_displacement`, `25_invisible_text`, `44_header_footer`, `59_shape_anchor`, `66_table_cell_width` |
| `one-page-rotated-180-degrees` | **5** | `18_displacement`, `43_within_10pt_x`, `60_text_column_right_edge`, `62_table_columns`, `63_table_rows` |
| `script-malayalam-06` | **5** | `17_matched_runs`, `18_displacement`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` |
| `script-mixed-indian-07` | **5** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `23_line_pitch` |
| `table-with-rotated-header` | **5** | `04_chars_missing`, `18_displacement`, `45_char_accuracy`, `47_margins`, `59_shape_anchor` |
| `text-held-twice-shadow-text` | **5** | `13_text_colours`, `18_displacement`, `25_invisible_text`, `47_margins`, `60_text_column_right_edge` |
| `01_stamp_rotated_15deg_upright` | **6** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `23_line_pitch`, `35_rotation`, `59_shape_anchor` |
| `02_stamp_rotated_15deg_upleft` | **6** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `23_line_pitch`, `35_rotation`, `59_shape_anchor` |
| `05_round_company_seal_curved_text` | **6** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `06_rect_paid_stamp_red_transparent` | **6** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `23_line_pitch`, `35_rotation`, `59_shape_anchor` |
| `20_numbered_list_separate_column_txtpos` | **6** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `44_header_footer`, `45_char_accuracy` |
| `353_admit_card` | **6** | `04_chars_missing`, `18_displacement`, `23_line_pitch`, `26_text_overlap`, `44_header_footer`, `59_shape_anchor` |
| `371_experience_certificate` | **6** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `45_char_accuracy`, `59_shape_anchor` |
| `gst-invoice-horizontal-rules-only` | **6** | `04_chars_missing`, `18_displacement`, `23_line_pitch`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` |
| `script-bengali-02` | **6** | `05_chars_extra`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `43_within_10pt_x`, `47_margins` |
| `script-telugu-03` | **6** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `43_within_10pt_x`, `47_margins` |
| `04_stamp_180deg_upside_down` | **7** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `23_line_pitch`, `35_rotation`, `59_shape_anchor`, `60_text_column_right_edge` |
| `14_stamp_chars_positioned_td` | **7** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `23_line_pitch`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `383_api_docs_page` | **7** | `18_displacement`, `23_line_pitch`, `25_invisible_text`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge`, `66_table_cell_width` |
| `400_comic_page_speech_bubbles` | **7** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `45_char_accuracy`, `59_shape_anchor` |
| `66_two_col_footnotes_bottom` | **7** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `44_header_footer`, `45_char_accuracy` |
| `eq-display-02` | **7** | `17_matched_runs`, `18_displacement`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` |
| `legal-lineno-table-04` | **7** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `03_stamp_vertical_90deg` | **8** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `23_line_pitch`, `35_rotation`, `59_shape_anchor`, `62_table_columns`, `63_table_rows` |
| `08_two_overlapping_stamps` | **8** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `35_rotation`, `45_char_accuracy`, `59_shape_anchor` |
| `13_stamp_non_english` | **8** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `35_rotation`, `45_char_accuracy`, `59_shape_anchor` |
| `78_mixed_english_devanagari_line` | **8** | `05_chars_extra`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `26_text_overlap`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` |
| `80_gstin_pan_cin_ifsc_table` | **8** | `01_page_count`, `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `44_header_footer`, `45_char_accuracy`, `55_orientation_mix` |
| `academic-paper-ieee-2col-abstract` | **8** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `26_text_overlap`, `44_header_footer`, `45_char_accuracy`, `47_margins` |
| `magazine-2col-pullquote-spanning` | **8** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` |
| `newspaper-2col-fullwidth-headline` | **8** | `01_page_count`, `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `32_stroke_lines`, `39_image_position`, `55_orientation_mix` |
| `script-kannada-05` | **8** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `59_shape_anchor` |
| `script-tamil-01` | **8** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `38_list_markers`, `47_margins`, `53_embedded_faces`, `60_text_column_right_edge` |
| `15_stamp_on_scanned_page` | **9** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `31_pages_lost_their_text`, `35_rotation`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor` |
| `305_vaccination_certificate` | **9** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `34b_span_colour_match`, `34c_span_weight_match`, `43_within_10pt_x`, `45_char_accuracy` |
| `331_pid_diagram` | **9** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `59_shape_anchor` |
| `401_trifold_brochure` | **9** | `01_page_count`, `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `32_stroke_lines`, `45_char_accuracy`, `55_orientation_mix`, `60_text_column_right_edge` |
| `65_two_col_full_width_figure_caption` | **9** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `eq-fraction-03` | **9** | `17_matched_runs`, `18_displacement`, `23_line_pitch`, `34c_span_weight_match`, `36_underline_rules`, `37_super_subscript`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` |
| `policy-2col-spanning-section-heading` | **9** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `script-gujarati-04` | **9** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `43_within_10pt_x`, `44_header_footer`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge` |
| `322_mutual_fund_factsheet` | **10** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `25_invisible_text`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `69_two_col_legal_numbered_clauses` | **10** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `38_list_markers`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` |
| `eq-inline-01` | **10** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `34c_span_weight_match`, `36_underline_rules`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `323_credit_card_statement` | **11** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `25_invisible_text`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge`, `66_table_cell_width` |
| `eq-mixed-06` | **11** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `318_court_summons_form` | **12** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `34b_span_colour_match`, `34c_span_weight_match`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge` |
| `eq-integral-04` | **12** | `04_chars_missing`, `05_chars_extra`, `10_font_sizes`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `eq-matrix-05` | **13** | `01_page_count`, `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `34c_span_weight_match`, `38_list_markers`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `55_orientation_mix`, `60_text_column_right_edge` |
| `041122-Account_Opening_Form` | **22** | `01_page_count`, `04_chars_missing`, `05_chars_extra`, `10_font_sizes`, `14_filled_shapes`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `32_stroke_lines`, `34a_span_size_match`, `37_super_subscript`, `38_list_markers`, `43_within_10pt_x`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `55_orientation_mix`, `59_shape_anchor`, `60_text_column_right_edge`, `62_table_columns`, `65_table_span_down`, `66_table_cell_width` |
| `Prakashan_Print_Fidelity_Handbook` | **22** | `01_page_count`, `04_chars_missing`, `05_chars_extra`, `10_font_sizes`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `25_invisible_text`, `31_pages_lost_their_text`, `32_stroke_lines`, `37_super_subscript`, `38_list_markers`, `39_image_position`, `43_within_10pt_x`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `52_outline`, `53_embedded_faces`, `55_orientation_mix`, `59_shape_anchor`, `60_text_column_right_edge` |
| `Account_Opening_Form_Fillable_filled` | **24** | `01_page_count`, `04_chars_missing`, `05_chars_extra`, `10_font_sizes`, `14_filled_shapes`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `32_stroke_lines`, `34a_span_size_match`, `37_super_subscript`, `38_list_markers`, `43_within_10pt_x`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `51_field_values`, `55_orientation_mix`, `59_shape_anchor`, `60_text_column_right_edge`, `62_table_columns`, `63_table_rows`, `65_table_span_down`, `66_table_cell_width` |

## Clean

| document |
|---|
| `18_centred_heading_left_body_txtpos` |
| `19_hanging_indent_txtpos` |
| `24_address_block_indents_txtpos` |
| `26_footnote_marker_bottom_note_txtpos` |
| `32_serif_nondefault_body` |
| `37_font_not_embedded_substitution` |
| `45_coloured_callout_box` |
| `47_grey_body_black_headings` |
| `49_coloured_background_block_paragraph` |
| `51_two_cm_margins` |
| `54_two_column_body_full_width_header_footer` |
| `62_two_col_newsletter_pull_quote` |
| `70_magazine_drop_cap_photo_caption` |

## Not scored — the page count did not match

A refusal is a defect, not a pass. These could not be compared line by line.

| document |
|---|
| `300_prescription_rx` |
| `301_lab_report_panel` |
| `320_balance_sheet_statutory` |
| `330_cad_drawing_sheet` |
| `341_shipping_manifest` |
| `344_customs_declaration` |
| `360_restaurant_menu` |
| `363_warranty_card` |
| `370_offer_letter` |
| `390_wide_data_appendix` |
| `406_passport_mrz_page` |
| `52_one_cm_margin_wide_body` |
| `59_landscape_mixed_portrait` |
| `77_arabic_rtl_document` |
| `bus-timetable-station-left-times-right` |
| `itr-computation-with-slab-table` |
| `newsletter-3col-header-footer` |
| `payslip-label-left-amount-right` |
| `price-list-2col-dense-right-aligned` |
| `price-list-right-aligned-amounts` |
| `script-devanagari-heavy-08` |

## On another engine — do not read as this engine's

| document | engine |
|---|---|
| `07_stamp_over_table` | `689aeca8027c0078` |

