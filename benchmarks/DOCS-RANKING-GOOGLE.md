# Documents, ranked by how close they are to clean — GOOGLE's measurements

**This file is a BUILD PRODUCT.** Generated from `benchmarks/gverify/` by `docs-rank.py`. Never edit it by hand — `docs-rank.py --check` fails the moment the committed table stops matching the store, and `health.py` runs that check every pass.

Every number here is read out of the store at generation time. `docs-rank.py --verify` re-derives all of it and compares this file against that derivation line by line.

    documents in the store   194
    clean, every check       29
    failing at least one     68
    not scored (page count)  8
    on another engine        89   <- their verdict is not this engine's
    of which clean           23   <- no failing check on their own engine
        361_product_catalogue_grid, 37_font_not_embedded_substitution, 413_tagged_pdf_actualtext, 41_coloured_headings_white_bg, 45_coloured_callout_box, 49_coloured_background_block_paragraph, 53_single_space_body_15_headings, 62_two_col_newsletter_pull_quote, 73_marksheet_subject_marks_grade, annual-review-2col-uneven-columns, checkbox-mixed-07, electricity-bill
    engine                   ffc0602ac3221d26

## Distance to clean

A document with one check left is finished outright by one class fix. This is the cheapest work on the board, and it is the only place a fix shows up before the clean count moves: clearing a class pushes documents down this table.

| checks left | documents |
|---:|---:|
| 1 | 29 |
| 2 | 13 |
| 3 | 11 |
| 4 | 9 |
| 5 | 1 |
| 6 | 1 |
| 7 | 1 |
| 8 | 1 |
| 11 | 1 |
| 12 | 1 |

## Every failing document, cheapest first

| document | checks left | which checks |
|---|---:|---|
| `303_discharge_summary` | **1** | `18_displacement` |
| `306_clinical_protocol_synopsis` | **1** | `18_displacement` |
| `317_rti_response` | **1** | `47_margins` |
| `320_balance_sheet_statutory` | **1** | `18_displacement` |
| `325_demat_holdings_statement` | **1** | `18_displacement` |
| `335_msds_safety_data_sheet` | **1** | `18_displacement` |
| `340_bill_of_lading` | **1** | `18_displacement` |
| `341_shipping_manifest` | **1** | `18_displacement` |
| `342_packing_list` | **1** | `18_displacement` |
| `343_air_waybill` | **1** | `18_displacement` |
| `363_warranty_card` | **1** | `18_displacement` |
| `380_runbook_terminal_output` | **1** | `47_margins` |
| `403_crossword_puzzle` | **1** | `18_displacement` |
| `70_magazine_drop_cap_photo_caption` | **1** | `18_displacement` |
| `71_invoice_space_aligned_no_rules` | **1** | `18_displacement` |
| `72_bank_statement_no_rules_right_amounts` | **1** | `18_displacement` |
| `74_balance_sheet_indented_subitems` | **1** | `18_displacement` |
| `79_inr_indian_digit_grouping_table` | **1** | `59_shape_anchor` |
| `boq-tender-bill-of-quantities` | **1** | `60_text_column_right_edge` |
| `bus-timetable-station-left-times-right` | **1** | `18_displacement` |
| `eway-bill` | **1** | `18_displacement` |
| `gst-invoice-3line-items` | **1** | `18_displacement` |
| `landscape-page-inside-portrait-document` | **1** | `18_displacement` |
| `legal-pleading-us-01` | **1** | `18_displacement` |
| `marksheet-university-consolidated` | **1** | `18_displacement` |
| `price-list-2col-dense-right-aligned` | **1** | `18_displacement` |
| `purchase-order` | **1** | `26_text_overlap` |
| `table-inside-two-column-page` | **1** | `18_displacement` |
| `two-tables-stacked-with-no-gap` | **1** | `18_displacement` |
| `301_lab_report_panel` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `35_four_typefaces_one_page` | **2** | `18_displacement`, `59_shape_anchor` |
| `411_nested_xobject_transforms` | **2** | `04_chars_missing`, `17_matched_runs` |
| `42_table_coloured_header_alternating_rows` | **2** | `18_displacement`, `59_shape_anchor` |
| `52_one_cm_margin_wide_body` | **2** | `18_displacement`, `59_shape_anchor` |
| `56_table_indented_from_margin` | **2** | `18_displacement`, `59_shape_anchor` |
| `59_landscape_mixed_portrait` | **2** | `18_displacement`, `59_shape_anchor` |
| `68_journal_wide_table_spanning` | **2** | `18_displacement`, `59_shape_anchor` |
| `balance-sheet-and-profit-loss` | **2** | `18_displacement`, `27_text_off_page` |
| `balance-sheet-two-columns-of-figures` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `boq-horizontal-rules-only` | **2** | `18_displacement`, `45_char_accuracy` |
| `marksheet-subject-left-marks-right` | **2** | `18_displacement`, `46_text_crossing_rule` |
| `salary-slip-corporate` | **2** | `18_displacement`, `53_embedded_faces` |
| `360_restaurant_menu` | **3** | `18_displacement`, `43_within_10pt_x`, `47_margins` |
| `364_event_ticket` | **3** | `04_chars_missing`, `18_displacement`, `45_char_accuracy` |
| `374_org_chart` | **3** | `18_displacement`, `26_text_overlap`, `59_shape_anchor` |
| `381_incident_report_timeline` | **3** | `04_chars_missing`, `18_displacement`, `59_shape_anchor` |
| `38_faux_bold_italic_synthesised` | **3** | `04_chars_missing`, `46_text_crossing_rule`, `60_text_column_right_edge` |
| `64_newspaper_uneven_columns_ad_boxes` | **3** | `18_displacement`, `23_line_pitch`, `26_text_overlap` |
| `76_devanagari_table` | **3** | `18_displacement`, `34a_span_size_match`, `47_margins` |
| `form16-part-b` | **3** | `04_chars_missing`, `18_displacement`, `27_text_off_page` |
| `journal-2col-with-footnotes` | **3** | `18_displacement`, `26_text_overlap`, `37_super_subscript` |
| `newsletter-3col-header-footer` | **3** | `18_displacement`, `26_text_overlap`, `59_shape_anchor` |
| `property-tax-receipt` | **3** | `04_chars_missing`, `13_text_colours`, `18_displacement` |
| `373_leave_application_form` | **4** | `18_displacement`, `23_line_pitch`, `59_shape_anchor`, `60_text_column_right_edge` |
| `405_sheet_music_lyrics` | **4** | `18_displacement`, `45_char_accuracy`, `46_text_crossing_rule`, `60_text_column_right_edge` |
| `406_passport_mrz_page` | **4** | `18_displacement`, `26_text_overlap`, `59_shape_anchor`, `60_text_column_right_edge` |
| `43_red_stamp_over_black_text` | **4** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `35_rotation` |
| `58_header_rule_footer_rule` | **4** | `04_chars_missing`, `18_displacement`, `27_text_off_page`, `44_header_footer` |
| `602_bookmarked_annual_report` | **4** | `04_chars_missing`, `18_displacement`, `27_text_off_page`, `52_outline` |
| `75_merged_header_cell_three_columns` | **4** | `18_displacement`, `59_shape_anchor`, `64_table_span_across`, `65_table_span_down` |
| `checkbox-acroform-08` | **4** | `18_displacement`, `47_margins`, `51_field_values`, `59_shape_anchor` |
| `delivery-challan` | **4** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `26_text_overlap` |
| `legal-lineno-table-04` | **5** | `04_chars_missing`, `17_matched_runs`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `600_reviewed_invoice_with_annotations` | **6** | `05_chars_extra`, `18_displacement`, `32_stroke_lines`, `50_annotation_text`, `59_shape_anchor`, `62_table_columns` |
| `80_gstin_pan_cin_ifsc_table` | **7** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor` |
| `policy-2col-spanning-section-heading` | **8** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `eq-inline-01` | **11** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `46_text_crossing_rule`, `47_margins`, `60_text_column_right_edge` |
| `eq-integral-04` | **12** | `04_chars_missing`, `05_chars_extra`, `10_font_sizes`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |

## Clean

| document |
|---|
| `302_radiology_report` |
| `313_power_of_attorney` |
| `316_contract_with_schedules` |
| `321_auditors_report` |
| `34_monospace_document` |
| `362_price_list_dense` |
| `36_embedded_subset_font` |
| `370_offer_letter` |
| `382_architecture_diagram` |
| `391_survey_questionnaire_grid` |
| `394_map_with_legend` |
| `402_calendar_month_grid` |
| `410_form_xobject_reused` |
| `414_transparency_softmask` |
| `415_inline_images` |
| `46_chart_coloured_labels_body_text` |
| `47_grey_body_black_headings` |
| `48_form_coloured_border_coloured_values` |
| `50_invoice_coloured_total_row` |
| `51_two_cm_margins` |
| `54_two_column_body_full_width_header_footer` |
| `55_sidebar_box_beside_body` |
| `61_two_col_abstract_spanning` |
| `63_three_column_brochure` |
| `67_two_col_with_sidebar` |
| `admission-form-labels-left-boxes-right` |
| `checkbox-blank-05` |
| `salary-slip-factory-wages` |
| `table-with-no-header-row` |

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
| `344_customs_declaration` | `e2e92d44fae74de4` |
| `351_omr_answer_sheet` | `e2e92d44fae74de4` |
| `352_certificate_ornate_border` | `e2e92d44fae74de4` |
| `353_admit_card` | `e2e92d44fae74de4` |
| `361_product_catalogue_grid` | `e2e92d44fae74de4` |
| `365_recipe_card` | `e2e92d44fae74de4` |
| `371_experience_certificate` | `e2e92d44fae74de4` |
| `372_timesheet_grid` | `e2e92d44fae74de4` |
| `375_attendance_register` | `e2e92d44fae74de4` |
| `37_font_not_embedded_substitution` | `e2e92d44fae74de4` |
| `383_api_docs_page` | `e2e92d44fae74de4` |
| `390_wide_data_appendix` | `e2e92d44fae74de4` |
| `392_statistical_console_output` | `e2e92d44fae74de4` |
| `393_spectrum_peak_table` | `e2e92d44fae74de4` |
| `39_small_caps_letter_spacing` | `e2e92d44fae74de4` |
| `400_comic_page_speech_bubbles` | `e2e92d44fae74de4` |
| `404_sudoku_grid` | `e2e92d44fae74de4` |
| `407_id_card_front_back` | `e2e92d44fae74de4` |
| `40_devanagari_shaping_font` | `e2e92d44fae74de4` |
| `412_page_labels_roman` | `e2e92d44fae74de4` |
| `413_tagged_pdf_actualtext` | `e2e92d44fae74de4` |
| `416_many_tiny_pages` | `e2e92d44fae74de4` |
| `417_rotate180_and_mirrored` | `e2e92d44fae74de4` |
| `41_coloured_headings_white_bg` | `e2e92d44fae74de4` |
| `44_coloured_underlined_hyperlinks` | `e2e92d44fae74de4` |
| `45_coloured_callout_box` | `e2e92d44fae74de4` |
| `49_coloured_background_block_paragraph` | `e2e92d44fae74de4` |
| `53_single_space_body_15_headings` | `e2e92d44fae74de4` |
| `57_centred_title_page_left_body_pages` | `e2e92d44fae74de4` |
| `601_fillable_admission_form` | `e2e92d44fae74de4` |
| `62_two_col_newsletter_pull_quote` | `e2e92d44fae74de4` |
| `65_two_col_full_width_figure_caption` | `e2e92d44fae74de4` |
| `66_two_col_footnotes_bottom` | `e2e92d44fae74de4` |
| `69_two_col_legal_numbered_clauses` | `e2e92d44fae74de4` |
| `73_marksheet_subject_marks_grade` | `e2e92d44fae74de4` |
| `77_arabic_rtl_document` | `e2e92d44fae74de4` |
| `78_mixed_english_devanagari_line` | `e2e92d44fae74de4` |
| `academic-paper-ieee-2col-abstract` | `e2e92d44fae74de4` |
| `admit-card` | `e2e92d44fae74de4` |
| `annual-review-2col-uneven-columns` | `e2e92d44fae74de4` |
| `bank-statement-5-pages` | `e2e92d44fae74de4` |
| `bank-statement-horizontal-rules-only` | `e2e92d44fae74de4` |
| `brochure-3col-with-sidebar-box` | `e2e92d44fae74de4` |
| `checkbox-mixed-07` | `e2e92d44fae74de4` |
| `checkbox-ticked-06` | `e2e92d44fae74de4` |
| `electricity-bill` | `e2e92d44fae74de4` |
| `eq-display-02` | `e2e92d44fae74de4` |
| `eq-fraction-03` | `e2e92d44fae74de4` |
| `eq-matrix-05` | `e2e92d44fae74de4` |
| `eq-mixed-06` | `e2e92d44fae74de4` |
| `gst-invoice-horizontal-rules-only` | `e2e92d44fae74de4` |
| `gst-invoice-multipage-item-table` | `e2e92d44fae74de4` |
| `gst-invoice-with-qr-code` | `e2e92d44fae74de4` |
| `hand-note-mixed-03` | `e2e92d44fae74de4` |
| `hand-note-plain-02` | `e2e92d44fae74de4` |
| `hand-note-ruled-01` | `e2e92d44fae74de4` |
| `hand-note-stamp-04` | `e2e92d44fae74de4` |
| `insurance-policy-schedule` | `e2e92d44fae74de4` |
| `invoice-line-items-qty-rate-amount` | `e2e92d44fae74de4` |
| `legal-indian-court-03` | `e2e92d44fae74de4` |
| `legal-pleading-us-02` | `e2e92d44fae74de4` |
| `magazine-2col-pullquote-spanning` | `e2e92d44fae74de4` |
| `mobile-bill` | `e2e92d44fae74de4` |
| `mutual-fund-statement` | `e2e92d44fae74de4` |
| `newspaper-2col-fullwidth-headline` | `e2e92d44fae74de4` |
| `one-page-rotated-180-degrees` | `e2e92d44fae74de4` |
| `payslip-label-left-amount-right` | `e2e92d44fae74de4` |
| `price-list-right-aligned-amounts` | `e2e92d44fae74de4` |
| `product-catalogue-code-left-price-right` | `e2e92d44fae74de4` |
| `question-paper-marks-right-margin` | `e2e92d44fae74de4` |
| `report-2col-table-spanning-both-columns` | `e2e92d44fae74de4` |
| `scan-form-clean-05` | `e2e92d44fae74de4` |
| `scan-form-shadow-06` | `e2e92d44fae74de4` |
| `scan-receipt-07` | `e2e92d44fae74de4` |
| `scan-tilted-08` | `e2e92d44fae74de4` |
| `script-bengali-02` | `e2e92d44fae74de4` |
| `script-devanagari-heavy-08` | `e2e92d44fae74de4` |
| `script-gujarati-04` | `e2e92d44fae74de4` |
| `script-kannada-05` | `e2e92d44fae74de4` |
| `script-malayalam-06` | `e2e92d44fae74de4` |
| `script-mixed-indian-07` | `e2e92d44fae74de4` |
| `script-tamil-01` | `e2e92d44fae74de4` |
| `script-telugu-03` | `e2e92d44fae74de4` |
| `table-across-page-break-repeated-header` | `e2e92d44fae74de4` |
| `table-of-contents-dot-leaders` | `e2e92d44fae74de4` |
| `table-with-merged-cells` | `e2e92d44fae74de4` |
| `table-with-rotated-header` | `e2e92d44fae74de4` |
| `text-held-twice-shadow-text` | `e2e92d44fae74de4` |
| `very-long-single-column-table` | `e2e92d44fae74de4` |

