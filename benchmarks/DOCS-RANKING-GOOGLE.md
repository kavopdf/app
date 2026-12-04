# Documents, ranked by how close they are to clean — GOOGLE's measurements

**This file is a BUILD PRODUCT.** Generated from `benchmarks/gverify/` by `docs-rank.py`. Never edit it by hand — `docs-rank.py --check` fails the moment the committed table stops matching the store, and `health.py` runs that check every pass.

Every number here is read out of the store at generation time. `docs-rank.py --verify` re-derives all of it and compares this file against that derivation line by line.

    documents in the store   244
    clean, every check       38
    failing at least one     80
    not scored (page count)  8
    on another engine        118   <- their verdict is not this engine's
    of which clean           32   <- no failing check on their own engine
        41_coloured_headings_white_bg, 50_invoice_coloured_total_row, 51_two_cm_margins, 53_single_space_body_15_headings, 54_two_column_body_full_width_header_footer, 55_sidebar_box_beside_body, 61_two_col_abstract_spanning, 62_two_col_newsletter_pull_quote, 63_three_column_brochure, 67_two_col_with_sidebar, 71_invoice_space_aligned_no_rules, 73_marksheet_subject_marks_grade
    engine                   ea8e0248e6d72c51

## Distance to clean

A document with one check left is finished outright by one class fix. This is the cheapest work on the board, and it is the only place a fix shows up before the clean count moves: clearing a class pushes documents down this table.

| checks left | documents |
|---:|---:|
| 1 | 17 |
| 2 | 16 |
| 3 | 11 |
| 4 | 16 |
| 5 | 8 |
| 6 | 4 |
| 7 | 3 |
| 8 | 4 |
| 9 | 1 |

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
| `340_bill_of_lading` | **1** | `18_displacement` |
| `341_shipping_manifest` | **1** | `18_displacement` |
| `342_packing_list` | **1** | `18_displacement` |
| `343_air_waybill` | **1** | `18_displacement` |
| `363_warranty_card` | **1** | `18_displacement` |
| `380_runbook_terminal_output` | **1** | `47_margins` |
| `381_incident_report_timeline` | **1** | `04_chars_missing` |
| `392_statistical_console_output` | **1** | `47_margins` |
| `403_crossword_puzzle` | **1** | `18_displacement` |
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
| `372_timesheet_grid` | **2** | `18_displacement`, `59_shape_anchor` |
| `393_spectrum_peak_table` | **2** | `18_displacement`, `59_shape_anchor` |
| `411_nested_xobject_transforms` | **2** | `04_chars_missing`, `17_matched_runs` |
| `412_page_labels_roman` | **2** | `18_displacement`, `27_text_off_page` |
| `42_table_coloured_header_alternating_rows` | **2** | `18_displacement`, `59_shape_anchor` |
| `44_coloured_underlined_hyperlinks` | **2** | `40_link_targets`, `46_text_crossing_rule` |
| `28_value_overflows_cell_txtpos` | **3** | `43_within_10pt_x`, `47_margins`, `59_shape_anchor` |
| `312_affidavit_stamp_paper` | **3** | `04_chars_missing`, `13_text_colours`, `17_matched_runs` |
| `324_loan_amortisation_schedule` | **3** | `18_displacement`, `27_text_off_page`, `59_shape_anchor` |
| `333_datasheet_spec_tables` | **3** | `18_displacement`, `59_shape_anchor`, `66_table_cell_width` |
| `360_restaurant_menu` | **3** | `18_displacement`, `43_within_10pt_x`, `47_margins` |
| `364_event_ticket` | **3** | `04_chars_missing`, `18_displacement`, `45_char_accuracy` |
| `374_org_chart` | **3** | `18_displacement`, `26_text_overlap`, `59_shape_anchor` |
| `390_wide_data_appendix` | **3** | `47_margins`, `59_shape_anchor`, `66_table_cell_width` |
| `39_small_caps_letter_spacing` | **3** | `26_text_overlap`, `43_within_10pt_x`, `47_margins` |
| `406_passport_mrz_page` | **3** | `18_displacement`, `59_shape_anchor`, `60_text_column_right_edge` |
| `40_devanagari_shaping_font` | **3** | `34a_span_size_match`, `38_list_markers`, `47_margins` |
| `02_stamp_rotated_15deg_upleft` | **4** | `04_chars_missing`, `13_text_colours`, `35_rotation`, `46_text_crossing_rule` |
| `09_stamp_font_not_embedded` | **4** | `04_chars_missing`, `13_text_colours`, `35_rotation`, `59_shape_anchor` |
| `20_numbered_list_separate_column_txtpos` | **4** | `04_chars_missing`, `17_matched_runs`, `44_header_footer`, `45_char_accuracy` |
| `25_signature_block_underscores_txtpos` | **4** | `04_chars_missing`, `18_displacement`, `45_char_accuracy`, `60_text_column_right_edge` |
| `311_fir_police_form` | **4** | `04_chars_missing`, `18_displacement`, `45_char_accuracy`, `60_text_column_right_edge` |
| `314_tender_rfp_boq` | **4** | `18_displacement`, `42_justification_edges`, `59_shape_anchor`, `63_table_rows` |
| `330_cad_drawing_sheet` | **4** | `04_chars_missing`, `18_displacement`, `45_char_accuracy`, `47_margins` |
| `344_customs_declaration` | **4** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `60_text_column_right_edge` |
| `352_certificate_ornate_border` | **4** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `45_char_accuracy` |
| `373_leave_application_form` | **4** | `18_displacement`, `23_line_pitch`, `59_shape_anchor`, `60_text_column_right_edge` |
| `375_attendance_register` | **4** | `18_displacement`, `43_within_10pt_x`, `47_margins`, `59_shape_anchor` |
| `38_faux_bold_italic_synthesised` | **4** | `04_chars_missing`, `18_displacement`, `59_shape_anchor`, `60_text_column_right_edge` |
| `404_sudoku_grid` | **4** | `18_displacement`, `23_line_pitch`, `47_margins`, `59_shape_anchor` |
| `405_sheet_music_lyrics` | **4** | `18_displacement`, `45_char_accuracy`, `46_text_crossing_rule`, `60_text_column_right_edge` |
| `417_rotate180_and_mirrored` | **4** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `27_text_off_page` |
| `43_red_stamp_over_black_text` | **4** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `35_rotation` |
| `01_stamp_rotated_15deg_upright` | **5** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `35_rotation`, `59_shape_anchor` |
| `03_stamp_vertical_90deg` | **5** | `04_chars_missing`, `13_text_colours`, `35_rotation`, `62_table_columns`, `63_table_rows` |
| `06_rect_paid_stamp_red_transparent` | **5** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `35_rotation`, `59_shape_anchor` |
| `11_stamp_with_signature_image` | **5** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `35_rotation`, `45_char_accuracy` |
| `305_vaccination_certificate` | **5** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `43_within_10pt_x`, `45_char_accuracy` |
| `332_bom_on_drawing` | **5** | `18_displacement`, `26_text_overlap`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge` |
| `353_admit_card` | **5** | `04_chars_missing`, `18_displacement`, `26_text_overlap`, `44_header_footer`, `59_shape_anchor` |
| `371_experience_certificate` | **5** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `45_char_accuracy`, `59_shape_anchor` |
| `04_stamp_180deg_upside_down` | **6** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `35_rotation`, `59_shape_anchor`, `60_text_column_right_edge` |
| `14_stamp_chars_positioned_td` | **6** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `383_api_docs_page` | **6** | `04_chars_missing`, `18_displacement`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge`, `66_table_cell_width` |
| `400_comic_page_speech_bubbles` | **6** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `45_char_accuracy`, `59_shape_anchor` |
| `08_two_overlapping_stamps` | **7** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `35_rotation`, `45_char_accuracy`, `59_shape_anchor` |
| `13_stamp_non_english` | **7** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `35_rotation`, `45_char_accuracy`, `59_shape_anchor` |
| `323_credit_card_statement` | **7** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `45_char_accuracy`, `60_text_column_right_edge`, `66_table_cell_width` |
| `07_stamp_over_table` | **8** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `26_text_overlap`, `35_rotation`, `43_within_10pt_x`, `47_margins`, `59_shape_anchor` |
| `318_court_summons_form` | **8** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `322_mutual_fund_factsheet` | **8** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` |
| `331_pid_diagram` | **8** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `59_shape_anchor` |
| `15_stamp_on_scanned_page` | **9** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `31_pages_lost_their_text`, `35_rotation`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor` |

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
| `361_product_catalogue_grid` |
| `362_price_list_dense` |
| `36_embedded_subset_font` |
| `370_offer_letter` |
| `37_font_not_embedded_substitution` |
| `382_architecture_diagram` |
| `391_survey_questionnaire_grid` |
| `394_map_with_legend` |
| `402_calendar_month_grid` |
| `407_id_card_front_back` |
| `410_form_xobject_reused` |
| `413_tagged_pdf_actualtext` |
| `414_transparency_softmask` |
| `415_inline_images` |
| `45_coloured_callout_box` |
| `46_chart_coloured_labels_body_text` |
| `47_grey_body_black_headings` |
| `48_form_coloured_border_coloured_values` |
| `49_coloured_background_block_paragraph` |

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
| `365_recipe_card` | `ffc0602ac3221d26` |
| `416_many_tiny_pages` | `ffc0602ac3221d26` |
| `41_coloured_headings_white_bg` | `ffc0602ac3221d26` |
| `50_invoice_coloured_total_row` | `070054f9fae91c57` |
| `51_two_cm_margins` | `070054f9fae91c57` |
| `52_one_cm_margin_wide_body` | `ffc0602ac3221d26` |
| `53_single_space_body_15_headings` | `ffc0602ac3221d26` |
| `54_two_column_body_full_width_header_footer` | `070054f9fae91c57` |
| `55_sidebar_box_beside_body` | `070054f9fae91c57` |
| `56_table_indented_from_margin` | `ffc0602ac3221d26` |
| `57_centred_title_page_left_body_pages` | `ffc0602ac3221d26` |
| `58_header_rule_footer_rule` | `070054f9fae91c57` |
| `59_landscape_mixed_portrait` | `070054f9fae91c57` |
| `600_reviewed_invoice_with_annotations` | `ffc0602ac3221d26` |
| `601_fillable_admission_form` | `ffc0602ac3221d26` |
| `602_bookmarked_annual_report` | `070054f9fae91c57` |
| `61_two_col_abstract_spanning` | `ffc0602ac3221d26` |
| `62_two_col_newsletter_pull_quote` | `ffc0602ac3221d26` |
| `63_three_column_brochure` | `070054f9fae91c57` |
| `64_newspaper_uneven_columns_ad_boxes` | `070054f9fae91c57` |
| `65_two_col_full_width_figure_caption` | `ffc0602ac3221d26` |
| `66_two_col_footnotes_bottom` | `ffc0602ac3221d26` |
| `67_two_col_with_sidebar` | `070054f9fae91c57` |
| `68_journal_wide_table_spanning` | `070054f9fae91c57` |
| `69_two_col_legal_numbered_clauses` | `ffc0602ac3221d26` |
| `70_magazine_drop_cap_photo_caption` | `ffc0602ac3221d26` |
| `71_invoice_space_aligned_no_rules` | `070054f9fae91c57` |
| `72_bank_statement_no_rules_right_amounts` | `070054f9fae91c57` |
| `73_marksheet_subject_marks_grade` | `ffc0602ac3221d26` |
| `74_balance_sheet_indented_subitems` | `ffc0602ac3221d26` |
| `75_merged_header_cell_three_columns` | `070054f9fae91c57` |
| `76_devanagari_table` | `070054f9fae91c57` |
| `77_arabic_rtl_document` | `ffc0602ac3221d26` |
| `78_mixed_english_devanagari_line` | `ffc0602ac3221d26` |
| `79_inr_indian_digit_grouping_table` | `070054f9fae91c57` |
| `80_gstin_pan_cin_ifsc_table` | `070054f9fae91c57` |
| `academic-paper-ieee-2col-abstract` | `070054f9fae91c57` |
| `admission-form-labels-left-boxes-right` | `070054f9fae91c57` |
| `admit-card` | `ffc0602ac3221d26` |
| `annual-review-2col-uneven-columns` | `ffc0602ac3221d26` |
| `balance-sheet-and-profit-loss` | `070054f9fae91c57` |
| `balance-sheet-two-columns-of-figures` | `070054f9fae91c57` |
| `bank-statement-5-pages` | `ffc0602ac3221d26` |
| `bank-statement-horizontal-rules-only` | `ffc0602ac3221d26` |
| `boq-horizontal-rules-only` | `070054f9fae91c57` |
| `boq-tender-bill-of-quantities` | `070054f9fae91c57` |
| `brochure-3col-with-sidebar-box` | `ffc0602ac3221d26` |
| `bus-timetable-station-left-times-right` | `ffc0602ac3221d26` |
| `checkbox-acroform-08` | `070054f9fae91c57` |
| `checkbox-blank-05` | `070054f9fae91c57` |
| `checkbox-mixed-07` | `ffc0602ac3221d26` |
| `checkbox-ticked-06` | `ffc0602ac3221d26` |
| `delivery-challan` | `070054f9fae91c57` |
| `electricity-bill` | `070054f9fae91c57` |
| `eq-display-02` | `ffc0602ac3221d26` |
| `eq-fraction-03` | `ffc0602ac3221d26` |
| `eq-inline-01` | `070054f9fae91c57` |
| `eq-integral-04` | `070054f9fae91c57` |
| `eq-matrix-05` | `ffc0602ac3221d26` |
| `eq-mixed-06` | `ffc0602ac3221d26` |
| `eway-bill` | `070054f9fae91c57` |
| `form16-part-b` | `070054f9fae91c57` |
| `gst-invoice-3line-items` | `ffc0602ac3221d26` |
| `gst-invoice-horizontal-rules-only` | `ffc0602ac3221d26` |
| `gst-invoice-multipage-item-table` | `070054f9fae91c57` |
| `gst-invoice-with-qr-code` | `070054f9fae91c57` |
| `hand-note-mixed-03` | `ffc0602ac3221d26` |
| `hand-note-plain-02` | `ffc0602ac3221d26` |
| `hand-note-ruled-01` | `070054f9fae91c57` |
| `hand-note-stamp-04` | `ffc0602ac3221d26` |
| `insurance-policy-schedule` | `ffc0602ac3221d26` |
| `invoice-line-items-qty-rate-amount` | `ffc0602ac3221d26` |
| `journal-2col-with-footnotes` | `ffc0602ac3221d26` |
| `landscape-page-inside-portrait-document` | `ffc0602ac3221d26` |
| `legal-indian-court-03` | `ffc0602ac3221d26` |
| `legal-lineno-table-04` | `070054f9fae91c57` |
| `legal-pleading-us-01` | `070054f9fae91c57` |
| `legal-pleading-us-02` | `ffc0602ac3221d26` |
| `magazine-2col-pullquote-spanning` | `ffc0602ac3221d26` |
| `marksheet-subject-left-marks-right` | `070054f9fae91c57` |
| `marksheet-university-consolidated` | `070054f9fae91c57` |
| `mobile-bill` | `ffc0602ac3221d26` |
| `mutual-fund-statement` | `ffc0602ac3221d26` |
| `newsletter-3col-header-footer` | `070054f9fae91c57` |
| `newspaper-2col-fullwidth-headline` | `070054f9fae91c57` |
| `one-page-rotated-180-degrees` | `ffc0602ac3221d26` |
| `payslip-label-left-amount-right` | `ffc0602ac3221d26` |
| `policy-2col-spanning-section-heading` | `070054f9fae91c57` |
| `price-list-2col-dense-right-aligned` | `070054f9fae91c57` |
| `price-list-right-aligned-amounts` | `ffc0602ac3221d26` |
| `product-catalogue-code-left-price-right` | `ffc0602ac3221d26` |
| `property-tax-receipt` | `070054f9fae91c57` |
| `purchase-order` | `070054f9fae91c57` |
| `question-paper-marks-right-margin` | `ffc0602ac3221d26` |
| `report-2col-table-spanning-both-columns` | `ffc0602ac3221d26` |
| `salary-slip-corporate` | `070054f9fae91c57` |
| `salary-slip-factory-wages` | `070054f9fae91c57` |
| `scan-form-clean-05` | `ffc0602ac3221d26` |
| `scan-form-shadow-06` | `ffc0602ac3221d26` |
| `scan-receipt-07` | `070054f9fae91c57` |
| `scan-tilted-08` | `ffc0602ac3221d26` |
| `script-bengali-02` | `ffc0602ac3221d26` |
| `script-devanagari-heavy-08` | `ffc0602ac3221d26` |
| `script-gujarati-04` | `ffc0602ac3221d26` |
| `script-kannada-05` | `ffc0602ac3221d26` |
| `script-malayalam-06` | `ffc0602ac3221d26` |
| `script-mixed-indian-07` | `ffc0602ac3221d26` |
| `script-tamil-01` | `ffc0602ac3221d26` |
| `script-telugu-03` | `ffc0602ac3221d26` |
| `table-across-page-break-repeated-header` | `ffc0602ac3221d26` |
| `table-inside-two-column-page` | `ffc0602ac3221d26` |
| `table-of-contents-dot-leaders` | `ffc0602ac3221d26` |
| `table-with-merged-cells` | `ffc0602ac3221d26` |
| `table-with-no-header-row` | `ffc0602ac3221d26` |
| `table-with-rotated-header` | `ffc0602ac3221d26` |
| `text-held-twice-shadow-text` | `ffc0602ac3221d26` |
| `two-tables-stacked-with-no-gap` | `ffc0602ac3221d26` |
| `very-long-single-column-table` | `ffc0602ac3221d26` |

