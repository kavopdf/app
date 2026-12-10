# Documents, ranked by how close they are to clean — GOOGLE's measurements

**This file is a BUILD PRODUCT.** Generated from `benchmarks/gverify/` by `docs-rank.py`. Never edit it by hand — `docs-rank.py --check` fails the moment the committed table stops matching the store, and `health.py` runs that check every pass.

Every number here is read out of the store at generation time. `docs-rank.py --verify` re-derives all of it and compares this file against that derivation line by line.

    documents in the store   244
    clean, every check       6
    failing at least one     107
    not scored (page count)  85
    on another engine        46   <- their verdict is not this engine's
    of which clean           4   <- no failing check on their own engine
        18_centred_heading_left_body_txtpos, 19_hanging_indent_txtpos, 26_footnote_marker_bottom_note_txtpos, 32_serif_nondefault_body
    engine                   1adc038aedfa2e32

## Distance to clean

A document with one check left is finished outright by one class fix. This is the cheapest work on the board, and it is the only place a fix shows up before the clean count moves: clearing a class pushes documents down this table.

| checks left | documents |
|---:|---:|
| 1 | 20 |
| 2 | 21 |
| 3 | 28 |
| 4 | 7 |
| 5 | 9 |
| 6 | 5 |
| 7 | 5 |
| 8 | 4 |
| 9 | 4 |
| 10 | 2 |
| 11 | 1 |
| 12 | 1 |

## Every failing document, cheapest first

| document | checks left | which checks |
|---|---:|---|
| `402_calendar_month_grid` | **1** | `18_displacement` |
| `413_tagged_pdf_actualtext` | **1** | `18_displacement` |
| `414_transparency_softmask` | **1** | `18_displacement` |
| `415_inline_images` | **1** | `18_displacement` |
| `417_rotate180_and_mirrored` | **1** | `18_displacement` |
| `41_coloured_headings_white_bg` | **1** | `18_displacement` |
| `46_chart_coloured_labels_body_text` | **1** | `18_displacement` |
| `53_single_space_body_15_headings` | **1** | `18_displacement` |
| `61_two_col_abstract_spanning` | **1** | `18_displacement` |
| `62_two_col_newsletter_pull_quote` | **1** | `18_displacement` |
| `63_three_column_brochure` | **1** | `18_displacement` |
| `70_magazine_drop_cap_photo_caption` | **1** | `18_displacement` |
| `annual-review-2col-uneven-columns` | **1** | `18_displacement` |
| `checkbox-mixed-07` | **1** | `18_displacement` |
| `electricity-bill` | **1** | `18_displacement` |
| `insurance-policy-schedule` | **1** | `18_displacement` |
| `legal-pleading-us-01` | **1** | `18_displacement` |
| `report-2col-table-spanning-both-columns` | **1** | `18_displacement` |
| `table-with-merged-cells` | **1** | `18_displacement` |
| `two-tables-stacked-with-no-gap` | **1** | `18_displacement` |
| `342_packing_list` | **2** | `18_displacement`, `23_line_pitch` |
| `34_monospace_document` | **2** | `18_displacement`, `23_line_pitch` |
| `361_product_catalogue_grid` | **2** | `18_displacement`, `59_shape_anchor` |
| `373_leave_application_form` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `382_architecture_diagram` | **2** | `18_displacement`, `59_shape_anchor` |
| `393_spectrum_peak_table` | **2** | `18_displacement`, `23_line_pitch` |
| `394_map_with_legend` | **2** | `18_displacement`, `59_shape_anchor` |
| `410_form_xobject_reused` | **2** | `18_displacement`, `23_line_pitch` |
| `55_sidebar_box_beside_body` | **2** | `18_displacement`, `59_shape_anchor` |
| `57_centred_title_page_left_body_pages` | **2** | `18_displacement`, `44_header_footer` |
| `58_header_rule_footer_rule` | **2** | `18_displacement`, `44_header_footer` |
| `64_newspaper_uneven_columns_ad_boxes` | **2** | `18_displacement`, `59_shape_anchor` |
| `boq-tender-bill-of-quantities` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `checkbox-acroform-08` | **2** | `18_displacement`, `51_field_values` |
| `checkbox-ticked-06` | **2** | `18_displacement`, `59_shape_anchor` |
| `invoice-line-items-qty-rate-amount` | **2** | `18_displacement`, `23_line_pitch` |
| `legal-indian-court-03` | **2** | `18_displacement`, `44_header_footer` |
| `marksheet-university-consolidated` | **2** | `18_displacement`, `59_shape_anchor` |
| `purchase-order` | **2** | `18_displacement`, `59_shape_anchor` |
| `salary-slip-factory-wages` | **2** | `18_displacement`, `59_shape_anchor` |
| `table-inside-two-column-page` | **2** | `18_displacement`, `23_line_pitch` |
| `350_question_paper` | **3** | `18_displacement`, `23_line_pitch`, `60_text_column_right_edge` |
| `372_timesheet_grid` | **3** | `18_displacement`, `23_line_pitch`, `25_invisible_text` |
| `375_attendance_register` | **3** | `18_displacement`, `43_within_10pt_x`, `47_margins` |
| `391_survey_questionnaire_grid` | **3** | `18_displacement`, `45_char_accuracy`, `59_shape_anchor` |
| `392_statistical_console_output` | **3** | `18_displacement`, `23_line_pitch`, `47_margins` |
| `407_id_card_front_back` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `411_nested_xobject_transforms` | **3** | `04_chars_missing`, `17_matched_runs`, `18_displacement` |
| `412_page_labels_roman` | **3** | `18_displacement`, `23_line_pitch`, `44_header_footer` |
| `416_many_tiny_pages` | **3** | `18_displacement`, `23_line_pitch`, `44_header_footer` |
| `44_coloured_underlined_hyperlinks` | **3** | `18_displacement`, `36_underline_rules`, `40_link_targets` |
| `601_fillable_admission_form` | **3** | `18_displacement`, `23_line_pitch`, `51_field_values` |
| `602_bookmarked_annual_report` | **3** | `18_displacement`, `23_line_pitch`, `52_outline` |
| `67_two_col_with_sidebar` | **3** | `18_displacement`, `26_text_overlap`, `59_shape_anchor` |
| `79_inr_indian_digit_grouping_table` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `admission-form-labels-left-boxes-right` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `brochure-3col-with-sidebar-box` | **3** | `18_displacement`, `26_text_overlap`, `59_shape_anchor` |
| `checkbox-blank-05` | **3** | `18_displacement`, `23_line_pitch`, `47_margins` |
| `hand-note-mixed-03` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `hand-note-plain-02` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `hand-note-ruled-01` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `hand-note-stamp-04` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `journal-2col-with-footnotes` | **3** | `18_displacement`, `23_line_pitch`, `37_super_subscript` |
| `legal-pleading-us-02` | **3** | `04_chars_missing`, `18_displacement`, `45_char_accuracy` |
| `scan-form-clean-05` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `scan-form-shadow-06` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `scan-receipt-07` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `scan-tilted-08` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `table-of-contents-dot-leaders` | **3** | `18_displacement`, `47_margins`, `60_text_column_right_edge` |
| `340_bill_of_lading` | **4** | `18_displacement`, `23_line_pitch`, `59_shape_anchor`, `60_text_column_right_edge` |
| `404_sudoku_grid` | **4** | `18_displacement`, `23_line_pitch`, `43_within_10pt_x`, `47_margins` |
| `405_sheet_music_lyrics` | **4** | `18_displacement`, `45_char_accuracy`, `46_text_crossing_rule`, `60_text_column_right_edge` |
| `600_reviewed_invoice_with_annotations` | **4** | `18_displacement`, `23_line_pitch`, `50_annotation_text`, `62_table_columns` |
| `gst-invoice-with-qr-code` | **4** | `18_displacement`, `26_text_overlap`, `59_shape_anchor`, `66_table_cell_width` |
| `product-catalogue-code-left-price-right` | **4** | `18_displacement`, `23_line_pitch`, `26_text_overlap`, `47_margins` |
| `property-tax-receipt` | **4** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `59_shape_anchor` |
| `352_certificate_ornate_border` | **5** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `45_char_accuracy` |
| `364_event_ticket` | **5** | `04_chars_missing`, `18_displacement`, `23_line_pitch`, `45_char_accuracy`, `59_shape_anchor` |
| `380_runbook_terminal_output` | **5** | `18_displacement`, `23_line_pitch`, `25_invisible_text`, `47_margins`, `59_shape_anchor` |
| `39_small_caps_letter_spacing` | **5** | `18_displacement`, `25_invisible_text`, `26_text_overlap`, `43_within_10pt_x`, `47_margins` |
| `43_red_stamp_over_black_text` | **5** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `35_rotation` |
| `60_page_border` | **5** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `45_char_accuracy`, `59_shape_anchor` |
| `admit-card` | **5** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `45_char_accuracy`, `59_shape_anchor` |
| `script-malayalam-06` | **5** | `17_matched_runs`, `18_displacement`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` |
| `script-mixed-indian-07` | **5** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `23_line_pitch` |
| `353_admit_card` | **6** | `04_chars_missing`, `18_displacement`, `23_line_pitch`, `26_text_overlap`, `44_header_footer`, `59_shape_anchor` |
| `371_experience_certificate` | **6** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `45_char_accuracy`, `59_shape_anchor` |
| `gst-invoice-horizontal-rules-only` | **6** | `04_chars_missing`, `18_displacement`, `23_line_pitch`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` |
| `script-bengali-02` | **6** | `05_chars_extra`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `43_within_10pt_x`, `47_margins` |
| `script-telugu-03` | **6** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `43_within_10pt_x`, `47_margins` |
| `383_api_docs_page` | **7** | `18_displacement`, `23_line_pitch`, `25_invisible_text`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge`, `66_table_cell_width` |
| `400_comic_page_speech_bubbles` | **7** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `45_char_accuracy`, `59_shape_anchor` |
| `66_two_col_footnotes_bottom` | **7** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `44_header_footer`, `45_char_accuracy` |
| `eq-display-02` | **7** | `17_matched_runs`, `18_displacement`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` |
| `legal-lineno-table-04` | **7** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `78_mixed_english_devanagari_line` | **8** | `05_chars_extra`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `26_text_overlap`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` |
| `academic-paper-ieee-2col-abstract` | **8** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `26_text_overlap`, `44_header_footer`, `45_char_accuracy`, `47_margins` |
| `magazine-2col-pullquote-spanning` | **8** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` |
| `script-tamil-01` | **8** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `38_list_markers`, `47_margins`, `53_embedded_faces`, `60_text_column_right_edge` |
| `65_two_col_full_width_figure_caption` | **9** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `eq-fraction-03` | **9** | `17_matched_runs`, `18_displacement`, `23_line_pitch`, `34c_span_weight_match`, `36_underline_rules`, `37_super_subscript`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` |
| `policy-2col-spanning-section-heading` | **9** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `script-gujarati-04` | **9** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `43_within_10pt_x`, `44_header_footer`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge` |
| `69_two_col_legal_numbered_clauses` | **10** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `38_list_markers`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` |
| `eq-inline-01` | **10** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `34c_span_weight_match`, `36_underline_rules`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `eq-mixed-06` | **11** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `eq-integral-04` | **12** | `04_chars_missing`, `05_chars_extra`, `10_font_sizes`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |

## Clean

| document |
|---|
| `37_font_not_embedded_substitution` |
| `45_coloured_callout_box` |
| `47_grey_body_black_headings` |
| `49_coloured_background_block_paragraph` |
| `51_two_cm_margins` |
| `54_two_column_body_full_width_header_footer` |

## Not scored — the page count did not match

A refusal is a defect, not a pass. These could not be compared line by line.

| document |
|---|
| `041122-Account_Opening_Form` |
| `07_stamp_over_table` |
| `08_two_overlapping_stamps` |
| `10_stamp_as_image` |
| `13_stamp_non_english` |
| `14_stamp_chars_positioned_td` |
| `17_three_column_widths_txtpos` |
| `21_form_labels_x60_values_x300_txtpos` |
| `29_dot_leaders_txtpos` |
| `300_prescription_rx` |
| `301_lab_report_panel` |
| `30_mixed_font_sizes_one_baseline_txtpos` |
| `320_balance_sheet_statutory` |
| `325_demat_holdings_statement` |
| `330_cad_drawing_sheet` |
| `333_datasheet_spec_tables` |
| `33_sans_nondefault_body` |
| `341_shipping_manifest` |
| `343_air_waybill` |
| `344_customs_declaration` |
| `351_omr_answer_sheet` |
| `35_four_typefaces_one_page` |
| `360_restaurant_menu` |
| `362_price_list_dense` |
| `363_warranty_card` |
| `365_recipe_card` |
| `36_embedded_subset_font` |
| `370_offer_letter` |
| `374_org_chart` |
| `381_incident_report_timeline` |
| `38_faux_bold_italic_synthesised` |
| `390_wide_data_appendix` |
| `401_trifold_brochure` |
| `403_crossword_puzzle` |
| `406_passport_mrz_page` |
| `40_devanagari_shaping_font` |
| `42_table_coloured_header_alternating_rows` |
| `48_form_coloured_border_coloured_values` |
| `50_invoice_coloured_total_row` |
| `52_one_cm_margin_wide_body` |
| `56_table_indented_from_margin` |
| `59_landscape_mixed_portrait` |
| `68_journal_wide_table_spanning` |
| `71_invoice_space_aligned_no_rules` |
| `72_bank_statement_no_rules_right_amounts` |
| `73_marksheet_subject_marks_grade` |
| `74_balance_sheet_indented_subitems` |
| `75_merged_header_cell_three_columns` |
| `76_devanagari_table` |
| `77_arabic_rtl_document` |
| `80_gstin_pan_cin_ifsc_table` |
| `Account_Opening_Form_Fillable_filled` |
| `balance-sheet-and-profit-loss` |
| `balance-sheet-two-columns-of-figures` |
| `bank-statement-5-pages` |
| `bank-statement-horizontal-rules-only` |
| `boq-horizontal-rules-only` |
| `bus-timetable-station-left-times-right` |
| `delivery-challan` |
| `eq-matrix-05` |
| `eway-bill` |
| `form16-part-b` |
| `gst-invoice-3line-items` |
| `gst-invoice-multipage-item-table` |
| `itr-computation-with-slab-table` |
| `landscape-page-inside-portrait-document` |
| `marksheet-subject-left-marks-right` |
| `mobile-bill` |
| `mutual-fund-statement` |
| `newsletter-3col-header-footer` |
| `newspaper-2col-fullwidth-headline` |
| `one-page-rotated-180-degrees` |
| `payslip-label-left-amount-right` |
| `Prakashan_Print_Fidelity_Handbook` |
| `price-list-2col-dense-right-aligned` |
| `price-list-right-aligned-amounts` |
| `question-paper-marks-right-margin` |
| `salary-slip-corporate` |
| `script-devanagari-heavy-08` |
| `script-kannada-05` |
| `table-across-page-break-repeated-header` |
| `table-with-no-header-row` |
| `table-with-rotated-header` |
| `text-held-twice-shadow-text` |
| `very-long-single-column-table` |

## On another engine — do not read as this engine's

| document | engine |
|---|---|
| `01_stamp_rotated_15deg_upright` | `7691733082f4f389` |
| `02_stamp_rotated_15deg_upleft` | `7691733082f4f389` |
| `03_stamp_vertical_90deg` | `7691733082f4f389` |
| `04_stamp_180deg_upside_down` | `7691733082f4f389` |
| `05_round_company_seal_curved_text` | `7691733082f4f389` |
| `06_rect_paid_stamp_red_transparent` | `7691733082f4f389` |
| `09_stamp_font_not_embedded` | `7691733082f4f389` |
| `11_stamp_with_signature_image` | `7691733082f4f389` |
| `12_stamp_across_page_break` | `7691733082f4f389` |
| `15_stamp_on_scanned_page` | `7691733082f4f389` |
| `16_right_aligned_amounts_txtpos` | `7691733082f4f389` |
| `18_centred_heading_left_body_txtpos` | `7691733082f4f389` |
| `19_hanging_indent_txtpos` | `7691733082f4f389` |
| `20_numbered_list_separate_column_txtpos` | `7691733082f4f389` |
| `22_invoice_four_columns_txtpos` | `7691733082f4f389` |
| `23_timetable_grid_txtpos` | `7691733082f4f389` |
| `24_address_block_indents_txtpos` | `7691733082f4f389` |
| `25_signature_block_underscores_txtpos` | `7691733082f4f389` |
| `26_footnote_marker_bottom_note_txtpos` | `7691733082f4f389` |
| `27_two_column_left_short_txtpos` | `7691733082f4f389` |
| `28_value_overflows_cell_txtpos` | `7691733082f4f389` |
| `302_radiology_report` | `7691733082f4f389` |
| `303_discharge_summary` | `7691733082f4f389` |
| `304_package_insert_small_print` | `7691733082f4f389` |
| `305_vaccination_certificate` | `7691733082f4f389` |
| `306_clinical_protocol_synopsis` | `7691733082f4f389` |
| `310_court_judgment` | `7691733082f4f389` |
| `311_fir_police_form` | `7691733082f4f389` |
| `312_affidavit_stamp_paper` | `7691733082f4f389` |
| `313_power_of_attorney` | `7691733082f4f389` |
| `314_tender_rfp_boq` | `7691733082f4f389` |
| `315_gazette_notification` | `7691733082f4f389` |
| `316_contract_with_schedules` | `7691733082f4f389` |
| `317_rti_response` | `7691733082f4f389` |
| `318_court_summons_form` | `7691733082f4f389` |
| `31_times_body_arial_headings` | `7691733082f4f389` |
| `321_auditors_report` | `7691733082f4f389` |
| `322_mutual_fund_factsheet` | `7691733082f4f389` |
| `323_credit_card_statement` | `7691733082f4f389` |
| `324_loan_amortisation_schedule` | `7691733082f4f389` |
| `326_itr_computation` | `7691733082f4f389` |
| `32_serif_nondefault_body` | `7691733082f4f389` |
| `331_pid_diagram` | `7691733082f4f389` |
| `332_bom_on_drawing` | `7691733082f4f389` |
| `334_patent_document` | `7691733082f4f389` |
| `335_msds_safety_data_sheet` | `7691733082f4f389` |

