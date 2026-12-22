# Documents, ranked by how close they are to clean — GOOGLE's measurements

**This file is a BUILD PRODUCT.** Generated from `benchmarks/gverify/` by `docs-rank.py`. Never edit it by hand — `docs-rank.py --check` fails the moment the committed table stops matching the store, and `health.py` runs that check every pass.

Every number here is read out of the store at generation time. `docs-rank.py --verify` re-derives all of it and compares this file against that derivation line by line.

    documents in the store   244
    clean, every check       8
    failing at least one     156
    not scored (page count)  0
    on another engine        80   <- their verdict is not this engine's
    of which clean           18   <- no failing check on their own engine
        18_centred_heading_left_body_txtpos, 19_hanging_indent_txtpos, 32_serif_nondefault_body, 37_font_not_embedded_substitution, 45_coloured_callout_box, 47_grey_body_black_headings, 49_coloured_background_block_paragraph, 51_two_cm_margins, 54_two_column_body_full_width_header_footer, 70_magazine_drop_cap_photo_caption, hand-note-mixed-03, hand-note-plain-02
    engine                   64b0ff96fafdab9b

## Distance to clean

A document with one check left is finished outright by one class fix. This is the cheapest work on the board, and it is the only place a fix shows up before the clean count moves: clearing a class pushes documents down this table.

| checks left | documents |
|---:|---:|
| 1 | 30 |
| 2 | 37 |
| 3 | 25 |
| 4 | 13 |
| 5 | 14 |
| 6 | 7 |
| 7 | 9 |
| 8 | 6 |
| 9 | 2 |
| 10 | 4 |
| 11 | 5 |
| 12 | 1 |
| 19 | 1 |
| 21 | 1 |
| 23 | 1 |

## Every failing document, cheapest first

| document | checks left | which checks |
|---|---:|---|
| `16_right_aligned_amounts_txtpos` | **1** | `18_displacement` |
| `22_invoice_four_columns_txtpos` | **1** | `18_displacement` |
| `25_signature_block_underscores_txtpos` | **1** | `18_displacement` |
| `29_dot_leaders_txtpos` | **1** | `18_displacement` |
| `303_discharge_summary` | **1** | `18_displacement` |
| `320_balance_sheet_statutory` | **1** | `18_displacement` |
| `325_demat_holdings_statement` | **1** | `18_displacement` |
| `334_patent_document` | **1** | `18_displacement` |
| `342_packing_list` | **1** | `18_displacement` |
| `374_org_chart` | **1** | `18_displacement` |
| `402_calendar_month_grid` | **1** | `18_displacement` |
| `44_coloured_underlined_hyperlinks` | **1** | `40_link_targets` |
| `73_marksheet_subject_marks_grade` | **1** | `18_displacement` |
| `annual-review-2col-uneven-columns` | **1** | `18_displacement` |
| `bus-timetable-station-left-times-right` | **1** | `18_displacement` |
| `electricity-bill` | **1** | `18_displacement` |
| `eway-bill` | **1** | `18_displacement` |
| `gst-invoice-3line-items` | **1** | `18_displacement` |
| `insurance-policy-schedule` | **1** | `18_displacement` |
| `invoice-line-items-qty-rate-amount` | **1** | `18_displacement` |
| `landscape-page-inside-portrait-document` | **1** | `18_displacement` |
| `legal-pleading-us-01` | **1** | `18_displacement` |
| `marksheet-subject-left-marks-right` | **1** | `18_displacement` |
| `marksheet-university-consolidated` | **1** | `18_displacement` |
| `mobile-bill` | **1** | `18_displacement` |
| `purchase-order` | **1** | `18_displacement` |
| `report-2col-table-spanning-both-columns` | **1** | `18_displacement` |
| `table-with-merged-cells` | **1** | `18_displacement` |
| `table-with-no-header-row` | **1** | `18_displacement` |
| `two-tables-stacked-with-no-gap` | **1** | `18_displacement` |
| `17_three_column_widths_txtpos` | **2** | `18_displacement`, `23_line_pitch` |
| `21_form_labels_x60_values_x300_txtpos` | **2** | `43_within_10pt_x`, `47_margins` |
| `23_timetable_grid_txtpos` | **2** | `18_displacement`, `59_shape_anchor` |
| `301_lab_report_panel` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `30_mixed_font_sizes_one_baseline_txtpos` | **2** | `18_displacement`, `59_shape_anchor` |
| `33_sans_nondefault_body` | **2** | `18_displacement`, `59_shape_anchor` |
| `351_omr_answer_sheet` | **2** | `18_displacement`, `59_shape_anchor` |
| `35_four_typefaces_one_page` | **2** | `18_displacement`, `59_shape_anchor` |
| `36_embedded_subset_font` | **2** | `18_displacement`, `59_shape_anchor` |
| `381_incident_report_timeline` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `382_architecture_diagram` | **2** | `18_displacement`, `23_line_pitch` |
| `403_crossword_puzzle` | **2** | `18_displacement`, `59_shape_anchor` |
| `42_table_coloured_header_alternating_rows` | **2** | `18_displacement`, `59_shape_anchor` |
| `46_chart_coloured_labels_body_text` | **2** | `17_matched_runs`, `18_displacement` |
| `50_invoice_coloured_total_row` | **2** | `18_displacement`, `59_shape_anchor` |
| `52_one_cm_margin_wide_body` | **2** | `18_displacement`, `59_shape_anchor` |
| `55_sidebar_box_beside_body` | **2** | `18_displacement`, `59_shape_anchor` |
| `56_table_indented_from_margin` | **2** | `18_displacement`, `59_shape_anchor` |
| `57_centred_title_page_left_body_pages` | **2** | `18_displacement`, `44_header_footer` |
| `58_header_rule_footer_rule` | **2** | `18_displacement`, `44_header_footer` |
| `59_landscape_mixed_portrait` | **2** | `18_displacement`, `59_shape_anchor` |
| `64_newspaper_uneven_columns_ad_boxes` | **2** | `18_displacement`, `59_shape_anchor` |
| `68_journal_wide_table_spanning` | **2** | `18_displacement`, `59_shape_anchor` |
| `71_invoice_space_aligned_no_rules` | **2** | `18_displacement`, `26_text_overlap` |
| `74_balance_sheet_indented_subitems` | **2** | `18_displacement`, `43_within_10pt_x` |
| `79_inr_indian_digit_grouping_table` | **2** | `18_displacement`, `59_shape_anchor` |
| `balance-sheet-and-profit-loss` | **2** | `18_displacement`, `44_header_footer` |
| `balance-sheet-two-columns-of-figures` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `boq-tender-bill-of-quantities` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `checkbox-ticked-06` | **2** | `18_displacement`, `59_shape_anchor` |
| `legal-indian-court-03` | **2** | `18_displacement`, `44_header_footer` |
| `price-list-2col-dense-right-aligned` | **2** | `18_displacement`, `46_text_crossing_rule` |
| `question-paper-marks-right-margin` | **2** | `18_displacement`, `60_text_column_right_edge` |
| `salary-slip-corporate` | **2** | `18_displacement`, `53_embedded_faces` |
| `salary-slip-factory-wages` | **2** | `18_displacement`, `59_shape_anchor` |
| `table-inside-two-column-page` | **2** | `18_displacement`, `23_line_pitch` |
| `very-long-single-column-table` | **2** | `18_displacement`, `44_header_footer` |
| `10_stamp_as_image` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `326_itr_computation` | **3** | `18_displacement`, `60_text_column_right_edge`, `63_table_rows` |
| `340_bill_of_lading` | **3** | `18_displacement`, `59_shape_anchor`, `60_text_column_right_edge` |
| `343_air_waybill` | **3** | `18_displacement`, `59_shape_anchor`, `60_text_column_right_edge` |
| `350_question_paper` | **3** | `18_displacement`, `23_line_pitch`, `60_text_column_right_edge` |
| `373_leave_application_form` | **3** | `18_displacement`, `59_shape_anchor`, `60_text_column_right_edge` |
| `391_survey_questionnaire_grid` | **3** | `18_displacement`, `45_char_accuracy`, `59_shape_anchor` |
| `60_page_border` | **3** | `04_chars_missing`, `17_matched_runs`, `45_char_accuracy` |
| `admission-form-labels-left-boxes-right` | **3** | `18_displacement`, `23_line_pitch`, `59_shape_anchor` |
| `bank-statement-horizontal-rules-only` | **3** | `18_displacement`, `23_line_pitch`, `45_char_accuracy` |
| `boq-horizontal-rules-only` | **3** | `18_displacement`, `23_line_pitch`, `45_char_accuracy` |
| `brochure-3col-with-sidebar-box` | **3** | `18_displacement`, `26_text_overlap`, `59_shape_anchor` |
| `checkbox-acroform-08` | **3** | `17_matched_runs`, `18_displacement`, `51_field_values` |
| `checkbox-blank-05` | **3** | `17_matched_runs`, `18_displacement`, `23_line_pitch` |
| `form16-part-b` | **3** | `18_displacement`, `44_header_footer`, `59_shape_anchor` |
| `gst-invoice-multipage-item-table` | **3** | `18_displacement`, `25_invisible_text`, `44_header_footer` |
| `itr-computation-with-slab-table` | **3** | `18_displacement`, `32_stroke_lines`, `63_table_rows` |
| `legal-pleading-us-02` | **3** | `04_chars_missing`, `18_displacement`, `45_char_accuracy` |
| `newsletter-3col-header-footer` | **3** | `18_displacement`, `26_text_overlap`, `59_shape_anchor` |
| `newspaper-2col-fullwidth-headline` | **3** | `04_chars_missing`, `18_displacement`, `45_char_accuracy` |
| `payslip-label-left-amount-right` | **3** | `17_matched_runs`, `18_displacement`, `53_embedded_faces` |
| `price-list-right-aligned-amounts` | **3** | `17_matched_runs`, `18_displacement`, `53_embedded_faces` |
| `property-tax-receipt` | **3** | `04_chars_missing`, `13_text_colours`, `18_displacement` |
| `table-across-page-break-repeated-header` | **3** | `18_displacement`, `44_header_footer`, `59_shape_anchor` |
| `table-of-contents-dot-leaders` | **3** | `18_displacement`, `47_margins`, `60_text_column_right_edge` |
| `12_stamp_across_page_break` | **4** | `05_chars_extra`, `18_displacement`, `27_text_off_page`, `44_header_footer` |
| `28_value_overflows_cell_txtpos` | **4** | `18_displacement`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` |
| `344_customs_declaration` | **4** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `60_text_column_right_edge` |
| `38_faux_bold_italic_synthesised` | **4** | `04_chars_missing`, `18_displacement`, `59_shape_anchor`, `60_text_column_right_edge` |
| `406_passport_mrz_page` | **4** | `18_displacement`, `26_text_overlap`, `59_shape_anchor`, `60_text_column_right_edge` |
| `40_devanagari_shaping_font` | **4** | `17_matched_runs`, `18_displacement`, `38_list_markers`, `47_margins` |
| `43_red_stamp_over_black_text` | **4** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `35_rotation` |
| `601_fillable_admission_form` | **4** | `17_matched_runs`, `18_displacement`, `23_line_pitch`, `51_field_values` |
| `bank-statement-5-pages` | **4** | `18_displacement`, `25_invisible_text`, `44_header_footer`, `59_shape_anchor` |
| `delivery-challan` | **4** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `26_text_overlap` |
| `gst-invoice-with-qr-code` | **4** | `18_displacement`, `26_text_overlap`, `59_shape_anchor`, `66_table_cell_width` |
| `journal-2col-with-footnotes` | **4** | `17_matched_runs`, `18_displacement`, `23_line_pitch`, `37_super_subscript` |
| `product-catalogue-code-left-price-right` | **4** | `18_displacement`, `23_line_pitch`, `26_text_overlap`, `47_margins` |
| `09_stamp_font_not_embedded` | **5** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `35_rotation`, `59_shape_anchor` |
| `312_affidavit_stamp_paper` | **5** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `60_text_column_right_edge` |
| `330_cad_drawing_sheet` | **5** | `04_chars_missing`, `18_displacement`, `45_char_accuracy`, `47_margins`, `59_shape_anchor` |
| `335_msds_safety_data_sheet` | **5** | `18_displacement`, `23_line_pitch`, `25_invisible_text`, `59_shape_anchor`, `60_text_column_right_edge` |
| `352_certificate_ornate_border` | **5** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `45_char_accuracy` |
| `353_admit_card` | **5** | `04_chars_missing`, `18_displacement`, `26_text_overlap`, `44_header_footer`, `59_shape_anchor` |
| `405_sheet_music_lyrics` | **5** | `17_matched_runs`, `18_displacement`, `45_char_accuracy`, `46_text_crossing_rule`, `60_text_column_right_edge` |
| `admit-card` | **5** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `45_char_accuracy`, `59_shape_anchor` |
| `mutual-fund-statement` | **5** | `18_displacement`, `25_invisible_text`, `44_header_footer`, `59_shape_anchor`, `66_table_cell_width` |
| `one-page-rotated-180-degrees` | **5** | `18_displacement`, `43_within_10pt_x`, `60_text_column_right_edge`, `62_table_columns`, `63_table_rows` |
| `script-malayalam-06` | **5** | `17_matched_runs`, `18_displacement`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` |
| `script-mixed-indian-07` | **5** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `23_line_pitch` |
| `table-with-rotated-header` | **5** | `04_chars_missing`, `18_displacement`, `45_char_accuracy`, `47_margins`, `59_shape_anchor` |
| `text-held-twice-shadow-text` | **5** | `13_text_colours`, `18_displacement`, `25_invisible_text`, `47_margins`, `60_text_column_right_edge` |
| `01_stamp_rotated_15deg_upright` | **6** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `23_line_pitch`, `35_rotation`, `59_shape_anchor` |
| `02_stamp_rotated_15deg_upleft` | **6** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `23_line_pitch`, `35_rotation`, `59_shape_anchor` |
| `06_rect_paid_stamp_red_transparent` | **6** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `23_line_pitch`, `35_rotation`, `59_shape_anchor` |
| `11_stamp_with_signature_image` | **6** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `35_rotation`, `45_char_accuracy` |
| `600_reviewed_invoice_with_annotations` | **6** | `18_displacement`, `23_line_pitch`, `47_margins`, `50_annotation_text`, `60_text_column_right_edge`, `62_table_columns` |
| `78_mixed_english_devanagari_line` | **6** | `05_chars_extra`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `26_text_overlap`, `47_margins` |
| `script-telugu-03` | **6** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `43_within_10pt_x`, `47_margins` |
| `04_stamp_180deg_upside_down` | **7** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `23_line_pitch`, `35_rotation`, `59_shape_anchor`, `60_text_column_right_edge` |
| `05_round_company_seal_curved_text` | **7** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `07_stamp_over_table` | **7** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `35_rotation`, `43_within_10pt_x`, `47_margins`, `59_shape_anchor` |
| `14_stamp_chars_positioned_td` | **7** | `04_chars_missing`, `13_text_colours`, `18_displacement`, `23_line_pitch`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `66_two_col_footnotes_bottom` | **7** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `44_header_footer`, `45_char_accuracy`, `60_text_column_right_edge` |
| `77_arabic_rtl_document` | **7** | `17_matched_runs`, `18_displacement`, `26_text_overlap`, `43_within_10pt_x`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge` |
| `eq-display-02` | **7** | `17_matched_runs`, `18_displacement`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` |
| `script-devanagari-heavy-08` | **7** | `04_chars_missing`, `10_font_sizes`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `47_margins`, `59_shape_anchor` |
| `script-tamil-01` | **7** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `38_list_markers`, `53_embedded_faces`, `60_text_column_right_edge` |
| `08_two_overlapping_stamps` | **8** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `35_rotation`, `45_char_accuracy`, `59_shape_anchor` |
| `13_stamp_non_english` | **8** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `35_rotation`, `45_char_accuracy`, `59_shape_anchor` |
| `305_vaccination_certificate` | **8** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `34b_span_colour_match`, `34c_span_weight_match`, `43_within_10pt_x`, `45_char_accuracy` |
| `65_two_col_full_width_figure_caption` | **8** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `legal-lineno-table-04` | **8** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `script-kannada-05` | **8** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `59_shape_anchor` |
| `academic-paper-ieee-2col-abstract` | **9** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `26_text_overlap`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `eq-fraction-03` | **9** | `17_matched_runs`, `18_displacement`, `23_line_pitch`, `34c_span_weight_match`, `36_underline_rules`, `37_super_subscript`, `43_within_10pt_x`, `47_margins`, `60_text_column_right_edge` |
| `eq-inline-01` | **10** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `34c_span_weight_match`, `36_underline_rules`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `gst-invoice-horizontal-rules-only` | **10** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `43_within_10pt_x`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `policy-2col-spanning-section-heading` | **10** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `43_within_10pt_x`, `44_header_footer`, `45_char_accuracy`, `59_shape_anchor`, `60_text_column_right_edge` |
| `script-gujarati-04` | **10** | `04_chars_missing`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `25_invisible_text`, `43_within_10pt_x`, `44_header_footer`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge` |
| `323_credit_card_statement` | **11** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `25_invisible_text`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge`, `66_table_cell_width` |
| `69_two_col_legal_numbered_clauses` | **11** | `04_chars_missing`, `10_font_sizes`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `38_list_markers`, `43_within_10pt_x`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `eq-integral-04` | **11** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `eq-matrix-05` | **11** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `34c_span_weight_match`, `38_list_markers`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `eq-mixed-06` | **11** | `04_chars_missing`, `05_chars_extra`, `17_matched_runs`, `18_displacement`, `26_text_overlap`, `34c_span_weight_match`, `37_super_subscript`, `43_within_10pt_x`, `45_char_accuracy`, `47_margins`, `60_text_column_right_edge` |
| `322_mutual_fund_factsheet` | **12** | `04_chars_missing`, `13_text_colours`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `25_invisible_text`, `43_within_10pt_x`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge` |
| `Prakashan_Print_Fidelity_Handbook` | **19** | `04_chars_missing`, `05_chars_extra`, `10_font_sizes`, `17_matched_runs`, `18_displacement`, `25_invisible_text`, `26_text_overlap`, `32_stroke_lines`, `37_super_subscript`, `38_list_markers`, `42_justification_edges`, `43_within_10pt_x`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `52_outline`, `53_embedded_faces`, `59_shape_anchor`, `60_text_column_right_edge` |
| `041122-Account_Opening_Form` | **21** | `04_chars_missing`, `05_chars_extra`, `10_font_sizes`, `14_filled_shapes`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `32_stroke_lines`, `34a_span_size_match`, `37_super_subscript`, `38_list_markers`, `42_justification_edges`, `43_within_10pt_x`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `59_shape_anchor`, `60_text_column_right_edge`, `62_table_columns`, `65_table_span_down`, `66_table_cell_width` |
| `Account_Opening_Form_Fillable_filled` | **23** | `04_chars_missing`, `05_chars_extra`, `10_font_sizes`, `14_filled_shapes`, `17_matched_runs`, `18_displacement`, `23_line_pitch`, `32_stroke_lines`, `34a_span_size_match`, `37_super_subscript`, `38_list_markers`, `42_justification_edges`, `43_within_10pt_x`, `44_header_footer`, `45_char_accuracy`, `47_margins`, `51_field_values`, `59_shape_anchor`, `60_text_column_right_edge`, `62_table_columns`, `63_table_rows`, `65_table_span_down`, `66_table_cell_width` |

## Clean

| document |
|---|
| `24_address_block_indents_txtpos` |
| `26_footnote_marker_bottom_note_txtpos` |
| `315_gazette_notification` |
| `31_times_body_arial_headings` |
| `48_form_coloured_border_coloured_values` |
| `62_two_col_newsletter_pull_quote` |
| `63_three_column_brochure` |
| `checkbox-mixed-07` |

## On another engine — do not read as this engine's

| document | engine |
|---|---|
| `03_stamp_vertical_90deg` | `a252139c6eb989ca` |
| `15_stamp_on_scanned_page` | `a252139c6eb989ca` |
| `18_centred_heading_left_body_txtpos` | `a252139c6eb989ca` |
| `19_hanging_indent_txtpos` | `a252139c6eb989ca` |
| `20_numbered_list_separate_column_txtpos` | `a252139c6eb989ca` |
| `27_two_column_left_short_txtpos` | `a252139c6eb989ca` |
| `300_prescription_rx` | `a252139c6eb989ca` |
| `302_radiology_report` | `a252139c6eb989ca` |
| `304_package_insert_small_print` | `a252139c6eb989ca` |
| `306_clinical_protocol_synopsis` | `a252139c6eb989ca` |
| `310_court_judgment` | `a252139c6eb989ca` |
| `311_fir_police_form` | `bd92cc904b0c3beb` |
| `313_power_of_attorney` | `a252139c6eb989ca` |
| `314_tender_rfp_boq` | `bd92cc904b0c3beb` |
| `316_contract_with_schedules` | `a252139c6eb989ca` |
| `317_rti_response` | `a252139c6eb989ca` |
| `318_court_summons_form` | `a252139c6eb989ca` |
| `321_auditors_report` | `a252139c6eb989ca` |
| `324_loan_amortisation_schedule` | `a252139c6eb989ca` |
| `32_serif_nondefault_body` | `a252139c6eb989ca` |
| `331_pid_diagram` | `a252139c6eb989ca` |
| `332_bom_on_drawing` | `a252139c6eb989ca` |
| `333_datasheet_spec_tables` | `bd92cc904b0c3beb` |
| `341_shipping_manifest` | `a252139c6eb989ca` |
| `34_monospace_document` | `a252139c6eb989ca` |
| `360_restaurant_menu` | `a252139c6eb989ca` |
| `361_product_catalogue_grid` | `a252139c6eb989ca` |
| `362_price_list_dense` | `a252139c6eb989ca` |
| `363_warranty_card` | `a252139c6eb989ca` |
| `364_event_ticket` | `a252139c6eb989ca` |
| `365_recipe_card` | `a252139c6eb989ca` |
| `370_offer_letter` | `a252139c6eb989ca` |
| `371_experience_certificate` | `a252139c6eb989ca` |
| `372_timesheet_grid` | `a252139c6eb989ca` |
| `375_attendance_register` | `a252139c6eb989ca` |
| `37_font_not_embedded_substitution` | `a252139c6eb989ca` |
| `380_runbook_terminal_output` | `a252139c6eb989ca` |
| `383_api_docs_page` | `a252139c6eb989ca` |
| `390_wide_data_appendix` | `a252139c6eb989ca` |
| `392_statistical_console_output` | `a252139c6eb989ca` |
| `393_spectrum_peak_table` | `a252139c6eb989ca` |
| `394_map_with_legend` | `a252139c6eb989ca` |
| `39_small_caps_letter_spacing` | `a252139c6eb989ca` |
| `400_comic_page_speech_bubbles` | `a252139c6eb989ca` |
| `401_trifold_brochure` | `a252139c6eb989ca` |
| `404_sudoku_grid` | `a252139c6eb989ca` |
| `407_id_card_front_back` | `a252139c6eb989ca` |
| `410_form_xobject_reused` | `a252139c6eb989ca` |
| `411_nested_xobject_transforms` | `a252139c6eb989ca` |
| `412_page_labels_roman` | `a252139c6eb989ca` |
| `413_tagged_pdf_actualtext` | `a252139c6eb989ca` |
| `414_transparency_softmask` | `a252139c6eb989ca` |
| `415_inline_images` | `a252139c6eb989ca` |
| `416_many_tiny_pages` | `a252139c6eb989ca` |
| `417_rotate180_and_mirrored` | `a252139c6eb989ca` |
| `41_coloured_headings_white_bg` | `a252139c6eb989ca` |
| `45_coloured_callout_box` | `a252139c6eb989ca` |
| `47_grey_body_black_headings` | `a252139c6eb989ca` |
| `49_coloured_background_block_paragraph` | `a252139c6eb989ca` |
| `51_two_cm_margins` | `a252139c6eb989ca` |
| `53_single_space_body_15_headings` | `a252139c6eb989ca` |
| `54_two_column_body_full_width_header_footer` | `a252139c6eb989ca` |
| `602_bookmarked_annual_report` | `a252139c6eb989ca` |
| `61_two_col_abstract_spanning` | `a252139c6eb989ca` |
| `67_two_col_with_sidebar` | `a252139c6eb989ca` |
| `70_magazine_drop_cap_photo_caption` | `a252139c6eb989ca` |
| `72_bank_statement_no_rules_right_amounts` | `a252139c6eb989ca` |
| `75_merged_header_cell_three_columns` | `a252139c6eb989ca` |
| `76_devanagari_table` | `a252139c6eb989ca` |
| `80_gstin_pan_cin_ifsc_table` | `a252139c6eb989ca` |
| `hand-note-mixed-03` | `52aee07e3fb0f26f` |
| `hand-note-plain-02` | `52aee07e3fb0f26f` |
| `hand-note-ruled-01` | `52aee07e3fb0f26f` |
| `hand-note-stamp-04` | `52aee07e3fb0f26f` |
| `magazine-2col-pullquote-spanning` | `a252139c6eb989ca` |
| `scan-form-clean-05` | `52aee07e3fb0f26f` |
| `scan-form-shadow-06` | `52aee07e3fb0f26f` |
| `scan-receipt-07` | `52aee07e3fb0f26f` |
| `scan-tilted-08` | `52aee07e3fb0f26f` |
| `script-bengali-02` | `a252139c6eb989ca` |

