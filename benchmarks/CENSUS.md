# Census - what was lost, and where

Every document the ranking calls defective, with what the SOURCE holds beside
what the OUTPUT holds. The counts are facts. The `signal` is a candidate
mechanism and it is deliberately conservative: it fires only when the evidence
is unambiguous. `none-identified` means the counts do not point at one cause,
and that is a real answer - a wrong mechanism sends the fixer after a patch
that cannot work.

**160 defective documents censused.**

| signal | documents | total share@5 | worst document |
|---|---|---|---|
| images-mostly-missing | 1 | 68.2% | Prakashan_Print_Fidelity_Handbook 68.2%@5 p9 |
| rules-not-tables | 10 | 216.9% | boq-horizontal-rules-only 49.7%@5 p1 |
| text-missing | 22 | 339.5% | 66_two_col_footnotes_bottom 78.1%@5 p1 |
| annotations-present | 1 | 38.5% | 600_reviewed_invoice_with_annotati 38.5%@5 p1 |
| none-identified | 126 | 2944.3% | Account_Opening_Form_Fillable_fill 99.0%@5 p8 |

## Where the ink went, in points

`dx` positive = the output ink sits right of the source; `dy` positive = below it.
A whole page shifted one way is an offset or margin bug. Signs scattered is a
layout bug. `moved_gt20` is the share of ink that moved more than 20 pt.

| document | share@5 | dx | dy | explains | still >20pt |
|---|---|---|---|---|---|
| Account_Opening_Form_Fillable_fill | 99.02 | 0.0 | -15.0 | 0.0 | 65.0% |
| 041122-Account_Opening_Form | 99.02 | 0.0 | -15.1 | 0.0 | 66.0% |
| 66_two_col_footnotes_bottom | 78.06 | 0.0 | 0.0 | 0.0 | 30.0% |
| itr-computation-with-slab-table | 77.77 | 0.0 | -43.2 | 7.0 | 13.0% |
| 77_arabic_rtl_document | 73.12 | 0.5 | 32.2 | 20.0 | 1.0% |
| legal-indian-court-03 | 71.5 | 0.0 | -29.8 | 13.0 | 3.0% |
| script-tamil-01 | 71.03 | 0.0 | -28.8 | 4.0 | 18.0% |
| eq-mixed-06 | 70.74 | -1.9 | 9.6 | 4.0 | 15.0% |
| product-catalogue-code-left-price- | 70.44 | 0.0 | -8.2 | 7.0 | 20.0% |
| Prakashan_Print_Fidelity_Handbook | 68.16 | 51.3 | -59.7 | 0.0 | 19.0% |
| 78_mixed_english_devanagari_line | 67.32 | 0.0 | 79.2 | 4.0 | 17.0% |
| 312_affidavit_stamp_paper | 64.13 | 0.0 | 19.7 | 25.0 | 1.0% |
| legal-pleading-us-02 | 64.03 | 0.0 | 0.0 | 0.0 | 10.0% |
| table-of-contents-dot-leaders | 63.93 | 3.4 | 0.0 | 0.0 | 12.0% |
| 12_stamp_across_page_break | 62.76 | 0.0 | 1.5 | 53.0 | 0.0% |
| eq-display-02 | 59.97 | -0.5 | 1.4 | 0.0 | 14.0% |
| 350_question_paper | 58.84 | 0.0 | -10.6 | 2.0 | 9.0% |
| eq-integral-04 | 58.73 | 4.3 | -1.9 | 1.0 | 16.0% |
| 39_small_caps_letter_spacing | 57.37 | 0.0 | 5.3 | 33.0 | 0.0% |
| eq-fraction-03 | 57.24 | 1.4 | 0.0 | 1.0 | 23.0% |
| 40_devanagari_shaping_font | 55.69 | 0.5 | 11.5 | 15.0 | 2.0% |
| 360_restaurant_menu | 52.24 | 0.0 | -4.8 | 11.0 | 16.0% |
| 34_monospace_document | 51.54 | 0.0 | -7.2 | 6.0 | 12.0% |
| checkbox-mixed-07 | 50.91 | 0.0 | 33.6 | 3.0 | 5.0% |
| boq-horizontal-rules-only | 49.69 | 0.0 | 0.0 | 0.0 | 6.0% |
| bank-statement-horizontal-rules-on | 47.74 | 0.0 | 0.0 | 0.0 | 0.0% |
| academic-paper-ieee-2col-abstract | 47.58 | -0.7 | 6.2 | 4.0 | 4.0% |
| text-held-twice-shadow-text | 46.33 | 0.0 | -2.4 | 3.0 | 7.0% |
| gst-invoice-horizontal-rules-only | 46.21 | 0.0 | 0.0 | 0.0 | 15.0% |
| journal-2col-with-footnotes | 45.94 | 0.0 | -10.1 | 11.0 | 8.0% |


## images-mostly-missing (1 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| Prakashan_Print_Fidelity_Handbook | 68.16 | 9 | 300 | 33 | 23231 | 11000 | 1280 | 316 |

## rules-not-tables (10 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| boq-horizontal-rules-only | 49.69 | 1 | 0 | 0 | 2289 | 2326 | 33 | 0 |
| bank-statement-horizontal-rules-on | 47.74 | 1 | 0 | 0 | 2903 | 2918 | 39 | 0 |
| checkbox-ticked-06 | 34.88 | 1 | 0 | 0 | 632 | 625 | 30 | 0 |
| 394_map_with_legend | 25.06 | 1 | 0 | 0 | 262 | 247 | 25 | 0 |
| admission-form-labels-left-boxes-r | 20.96 | 1 | 0 | 0 | 1174 | 1146 | 26 | 0 |
| 391_survey_questionnaire_grid | 17.98 | 1 | 0 | 0 | 556 | 562 | 81 | 0 |
| 382_architecture_diagram | 9.88 | 1 | 0 | 0 | 382 | 365 | 34 | 0 |
| 46_chart_coloured_labels_body_text | 7.3 | 1 | 0 | 0 | 895 | 807 | 24 | 0 |
| 405_sheet_music_lyrics | 1.93 | 1 | 0 | 0 | 371 | 382 | 144 | 0 |
| 21_form_labels_x60_values_x300_txt | 1.49 | 1 | 0 | 0 | 1219 | 1117 | 21 | 0 |

## text-missing (22 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| 66_two_col_footnotes_bottom | 78.06 | 1 | 0 | 0 | 1802 | 1325 | 4 | 0 |
| academic-paper-ieee-2col-abstract | 47.58 | 2 | 0 | 0 | 6480 | 3411 | 14 | 24 |
| eq-matrix-05 | 33.4 | 1 | 0 | 0 | 629 | 370 | 1 | 95 |
| eq-inline-01 | 33.09 | 1 | 0 | 0 | 1191 | 801 | 5 | 0 |
| 03_stamp_vertical_90deg | 22.64 | 1 | 0 | 0 | 1611 | 1364 | 23 | 108 |
| 69_two_col_legal_numbered_clauses | 17.71 | 1 | 0 | 0 | 2068 | 665 | 3 | 0 |
| 330_cad_drawing_sheet | 13.18 | 1 | 0 | 0 | 497 | 384 | 113 | 40 |
| magazine-2col-pullquote-spanning | 12.72 | 1 | 1 | 1 | 2426 | 205 | 4 | 0 |
| 65_two_col_full_width_figure_capti | 12.16 | 1 | 0 | 0 | 1932 | 1260 | 49 | 0 |
| 332_bom_on_drawing | 10.67 | 1 | 0 | 0 | 650 | 545 | 58 | 42 |
| 23_timetable_grid_txtpos | 10.51 | 1 | 0 | 0 | 909 | 769 | 26 | 56 |
| 322_mutual_fund_factsheet | 7.04 | 1 | 0 | 0 | 1325 | 890 | 69 | 65 |
| 14_stamp_chars_positioned_td | 6.84 | 1 | 0 | 0 | 956 | 797 | 14 | 35 |
| policy-2col-spanning-section-headi | 6.38 | 1 | 0 | 0 | 3384 | 283 | 3 | 0 |
| 352_certificate_ornate_border | 6.32 | 1 | 1 | 2 | 484 | 409 | 16 | 0 |
| 390_wide_data_appendix | 4.84 | 1 | 0 | 0 | 2579 | 2176 | 400 | 399 |
| 323_credit_card_statement | 4.55 | 1 | 0 | 0 | 1082 | 789 | 98 | 60 |
| 402_calendar_month_grid | 3.94 | 1 | 0 | 0 | 288 | 168 | 48 | 42 |
| 60_page_border | 2.87 | 1 | 0 | 0 | 782 | 571 | 15 | 0 |
| 375_attendance_register | 2.03 | 1 | 0 | 0 | 1258 | 799 | 456 | 455 |
| legal-lineno-table-04 | 1.58 | 1 | 0 | 0 | 1105 | 601 | 22 | 18 |
| 403_crossword_puzzle | 1.4 | 1 | 0 | 0 | 438 | 337 | 169 | 14 |

## annotations-present (1 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| 600_reviewed_invoice_with_annotati | 38.53 | 1 | 0 | 0 | 776 | 722 | 23 | 50 |

## none-identified (126 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| Account_Opening_Form_Fillable_fill | 99.02 | 8 | 1 | 1 | 48936 | 46052 | 2534 | 699 |
| 041122-Account_Opening_Form | 99.02 | 8 | 1 | 1 | 48837 | 45805 | 2534 | 659 |
| itr-computation-with-slab-table | 77.77 | 1 | 0 | 0 | 2041 | 1881 | 61 | 130 |
| 77_arabic_rtl_document | 73.12 | 1 | 0 | 0 | 681 | 647 | 16 | 25 |
| legal-indian-court-03 | 71.5 | 1 | 0 | 0 | 2492 | 2410 | 6 | 0 |
| script-tamil-01 | 71.03 | 1 | 0 | 0 | 944 | 892 | 21 | 20 |
| eq-mixed-06 | 70.74 | 1 | 0 | 0 | 826 | 830 | 12 | 0 |
| product-catalogue-code-left-price- | 70.44 | 1 | 0 | 0 | 2238 | 2234 | 21 | 2 |
| 78_mixed_english_devanagari_line | 67.32 | 1 | 0 | 0 | 814 | 756 | 0 | 0 |
| 312_affidavit_stamp_paper | 64.13 | 1 | 0 | 0 | 1387 | 1297 | 4 | 0 |
| legal-pleading-us-02 | 64.03 | 1 | 0 | 0 | 1758 | 1571 | 8 | 0 |
| table-of-contents-dot-leaders | 63.93 | 1 | 0 | 0 | 3358 | 3215 | 2 | 0 |
| 12_stamp_across_page_break | 62.76 | 2 | 0 | 0 | 2861 | 2856 | 10 | 0 |
| eq-display-02 | 59.97 | 1 | 0 | 0 | 809 | 803 | 6 | 12 |
| 350_question_paper | 58.84 | 1 | 0 | 0 | 3090 | 3054 | 1 | 0 |
| eq-integral-04 | 58.73 | 1 | 0 | 0 | 688 | 670 | 7 | 0 |
| 39_small_caps_letter_spacing | 57.37 | 1 | 0 | 0 | 1281 | 1183 | 2 | 2 |
| eq-fraction-03 | 57.24 | 1 | 0 | 0 | 824 | 788 | 25 | 9 |
| 40_devanagari_shaping_font | 55.69 | 1 | 0 | 0 | 891 | 865 | 12 | 14 |
| 360_restaurant_menu | 52.24 | 1 | 0 | 0 | 1778 | 2116 | 45 | 82 |
| 34_monospace_document | 51.54 | 1 | 0 | 0 | 1657 | 1555 | 2 | 0 |
| checkbox-mixed-07 | 50.91 | 1 | 0 | 0 | 755 | 742 | 18 | 0 |
| text-held-twice-shadow-text | 46.33 | 1 | 0 | 0 | 2165 | 2122 | 16 | 28 |
| gst-invoice-horizontal-rules-only | 46.21 | 1 | 0 | 0 | 1294 | 1162 | 16 | 0 |
| journal-2col-with-footnotes | 45.94 | 1 | 0 | 0 | 4346 | 4311 | 2 | 0 |
| ... 101 more | | | | | | | | |
