# Stage C targets — kavopdf/app benchmarks/gverify + gverify-lo

Source files read: 244 JSON files in `benchmarks/gverify/` (Google store) and 244 JSON files in `benchmarks/gverify-lo/` (LibreOffice store), repo kavopdf/app cloned at depth 1. Baselines recomputed: Google clean (failed == []) = 30 of 244; LibreOffice clean = 75 of 244.

## 1. Failing check names, ranked (Google, documents failing each)

| # | check | docs failing | docs where it is the ONLY failing check |
|---|---|---|---|
| 1 | 18_displacement | 206 | 53 |
| 2 | 59_shape_anchor | 75 | 0 |
| 3 | 04_chars_missing | 61 | 0 |
| 4 | 23_line_pitch | 52 | 0 |
| 5 | 17_matched_runs | 51 | 0 |
| 6 | 45_char_accuracy | 45 | 0 |
| 7 | 47_margins | 42 | 0 |
| 8 | 60_text_column_right_edge | 39 | 0 |
| 9 | 13_text_colours | 33 | 0 |
| 10 | 43_within_10pt_x | 33 | 0 |
| 11 | 44_header_footer | 29 | 0 |
| 12 | 25_invisible_text | 15 | 0 |
| 13 | 26_text_overlap | 15 | 0 |
| 14 | 05_chars_extra | 12 | 0 |
| 15 | 10_font_sizes | 9 | 0 |
| 16 | 37_super_subscript | 9 | 0 |
| 17 | 66_table_cell_width | 8 | 0 |
| 18 | 38_list_markers | 6 | 0 |
| 19 | 63_table_rows | 6 | 0 |
| 20 | 62_table_columns | 5 | 0 |
| 21 | 32_stroke_lines | 4 | 0 |
| 22 | 42_justification_edges | 3 | 0 |
| 23 | 14_filled_shapes | 2 | 0 |
| 24 | 34a_span_size_match | 2 | 0 |
| 25 | 36_underline_rules | 2 | 0 |
| 26 | 46_text_crossing_rule | 2 | 0 |
| 27 | 52_outline | 2 | 0 |
| 28 | 65_table_span_down | 2 | 0 |
| 29 | 27_text_off_page | 1 | 0 |
| 30 | 31_pages_lost_their_text | 1 | 0 |
| 31 | 34b_span_colour_match | 1 | 0 |
| 32 | 34c_span_weight_match | 1 | 0 |
| 33 | 51_field_values | 1 | 0 |
| 34 | 53_embedded_faces | 1 | 0 |
| 35 | 64_table_span_across | 1 | 0 |

Same table, LibreOffice store:

| # | check | docs failing | only failing |
|---|---|---|---|
| 1 | 18_displacement | 148 | 57 |
| 2 | 59_shape_anchor | 49 | 1 |
| 3 | 47_margins | 36 | 0 |
| 4 | 60_text_column_right_edge | 32 | 3 |
| 5 | 43_within_10pt_x | 26 | 1 |
| 6 | 23_line_pitch | 17 | 0 |
| 7 | 17_matched_runs | 16 | 1 |
| 8 | 26_text_overlap | 13 | 0 |
| 9 | 44_header_footer | 12 | 0 |
| 10 | 04_chars_missing | 10 | 0 |
| 11 | 05_chars_extra | 10 | 0 |
| 12 | 37_super_subscript | 9 | 0 |
| 13 | 66_table_cell_width | 8 | 2 |
| 14 | 42_justification_edges | 6 | 0 |
| 15 | 63_table_rows | 6 | 0 |
| 16 | 14_filled_shapes | 5 | 3 |
| 17 | 25_invisible_text | 5 | 0 |
| 18 | 62_table_columns | 5 | 0 |
| 19 | 10_font_sizes | 4 | 0 |
| 20 | 36_underline_rules | 4 | 0 |
| 21 | 27_text_off_page | 3 | 0 |
| 22 | 34a_span_size_match | 3 | 0 |
| 23 | 32_stroke_lines | 2 | 0 |
| 24 | 45_char_accuracy | 2 | 0 |
| 25 | 52_outline | 2 | 1 |
| 26 | 65_table_span_down | 2 | 0 |
| 27 | 38_list_markers | 1 | 0 |
| 28 | 40_link_targets | 1 | 1 |
| 29 | 46_text_crossing_rule | 1 | 0 |
| 30 | 51_field_values | 1 | 0 |
| 31 | 53_embedded_faces | 1 | 0 |
| 32 | 64_table_span_across | 1 | 0 |

## 2. Documents failing exactly one check (Google, n=53)

| document | only failing check |
|---|---|
| 16_right_aligned_amounts_txtpos | 18_displacement |
| 22_invoice_four_columns_txtpos | 18_displacement |
| 25_signature_block_underscores_txtpos | 18_displacement |
| 27_two_column_left_short_txtpos | 18_displacement |
| 29_dot_leaders_txtpos | 18_displacement |
| 301_lab_report_panel | 18_displacement |
| 302_radiology_report | 18_displacement |
| 303_discharge_summary | 18_displacement |
| 310_court_judgment | 18_displacement |
| 313_power_of_attorney | 18_displacement |
| 316_contract_with_schedules | 18_displacement |
| 320_balance_sheet_statutory | 18_displacement |
| 321_auditors_report | 18_displacement |
| 325_demat_holdings_statement | 18_displacement |
| 334_patent_document | 18_displacement |
| 341_shipping_manifest | 18_displacement |
| 342_packing_list | 18_displacement |
| 362_price_list_dense | 18_displacement |
| 365_recipe_card | 18_displacement |
| 370_offer_letter | 18_displacement |
| 374_org_chart | 18_displacement |
| 381_incident_report_timeline | 18_displacement |
| 402_calendar_month_grid | 18_displacement |
| 413_tagged_pdf_actualtext | 18_displacement |
| 414_transparency_softmask | 18_displacement |
| 415_inline_images | 18_displacement |
| 417_rotate180_and_mirrored | 18_displacement |
| 41_coloured_headings_white_bg | 18_displacement |
| 53_single_space_body_15_headings | 18_displacement |
| 61_two_col_abstract_spanning | 18_displacement |
| 73_marksheet_subject_marks_grade | 18_displacement |
| annual-review-2col-uneven-columns | 18_displacement |
| balance-sheet-and-profit-loss | 18_displacement |
| balance-sheet-two-columns-of-figures | 18_displacement |
| bus-timetable-station-left-times-right | 18_displacement |
| electricity-bill | 18_displacement |
| eway-bill | 18_displacement |
| gst-invoice-3line-items | 18_displacement |
| insurance-policy-schedule | 18_displacement |
| invoice-line-items-qty-rate-amount | 18_displacement |
| landscape-page-inside-portrait-document | 18_displacement |
| legal-pleading-us-01 | 18_displacement |
| marksheet-subject-left-marks-right | 18_displacement |
| marksheet-university-consolidated | 18_displacement |
| mobile-bill | 18_displacement |
| payslip-label-left-amount-right | 18_displacement |
| price-list-right-aligned-amounts | 18_displacement |
| purchase-order | 18_displacement |
| report-2col-table-spanning-both-columns | 18_displacement |
| salary-slip-corporate | 18_displacement |
| table-with-merged-cells | 18_displacement |
| table-with-no-header-row | 18_displacement |
| two-tables-stacked-with-no-gap | 18_displacement |

## Documents failing exactly two checks (Google, n=51)

| document | failing checks |
|---|---|
| 10_stamp_as_image | 18_displacement, 59_shape_anchor |
| 12_stamp_across_page_break | 05_chars_extra, 27_text_off_page |
| 21_form_labels_x60_values_x300_txtpos | 43_within_10pt_x, 47_margins |
| 23_timetable_grid_txtpos | 18_displacement, 59_shape_anchor |
| 300_prescription_rx | 18_displacement, 59_shape_anchor |
| 304_package_insert_small_print | 18_displacement, 23_line_pitch |
| 30_mixed_font_sizes_one_baseline_txtpos | 18_displacement, 59_shape_anchor |
| 317_rti_response | 18_displacement, 23_line_pitch |
| 326_itr_computation | 18_displacement, 63_table_rows |
| 333_datasheet_spec_tables | 18_displacement, 66_table_cell_width |
| 33_sans_nondefault_body | 18_displacement, 59_shape_anchor |
| 340_bill_of_lading | 18_displacement, 59_shape_anchor |
| 343_air_waybill | 18_displacement, 59_shape_anchor |
| 34_monospace_document | 18_displacement, 23_line_pitch |
| 351_omr_answer_sheet | 18_displacement, 59_shape_anchor |
| 35_four_typefaces_one_page | 18_displacement, 59_shape_anchor |
| 361_product_catalogue_grid | 18_displacement, 59_shape_anchor |
| 363_warranty_card | 18_displacement, 59_shape_anchor |
| 36_embedded_subset_font | 18_displacement, 59_shape_anchor |
| 373_leave_application_form | 18_displacement, 59_shape_anchor |
| 382_architecture_diagram | 18_displacement, 23_line_pitch |
| 393_spectrum_peak_table | 18_displacement, 23_line_pitch |
| 394_map_with_legend | 18_displacement, 59_shape_anchor |
| 403_crossword_puzzle | 18_displacement, 59_shape_anchor |
| 40_devanagari_shaping_font | 18_displacement, 47_margins |
| 410_form_xobject_reused | 18_displacement, 23_line_pitch |
| 42_table_coloured_header_alternating_rows | 18_displacement, 59_shape_anchor |
| 46_chart_coloured_labels_body_text | 17_matched_runs, 18_displacement |
| 50_invoice_coloured_total_row | 18_displacement, 59_shape_anchor |
| 52_one_cm_margin_wide_body | 18_displacement, 59_shape_anchor |
| 55_sidebar_box_beside_body | 18_displacement, 59_shape_anchor |
| 56_table_indented_from_margin | 18_displacement, 59_shape_anchor |
| 57_centred_title_page_left_body_pages | 18_displacement, 44_header_footer |
| 58_header_rule_footer_rule | 18_displacement, 44_header_footer |
| 59_landscape_mixed_portrait | 18_displacement, 59_shape_anchor |
| 64_newspaper_uneven_columns_ad_boxes | 18_displacement, 59_shape_anchor |
| 68_journal_wide_table_spanning | 18_displacement, 59_shape_anchor |
| 71_invoice_space_aligned_no_rules | 18_displacement, 26_text_overlap |
| 72_bank_statement_no_rules_right_amounts | 18_displacement, 23_line_pitch |
| 74_balance_sheet_indented_subitems | 18_displacement, 43_within_10pt_x |
| 76_devanagari_table | 18_displacement, 23_line_pitch |
| 79_inr_indian_digit_grouping_table | 18_displacement, 59_shape_anchor |
| boq-tender-bill-of-quantities | 18_displacement, 60_text_column_right_edge |
| checkbox-ticked-06 | 18_displacement, 59_shape_anchor |
| legal-indian-court-03 | 18_displacement, 44_header_footer |
| price-list-2col-dense-right-aligned | 18_displacement, 46_text_crossing_rule |
| question-paper-marks-right-margin | 18_displacement, 60_text_column_right_edge |
| salary-slip-factory-wages | 18_displacement, 59_shape_anchor |
| table-inside-two-column-page | 18_displacement, 23_line_pitch |
| table-of-contents-dot-leaders | 18_displacement, 47_margins |
| very-long-single-column-table | 18_displacement, 44_header_footer |

LibreOffice equivalents: 70 docs fail exactly one check, 44 fail exactly two.

### LibreOffice, exactly one failing check

| document | only failing check |
|---|---|
| 02_stamp_rotated_15deg_upleft | 18_displacement |
| 05_round_company_seal_curved_text | 60_text_column_right_edge |
| 08_two_overlapping_stamps | 18_displacement |
| 10_stamp_as_image | 18_displacement |
| 14_stamp_chars_positioned_td | 18_displacement |
| 16_right_aligned_amounts_txtpos | 18_displacement |
| 22_invoice_four_columns_txtpos | 18_displacement |
| 25_signature_block_underscores_txtpos | 18_displacement |
| 27_two_column_left_short_txtpos | 18_displacement |
| 300_prescription_rx | 18_displacement |
| 301_lab_report_panel | 18_displacement |
| 305_vaccination_certificate | 60_text_column_right_edge |
| 315_gazette_notification | 18_displacement |
| 316_contract_with_schedules | 18_displacement |
| 320_balance_sheet_statutory | 18_displacement |
| 325_demat_holdings_statement | 18_displacement |
| 330_cad_drawing_sheet | 18_displacement |
| 333_datasheet_spec_tables | 66_table_cell_width |
| 341_shipping_manifest | 18_displacement |
| 34_monospace_document | 18_displacement |
| 350_question_paper | 18_displacement |
| 351_omr_answer_sheet | 18_displacement |
| 352_certificate_ornate_border | 59_shape_anchor |
| 361_product_catalogue_grid | 18_displacement |
| 364_event_ticket | 18_displacement |
| 365_recipe_card | 18_displacement |
| 371_experience_certificate | 17_matched_runs |
| 381_incident_report_timeline | 18_displacement |
| 383_api_docs_page | 66_table_cell_width |
| 400_comic_page_speech_bubbles | 14_filled_shapes |
| 401_trifold_brochure | 18_displacement |
| 407_id_card_front_back | 14_filled_shapes |
| 41_coloured_headings_white_bg | 18_displacement |
| 44_coloured_underlined_hyperlinks | 40_link_targets |
| 46_chart_coloured_labels_body_text | 18_displacement |
| 53_single_space_body_15_headings | 18_displacement |
| 59_landscape_mixed_portrait | 18_displacement |
| 602_bookmarked_annual_report | 52_outline |
| 60_page_border | 60_text_column_right_edge |
| 61_two_col_abstract_spanning | 18_displacement |
| 64_newspaper_uneven_columns_ad_boxes | 18_displacement |
| 70_magazine_drop_cap_photo_caption | 18_displacement |
| 71_invoice_space_aligned_no_rules | 18_displacement |
| 76_devanagari_table | 18_displacement |
| 80_gstin_pan_cin_ifsc_table | 18_displacement |
| admit-card | 18_displacement |
| annual-review-2col-uneven-columns | 18_displacement |
| balance-sheet-two-columns-of-figures | 18_displacement |
| bank-statement-horizontal-rules-only | 18_displacement |
| brochure-3col-with-sidebar-box | 18_displacement |
| bus-timetable-station-left-times-right | 18_displacement |
| checkbox-acroform-08 | 14_filled_shapes |
| delivery-challan | 18_displacement |
| eway-bill | 18_displacement |
| gst-invoice-3line-items | 18_displacement |
| insurance-policy-schedule | 18_displacement |
| invoice-line-items-qty-rate-amount | 18_displacement |
| landscape-page-inside-portrait-document | 18_displacement |
| legal-pleading-us-01 | 18_displacement |
| marksheet-subject-left-marks-right | 18_displacement |
| marksheet-university-consolidated | 18_displacement |
| payslip-label-left-amount-right | 18_displacement |
| policy-2col-spanning-section-heading | 18_displacement |
| price-list-right-aligned-amounts | 18_displacement |
| property-tax-receipt | 18_displacement |
| purchase-order | 18_displacement |
| report-2col-table-spanning-both-columns | 18_displacement |
| salary-slip-factory-wages | 18_displacement |
| script-gujarati-04 | 43_within_10pt_x |
| table-with-no-header-row | 18_displacement |
### LibreOffice, exactly two failing checks

| document | failing checks |
|---|---|
| 01_stamp_rotated_15deg_upright | 18_displacement, 59_shape_anchor |
| 04_stamp_180deg_upside_down | 18_displacement, 59_shape_anchor |
| 06_rect_paid_stamp_red_transparent | 18_displacement, 59_shape_anchor |
| 15_stamp_on_scanned_page | 43_within_10pt_x, 59_shape_anchor |
| 21_form_labels_x60_values_x300_txtpos | 43_within_10pt_x, 47_margins |
| 30_mixed_font_sizes_one_baseline_txtpos | 18_displacement, 59_shape_anchor |
| 312_affidavit_stamp_paper | 18_displacement, 59_shape_anchor |
| 332_bom_on_drawing | 18_displacement, 59_shape_anchor |
| 334_patent_document | 18_displacement, 59_shape_anchor |
| 33_sans_nondefault_body | 18_displacement, 59_shape_anchor |
| 342_packing_list | 18_displacement, 59_shape_anchor |
| 343_air_waybill | 18_displacement, 59_shape_anchor |
| 344_customs_declaration | 18_displacement, 60_text_column_right_edge |
| 35_four_typefaces_one_page | 18_displacement, 59_shape_anchor |
| 363_warranty_card | 18_displacement, 59_shape_anchor |
| 374_org_chart | 18_displacement, 59_shape_anchor |
| 375_attendance_register | 18_displacement, 59_shape_anchor |
| 394_map_with_legend | 18_displacement, 59_shape_anchor |
| 406_passport_mrz_page | 18_displacement, 59_shape_anchor |
| 40_devanagari_shaping_font | 18_displacement, 47_margins |
| 50_invoice_coloured_total_row | 59_shape_anchor, 60_text_column_right_edge |
| 55_sidebar_box_beside_body | 18_displacement, 59_shape_anchor |
| 56_table_indented_from_margin | 18_displacement, 59_shape_anchor |
| 67_two_col_with_sidebar | 18_displacement, 59_shape_anchor |
| 68_journal_wide_table_spanning | 18_displacement, 59_shape_anchor |
| balance-sheet-and-profit-loss | 18_displacement, 44_header_footer |
| bank-statement-5-pages | 18_displacement, 44_header_footer |
| boq-horizontal-rules-only | 18_displacement, 23_line_pitch |
| boq-tender-bill-of-quantities | 18_displacement, 60_text_column_right_edge |
| electricity-bill | 18_displacement, 59_shape_anchor |
| form16-part-b | 18_displacement, 44_header_footer |
| gst-invoice-multipage-item-table | 18_displacement, 44_header_footer |
| legal-indian-court-03 | 18_displacement, 44_header_footer |
| legal-pleading-us-02 | 18_displacement, 23_line_pitch |
| mobile-bill | 18_displacement, 59_shape_anchor |
| newspaper-2col-fullwidth-headline | 18_displacement, 26_text_overlap |
| price-list-2col-dense-right-aligned | 18_displacement, 46_text_crossing_rule |
| question-paper-marks-right-margin | 18_displacement, 60_text_column_right_edge |
| salary-slip-corporate | 18_displacement, 59_shape_anchor |
| script-bengali-02 | 43_within_10pt_x, 47_margins |
| script-devanagari-heavy-08 | 18_displacement, 47_margins |
| table-across-page-break-repeated-header | 18_displacement, 44_header_footer |
| table-inside-two-column-page | 18_displacement, 23_line_pitch |
| very-long-single-column-table | 18_displacement, 44_header_footer |

## 3. Which single check, cleared, would move the most documents to fully clean

- Google (primary): **18_displacement** — it is the ONLY failing check on **53** documents. Clearing it alone takes Google clean from 30/244 to 83/244.
- No other check is the sole failure on any document in the Google store (all other checks have 0 documents where they are the only failure — see the table above).
- LibreOffice: also **18_displacement**, sole failure on 57 documents (takes LibreOffice clean from 75/244 to 132/244).
- Second-order (Google): after 18_displacement, the next checks add almost nothing on their own — 44_header_footer, 38_list_markers, 10_font_sizes and 52_outline add 0 documents; 60_text_column_right_edge adds 2; 63_table_rows adds 1. Cumulative: 18_displacement -> 83 clean; + 60_text_column_right_edge -> 89; + 63_table_rows -> 90.
- Document-level corollary: 0 of the 25 documents with pages > 1 are clean in the Google store (all 25 fail at least one check).

## 4. Checks with a distinct small cluster sharing a document property

Properties the stores actually expose: `pages`, `total` (number of checks offered: 42 for 155 docs, 47 for 79, 41 for 8, 44 for 2), `engine` (Google: dc5072e4a11656a6 x226, a4814b5246bc0114 x9, 60fe837710dee002 x4, 2adf93eb9e144e04 x3, 04d72245eaacb503 x2; LibreOffice: 2adf93eb9e144e04 x244), `checks_stamp` (single value sha1:7f52ee3e28ef4e46 for all 244 Google records), `docxml` hash (244 distinct), `displacement` sub-fields, and the document name. There is **no** columns/table-count/page-orientation field in the store — those could not be verified from the JSON.

Clusters found (Google store):

| check | failers | cluster | cluster size | what it shares |
|---|---|---|---|---|
| 37_super_subscript | 9 | eq-fraction-03, eq-inline-01, eq-integral-04, eq-mixed-06 | 4 | the entire `engine` = 60fe837710dee002 group (4 of 4) — every document written by that engine fails it; all four are `eq-*` equation documents |
| 17_matched_runs | 51 | the 8 `script-*` documents + the 6 `eq-*` documents | 14 | all 8 script-* and all 6 eq-* fail it (27% of the check's 51 failers) |
| 14_filled_shapes, 34a_span_size_match, 65_table_span_down | 2 each | 041122-Account_Opening_Form, Account_Opening_Form_Fillable_filled | 2 | the only two documents with pages = 9 (both also total = 47); these three checks have no other failer in the corpus |
| 66_table_cell_width | 8 | the 8 failers | 8 | all 8 are total = 47 documents (0 of the 165 non-47 documents fail it); includes both pages = 9 forms |
| 52_outline | 2 | 602_bookmarked_annual_report, Prakashan_Print_Fidelity_Handbook | 2 | the only two failers; both are pages > 1 (3 and 10 pages) |
| 36_underline_rules | 2 | eq-fraction-03, eq-inline-01 | 2 | both are `eq-*` equation documents (2 of 6 eq docs) |
| 44_header_footer | 29 | multipage documents | 16 of 25 | 16 of the 25 pages > 1 documents fail it (64%) vs 13 of the 219 single-page documents (6%); it is the only check besides 18_displacement that fails on >= 50% of multipage documents |
| 25_invisible_text | 15 | total = 47 documents | 13 of 15 | 13 of its 15 failers are total = 47 (base rate 79/244 = 32%), only 2 failers are non-47 |
| 43_within_10pt_x, 47_margins | 33, 42 | `eq-*` documents | 6 of 6 each | all 6 eq-* documents fail both checks |

No check fails on all 25 multipage documents, and no check other than 18_displacement has an exclusive cluster: for every check above, the cluster is a subset of the check's failers, not the whole of it (except the 2-failer checks 14_filled_shapes, 34a_span_size_match, 65_table_span_down, 52_outline and 36_underline_rules, where the cluster IS the entire failer set).

## Caveats / not verified

- Check definitions (what 18_displacement etc. measure) were not read from code; the analysis uses check names exactly as they appear in `failed`.
- The `engine` field is a hash; the label "engine" is the store's own field name. I did not verify what produced it (verifier build vs document generator).
- No columns/table-count property exists in the JSON, so a "columns" cluster could not be tested.
- 7 of the 244 Google records carry a `detail` object (e.g. 47_margins detail); the rest do not, so detail-level analysis covers only those 7.
