# Which documents are ONE check away from clean — and what that check measures

Read-only analysis of `benchmarks/gverify/*.json` (244 records: 236 scored, 8 `page_count_refused`). Nothing was converted or uploaded; no file in the repo was modified.

## Provenance of the table used

| field | value |
|:--|:--|
| table | `benchmarks/gverify/*.json` — one JSON per document, the store `ratchet_google.py` and `classify_google.py` read |
| engine | `e2e92d44fae74de4` on all 236 scored rows. The 8 refused rows are not scores; two of them (29 Nov) carry the older `f4ce54f257d15f1c` |
| verifier builds in the store | `390200-…` 216 rows (02 Dec 22:53 – 03 Dec 02:52), `391531-…` 14 rows (03 Dec 03:02), `393514-…` 6 rows (03 Dec 09:44) |
| current tree build | `tools/p2w-bench/verify_google.py` is 393514 bytes — the `393514` generation, which has scored **no corpus document**, only six probe docs (`hand-note-*`, `scan-*`) |
| denominators | 41 / 42 / 44 / 47 are **abstention**, not older instruments: "A check that had nothing to judge is simply absent from `checks`, so it does not enter `total`" (`verify_google.py:6666-6667`). Checks 62–66 appear only on 47- and 44-total rows |
| stale table found | `benchmarks/DISP-TABLE.csv` disagrees with this store on **39 of 213** rows for check 18 alone (e.g. `320_balance_sheet_statutory`, `341_shipping_manifest`, `403_crossword_puzzle`, `price-list-2col-dense-right-aligned` read `google_fail_18=False` but are solo-18 in the store). Same disagreement recorded at `FINDINGS/18-CELLBOX-BASELINE-SHIFT-IS-STRUCTURAL-AND-CELLPLACED-REFUTED-03DEC-fixer.md:130-134` |

Counts: **236 scored · 60 clean · 176 open · 8 refused** (a refused document is not a pass).

## 1. Every open document, and the exact checks it fails

`tot` is that row's denominator; `gen` is the verifier build (A1–A5 = `390200` at 22:53 / 23:51 / 00:24 / 00:59 / 02:52, B1 = `391531` at 03:02).

| document | tot | gen | failing checks |
|:--|--:|:--|:--|
| eq-integral-04 | 42 | A5 | 04_chars_missing, 05_chars_extra, 10_font_sizes, 17_matched_runs, 18_displacement, 26_text_overlap, 34c_span_weight_match, 37_super_subscript, 43_within_10pt_x, 45_char_accuracy, 47_margins, 60_text_column_right_edge |
| eq-matrix-05 | 42 | B1 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 18_displacement, 23_line_pitch, 26_text_overlap, 34c_span_weight_match, 38_list_markers, 43_within_10pt_x, 45_char_accuracy, 47_margins, 60_text_column_right_edge |
| eq-mixed-06 | 42 | B1 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 18_displacement, 26_text_overlap, 34c_span_weight_match, 37_super_subscript, 43_within_10pt_x, 45_char_accuracy, 46_text_crossing_rule, 47_margins, 60_text_column_right_edge |
| eq-inline-01 | 42 | A5 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 18_displacement, 26_text_overlap, 34c_span_weight_match, 37_super_subscript, 43_within_10pt_x, 46_text_crossing_rule, 47_margins, 60_text_column_right_edge |
| script-tamil-01 | 47 | A5 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 18_displacement, 26_text_overlap, 38_list_markers, 43_within_10pt_x, 47_margins, 53_embedded_faces, 59_shape_anchor, 60_text_column_right_edge |
| eq-display-02 | 42 | B1 | 04_chars_missing, 17_matched_runs, 18_displacement, 26_text_overlap, 34c_span_weight_match, 37_super_subscript, 43_within_10pt_x, 45_char_accuracy, 47_margins, 60_text_column_right_edge |
| 15_stamp_on_scanned_page | 42 | A2 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 31_pages_lost_their_text, 35_rotation, 44_header_footer, 45_char_accuracy, 59_shape_anchor |
| 331_pid_diagram | 42 | A1 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 32_stroke_lines, 44_header_footer, 45_char_accuracy, 47_margins, 59_shape_anchor |
| eq-fraction-03 | 42 | B1 | 17_matched_runs, 18_displacement, 23_line_pitch, 26_text_overlap, 34c_span_weight_match, 37_super_subscript, 43_within_10pt_x, 47_margins, 60_text_column_right_edge |
| magazine-2col-pullquote-spanning | 42 | A4 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 43_within_10pt_x, 44_header_footer, 45_char_accuracy, 47_margins, 60_text_column_right_edge |
| 318_court_summons_form | 47 | A1 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 43_within_10pt_x, 45_char_accuracy, 47_margins, 60_text_column_right_edge |
| 322_mutual_fund_factsheet | 47 | A1 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 26_text_overlap, 44_header_footer, 45_char_accuracy, 60_text_column_right_edge |
| 69_two_col_legal_numbered_clauses | 42 | A4 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 38_list_markers, 44_header_footer, 45_char_accuracy, 60_text_column_right_edge |
| academic-paper-ieee-2col-abstract | 47 | A4 | 04_chars_missing, 17_matched_runs, 18_displacement, 27_text_off_page, 44_header_footer, 45_char_accuracy, 47_margins, 60_text_column_right_edge |
| policy-2col-spanning-section-heading | 42 | A4 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 44_header_footer, 45_char_accuracy, 59_shape_anchor, 60_text_column_right_edge |
| 03_stamp_vertical_90deg | 44 | A1 | 04_chars_missing, 13_text_colours, 18_displacement, 35_rotation, 59_shape_anchor, 62_table_columns, 63_table_rows |
| 07_stamp_over_table | 42 | A2 | 04_chars_missing, 13_text_colours, 18_displacement, 26_text_overlap, 35_rotation, 43_within_10pt_x, 47_margins |
| 13_stamp_non_english | 42 | A1 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 35_rotation, 45_char_accuracy, 59_shape_anchor |
| 323_credit_card_statement | 47 | A2 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 45_char_accuracy, 60_text_column_right_edge, 66_table_cell_width |
| 400_comic_page_speech_bubbles | 42 | A2 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 32_stroke_lines, 45_char_accuracy, 59_shape_anchor |
| 65_two_col_full_width_figure_caption | 42 | A4 | 04_chars_missing, 13_text_colours, 17_matched_runs, 44_header_footer, 45_char_accuracy, 59_shape_anchor, 60_text_column_right_edge |
| 77_arabic_rtl_document | 47 | A4 | 17_matched_runs, 18_displacement, 26_text_overlap, 43_within_10pt_x, 47_margins, 59_shape_anchor, 60_text_column_right_edge |
| 78_mixed_english_devanagari_line | 42 | A4 | 05_chars_extra, 17_matched_runs, 18_displacement, 26_text_overlap, 43_within_10pt_x, 47_margins, 60_text_column_right_edge |
| 80_gstin_pan_cin_ifsc_table | 42 | A4 | 04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 44_header_footer, 45_char_accuracy, 59_shape_anchor |
| one-page-rotated-180-degrees | 47 | A4 | 04_chars_missing, 18_displacement, 27_text_off_page, 43_within_10pt_x, 60_text_column_right_edge, 62_table_columns, 63_table_rows |
| script-kannada-05 | 42 | A5 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 18_displacement, 45_char_accuracy, 47_margins, 59_shape_anchor |
| script-telugu-03 | 42 | A5 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 26_text_overlap, 34a_span_size_match, 43_within_10pt_x, 47_margins |
| 04_stamp_180deg_upside_down | 42 | A1 | 04_chars_missing, 13_text_colours, 18_displacement, 35_rotation, 59_shape_anchor, 60_text_column_right_edge |
| 08_two_overlapping_stamps | 42 | A1 | 04_chars_missing, 13_text_colours, 17_matched_runs, 35_rotation, 45_char_accuracy, 46_text_crossing_rule |
| 371_experience_certificate | 42 | A2 | 04_chars_missing, 13_text_colours, 17_matched_runs, 45_char_accuracy, 59_shape_anchor, 60_text_column_right_edge |
| 383_api_docs_page | 47 | A2 | 04_chars_missing, 18_displacement, 47_margins, 59_shape_anchor, 60_text_column_right_edge, 66_table_cell_width |
| 600_reviewed_invoice_with_annotations | 44 | A4 | 05_chars_extra, 18_displacement, 32_stroke_lines, 50_annotation_text, 59_shape_anchor, 62_table_columns |
| gst-invoice-horizontal-rules-only | 42 | A4 | 04_chars_missing, 18_displacement, 26_text_overlap, 44_header_footer, 45_char_accuracy, 60_text_column_right_edge |
| script-devanagari-heavy-08 | 47 | B1 | 04_chars_missing, 10_font_sizes, 17_matched_runs, 45_char_accuracy, 47_margins, 59_shape_anchor |
| script-gujarati-04 | 47 | A5 | 04_chars_missing, 17_matched_runs, 43_within_10pt_x, 44_header_footer, 47_margins, 60_text_column_right_edge |
| 01_stamp_rotated_15deg_upright | 42 | A1 | 04_chars_missing, 13_text_colours, 18_displacement, 35_rotation, 59_shape_anchor |
| 11_stamp_with_signature_image | 42 | A2 | 04_chars_missing, 13_text_colours, 17_matched_runs, 35_rotation, 45_char_accuracy |
| 14_stamp_chars_positioned_td | 42 | A1 | 04_chars_missing, 13_text_colours, 45_char_accuracy, 46_text_crossing_rule, 60_text_column_right_edge |
| 305_vaccination_certificate | 47 | A2 | 04_chars_missing, 13_text_colours, 17_matched_runs, 43_within_10pt_x, 45_char_accuracy |
| 314_tender_rfp_boq | 47 | A1 | 18_displacement, 42_justification_edges, 59_shape_anchor, 60_text_column_right_edge, 63_table_rows |
| 332_bom_on_drawing | 47 | A1 | 18_displacement, 26_text_overlap, 47_margins, 59_shape_anchor, 60_text_column_right_edge |
| 352_certificate_ornate_border | 42 | A2 | 04_chars_missing, 13_text_colours, 17_matched_runs, 45_char_accuracy, 60_text_column_right_edge |
| 353_admit_card | 47 | A1 | 04_chars_missing, 18_displacement, 26_text_overlap, 44_header_footer, 59_shape_anchor |
| 601_fillable_admission_form | 42 | A4 | 04_chars_missing, 18_displacement, 51_field_values, 53_embedded_faces, 59_shape_anchor |
| 66_two_col_footnotes_bottom | 42 | A4 | 04_chars_missing, 13_text_colours, 17_matched_runs, 44_header_footer, 45_char_accuracy |
| bank-statement-5-pages | 47 | A4 | 18_displacement, 25_invisible_text, 27_text_off_page, 44_header_footer, 59_shape_anchor |
| gst-invoice-multipage-item-table | 47 | A4 | 18_displacement, 25_invisible_text, 26_text_overlap, 27_text_off_page, 44_header_footer |
| legal-lineno-table-04 | 47 | A5 | 04_chars_missing, 17_matched_runs, 45_char_accuracy, 47_margins, 60_text_column_right_edge |
| mutual-fund-statement | 47 | A4 | 18_displacement, 25_invisible_text, 27_text_off_page, 59_shape_anchor, 66_table_cell_width |
| script-bengali-02 | 42 | B1 | 05_chars_extra, 17_matched_runs, 18_displacement, 43_within_10pt_x, 47_margins |
| script-mixed-indian-07 | 42 | B1 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 18_displacement, 44_header_footer |
| table-across-page-break-repeated-header | 47 | A4 | 04_chars_missing, 18_displacement, 27_text_off_page, 44_header_footer, 60_text_column_right_edge |
| 02_stamp_rotated_15deg_upleft | 42 | A1 | 04_chars_missing, 13_text_colours, 35_rotation, 46_text_crossing_rule |
| 06_rect_paid_stamp_red_transparent | 42 | A1 | 04_chars_missing, 13_text_colours, 35_rotation, 46_text_crossing_rule |
| 09_stamp_font_not_embedded | 42 | A1 | 04_chars_missing, 13_text_colours, 35_rotation, 59_shape_anchor |
| 20_numbered_list_separate_column_txtpos | 42 | A1 | 04_chars_missing, 17_matched_runs, 44_header_footer, 45_char_accuracy |
| 25_signature_block_underscores_txtpos | 42 | A1 | 04_chars_missing, 18_displacement, 45_char_accuracy, 60_text_column_right_edge |
| 311_fir_police_form | 47 | A2 | 04_chars_missing, 18_displacement, 45_char_accuracy, 60_text_column_right_edge |
| 312_affidavit_stamp_paper | 42 | A1 | 04_chars_missing, 13_text_colours, 17_matched_runs, 60_text_column_right_edge |
| 326_itr_computation | 47 | A1 | 18_displacement, 59_shape_anchor, 60_text_column_right_edge, 63_table_rows |
| 330_cad_drawing_sheet | 47 | A1 | 04_chars_missing, 18_displacement, 45_char_accuracy, 47_margins |
| 344_customs_declaration | 47 | A2 | 04_chars_missing, 13_text_colours, 18_displacement, 60_text_column_right_edge |
| 373_leave_application_form | 47 | A2 | 18_displacement, 23_line_pitch, 59_shape_anchor, 60_text_column_right_edge |
| 375_attendance_register | 47 | A2 | 18_displacement, 43_within_10pt_x, 47_margins, 59_shape_anchor |
| 381_incident_report_timeline | 47 | A2 | 04_chars_missing, 18_displacement, 59_shape_anchor, 60_text_column_right_edge |
| 404_sudoku_grid | 47 | A2 | 18_displacement, 23_line_pitch, 47_margins, 59_shape_anchor |
| 405_sheet_music_lyrics | 42 | A2 | 18_displacement, 45_char_accuracy, 46_text_crossing_rule, 60_text_column_right_edge |
| 406_passport_mrz_page | 42 | A2 | 18_displacement, 26_text_overlap, 59_shape_anchor, 60_text_column_right_edge |
| 40_devanagari_shaping_font | 47 | A2 | 18_displacement, 34a_span_size_match, 38_list_markers, 47_margins |
| 417_rotate180_and_mirrored | 42 | A2 | 04_chars_missing, 17_matched_runs, 18_displacement, 27_text_off_page |
| 43_red_stamp_over_black_text | 42 | A2 | 04_chars_missing, 13_text_colours, 17_matched_runs, 35_rotation |
| 58_header_rule_footer_rule | 42 | A4 | 04_chars_missing, 18_displacement, 27_text_off_page, 44_header_footer |
| 602_bookmarked_annual_report | 42 | A4 | 04_chars_missing, 18_displacement, 27_text_off_page, 52_outline |
| 75_merged_header_cell_three_columns | 47 | A4 | 18_displacement, 59_shape_anchor, 64_table_span_across, 65_table_span_down |
| admit-card | 47 | A4 | 04_chars_missing, 13_text_colours, 18_displacement, 45_char_accuracy |
| checkbox-acroform-08 | 42 | A5 | 18_displacement, 47_margins, 51_field_values, 59_shape_anchor |
| delivery-challan | 47 | A4 | 04_chars_missing, 13_text_colours, 18_displacement, 26_text_overlap |
| legal-pleading-us-02 | 42 | B1 | 04_chars_missing, 18_displacement, 27_text_off_page, 45_char_accuracy |
| newspaper-2col-fullwidth-headline | 42 | A4 | 04_chars_missing, 18_displacement, 26_text_overlap, 45_char_accuracy |
| script-malayalam-06 | 42 | B1 | 05_chars_extra, 17_matched_runs, 47_margins, 60_text_column_right_edge |
| table-with-rotated-header | 47 | A4 | 04_chars_missing, 45_char_accuracy, 47_margins, 59_shape_anchor |
| very-long-single-column-table | 47 | A4 | 04_chars_missing, 18_displacement, 27_text_off_page, 44_header_footer |
| 28_value_overflows_cell_txtpos | 42 | A1 | 43_within_10pt_x, 47_margins, 59_shape_anchor |
| 310_court_judgment | 42 | A1 | 43_within_10pt_x, 47_margins, 60_text_column_right_edge |
| 324_loan_amortisation_schedule | 47 | A1 | 18_displacement, 27_text_off_page, 59_shape_anchor |
| 333_datasheet_spec_tables | 47 | A2 | 18_displacement, 59_shape_anchor, 66_table_cell_width |
| 360_restaurant_menu | 42 | A1 | 18_displacement, 43_within_10pt_x, 47_margins |
| 364_event_ticket | 42 | A1 | 04_chars_missing, 18_displacement, 45_char_accuracy |
| 374_org_chart | 42 | A2 | 18_displacement, 26_text_overlap, 59_shape_anchor |
| 38_faux_bold_italic_synthesised | 42 | A2 | 04_chars_missing, 46_text_crossing_rule, 60_text_column_right_edge |
| 390_wide_data_appendix | 47 | A2 | 47_margins, 59_shape_anchor, 66_table_cell_width |
| 39_small_caps_letter_spacing | 42 | A2 | 26_text_overlap, 43_within_10pt_x, 47_margins |
| 57_centred_title_page_left_body_pages | 42 | A4 | 18_displacement, 27_text_off_page, 44_header_footer |
| 64_newspaper_uneven_columns_ad_boxes | 42 | A4 | 18_displacement, 23_line_pitch, 26_text_overlap |
| 76_devanagari_table | 47 | A4 | 18_displacement, 34a_span_size_match, 47_margins |
| form16-part-b | 47 | A4 | 04_chars_missing, 18_displacement, 27_text_off_page |
| journal-2col-with-footnotes | 42 | A4 | 18_displacement, 26_text_overlap, 37_super_subscript |
| legal-indian-court-03 | 42 | B1 | 18_displacement, 27_text_off_page, 44_header_footer |
| newsletter-3col-header-footer | 42 | A4 | 18_displacement, 26_text_overlap, 59_shape_anchor |
| payslip-label-left-amount-right | 42 | A4 | 18_displacement, 46_text_crossing_rule, 53_embedded_faces |
| property-tax-receipt | 47 | A4 | 04_chars_missing, 13_text_colours, 18_displacement |
| text-held-twice-shadow-text | 47 | A4 | 13_text_colours, 25_invisible_text, 60_text_column_right_edge |
| 12_stamp_across_page_break | 42 | A1 | 05_chars_extra, 27_text_off_page |
| 21_form_labels_x60_values_x300_txtpos | 42 | A1 | 43_within_10pt_x, 47_margins |
| 22_invoice_four_columns_txtpos | 42 | A1 | 18_displacement, 46_text_crossing_rule |
| 23_timetable_grid_txtpos | 47 | A2 | 18_displacement, 59_shape_anchor |
| 300_prescription_rx | 47 | A1 | 18_displacement, 59_shape_anchor |
| 301_lab_report_panel | 47 | A2 | 18_displacement, 60_text_column_right_edge |
| 30_mixed_font_sizes_one_baseline_txtpos | 42 | A1 | 18_displacement, 59_shape_anchor |
| 317_rti_response | 42 | A1 | 47_margins, 60_text_column_right_edge |
| 335_msds_safety_data_sheet | 47 | A1 | 18_displacement, 60_text_column_right_edge |
| 340_bill_of_lading | 42 | A2 | 18_displacement, 60_text_column_right_edge |
| 343_air_waybill | 42 | A1 | 18_displacement, 60_text_column_right_edge |
| 351_omr_answer_sheet | 42 | A1 | 18_displacement, 59_shape_anchor |
| 35_four_typefaces_one_page | 42 | A1 | 18_displacement, 59_shape_anchor |
| 363_warranty_card | 42 | A1 | 18_displacement, 60_text_column_right_edge |
| 365_recipe_card | 42 | A2 | 47_margins, 60_text_column_right_edge |
| 372_timesheet_grid | 47 | A2 | 18_displacement, 59_shape_anchor |
| 393_spectrum_peak_table | 47 | A2 | 18_displacement, 59_shape_anchor |
| 411_nested_xobject_transforms | 42 | A2 | 04_chars_missing, 17_matched_runs |
| 412_page_labels_roman | 42 | A2 | 18_displacement, 27_text_off_page |
| 416_many_tiny_pages | 42 | A2 | 18_displacement, 27_text_off_page |
| 42_table_coloured_header_alternating_rows | 42 | A2 | 18_displacement, 59_shape_anchor |
| 44_coloured_underlined_hyperlinks | 42 | A2 | 40_link_targets, 46_text_crossing_rule |
| 52_one_cm_margin_wide_body | 42 | A4 | 18_displacement, 59_shape_anchor |
| 56_table_indented_from_margin | 42 | A4 | 18_displacement, 59_shape_anchor |
| 59_landscape_mixed_portrait | 42 | A4 | 18_displacement, 59_shape_anchor |
| 68_journal_wide_table_spanning | 42 | A4 | 18_displacement, 59_shape_anchor |
| balance-sheet-and-profit-loss | 47 | A4 | 18_displacement, 27_text_off_page |
| balance-sheet-two-columns-of-figures | 42 | A4 | 18_displacement, 60_text_column_right_edge |
| bank-statement-horizontal-rules-only | 42 | A4 | 18_displacement, 45_char_accuracy |
| boq-horizontal-rules-only | 42 | A4 | 18_displacement, 45_char_accuracy |
| boq-tender-bill-of-quantities | 47 | A4 | 18_displacement, 60_text_column_right_edge |
| brochure-3col-with-sidebar-box | 42 | A4 | 18_displacement, 59_shape_anchor |
| checkbox-ticked-06 | 42 | B1 | 18_displacement, 59_shape_anchor |
| gst-invoice-with-qr-code | 47 | A4 | 26_text_overlap, 66_table_cell_width |
| hand-note-mixed-03 | 42 | B1 | 45_char_accuracy, 61_blank_not_filled |
| hand-note-stamp-04 | 42 | B1 | 45_char_accuracy, 61_blank_not_filled |
| marksheet-subject-left-marks-right | 47 | A4 | 18_displacement, 46_text_crossing_rule |
| price-list-right-aligned-amounts | 42 | A4 | 18_displacement, 53_embedded_faces |
| question-paper-marks-right-margin | 42 | A4 | 18_displacement, 60_text_column_right_edge |
| salary-slip-corporate | 47 | A4 | 18_displacement, 53_embedded_faces |
| table-of-contents-dot-leaders | 42 | A4 | 47_margins, 60_text_column_right_edge |
| 302_radiology_report | 42 | A1 | 60_text_column_right_edge |
| 303_discharge_summary | 47 | A3 | 18_displacement |
| 306_clinical_protocol_synopsis | 47 | A3 | 18_displacement |
| 313_power_of_attorney | 42 | A1 | 60_text_column_right_edge |
| 316_contract_with_schedules | 47 | A1 | 60_text_column_right_edge |
| 320_balance_sheet_statutory | 47 | A1 | 18_displacement |
| 321_auditors_report | 42 | A1 | 60_text_column_right_edge |
| 325_demat_holdings_statement | 47 | A1 | 18_displacement |
| 33_sans_nondefault_body | 42 | A1 | 46_text_crossing_rule |
| 341_shipping_manifest | 47 | A1 | 18_displacement |
| 342_packing_list | 47 | A3 | 18_displacement |
| 370_offer_letter | 47 | A1 | 60_text_column_right_edge |
| 380_runbook_terminal_output | 42 | A2 | 47_margins |
| 392_statistical_console_output | 42 | A2 | 47_margins |
| 403_crossword_puzzle | 42 | A2 | 18_displacement |
| 407_id_card_front_back | 42 | A2 | 32_stroke_lines |
| 70_magazine_drop_cap_photo_caption | 42 | A4 | 18_displacement |
| 71_invoice_space_aligned_no_rules | 42 | A4 | 18_displacement |
| 72_bank_statement_no_rules_right_amounts | 42 | A4 | 18_displacement |
| 74_balance_sheet_indented_subitems | 42 | A4 | 18_displacement |
| 79_inr_indian_digit_grouping_table | 42 | A4 | 59_shape_anchor |
| bus-timetable-station-left-times-right | 42 | A4 | 18_displacement |
| eway-bill | 47 | A4 | 18_displacement |
| gst-invoice-3line-items | 47 | A4 | 18_displacement |
| invoice-line-items-qty-rate-amount | 47 | A4 | 26_text_overlap |
| landscape-page-inside-portrait-document | 47 | A4 | 18_displacement |
| legal-pleading-us-01 | 42 | A5 | 18_displacement |
| marksheet-university-consolidated | 47 | A4 | 18_displacement |
| price-list-2col-dense-right-aligned | 42 | A4 | 18_displacement |
| purchase-order | 47 | A4 | 26_text_overlap |
| table-inside-two-column-page | 47 | A4 | 18_displacement |
| table-with-no-header-row | 47 | A4 | 18_displacement |
| two-tables-stacked-with-no-gap | 47 | A4 | 18_displacement |

**Refused, no check set at all** (`page_count_refused`): `041122-Account_Opening_Form`, `05_round_company_seal_curved_text`, `350_question_paper`, `401_trifold_brochure`, `60_page_border`, `Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`, `itr-computation-with-slab-table`

## 2. Signature census

| n | signature | documents |
|--:|:--|:--|
| 21 | 18_displacement | 303_discharge_summary, 306_clinical_protocol_synopsis, 320_balance_sheet_statutory, 325_demat_holdings_statement, 341_shipping_manifest, 342_packing_list, 403_crossword_puzzle, 70_magazine_drop_cap_photo_caption, 71_invoice_space_aligned_no_rules, 72_bank_statement_no_rules_right_amounts, 74_balance_sheet_indented_subitems, bus-timetable-station-left-times-right, eway-bill, gst-invoice-3line-items, landscape-page-inside-portrait-document, legal-pleading-us-01, marksheet-university-consolidated, price-list-2col-dense-right-aligned, table-inside-two-column-page, table-with-no-header-row, two-tables-stacked-with-no-gap |
| 14 | 18_displacement, 59_shape_anchor | 23_timetable_grid_txtpos, 300_prescription_rx, 30_mixed_font_sizes_one_baseline_txtpos, 351_omr_answer_sheet, 35_four_typefaces_one_page, 372_timesheet_grid, 393_spectrum_peak_table, 42_table_coloured_header_alternating_rows, 52_one_cm_margin_wide_body, 56_table_indented_from_margin, 59_landscape_mixed_portrait, 68_journal_wide_table_spanning, brochure-3col-with-sidebar-box, checkbox-ticked-06 |
| 8 | 18_displacement, 60_text_column_right_edge | 301_lab_report_panel, 335_msds_safety_data_sheet, 340_bill_of_lading, 343_air_waybill, 363_warranty_card, balance-sheet-two-columns-of-figures, boq-tender-bill-of-quantities, question-paper-marks-right-margin |
| 5 | 60_text_column_right_edge | 302_radiology_report, 313_power_of_attorney, 316_contract_with_schedules, 321_auditors_report, 370_offer_letter |
| 3 | 18_displacement, 27_text_off_page | 412_page_labels_roman, 416_many_tiny_pages, balance-sheet-and-profit-loss |
| 3 | 47_margins, 60_text_column_right_edge | 317_rti_response, 365_recipe_card, table-of-contents-dot-leaders |
| 2 | 04_chars_missing, 13_text_colours, 35_rotation, 46_text_crossing_rule | 02_stamp_rotated_15deg_upleft, 06_rect_paid_stamp_red_transparent |
| 2 | 04_chars_missing, 18_displacement, 27_text_off_page, 44_header_footer | 58_header_rule_footer_rule, very-long-single-column-table |
| 2 | 04_chars_missing, 18_displacement, 45_char_accuracy, 60_text_column_right_edge | 25_signature_block_underscores_txtpos, 311_fir_police_form |
| 2 | 18_displacement, 26_text_overlap, 59_shape_anchor | 374_org_chart, newsletter-3col-header-footer |
| 2 | 18_displacement, 27_text_off_page, 44_header_footer | 57_centred_title_page_left_body_pages, legal-indian-court-03 |
| 2 | 18_displacement, 45_char_accuracy | bank-statement-horizontal-rules-only, boq-horizontal-rules-only |
| 2 | 18_displacement, 46_text_crossing_rule | 22_invoice_four_columns_txtpos, marksheet-subject-left-marks-right |
| 2 | 18_displacement, 53_embedded_faces | price-list-right-aligned-amounts, salary-slip-corporate |
| 2 | 26_text_overlap | invoice-line-items-qty-rate-amount, purchase-order |
| 2 | 45_char_accuracy, 61_blank_not_filled | hand-note-mixed-03, hand-note-stamp-04 |
| 2 | 47_margins | 380_runbook_terminal_output, 392_statistical_console_output |
| 1 | 04_chars_missing, 05_chars_extra, 10_font_sizes, 17_matched_runs, 18_displacement, 26_text_overlap, 34c_span_weight_match, 37_super_subscript, 43_within_10pt_x, 45_char_accuracy, 47_margins, 60_text_column_right_edge | eq-integral-04 |
| 1 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 18_displacement, 23_line_pitch, 26_text_overlap, 34c_span_weight_match, 38_list_markers, 43_within_10pt_x, 45_char_accuracy, 47_margins, 60_text_column_right_edge | eq-matrix-05 |
| 1 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 18_displacement, 26_text_overlap, 34c_span_weight_match, 37_super_subscript, 43_within_10pt_x, 45_char_accuracy, 46_text_crossing_rule, 47_margins, 60_text_column_right_edge | eq-mixed-06 |
| 1 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 18_displacement, 26_text_overlap, 34c_span_weight_match, 37_super_subscript, 43_within_10pt_x, 46_text_crossing_rule, 47_margins, 60_text_column_right_edge | eq-inline-01 |
| 1 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 18_displacement, 26_text_overlap, 38_list_markers, 43_within_10pt_x, 47_margins, 53_embedded_faces, 59_shape_anchor, 60_text_column_right_edge | script-tamil-01 |
| 1 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 18_displacement, 44_header_footer | script-mixed-indian-07 |
| 1 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 18_displacement, 45_char_accuracy, 47_margins, 59_shape_anchor | script-kannada-05 |
| 1 | 04_chars_missing, 05_chars_extra, 17_matched_runs, 26_text_overlap, 34a_span_size_match, 43_within_10pt_x, 47_margins | script-telugu-03 |
| 1 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 31_pages_lost_their_text, 35_rotation, 44_header_footer, 45_char_accuracy, 59_shape_anchor | 15_stamp_on_scanned_page |
| 1 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 32_stroke_lines, 44_header_footer, 45_char_accuracy, 47_margins, 59_shape_anchor | 331_pid_diagram |
| 1 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 32_stroke_lines, 45_char_accuracy, 59_shape_anchor | 400_comic_page_speech_bubbles |
| 1 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 38_list_markers, 44_header_footer, 45_char_accuracy, 60_text_column_right_edge | 69_two_col_legal_numbered_clauses |
| 1 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 43_within_10pt_x, 44_header_footer, 45_char_accuracy, 47_margins, 60_text_column_right_edge | magazine-2col-pullquote-spanning |
| 1 | 04_chars_missing, 10_font_sizes, 13_text_colours, 17_matched_runs, 44_header_footer, 45_char_accuracy, 59_shape_anchor, 60_text_column_right_edge | policy-2col-spanning-section-heading |
| 1 | 04_chars_missing, 10_font_sizes, 17_matched_runs, 45_char_accuracy, 47_margins, 59_shape_anchor | script-devanagari-heavy-08 |
| 1 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 26_text_overlap, 44_header_footer, 45_char_accuracy, 60_text_column_right_edge | 322_mutual_fund_factsheet |
| 1 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 35_rotation, 45_char_accuracy, 59_shape_anchor | 13_stamp_non_english |
| 1 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 43_within_10pt_x, 45_char_accuracy, 47_margins, 60_text_column_right_edge | 318_court_summons_form |
| 1 | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 45_char_accuracy, 60_text_column_right_edge, 66_table_cell_width | 323_credit_card_statement |
| 1 | 04_chars_missing, 13_text_colours, 17_matched_runs, 35_rotation | 43_red_stamp_over_black_text |
| 1 | 04_chars_missing, 13_text_colours, 17_matched_runs, 35_rotation, 45_char_accuracy | 11_stamp_with_signature_image |
| 1 | 04_chars_missing, 13_text_colours, 17_matched_runs, 35_rotation, 45_char_accuracy, 46_text_crossing_rule | 08_two_overlapping_stamps |
| 1 | 04_chars_missing, 13_text_colours, 17_matched_runs, 43_within_10pt_x, 45_char_accuracy | 305_vaccination_certificate |
| 1 | 04_chars_missing, 13_text_colours, 17_matched_runs, 44_header_footer, 45_char_accuracy | 66_two_col_footnotes_bottom |
| 1 | 04_chars_missing, 13_text_colours, 17_matched_runs, 44_header_footer, 45_char_accuracy, 59_shape_anchor, 60_text_column_right_edge | 65_two_col_full_width_figure_caption |
| 1 | 04_chars_missing, 13_text_colours, 17_matched_runs, 45_char_accuracy, 59_shape_anchor, 60_text_column_right_edge | 371_experience_certificate |
| 1 | 04_chars_missing, 13_text_colours, 17_matched_runs, 45_char_accuracy, 60_text_column_right_edge | 352_certificate_ornate_border |
| 1 | 04_chars_missing, 13_text_colours, 17_matched_runs, 60_text_column_right_edge | 312_affidavit_stamp_paper |
| 1 | 04_chars_missing, 13_text_colours, 18_displacement | property-tax-receipt |
| 1 | 04_chars_missing, 13_text_colours, 18_displacement, 26_text_overlap | delivery-challan |
| 1 | 04_chars_missing, 13_text_colours, 18_displacement, 26_text_overlap, 35_rotation, 43_within_10pt_x, 47_margins | 07_stamp_over_table |
| 1 | 04_chars_missing, 13_text_colours, 18_displacement, 35_rotation, 59_shape_anchor | 01_stamp_rotated_15deg_upright |
| 1 | 04_chars_missing, 13_text_colours, 18_displacement, 35_rotation, 59_shape_anchor, 60_text_column_right_edge | 04_stamp_180deg_upside_down |
| 1 | 04_chars_missing, 13_text_colours, 18_displacement, 35_rotation, 59_shape_anchor, 62_table_columns, 63_table_rows | 03_stamp_vertical_90deg |
| 1 | 04_chars_missing, 13_text_colours, 18_displacement, 45_char_accuracy | admit-card |
| 1 | 04_chars_missing, 13_text_colours, 18_displacement, 60_text_column_right_edge | 344_customs_declaration |
| 1 | 04_chars_missing, 13_text_colours, 35_rotation, 59_shape_anchor | 09_stamp_font_not_embedded |
| 1 | 04_chars_missing, 13_text_colours, 45_char_accuracy, 46_text_crossing_rule, 60_text_column_right_edge | 14_stamp_chars_positioned_td |
| 1 | 04_chars_missing, 17_matched_runs | 411_nested_xobject_transforms |
| 1 | 04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 44_header_footer, 45_char_accuracy, 59_shape_anchor | 80_gstin_pan_cin_ifsc_table |
| 1 | 04_chars_missing, 17_matched_runs, 18_displacement, 26_text_overlap, 34c_span_weight_match, 37_super_subscript, 43_within_10pt_x, 45_char_accuracy, 47_margins, 60_text_column_right_edge | eq-display-02 |
| 1 | 04_chars_missing, 17_matched_runs, 18_displacement, 27_text_off_page | 417_rotate180_and_mirrored |
| 1 | 04_chars_missing, 17_matched_runs, 18_displacement, 27_text_off_page, 44_header_footer, 45_char_accuracy, 47_margins, 60_text_column_right_edge | academic-paper-ieee-2col-abstract |
| 1 | 04_chars_missing, 17_matched_runs, 43_within_10pt_x, 44_header_footer, 47_margins, 60_text_column_right_edge | script-gujarati-04 |
| 1 | 04_chars_missing, 17_matched_runs, 44_header_footer, 45_char_accuracy | 20_numbered_list_separate_column_txtpos |
| 1 | 04_chars_missing, 17_matched_runs, 45_char_accuracy, 47_margins, 60_text_column_right_edge | legal-lineno-table-04 |
| 1 | 04_chars_missing, 18_displacement, 26_text_overlap, 44_header_footer, 45_char_accuracy, 60_text_column_right_edge | gst-invoice-horizontal-rules-only |
| 1 | 04_chars_missing, 18_displacement, 26_text_overlap, 44_header_footer, 59_shape_anchor | 353_admit_card |
| 1 | 04_chars_missing, 18_displacement, 26_text_overlap, 45_char_accuracy | newspaper-2col-fullwidth-headline |
| 1 | 04_chars_missing, 18_displacement, 27_text_off_page | form16-part-b |
| 1 | 04_chars_missing, 18_displacement, 27_text_off_page, 43_within_10pt_x, 60_text_column_right_edge, 62_table_columns, 63_table_rows | one-page-rotated-180-degrees |
| 1 | 04_chars_missing, 18_displacement, 27_text_off_page, 44_header_footer, 60_text_column_right_edge | table-across-page-break-repeated-header |
| 1 | 04_chars_missing, 18_displacement, 27_text_off_page, 45_char_accuracy | legal-pleading-us-02 |
| 1 | 04_chars_missing, 18_displacement, 27_text_off_page, 52_outline | 602_bookmarked_annual_report |
| 1 | 04_chars_missing, 18_displacement, 45_char_accuracy | 364_event_ticket |
| 1 | 04_chars_missing, 18_displacement, 45_char_accuracy, 47_margins | 330_cad_drawing_sheet |
| 1 | 04_chars_missing, 18_displacement, 47_margins, 59_shape_anchor, 60_text_column_right_edge, 66_table_cell_width | 383_api_docs_page |
| 1 | 04_chars_missing, 18_displacement, 51_field_values, 53_embedded_faces, 59_shape_anchor | 601_fillable_admission_form |
| 1 | 04_chars_missing, 18_displacement, 59_shape_anchor, 60_text_column_right_edge | 381_incident_report_timeline |
| 1 | 04_chars_missing, 45_char_accuracy, 47_margins, 59_shape_anchor | table-with-rotated-header |
| 1 | 04_chars_missing, 46_text_crossing_rule, 60_text_column_right_edge | 38_faux_bold_italic_synthesised |
| 1 | 05_chars_extra, 17_matched_runs, 18_displacement, 26_text_overlap, 43_within_10pt_x, 47_margins, 60_text_column_right_edge | 78_mixed_english_devanagari_line |
| 1 | 05_chars_extra, 17_matched_runs, 18_displacement, 43_within_10pt_x, 47_margins | script-bengali-02 |
| 1 | 05_chars_extra, 17_matched_runs, 47_margins, 60_text_column_right_edge | script-malayalam-06 |
| 1 | 05_chars_extra, 18_displacement, 32_stroke_lines, 50_annotation_text, 59_shape_anchor, 62_table_columns | 600_reviewed_invoice_with_annotations |
| 1 | 05_chars_extra, 27_text_off_page | 12_stamp_across_page_break |
| 1 | 13_text_colours, 25_invisible_text, 60_text_column_right_edge | text-held-twice-shadow-text |
| 1 | 17_matched_runs, 18_displacement, 23_line_pitch, 26_text_overlap, 34c_span_weight_match, 37_super_subscript, 43_within_10pt_x, 47_margins, 60_text_column_right_edge | eq-fraction-03 |
| 1 | 17_matched_runs, 18_displacement, 26_text_overlap, 43_within_10pt_x, 47_margins, 59_shape_anchor, 60_text_column_right_edge | 77_arabic_rtl_document |
| 1 | 18_displacement, 23_line_pitch, 26_text_overlap | 64_newspaper_uneven_columns_ad_boxes |
| 1 | 18_displacement, 23_line_pitch, 47_margins, 59_shape_anchor | 404_sudoku_grid |
| 1 | 18_displacement, 23_line_pitch, 59_shape_anchor, 60_text_column_right_edge | 373_leave_application_form |
| 1 | 18_displacement, 25_invisible_text, 26_text_overlap, 27_text_off_page, 44_header_footer | gst-invoice-multipage-item-table |
| 1 | 18_displacement, 25_invisible_text, 27_text_off_page, 44_header_footer, 59_shape_anchor | bank-statement-5-pages |
| 1 | 18_displacement, 25_invisible_text, 27_text_off_page, 59_shape_anchor, 66_table_cell_width | mutual-fund-statement |
| 1 | 18_displacement, 26_text_overlap, 37_super_subscript | journal-2col-with-footnotes |
| 1 | 18_displacement, 26_text_overlap, 47_margins, 59_shape_anchor, 60_text_column_right_edge | 332_bom_on_drawing |
| 1 | 18_displacement, 26_text_overlap, 59_shape_anchor, 60_text_column_right_edge | 406_passport_mrz_page |
| 1 | 18_displacement, 27_text_off_page, 59_shape_anchor | 324_loan_amortisation_schedule |
| 1 | 18_displacement, 34a_span_size_match, 38_list_markers, 47_margins | 40_devanagari_shaping_font |
| 1 | 18_displacement, 34a_span_size_match, 47_margins | 76_devanagari_table |
| 1 | 18_displacement, 42_justification_edges, 59_shape_anchor, 60_text_column_right_edge, 63_table_rows | 314_tender_rfp_boq |
| 1 | 18_displacement, 43_within_10pt_x, 47_margins | 360_restaurant_menu |
| 1 | 18_displacement, 43_within_10pt_x, 47_margins, 59_shape_anchor | 375_attendance_register |
| 1 | 18_displacement, 45_char_accuracy, 46_text_crossing_rule, 60_text_column_right_edge | 405_sheet_music_lyrics |
| 1 | 18_displacement, 46_text_crossing_rule, 53_embedded_faces | payslip-label-left-amount-right |
| 1 | 18_displacement, 47_margins, 51_field_values, 59_shape_anchor | checkbox-acroform-08 |
| 1 | 18_displacement, 59_shape_anchor, 60_text_column_right_edge, 63_table_rows | 326_itr_computation |
| 1 | 18_displacement, 59_shape_anchor, 64_table_span_across, 65_table_span_down | 75_merged_header_cell_three_columns |
| 1 | 18_displacement, 59_shape_anchor, 66_table_cell_width | 333_datasheet_spec_tables |
| 1 | 26_text_overlap, 43_within_10pt_x, 47_margins | 39_small_caps_letter_spacing |
| 1 | 26_text_overlap, 66_table_cell_width | gst-invoice-with-qr-code |
| 1 | 32_stroke_lines | 407_id_card_front_back |
| 1 | 40_link_targets, 46_text_crossing_rule | 44_coloured_underlined_hyperlinks |
| 1 | 43_within_10pt_x, 47_margins | 21_form_labels_x60_values_x300_txtpos |
| 1 | 43_within_10pt_x, 47_margins, 59_shape_anchor | 28_value_overflows_cell_txtpos |
| 1 | 43_within_10pt_x, 47_margins, 60_text_column_right_edge | 310_court_judgment |
| 1 | 46_text_crossing_rule | 33_sans_nondefault_body |
| 1 | 47_margins, 59_shape_anchor, 66_table_cell_width | 390_wide_data_appendix |
| 1 | 59_shape_anchor | 79_inr_indian_digit_grouping_table |

**117 distinct signatures over 176 open documents; 100 are singletons.**

## 3. The shortlist — signatures that are exactly ONE check

| check | cleans alone | construct it measures | the comparison and the threshold | also fails on (open) |
|:--|--:|:--|:--|--:|
| `18_displacement` | 21 | Baseline y (`roy`) of every matched upright run, per page | `_tol(size) = min(max(0.35*size, 1.5), 4.5)` pt; page fails if `n_out > max(2, ceil(0.05*n))` or `n_out == len(ds)` or `worst_here > TAIL_FACTOR` (2.0) — `verify_google.py:6098, 6104, 6139-6140` | 122 |
| `60_text_column_right_edge` | 5 | Right edge of every body column, per page | `if rg > rs + RIGHT_OVERRUN + slack` (6.0 pt) / `if rg < rs - RIGHT_UNDERRUN - slack` (8.0 pt) — `verify_google.py:2713-2714, 2960, 2963` | 58 |
| `47_margins` | 2 | Body left-edge anchor per page, plus every matched run's left-edge registration | `abs(s_ml - g_ml) > LM_TOL` (3.0 pt); runs out beyond `DX_MED_TOL` 2.0 pt with tail budget `max(2, 5%)` and `DX_WORST_TOL` 24.0 pt — `verify_google.py:4395-4399, 4455, 4535` | 41 |
| `26_text_overlap` | 2 | Render runs whose boxes overlap other render runs | `on_text <= max(s_on_text, 2, len(g_runs)//50)` — `verify_google.py:6473-6474` | 27 |
| `46_text_crossing_rule` | 1 | A render rule crossing a line of text where the source had none | `g_c == 0`, with `XRULE_DY` 4.0 pt, `XTEXT_DY` 1.5 pt, `XRULE_OV` 0.80 — `verify_google.py:4249-4251, 4330` | 13 |
| `32_stroke_lines` | 1 | Isolated source rules that did not survive to the render | `not s_lost` — a count of lost rules, no ratio — `verify_google.py:3183` | 4 |
| `59_shape_anchor` | 1 | Text still inside the SAME enclosing box at the same offset | `n_out > max(2, ceil(0.05*n_judged))` or all out; `ANCHOR_TOL_PT` 3.0 pt, `ANCHOR_WIDTH_TOL` 1.5 pt — `verify_google.py:2374-2377, 2635-2644` | 54 |

### Collateral for each one-check fix

* **18** — the measured blast radius is not the upside: the scoped table-cell construct rewrites **66 of 214** documents for **8** reachable wins, and 23 of that accept set already pass 18 (`FINDINGS/18-CELLBOX-…-03DEC-fixer.md:60-80, 114`). 16 documents that pass 18 today have `worst_dy >= 3.0` pt, i.e. within one small step of the band, so a blanket baseline shift of ~3 pt would charge them too.
* **60** — the only measured construct (right tab stop) also costs `17_matched_runs` on the document it fixes (41/42 → 40/42, `FINDINGS/60-RIGHT-TAB-…-27NOV-fixer.md:11-16, 72-78`), and the check has a two-sided verdict, so a fix that over-tightens is charged as an underrun by the same clause (`RIGHT_UNDERRUN` 8.0 pt, `verify_google.py:2714`).
* **47** — `LM_TOL` is 3.0 pt on the page anchor; the tail clause already forgives one stray run, so a fix aimed at the two console-output documents moves every page's anchor at once.
* **26 / 46 / 32 / 59** — one or two documents each; the code names each class's cause directly (`verify_google.py:6412-6436` for 26's wrap-vs-line-on-line split, `:4249` for 46, `:3157-3160` for 32, `:2596-2614` for 59).

## 4. Judgement on the top two signatures

### `18_displacement` (21 documents) — a real construct, but not one construct, and a scoring margin underneath it

**What it measures.** The baseline y of every matched upright run (`roy`, not the bbox top), per page: `_tol(size) = min(max(0.35*size, 1.5), 4.5)` pt, and a page fails when `n_out > max(2, ceil(0.05*n))`, or when every run on the page is out, or when `worst_here > TAIL_FACTOR` (2.0) — `tools/p2w-bench/verify_google.py:6098-6140`.

**Engine side (real OOXML).** The engine writes a table cell's leading space into `w:before`, which Google floors at 0.069 em; the measured rewrite moves it into `w:line` and shifts baselines −4.4 to −6.7 pt in LibreOffice on all 66 documents it touches, and takes `74_balance_sheet_indented_subitems` 41/42 → 42/42 in Google — `FINDINGS/18-CELLBOX-BASELINE-SHIFT-IS-STRUCTURAL-AND-CELLPLACED-REFUTED-03DEC-fixer.md:60-80`. That is a real construct, in the engine's own output.

**Instrument side.** The same finding measures that 12 of the 20 then-solo-18 documents are not table-cell documents at all and are untouched by that construct (`:100-112`), that the accept set is 23 documents that already pass 18 against 8 that could become clean (`:114`), and that `70_magazine_drop_cap_photo_caption` has `docx_table_rows = 0`. Separately, the marginal singletons fail at `worst_dy` 2.6–3.5 pt (`303_discharge_summary` 3.1, `342_packing_list` 3.0, `gst-invoice-3line-items` 2.9, `two-tables-stacked-with-no-gap` 2.9) — inside the check's own 4.5 pt cap, and out only by a count of runs against a 0.35 em band at small type. That part is a margin, not a defect a reader sees.

**Verdict.** Mixed, and the majority is engine: 21 documents is at least two defects, one table-baseline construct plus a paragraph/flow family. It is not a scoring artefact that would vanish by loosening a number — but neither is it one fix.

### `60_text_column_right_edge` (5 documents) — real engine gap, with an instrument defect on the reader path

**What it measures.** The right edge of every body column, per page, against the source's own: `rg > rs + RIGHT_OVERRUN + slack` (6.0 pt) or `rg < rs - RIGHT_UNDERRUN - slack` (8.0 pt) — `verify_google.py:2713-2714, 2960-2963`, verdict at `:2976`.

**Engine side.** The engine writes no right constraint at all: `w:pgMar w:right="0"` (`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:2454`) and no `w:jc`/`rightTw` for a left-aligned body line, so the column ends wherever the renderer's substitute face advances to.

**Instrument side.** Google *does* honour a right tab stop to 0.11 pt (`FINDINGS/60-RIGHT-TAB-HONOURED-INSTRUMENT-BLIND-27NOV-fixer.md:36-52`), so this is not a Google-side limit. But the reader splits a tabbed line at the horizontal jump (`page_lines()`, cited there as `verify_google.py:2660`), so the one construct that places the edge is scored as an underrun and also costs `17_matched_runs` (`:63-78`). All five solo-60 documents pass `60` in the LibreOffice twin store (`benchmarks/gverify-lo/*.json`, `60` = `0/0`), which is what a missing right constraint looks like when the renderer's face happens to break in the same place.

**Verdict.** Engine, with a real instrument defect layered on top. The construct is placeable and unimplemented; the reader would mis-score the fix if it were implemented without repairing `page_lines()` first.

