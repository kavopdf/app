# Census - what was lost, and where

Every document the ranking calls defective, with what the SOURCE holds beside
what the OUTPUT holds. The counts are facts. The `signal` is a candidate
mechanism and it is deliberately conservative: it fires only when the evidence
is unambiguous. `none-identified` means the counts do not point at one cause,
and that is a real answer - a wrong mechanism sends the fixer after a patch
that cannot work.

**162 defective documents censused.**

| signal | documents | total share@5 | worst document |
|---|---|---|---|
| images-mostly-missing | 1 | 68.5% | Prakashan_Print_Fidelity_Handbook 68.5%@5 p9 |
| rules-not-tables | 10 | 216.9% | boq-horizontal-rules-only 49.7%@5 p1 |
| text-missing | 22 | 191.2% | academic-paper-ieee-2col-abstract 45.5%@5 p2 |
| annotations-present | 1 | 7.3% | 600_reviewed_invoice_with_annotati 7.3%@5 p1 |
| none-identified | 128 | 3516.2% | Account_Opening_Form_Fillable_fill 98.7%@5 p9 |

## Where the ink went, in points

`dx` positive = the output ink sits right of the source; `dy` positive = below it.
A whole page shifted one way is an offset or margin bug. Signs scattered is a
layout bug. `moved_gt20` is the share of ink that moved more than 20 pt.

| document | share@5 | dx | dy | explains | still >20pt |
|---|---|---|---|---|---|
| Account_Opening_Form_Fillable_fill | 98.65 | 38.5 | -39.2 | 1.0 | 70.0% |
| 041122-Account_Opening_Form | 98.65 | 38.6 | -39.4 | 1.0 | 70.0% |
| legal-indian-court-03 | 94.04 | 0.1 | -35.0 | 3.0 | 44.0% |
| newsletter-3col-header-footer | 90.37 | 4.8 | 117.1 | 3.0 | 16.0% |
| newspaper-2col-fullwidth-headline | 89.2 | -12.0 | -265.9 | 5.0 | 56.0% |
| itr-computation-with-slab-table | 79.68 | 0.0 | -23.5 | 10.0 | 1.0% |
| script-tamil-01 | 75.64 | 0.0 | 56.2 | 5.0 | 17.0% |
| 77_arabic_rtl_document | 74.88 | 0.5 | 32.2 | 20.0 | 1.0% |
| eq-mixed-06 | 70.67 | -1.9 | 9.6 | 4.0 | 15.0% |
| product-catalogue-code-left-price- | 70.44 | 0.0 | -8.2 | 7.0 | 20.0% |
| Prakashan_Print_Fidelity_Handbook | 68.53 | 51.3 | -58.8 | 0.0 | 19.0% |
| 78_mixed_english_devanagari_line | 68.11 | 0.0 | 89.8 | 6.0 | 20.0% |
| 312_affidavit_stamp_paper | 64.13 | 0.0 | 19.7 | 25.0 | 1.0% |
| legal-pleading-us-02 | 64.03 | 0.0 | 0.0 | 0.0 | 10.0% |
| table-of-contents-dot-leaders | 63.93 | 3.4 | 0.0 | 0.0 | 12.0% |
| 12_stamp_across_page_break | 62.76 | 0.0 | 1.5 | 53.0 | 0.0% |
| eq-display-02 | 59.82 | -0.5 | 1.4 | 1.0 | 15.0% |
| 350_question_paper | 58.96 | 0.0 | -10.6 | 2.0 | 9.0% |
| eq-integral-04 | 58.77 | 4.8 | -1.4 | 1.0 | 16.0% |
| 39_small_caps_letter_spacing | 57.37 | 0.0 | 5.3 | 33.0 | 0.0% |
| eq-fraction-03 | 57.1 | 1.4 | 0.0 | 1.0 | 23.0% |
| text-held-twice-shadow-text | 56.43 | 0.0 | -2.4 | 4.0 | 43.0% |
| 40_devanagari_shaping_font | 55.65 | 0.5 | 11.5 | 12.0 | 2.0% |
| 34_monospace_document | 51.54 | 0.0 | -7.2 | 6.0 | 12.0% |
| checkbox-mixed-07 | 50.91 | 0.0 | 33.6 | 3.0 | 5.0% |
| script-kannada-05 | 50.81 | 0.0 | 0.0 | 0.0 | 3.0% |
| boq-horizontal-rules-only | 49.69 | 0.0 | 0.0 | 0.0 | 6.0% |
| 360_restaurant_menu | 48.54 | 0.0 | -4.8 | 11.0 | 16.0% |
| bank-statement-horizontal-rules-on | 47.74 | 0.0 | 0.0 | 0.0 | 0.0% |
| script-devanagari-heavy-08 | 47.62 | 0.0 | 0.0 | 0.0 | 0.0% |


## images-mostly-missing (1 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| Prakashan_Print_Fidelity_Handbook | 68.53 | 9 | 300 | 33 | 23231 | 10999 | 1280 | 316 |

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
| academic-paper-ieee-2col-abstract | 45.55 | 2 | 0 | 0 | 6480 | 3410 | 14 | 24 |
| eq-matrix-05 | 29.79 | 1 | 0 | 0 | 629 | 369 | 1 | 95 |
| 03_stamp_vertical_90deg | 22.94 | 1 | 0 | 0 | 1611 | 1364 | 23 | 108 |
| 23_timetable_grid_txtpos | 13.47 | 1 | 0 | 0 | 909 | 769 | 26 | 56 |
| 332_bom_on_drawing | 13.18 | 1 | 0 | 0 | 650 | 545 | 58 | 42 |
| eq-inline-01 | 12.12 | 1 | 0 | 0 | 1191 | 798 | 5 | 0 |
| 330_cad_drawing_sheet | 9.5 | 1 | 0 | 0 | 497 | 384 | 113 | 40 |
| 14_stamp_chars_positioned_td | 7.83 | 1 | 0 | 0 | 956 | 797 | 14 | 35 |
| 352_certificate_ornate_border | 6.32 | 1 | 1 | 2 | 484 | 409 | 16 | 0 |
| 402_calendar_month_grid | 3.94 | 1 | 0 | 0 | 288 | 168 | 48 | 42 |
| magazine-2col-pullquote-spanning | 3.31 | 1 | 1 | 1 | 2426 | 205 | 4 | 0 |
| 66_two_col_footnotes_bottom | 3.21 | 1 | 0 | 0 | 1802 | 1325 | 4 | 0 |
| legal-lineno-table-04 | 2.89 | 1 | 0 | 0 | 1105 | 601 | 22 | 18 |
| 60_page_border | 2.87 | 1 | 0 | 0 | 782 | 571 | 15 | 0 |
| 69_two_col_legal_numbered_clauses | 2.53 | 1 | 0 | 0 | 2068 | 665 | 3 | 0 |
| policy-2col-spanning-section-headi | 2.39 | 1 | 0 | 0 | 3384 | 283 | 3 | 0 |
| 325_demat_holdings_statement | 2.1 | 1 | 0 | 0 | 1023 | 813 | 74 | 72 |
| 65_two_col_full_width_figure_capti | 1.88 | 1 | 0 | 0 | 1932 | 1260 | 49 | 0 |
| 390_wide_data_appendix | 1.58 | 1 | 0 | 0 | 2579 | 2176 | 400 | 399 |
| 403_crossword_puzzle | 1.4 | 1 | 0 | 0 | 438 | 337 | 169 | 14 |
| 08_two_overlapping_stamps | 1.21 | 1 | 0 | 0 | 837 | 708 | 16 | 10 |
| 322_mutual_fund_factsheet | 1.16 | 1 | 0 | 0 | 1325 | 890 | 69 | 65 |

## annotations-present (1 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| 600_reviewed_invoice_with_annotati | 7.33 | 1 | 0 | 0 | 776 | 722 | 23 | 50 |

## none-identified (128 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| Account_Opening_Form_Fillable_fill | 98.65 | 9 | 1 | 1 | 48936 | 48815 | 2534 | 699 |
| 041122-Account_Opening_Form | 98.65 | 9 | 1 | 1 | 48837 | 48573 | 2534 | 659 |
| legal-indian-court-03 | 94.04 | 2 | 0 | 0 | 2492 | 2410 | 6 | 0 |
| newsletter-3col-header-footer | 90.37 | 1 | 0 | 0 | 4531 | 4518 | 6 | 14 |
| newspaper-2col-fullwidth-headline | 89.2 | 1 | 1 | 1 | 3590 | 3426 | 4 | 2 |
| itr-computation-with-slab-table | 79.68 | 1 | 0 | 0 | 2041 | 1881 | 61 | 130 |
| script-tamil-01 | 75.64 | 1 | 0 | 0 | 944 | 892 | 21 | 20 |
| 77_arabic_rtl_document | 74.88 | 1 | 0 | 0 | 681 | 647 | 16 | 25 |
| eq-mixed-06 | 70.67 | 1 | 0 | 0 | 826 | 829 | 12 | 0 |
| product-catalogue-code-left-price- | 70.44 | 1 | 0 | 0 | 2238 | 2234 | 21 | 2 |
| 78_mixed_english_devanagari_line | 68.11 | 1 | 0 | 0 | 814 | 755 | 0 | 0 |
| 312_affidavit_stamp_paper | 64.13 | 1 | 0 | 0 | 1387 | 1297 | 4 | 0 |
| legal-pleading-us-02 | 64.03 | 1 | 0 | 0 | 1758 | 1571 | 8 | 0 |
| table-of-contents-dot-leaders | 63.93 | 1 | 0 | 0 | 3358 | 3215 | 2 | 0 |
| 12_stamp_across_page_break | 62.76 | 2 | 0 | 0 | 2861 | 2856 | 10 | 0 |
| eq-display-02 | 59.82 | 1 | 0 | 0 | 809 | 802 | 6 | 12 |
| 350_question_paper | 58.96 | 1 | 0 | 0 | 3090 | 3054 | 1 | 0 |
| eq-integral-04 | 58.77 | 1 | 0 | 0 | 688 | 667 | 7 | 0 |
| 39_small_caps_letter_spacing | 57.37 | 1 | 0 | 0 | 1281 | 1183 | 2 | 2 |
| eq-fraction-03 | 57.1 | 1 | 0 | 0 | 824 | 787 | 25 | 9 |
| text-held-twice-shadow-text | 56.43 | 1 | 0 | 0 | 2165 | 2122 | 16 | 28 |
| 40_devanagari_shaping_font | 55.65 | 1 | 0 | 0 | 891 | 865 | 12 | 14 |
| 34_monospace_document | 51.54 | 1 | 0 | 0 | 1657 | 1555 | 2 | 0 |
| checkbox-mixed-07 | 50.91 | 1 | 0 | 0 | 755 | 742 | 18 | 0 |
| script-kannada-05 | 50.81 | 1 | 0 | 0 | 1185 | 1151 | 4 | 0 |
| ... 103 more | | | | | | | | |
