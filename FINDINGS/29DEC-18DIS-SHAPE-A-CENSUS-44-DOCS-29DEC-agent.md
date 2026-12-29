# Documents whose first paragraph is a hairline-exact box placed by w:pgMar top

Predicate: first `<w:p>` has `w:before="0"`, `w:lineRule="exact"` with `1 < w:line <= 15` twips, and `w:pgMar/@w:top > 0`. Predicted dy1 = 0.8157*L*size - 0.8*hairline(size), L = Google's line box for the substituted face (Arial 1.1499 em, from Liberation Sans hhea: ascent 1854, descent 434, lineGap 67, upm 2048).

| document | size | face | predicted dy1 pt | tolerance pt | store docxml matches tree | failed checks |
|---|---:|---|---:|---:|---|---|
| 20_numbered_list_separate_column_txtpos | 12.0 | Arial | 10.7 | 4.2 | no | 04_chars_missing,17_matched_runs,18_displacement,23_line_pitch,44_header_footer,45_char_accuracy |
| 304_package_insert_small_print | 10.0 | DejaVuSans | 9.4 | 3.5 | yes | 18_displacement,23_line_pitch |
| 306_clinical_protocol_synopsis | 13.0 | DejaVuSans | 12.4 | 4.5 | yes | 18_displacement,23_line_pitch,25_invisible_text |
| 311_fir_police_form | 12.0 | DejaVuSans | 11.4 | 4.2 | no | 04_chars_missing,18_displacement,23_line_pitch,45_char_accuracy,60_text_column_right_edge |
| 317_rti_response | 11.0 | DejaVuSerif | 10.3 | 3.85 | yes | 18_displacement,23_line_pitch |
| 322_mutual_fund_factsheet | 13.0 | DejaVuSans | 12.4 | 4.5 | no | 04_chars_missing,13_text_colours,17_matched_runs,18_displacement,23_line_pitch,25_invisible_text,44_header_footer,45_char_accuracy,59_shape_anchor,60_text_column_right_edge |
| 323_credit_card_statement | 13.0 | DejaVuSans | 12.4 | 4.5 | no | 04_chars_missing,17_matched_runs,18_displacement,45_char_accuracy,66_table_cell_width |
| 331_pid_diagram | 8.0 | DejaVuSans | 7.5 | 2.8 | no | 04_chars_missing,10_font_sizes,13_text_colours,17_matched_runs,18_displacement,44_header_footer,45_char_accuracy,47_margins,59_shape_anchor |
| 335_msds_safety_data_sheet | 13.0 | DejaVuSans | 12.4 | 4.5 | yes | 18_displacement,23_line_pitch,25_invisible_text,59_shape_anchor |
| 364_event_ticket | 10.0 | DejaVuSans | 9.4 | 3.5 | yes | 04_chars_missing,18_displacement,23_line_pitch,45_char_accuracy,59_shape_anchor |
| 372_timesheet_grid | 13.0 | DejaVuSans | 12.4 | 4.5 | yes | 18_displacement,23_line_pitch,25_invisible_text |
| 380_runbook_terminal_output | 13.0 | DejaVuSans | 12.4 | 4.5 | yes | 18_displacement,23_line_pitch,25_invisible_text,47_margins,59_shape_anchor |
| 383_api_docs_page | 13.0 | DejaVuSans | 12.4 | 4.5 | yes | 18_displacement,23_line_pitch,25_invisible_text,43_within_10pt_x,47_margins,60_text_column_right_edge,66_table_cell_width |
| 392_statistical_console_output | 10.0 | DejaVuSans | 9.4 | 3.5 | yes | 18_displacement,23_line_pitch,47_margins |
| 393_spectrum_peak_table | 10.0 | DejaVuSans | 9.4 | 3.5 | yes | 18_displacement,23_line_pitch |
| 400_comic_page_speech_bubbles | 7.0 | DejaVuSans | 6.6 | 2.45 | no | 04_chars_missing,10_font_sizes,13_text_colours,17_matched_runs,18_displacement,45_char_accuracy,59_shape_anchor |
| 404_sudoku_grid | 14.0 | DejaVuSans | 13.4 | 4.5 | no | 18_displacement,23_line_pitch,43_within_10pt_x,47_margins |
| 407_id_card_front_back | 9.0 | DejaVuSans | 8.4 | 3.15 | yes | 18_displacement,23_line_pitch,59_shape_anchor |
| 410_form_xobject_reused | 12.0 | Arial | 10.7 | 4.2 | yes | 18_displacement,23_line_pitch |
| 411_nested_xobject_transforms | 16.0 | Arial | 14.5 | 4.5 | yes | 04_chars_missing,17_matched_runs,18_displacement |
| 413_tagged_pdf_actualtext | 11.0 | Arial | 9.8 | 3.85 | yes | 18_displacement |
| 414_transparency_softmask | 11.0 | Arial | 9.8 | 3.85 | yes | 18_displacement |
| 415_inline_images | 11.0 | Arial | 9.8 | 3.85 | yes | 18_displacement |
| 600_reviewed_invoice_with_annotations | 16.0 | Arial | 14.5 | 4.5 | no | 18_displacement,23_line_pitch,47_margins,60_text_column_right_edge,62_table_columns |
| 601_fillable_admission_form | 15.0 | Arial | 13.6 | 4.5 | no | - |
| 65_two_col_full_width_figure_caption | 11.0 | Times New Roman | 10.2 | 3.85 | no | 04_chars_missing,13_text_colours,17_matched_runs,18_displacement,44_header_footer,45_char_accuracy,59_shape_anchor,60_text_column_right_edge |
| 66_two_col_footnotes_bottom | 11.0 | Arial | 9.8 | 3.85 | no | 04_chars_missing,13_text_colours,17_matched_runs,18_displacement,44_header_footer,45_char_accuracy,60_text_column_right_edge |
| 69_two_col_legal_numbered_clauses | 12.0 | Times New Roman | 11.2 | 4.2 | no | 04_chars_missing,10_font_sizes,13_text_colours,17_matched_runs,18_displacement,38_list_markers,43_within_10pt_x,44_header_footer,45_char_accuracy,47_margins,60_text_column_right_edge |
| 76_devanagari_table | 11.0 | NotoSansDevanagari | 11.2 | 3.85 | no | 18_displacement,23_line_pitch |
| checkbox-acroform-08 | 15.0 | Arial | 13.6 | 4.5 | no | - |
| checkbox-blank-05 | 15.0 | Arial | 13.6 | 4.5 | yes | 17_matched_runs,18_displacement,23_line_pitch |
| eq-inline-01 | 14.0 | F36 | 13.6 | 4.5 | no | 04_chars_missing,17_matched_runs,18_displacement,36_underline_rules,37_super_subscript,43_within_10pt_x,45_char_accuracy,47_margins |
| eq-matrix-05 | 14.0 | F36 | 13.6 | 4.5 | no | 04_chars_missing,05_chars_extra,17_matched_runs,18_displacement,23_line_pitch,38_list_markers,43_within_10pt_x,45_char_accuracy,47_margins,60_text_column_right_edge |
| gst-invoice-horizontal-rules-only | 12.0 | Arial | 10.7 | 4.2 | no | 04_chars_missing,13_text_colours,17_matched_runs,18_displacement,23_line_pitch,43_within_10pt_x,44_header_footer,45_char_accuracy,47_margins,60_text_column_right_edge |
| legal-lineno-table-04 | 12.0 | Courier New | 10.6 | 4.2 | no | 04_chars_missing,17_matched_runs,18_displacement,23_line_pitch,43_within_10pt_x,45_char_accuracy,47_margins,60_text_column_right_edge |
| magazine-2col-pullquote-spanning | 20.0 | Times New Roman | 19.1 | 4.5 | no | 04_chars_missing,10_font_sizes,13_text_colours,17_matched_runs,18_displacement,43_within_10pt_x,44_header_footer,45_char_accuracy,60_text_column_right_edge |
| policy-2col-spanning-section-heading | 7.5 | Arial | 6.6 | 2.62 | no | 04_chars_missing,10_font_sizes,13_text_colours,17_matched_runs,18_displacement,44_header_footer,45_char_accuracy,59_shape_anchor,60_text_column_right_edge |
| script-bengali-02 | 11.0 | NotoSerifBengali | 11.7 | 3.85 | no | 05_chars_extra,17_matched_runs,18_displacement,23_line_pitch,43_within_10pt_x,47_margins |
| script-devanagari-heavy-08 | 11.0 | NotoSerifDevanagari | 13.4 | 3.85 | no | 04_chars_missing,17_matched_runs,18_displacement,23_line_pitch,47_margins,59_shape_anchor |
| script-gujarati-04 | 11.0 | NotoSansGujarati | 11.7 | 3.85 | no | 04_chars_missing,17_matched_runs,18_displacement,23_line_pitch,25_invisible_text,43_within_10pt_x,44_header_footer,47_margins,59_shape_anchor,60_text_column_right_edge |
| script-kannada-05 | 11.0 | NotoSansKannada | 11.7 | 3.85 | no | 04_chars_missing,05_chars_extra,17_matched_runs,18_displacement,43_within_10pt_x,45_char_accuracy,47_margins,59_shape_anchor |
| script-malayalam-06 | 11.0 | NotoSerifMalayalam | 13.4 | 3.85 | no | 17_matched_runs,18_displacement,43_within_10pt_x,47_margins,60_text_column_right_edge |
| script-mixed-indian-07 | 17.0 | NotoSans | 18.4 | 4.5 | no | 04_chars_missing,05_chars_extra,17_matched_runs,18_displacement,23_line_pitch |
| script-telugu-03 | 11.0 | NotoSansTelugu | 11.6 | 3.85 | no | 04_chars_missing,05_chars_extra,17_matched_runs,18_displacement,43_within_10pt_x,47_margins |

44 documents.
