# Documents, ranked by how close they are to clean — GOOGLE's measurements

**This file is a BUILD PRODUCT.** Generated from `benchmarks/gverify/` by `docs-rank.py`. Never edit it by hand — `docs-rank.py --check` fails the moment the committed table stops matching the store, and `health.py` runs that check every pass.

Every number here is read out of the store at generation time. `docs-rank.py --verify` re-derives all of it and compares this file against that derivation line by line.

    documents in the store   244
    clean, every check       43
    failing at least one     97
    not scored (page count)  8
    on another engine        96   <- their verdict is not this engine's
    of which clean           28   <- no failing check on their own engine
        361_product_catalogue_grid, 37_font_not_embedded_substitution, 382_architecture_diagram, 391_survey_questionnaire_grid, 407_id_card_front_back, 413_tagged_pdf_actualtext, 45_coloured_callout_box, 48_form_coloured_border_coloured_values, 49_coloured_background_block_paragraph, 53_single_space_body_15_headings, 61_two_col_abstract_spanning, 62_two_col_newsletter_pull_quote
    engine                   ebbffd9f8191d9ca

## Distance to clean

A document with one check left is finished outright by one class fix. This is the cheapest work on the board, and it is the only place a fix shows up before the clean count moves: clearing a class pushes documents down this table.

| checks left | documents |
|---:|---:|
| 1 | 23 |
| 2 | 19 |
| 3 | 15 |
| 4 | 17 |
| 5 | 8 |
| 6 | 2 |
| 7 | 4 |
| 8 | 6 |
| 9 | 1 |
| 11 | 2 |

## Every failing document, cheapest first

| document | checks left | which checks |
|---|---:|---|
| `29_dot_leaders_txtpos` | **1** | `18_displacement` |
| `301_lab_report_panel` | **1** | `60_text_column_right_edge` |
| `306_clinical_protocol_synopsis` | **1** | `18_displacement` |
| `30_mixed_font_sizes_one_baseline_txtpos` | **1** | `18_displacement` |
| `317_rti_response` | **1** | `47_margins` |
| `320_balance_sheet_statutory` | **1** | `18_displacement` |
| `335_msds_safety_data_sheet` | **1** | `18_displacement` |
| `33_sans_nondefault_body` | **1** | `46_text_crossing_rule` |
| `341_shipping_manifest` | **1** | `18_displacement` |
| `342_packing_list` | **1** | `18_displacement` |
| `343_air_waybill` | **1** | `18_displacement` |
| `363_warranty_card` | **1** | `18_displacement` |
| `380_runbook_terminal_output` | **1** | `47_margins` |
| `381_incident_report_timeline` | **1** | `04_chars_missing` |
| `72_bank_statement_no_rules_right_amounts` | **1** | `18_displacement` |
| `79_inr_indian_digit_grouping_table` | **1** | `59_shape_anchor` |
| `boq-tender-bill-of-quantities` | **1** | `60_text_column_right_edge` |
| `eway-bill` | **1** | `18_displacement` |
| `gst-invoice-with-qr-code` | **1** | `66_table_cell_width` |
| `legal-pleading-us-01` | **1** | `18_displacement` |
| `marksheet-subject-left-marks-right` | **1** | `18_displacement` |
| `marksheet-university-consolidated` | **1** | `18_displacement` |
| `price-list-2col-dense-right-aligned` | **1** | `18_displacement` |
| `10_stamp_as_image` | **2** | `18_displacement`, `59_shape_anchor` |
| `12_stamp_across_page_break` | **2** | `05_chars_extra`, `27_text_off_page` |
| `21_form_labels_x60_values_x300_txtpos` | **2** | `43_within_10pt_x`, `47_margins` |
| `22_invoice_four_columns_txtpos` | **2** | `18_displacement`, `46_text_crossing_rule` |
| `23_timetable_grid_txtpos` | **2** | `18_displacement`, `59_shape_anchor` |
| `300_prescription_rx` | **2** | `18_displacement`, `59_shape_anchor` |
| `310_court_judgment` | **2** | `43_within_10pt_x`, `47_margins` |
| `326_itr_computation` | **2** | `60_text_column_right_edge`, `63_table_rows` |
| `351_omr_answer_sheet` | **2** | `18_displacement`, `59_shape_anchor` |
| `35_four_typefaces_one_page` | **2** | `18_displacement`, `59_shape_anchor` |
| `393_spectrum_peak_table` | **2** | `18_displacement`, `59_shape_anchor` |
| `411_nested_xobject_transforms` | **2** | `04_chars_missing`, `17_matched_runs` |
| `42_table_coloured_header_alternating_rows` | **2** | `18_displacement`, `59_shape_anchor` |
| `59_landscape_mixed_portrait` | **2** | `18_displacement`, `59_shape_anchor` |
| `68_journal_wide_table_spanning` | **2** | `18_displacement`, `59_shape_anchor` |
| `balance-sheet-and-profit-loss` | **2** | `18_displacement`, `27_text_off_page` |
| `balance-sheet-two-columns-of-figures` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `boq-horizontal-rules-only` | **2** | `18_displacement`, `45_char_accuracy` |
| `salary-slip-corporate` | **2** | `18_displacement`, `53_embedded_faces` |
| `28_value_overflows_cell_txtpos` | **3** | `43_within_10pt_x`, `47_margins`, `59_shape_anchor` |
| `312_affidavit_stamp_paper` | **3** | `04_chars_missing`, `13_text_colours`, `17_matched_runs` |
| `324_loan_amortisation_schedule` | **3** | `18_displacement`, `27_text_off_page`, `59_shape_anchor` |
| `333_datasheet_spec_tables` | **3** | `18_displacement`, `59_shape_anchor`, `66_table_cell_width` |
| `360_restaurant_menu` | **3** | `18_displacement`, `43_within_10pt_x`, `47_margins` |
| `364_event_ticket` | **3** | `04_chars_missing`, `18_displacement`, `45_char_accuracy` |
| `374_org_chart` | **3** | `18_displacement`, `26_text_overlap`, `59_shape_anchor` |
| `390_wide_data_appendix` | **3** | `47_margins`, `59_shape_anchor`, `66_table_cell_width` |
| `406_passport_mrz_page` | **3** | `18_displacement`, `59_shape_anchor`, `60_text_column_right_edge` |
| `64_newspaper_uneven_columns_ad_boxes` | **3** | `18_displacement`, `23_line_pitch`, `26_text_overlap` |
| `76_devanagari_table` | **3** | `18_displacement`, `34a_span_size_match`, `47_margins` |
| `delivery-challan` | **3** | `04_chars_missing`, `13_text_colours`, `18_displacement` |
| `form16-part-b` | **3** | `04_chars_missing`, `18_displacement`, `27_text_off_page` |
| `newsletter-3col-header-footer` | **3** | `18_displacement`, `26_text_overlap`, `59_shape_anchor` |
| `property-tax-receipt` | **3** | `04_chars_missing`, `13_text_colours`, `18_displacement` |
| `02_stamp_rotated_15deg_upleft` | **4** | `04_chars_missing`, `13_text_colours`, `35_rotation`, `46_text_crossing_rule` |
| `09_stamp_font_not_embedded` | **4** | `04_chars_missing`, `13_text_colours`, `35_rotation`, `59_shape_anchor` |
| `20_numbered_list_separate_column_txtpos` | **4** | `04_chars_missing`, `17_matched_runs`, `44_header_footer`, `45_char_accuracy` |
| `25_signature_block_underscores_txtpos` | **4** | `04_chars_missing`, `18_displacement`, `45_char_accuracy`, `60_text_column_right_edge` |
| `311_fir_police_form` | **4** | `04_chars_missing`, `18_displacement`, `45_char_accuracy`, `60_text_column_right_edge` |
| `314_tender_rfp_boq` | **4** | `18_displacement`, `42_justification_edges`, `59_shape_anchor`, `63_table_rows` |
| `330_cad_drawing_sheet` | **4** | `04_chars_missing`, `18_displacement`, `45_char_accuracy`, `47_margins` |
| `373_leave_application_form` | **4** | `18_displacement`, `23_line_pitch`, `59_shape_anchor`, `60_text_column_right_edge` |
| `38_faux_bold_italic_synthesised` | **4** | `04_chars_missing`, `18_displacement`, `59_shape_anchor`, `60_text_column_right_edge` |
| `405_sheet_music_lyrics` | **4** | `18_displacement`, `45_char_accuracy`, `46_text_crossing_rule`, `60_text_column_right_edge` |
| `43_red_stamp_over_black_text` | **4** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `35_rotation` |
| `58_header_rule_footer_rule` | **4** | `04_chars_missing`, `18_displacement`, `27_text_off_page`, `44_header_footer` |
| `602_bookmarked_annual_report` | **4** | `04_chars_missing`, `18_displacement`, `27_text_off_page`, `52_outline` |
| `75_merged_header_cell_three_columns` | **4** | `18_displacement`, `59_shape_anchor`, `64_table_span_across`, `65_table_span_down` |
| `checkbox-acroform-08` | **4** | `18_displacement`, `47_margins`, `51_field_values`, `59_shape_anchor` |
| `gst-invoice-multipage-item-table` | **4** | `18_displacement`, `25_invisible_text`, `27_text_off_page`, `44_header_footer` |
| `newspaper-2col-fullwidth-headline` | **4** | `04_chars_missing`, `18_displacement`, `26_text_overlap`, `45_char_accuracy` |
| `01_stamp_rotated_15deg_upright` | **5** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `35_rotation`, `59_shape_anchor` |
| `03_stamp_vertical_90deg` | **5** | `04_chars_missing`, `13_text_colours`, `35_rotation`, `62_table_columns`, `63_table_rows` |
| `06_rect_paid_stamp_red_transparent` | **5** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `35_rotation`, `59_shape_anchor` |
| `11_stamp_with_signature_image` | **5** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `35_rotation`, `45_char_accuracy` |
| `305_vaccination_certificate` | **5** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `43_within_10pt_x`, `45_char_accuracy` |
| `332_bom_on_drawing` | **5** | `18_displacement`, `26_text_overlap`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge` |
| `353_admit_card` | **5** | `04_chars_missing`, `18_displacement`, `26_text_overlap`, `44_header_footer`, `59_shape_anchor` |
| `legal-lineno-table-04` | **5** | `04_chars_missing`, `17_matched_runs`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `04_stamp_180deg_upside_down` | **6** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `35_rotation`, `59_shape_anchor`, `60_text_column_right_edge` |
| `14_stamp_chars_positioned_td` | **6** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `08_two_overlapping_stamps` | **7** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `35_rotation`, `45_char_accuracy`, `59_shape_anchor` |
| `13_stamp_non_english` | **7** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `35_rotation`, `45_char_accuracy`, `59_shape_anchor` |
| `323_credit_card_statement` | **7** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `45_char_accuracy`, `60_text_column_right_edge`, `66_table_cell_width` |
| `80_gstin_pan_cin_ifsc_table` | **7** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor` |
| `07_stamp_over_table` | **8** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `26_text_overlap`, `35_rotation`, `43_within_10pt_x`, `47_margins`, `59_shape_anchor` |
| `318_court_summons_form` | **8** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `322_mutual_fund_factsheet` | **8** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` |
| `331_pid_diagram` | **8** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `59_shape_anchor` |
| `academic-paper-ieee-2col-abstract` | **8** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `27_text_off_page`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `policy-2col-spanning-section-heading` | **8** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `15_stamp_on_scanned_page` | **9** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `31_pages_lost_their_text`, `35_rotation`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor` |
| `eq-inline-01` | **11** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `34c_span_weight_match`, `36_underline_rules`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `eq-integral-04` | **11** | `04_chars_missing`, `05_chars_extra`, `10_font_sizes`, `17_matched_runs`, `18_displacement`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |

## Clean

| document |
|---|
| `16_right_aligned_amounts_txtpos` |
| `17_three_column_widths_txtpos` |
| `18_centred_heading_left_body_txtpos` |
| `19_hanging_indent_txtpos` |
| `24_address_block_indents_txtpos` |
| `26_footnote_marker_bottom_note_txtpos` |
| `27_two_column_left_short_txtpos` |
| `302_radiology_report` |
| `303_discharge_summary` |
| `304_package_insert_small_print` |
| `313_power_of_attorney` |
| `315_gazette_notification` |
| `316_contract_with_schedules` |
| `31_times_body_arial_headings` |
| `321_auditors_report` |
| `325_demat_holdings_statement` |
| `32_serif_nondefault_body` |
| `334_patent_document` |
| `34_monospace_document` |
| `362_price_list_dense` |
| `36_embedded_subset_font` |
| `370_offer_letter` |
| `394_map_with_legend` |
| `402_calendar_month_grid` |
| `410_form_xobject_reused` |
| `414_transparency_softmask` |
| `415_inline_images` |
| `46_chart_coloured_labels_body_text` |
| `47_grey_body_black_headings` |
| `50_invoice_coloured_total_row` |
| `51_two_cm_margins` |
| `54_two_column_body_full_width_header_footer` |
| `55_sidebar_box_beside_body` |
| `63_three_column_brochure` |
| `67_two_col_with_sidebar` |
| `71_invoice_space_aligned_no_rules` |
| `admission-form-labels-left-boxes-right` |
| `checkbox-blank-05` |
| `electricity-bill` |
| `hand-note-ruled-01` |
| `purchase-order` |
| `salary-slip-factory-wages` |
| `scan-receipt-07` |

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
| `340_bill_of_lading` | `80af8cbfd6c3df35` |
| `344_customs_declaration` | `80af8cbfd6c3df35` |
| `352_certificate_ornate_border` | `80af8cbfd6c3df35` |
| `361_product_catalogue_grid` | `80af8cbfd6c3df35` |
| `365_recipe_card` | `80af8cbfd6c3df35` |
| `371_experience_certificate` | `80af8cbfd6c3df35` |
| `372_timesheet_grid` | `80af8cbfd6c3df35` |
| `375_attendance_register` | `80af8cbfd6c3df35` |
| `37_font_not_embedded_substitution` | `80af8cbfd6c3df35` |
| `382_architecture_diagram` | `80af8cbfd6c3df35` |
| `383_api_docs_page` | `80af8cbfd6c3df35` |
| `391_survey_questionnaire_grid` | `80af8cbfd6c3df35` |
| `392_statistical_console_output` | `80af8cbfd6c3df35` |
| `39_small_caps_letter_spacing` | `80af8cbfd6c3df35` |
| `400_comic_page_speech_bubbles` | `80af8cbfd6c3df35` |
| `403_crossword_puzzle` | `80af8cbfd6c3df35` |
| `404_sudoku_grid` | `80af8cbfd6c3df35` |
| `407_id_card_front_back` | `80af8cbfd6c3df35` |
| `40_devanagari_shaping_font` | `80af8cbfd6c3df35` |
| `412_page_labels_roman` | `80af8cbfd6c3df35` |
| `413_tagged_pdf_actualtext` | `80af8cbfd6c3df35` |
| `416_many_tiny_pages` | `80af8cbfd6c3df35` |
| `417_rotate180_and_mirrored` | `80af8cbfd6c3df35` |
| `41_coloured_headings_white_bg` | `80af8cbfd6c3df35` |
| `44_coloured_underlined_hyperlinks` | `80af8cbfd6c3df35` |
| `45_coloured_callout_box` | `80af8cbfd6c3df35` |
| `48_form_coloured_border_coloured_values` | `80af8cbfd6c3df35` |
| `49_coloured_background_block_paragraph` | `80af8cbfd6c3df35` |
| `52_one_cm_margin_wide_body` | `80af8cbfd6c3df35` |
| `53_single_space_body_15_headings` | `80af8cbfd6c3df35` |
| `56_table_indented_from_margin` | `80af8cbfd6c3df35` |
| `57_centred_title_page_left_body_pages` | `80af8cbfd6c3df35` |
| `600_reviewed_invoice_with_annotations` | `80af8cbfd6c3df35` |
| `601_fillable_admission_form` | `80af8cbfd6c3df35` |
| `61_two_col_abstract_spanning` | `80af8cbfd6c3df35` |
| `62_two_col_newsletter_pull_quote` | `80af8cbfd6c3df35` |
| `65_two_col_full_width_figure_caption` | `80af8cbfd6c3df35` |
| `66_two_col_footnotes_bottom` | `80af8cbfd6c3df35` |
| `69_two_col_legal_numbered_clauses` | `80af8cbfd6c3df35` |
| `70_magazine_drop_cap_photo_caption` | `80af8cbfd6c3df35` |
| `73_marksheet_subject_marks_grade` | `80af8cbfd6c3df35` |
| `74_balance_sheet_indented_subitems` | `80af8cbfd6c3df35` |
| `77_arabic_rtl_document` | `80af8cbfd6c3df35` |
| `78_mixed_english_devanagari_line` | `80af8cbfd6c3df35` |
| `admit-card` | `80af8cbfd6c3df35` |
| `annual-review-2col-uneven-columns` | `80af8cbfd6c3df35` |
| `bank-statement-5-pages` | `80af8cbfd6c3df35` |
| `bank-statement-horizontal-rules-only` | `80af8cbfd6c3df35` |
| `brochure-3col-with-sidebar-box` | `80af8cbfd6c3df35` |
| `bus-timetable-station-left-times-right` | `80af8cbfd6c3df35` |
| `checkbox-mixed-07` | `80af8cbfd6c3df35` |
| `checkbox-ticked-06` | `80af8cbfd6c3df35` |
| `eq-display-02` | `80af8cbfd6c3df35` |
| `eq-fraction-03` | `80af8cbfd6c3df35` |
| `eq-matrix-05` | `80af8cbfd6c3df35` |
| `eq-mixed-06` | `80af8cbfd6c3df35` |
| `gst-invoice-3line-items` | `80af8cbfd6c3df35` |
| `gst-invoice-horizontal-rules-only` | `80af8cbfd6c3df35` |
| `hand-note-mixed-03` | `80af8cbfd6c3df35` |
| `hand-note-plain-02` | `80af8cbfd6c3df35` |
| `hand-note-stamp-04` | `80af8cbfd6c3df35` |
| `insurance-policy-schedule` | `80af8cbfd6c3df35` |
| `invoice-line-items-qty-rate-amount` | `80af8cbfd6c3df35` |
| `journal-2col-with-footnotes` | `80af8cbfd6c3df35` |
| `landscape-page-inside-portrait-document` | `80af8cbfd6c3df35` |
| `legal-indian-court-03` | `80af8cbfd6c3df35` |
| `legal-pleading-us-02` | `80af8cbfd6c3df35` |
| `magazine-2col-pullquote-spanning` | `80af8cbfd6c3df35` |
| `mobile-bill` | `80af8cbfd6c3df35` |
| `mutual-fund-statement` | `80af8cbfd6c3df35` |
| `one-page-rotated-180-degrees` | `80af8cbfd6c3df35` |
| `payslip-label-left-amount-right` | `80af8cbfd6c3df35` |
| `price-list-right-aligned-amounts` | `80af8cbfd6c3df35` |
| `product-catalogue-code-left-price-right` | `80af8cbfd6c3df35` |
| `question-paper-marks-right-margin` | `80af8cbfd6c3df35` |
| `report-2col-table-spanning-both-columns` | `80af8cbfd6c3df35` |
| `scan-form-clean-05` | `80af8cbfd6c3df35` |
| `scan-form-shadow-06` | `80af8cbfd6c3df35` |
| `scan-tilted-08` | `80af8cbfd6c3df35` |
| `script-bengali-02` | `80af8cbfd6c3df35` |
| `script-devanagari-heavy-08` | `80af8cbfd6c3df35` |
| `script-gujarati-04` | `80af8cbfd6c3df35` |
| `script-kannada-05` | `80af8cbfd6c3df35` |
| `script-malayalam-06` | `80af8cbfd6c3df35` |
| `script-mixed-indian-07` | `80af8cbfd6c3df35` |
| `script-tamil-01` | `80af8cbfd6c3df35` |
| `script-telugu-03` | `80af8cbfd6c3df35` |
| `table-across-page-break-repeated-header` | `80af8cbfd6c3df35` |
| `table-inside-two-column-page` | `80af8cbfd6c3df35` |
| `table-of-contents-dot-leaders` | `80af8cbfd6c3df35` |
| `table-with-merged-cells` | `80af8cbfd6c3df35` |
| `table-with-no-header-row` | `80af8cbfd6c3df35` |
| `table-with-rotated-header` | `80af8cbfd6c3df35` |
| `text-held-twice-shadow-text` | `80af8cbfd6c3df35` |
| `two-tables-stacked-with-no-gap` | `80af8cbfd6c3df35` |
| `very-long-single-column-table` | `80af8cbfd6c3df35` |

