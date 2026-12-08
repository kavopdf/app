# Documents, ranked by how close they are to clean — GOOGLE's measurements

**This file is a BUILD PRODUCT.** Generated from `benchmarks/gverify/` by `docs-rank.py`. Never edit it by hand — `docs-rank.py --check` fails the moment the committed table stops matching the store, and `health.py` runs that check every pass.

Every number here is read out of the store at generation time. `docs-rank.py --verify` re-derives all of it and compares this file against that derivation line by line.

    documents in the store   244
    clean, every check       0
    failing at least one     54
    not scored (page count)  190
    engine                   8ed6314ca0c29f8c

## Distance to clean

A document with one check left is finished outright by one class fix. This is the cheapest work on the board, and it is the only place a fix shows up before the clean count moves: clearing a class pushes documents down this table.

| checks left | documents |
|---:|---:|
| 1 | 4 |
| 2 | 3 |
| 3 | 18 |
| 4 | 3 |
| 5 | 7 |
| 6 | 5 |
| 7 | 4 |
| 8 | 1 |
| 9 | 5 |
| 10 | 3 |
| 11 | 1 |

## Every failing document, cheapest first

| document | checks left | which checks |
|---|---:|---|
| `413_tagged_pdf_actualtext` | **1** | `18_displacement` |
| `414_transparency_softmask` | **1** | `18_displacement` |
| `415_inline_images` | **1** | `18_displacement` |
| `417_rotate180_and_mirrored` | **1** | `18_displacement` |
| `304_package_insert_small_print` | **2** | `18_displacement`, `23_line_pitch` |
| `393_spectrum_peak_table` | **2** | `18_displacement`, `23_line_pitch` |
| `410_form_xobject_reused` | **2** | `18_displacement`, `23_line_pitch` |
| `306_clinical_protocol_synopsis` | **3** | `18_displacement`, `23_line_pitch`, `25_invisible_text` |
| `317_rti_response` | **3** | `18_displacement`, `23_line_pitch`, `60_text_column_right_edge` |
| `372_timesheet_grid` | **3** | `18_displacement`, `23_line_pitch`, `25_invisible_text` |
| `392_statistical_console_output` | **3** | `18_displacement`, `23_line_pitch`, `47_margins` |
| `407_id_card_front_back` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `411_nested_xobject_transforms` | **3** | `04_chars_missing`, `17_matched_runs`, `18_displacement` |
| `412_page_labels_roman` | **3** | `18_displacement`, `23_line_pitch`, `44_header_footer` |
| `416_many_tiny_pages` | **3** | `18_displacement`, `23_line_pitch`, `44_header_footer` |
| `602_bookmarked_annual_report` | **3** | `18_displacement`, `23_line_pitch`, `52_outline` |
| `checkbox-blank-05` | **3** | `18_displacement`, `23_line_pitch`, `47_margins` |
| `hand-note-mixed-03` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `hand-note-plain-02` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `hand-note-ruled-01` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `hand-note-stamp-04` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `scan-form-clean-05` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `scan-form-shadow-06` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `scan-receipt-07` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `scan-tilted-08` | **3** | `05_chars_extra`, `13_text_colours`, `28_clipped_at_edge` |
| `404_sudoku_grid` | **4** | `18_displacement`, `23_line_pitch`, `43_within_10pt_x`, `47_margins` |
| `601_fillable_admission_form` | **4** | `18_displacement`, `23_line_pitch`, `42_justification_edges`, `51_field_values` |
| `checkbox-acroform-08` | **4** | `18_displacement`, `23_line_pitch`, `47_margins`, `51_field_values` |
| `311_fir_police_form` | **5** | `04_chars_missing`, `18_displacement`, `23_line_pitch`, `45_char_accuracy`, `60_text_column_right_edge` |
| `324_loan_amortisation_schedule` | **5** | `18_displacement`, `23_line_pitch`, `25_invisible_text`, `44_header_footer`, `61_blank_not_filled` |
| `335_msds_safety_data_sheet` | **5** | `18_displacement`, `23_line_pitch`, `25_invisible_text`, `59_shape_anchor`, `60_text_column_right_edge` |
| `364_event_ticket` | **5** | `04_chars_missing`, `18_displacement`, `23_line_pitch`, `45_char_accuracy`, `59_shape_anchor` |
| `380_runbook_terminal_output` | **5** | `18_displacement`, `23_line_pitch`, `25_invisible_text`, `47_margins`, `59_shape_anchor` |
| `600_reviewed_invoice_with_annotations` | **5** | `05_chars_extra`, `18_displacement`, `23_line_pitch`, `50_annotation_text`, `62_table_columns` |
| `script-mixed-indian-07` | **5** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `23_line_pitch` |
| `20_numbered_list_separate_column_txtpos` | **6** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `44_header_footer`, `45_char_accuracy` |
| `gst-invoice-horizontal-rules-only` | **6** | `04_chars_missing`, `18_displacement`, `23_line_pitch`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` |
| `script-bengali-02` | **6** | `05_chars_extra`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `43_within_10pt_x`, `47_margins` |
| `script-malayalam-06` | **6** | `05_chars_extra`, `17_matched_runs`, `18_displacement`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` |
| `script-telugu-03` | **6** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `43_within_10pt_x`, `47_margins` |
| `383_api_docs_page` | **7** | `18_displacement`, `23_line_pitch`, `25_invisible_text`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge`, `66_table_cell_width` |
| `400_comic_page_speech_bubbles` | **7** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `45_char_accuracy`, `59_shape_anchor` |
| `66_two_col_footnotes_bottom` | **7** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `44_header_footer`, `45_char_accuracy` |
| `legal-lineno-table-04` | **7** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `magazine-2col-pullquote-spanning` | **8** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` |
| `15_stamp_on_scanned_page` | **9** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `31_pages_lost_their_text`, `35_rotation`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor` |
| `331_pid_diagram` | **9** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `59_shape_anchor` |
| `65_two_col_full_width_figure_caption` | **9** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `policy-2col-spanning-section-heading` | **9** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `script-gujarati-04` | **9** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `43_within_10pt_x`, `44_header_footer`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge` |
| `322_mutual_fund_factsheet` | **10** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `25_invisible_text`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `69_two_col_legal_numbered_clauses` | **10** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `38_list_markers`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` |
| `eq-inline-01` | **10** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `34c_span_weight_match`, `36_underline_rules`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `323_credit_card_statement` | **11** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `25_invisible_text`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge`, `66_table_cell_width` |

## Not scored — the page count did not match

A refusal is a defect, not a pass. These could not be compared line by line.

| document |
|---|
| `01_stamp_rotated_15deg_upright` |
| `02_stamp_rotated_15deg_upleft` |
| `03_stamp_vertical_90deg` |
| `041122-Account_Opening_Form` |
| `04_stamp_180deg_upside_down` |
| `05_round_company_seal_curved_text` |
| `06_rect_paid_stamp_red_transparent` |
| `07_stamp_over_table` |
| `08_two_overlapping_stamps` |
| `09_stamp_font_not_embedded` |
| `10_stamp_as_image` |
| `11_stamp_with_signature_image` |
| `12_stamp_across_page_break` |
| `13_stamp_non_english` |
| `14_stamp_chars_positioned_td` |
| `16_right_aligned_amounts_txtpos` |
| `17_three_column_widths_txtpos` |
| `18_centred_heading_left_body_txtpos` |
| `19_hanging_indent_txtpos` |
| `21_form_labels_x60_values_x300_txtpos` |
| `22_invoice_four_columns_txtpos` |
| `23_timetable_grid_txtpos` |
| `24_address_block_indents_txtpos` |
| `25_signature_block_underscores_txtpos` |
| `26_footnote_marker_bottom_note_txtpos` |
| `27_two_column_left_short_txtpos` |
| `28_value_overflows_cell_txtpos` |
| `29_dot_leaders_txtpos` |
| `300_prescription_rx` |
| `301_lab_report_panel` |
| `302_radiology_report` |
| `303_discharge_summary` |
| `305_vaccination_certificate` |
| `30_mixed_font_sizes_one_baseline_txtpos` |
| `310_court_judgment` |
| `312_affidavit_stamp_paper` |
| `313_power_of_attorney` |
| `314_tender_rfp_boq` |
| `315_gazette_notification` |
| `316_contract_with_schedules` |
| `318_court_summons_form` |
| `31_times_body_arial_headings` |
| `320_balance_sheet_statutory` |
| `321_auditors_report` |
| `325_demat_holdings_statement` |
| `326_itr_computation` |
| `32_serif_nondefault_body` |
| `330_cad_drawing_sheet` |
| `332_bom_on_drawing` |
| `333_datasheet_spec_tables` |
| `334_patent_document` |
| `33_sans_nondefault_body` |
| `340_bill_of_lading` |
| `341_shipping_manifest` |
| `342_packing_list` |
| `343_air_waybill` |
| `344_customs_declaration` |
| `34_monospace_document` |
| `350_question_paper` |
| `351_omr_answer_sheet` |
| `352_certificate_ornate_border` |
| `353_admit_card` |
| `35_four_typefaces_one_page` |
| `360_restaurant_menu` |
| `361_product_catalogue_grid` |
| `362_price_list_dense` |
| `363_warranty_card` |
| `365_recipe_card` |
| `36_embedded_subset_font` |
| `370_offer_letter` |
| `371_experience_certificate` |
| `373_leave_application_form` |
| `374_org_chart` |
| `375_attendance_register` |
| `37_font_not_embedded_substitution` |
| `381_incident_report_timeline` |
| `382_architecture_diagram` |
| `38_faux_bold_italic_synthesised` |
| `390_wide_data_appendix` |
| `391_survey_questionnaire_grid` |
| `394_map_with_legend` |
| `39_small_caps_letter_spacing` |
| `401_trifold_brochure` |
| `402_calendar_month_grid` |
| `403_crossword_puzzle` |
| `405_sheet_music_lyrics` |
| `406_passport_mrz_page` |
| `40_devanagari_shaping_font` |
| `41_coloured_headings_white_bg` |
| `42_table_coloured_header_alternating_rows` |
| `43_red_stamp_over_black_text` |
| `44_coloured_underlined_hyperlinks` |
| `45_coloured_callout_box` |
| `46_chart_coloured_labels_body_text` |
| `47_grey_body_black_headings` |
| `48_form_coloured_border_coloured_values` |
| `49_coloured_background_block_paragraph` |
| `50_invoice_coloured_total_row` |
| `51_two_cm_margins` |
| `52_one_cm_margin_wide_body` |
| `53_single_space_body_15_headings` |
| `54_two_column_body_full_width_header_footer` |
| `55_sidebar_box_beside_body` |
| `56_table_indented_from_margin` |
| `57_centred_title_page_left_body_pages` |
| `58_header_rule_footer_rule` |
| `59_landscape_mixed_portrait` |
| `60_page_border` |
| `61_two_col_abstract_spanning` |
| `62_two_col_newsletter_pull_quote` |
| `63_three_column_brochure` |
| `64_newspaper_uneven_columns_ad_boxes` |
| `67_two_col_with_sidebar` |
| `68_journal_wide_table_spanning` |
| `70_magazine_drop_cap_photo_caption` |
| `71_invoice_space_aligned_no_rules` |
| `72_bank_statement_no_rules_right_amounts` |
| `73_marksheet_subject_marks_grade` |
| `74_balance_sheet_indented_subitems` |
| `75_merged_header_cell_three_columns` |
| `76_devanagari_table` |
| `77_arabic_rtl_document` |
| `78_mixed_english_devanagari_line` |
| `79_inr_indian_digit_grouping_table` |
| `80_gstin_pan_cin_ifsc_table` |
| `academic-paper-ieee-2col-abstract` |
| `Account_Opening_Form_Fillable_filled` |
| `admission-form-labels-left-boxes-right` |
| `admit-card` |
| `annual-review-2col-uneven-columns` |
| `balance-sheet-and-profit-loss` |
| `balance-sheet-two-columns-of-figures` |
| `bank-statement-5-pages` |
| `bank-statement-horizontal-rules-only` |
| `boq-horizontal-rules-only` |
| `boq-tender-bill-of-quantities` |
| `brochure-3col-with-sidebar-box` |
| `bus-timetable-station-left-times-right` |
| `checkbox-mixed-07` |
| `checkbox-ticked-06` |
| `delivery-challan` |
| `electricity-bill` |
| `eq-display-02` |
| `eq-fraction-03` |
| `eq-integral-04` |
| `eq-matrix-05` |
| `eq-mixed-06` |
| `eway-bill` |
| `form16-part-b` |
| `gst-invoice-3line-items` |
| `gst-invoice-multipage-item-table` |
| `gst-invoice-with-qr-code` |
| `insurance-policy-schedule` |
| `invoice-line-items-qty-rate-amount` |
| `itr-computation-with-slab-table` |
| `journal-2col-with-footnotes` |
| `landscape-page-inside-portrait-document` |
| `legal-indian-court-03` |
| `legal-pleading-us-01` |
| `legal-pleading-us-02` |
| `marksheet-subject-left-marks-right` |
| `marksheet-university-consolidated` |
| `mobile-bill` |
| `mutual-fund-statement` |
| `newsletter-3col-header-footer` |
| `newspaper-2col-fullwidth-headline` |
| `one-page-rotated-180-degrees` |
| `payslip-label-left-amount-right` |
| `Prakashan_Print_Fidelity_Handbook` |
| `price-list-2col-dense-right-aligned` |
| `price-list-right-aligned-amounts` |
| `product-catalogue-code-left-price-right` |
| `property-tax-receipt` |
| `purchase-order` |
| `question-paper-marks-right-margin` |
| `report-2col-table-spanning-both-columns` |
| `salary-slip-corporate` |
| `salary-slip-factory-wages` |
| `script-devanagari-heavy-08` |
| `script-kannada-05` |
| `script-tamil-01` |
| `table-across-page-break-repeated-header` |
| `table-inside-two-column-page` |
| `table-of-contents-dot-leaders` |
| `table-with-merged-cells` |
| `table-with-no-header-row` |
| `table-with-rotated-header` |
| `text-held-twice-shadow-text` |
| `two-tables-stacked-with-no-gap` |
| `very-long-single-column-table` |

