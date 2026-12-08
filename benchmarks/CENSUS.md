# Census - what was lost, and where

Every document the ranking calls defective, with what the SOURCE holds beside
what the OUTPUT holds. The counts are facts. The `signal` is a candidate
mechanism and it is deliberately conservative: it fires only when the evidence
is unambiguous. `none-identified` means the counts do not point at one cause,
and that is a real answer - a wrong mechanism sends the fixer after a patch
that cannot work.

**118 defective documents censused.**

| signal | documents | total share@5 | worst document |
|---|---|---|---|
| images-mostly-missing | 1 | 85.4% | Prakashan_Print_Fidelity_Handbook 85.4%@5 p9 |
| rules-not-tables | 3 | 60.6% | checkbox-acroform-08 59.4%@5 p1 |
| text-missing | 13 | 79.0% | eq-matrix-05 25.8%@5 p1 |
| annotations-present | 1 | 51.2% | 600_reviewed_invoice_with_annotati 51.2%@5 p1 |
| none-identified | 100 | 1088.1% | 041122-Account_Opening_Form 98.7%@5 p9 |

## Where the ink went, in points

`dx` positive = the output ink sits right of the source; `dy` positive = below it.
A whole page shifted one way is an offset or margin bug. Signs scattered is a
layout bug. `moved_gt20` is the share of ink that moved more than 20 pt.

| document | share@5 | dx | dy | explains | still >20pt |
|---|---|---|---|---|---|
| 041122-Account_Opening_Form | 98.65 | 38.6 | -39.4 | 1.0 | 70.0% |
| Account_Opening_Form_Fillable_fill | 98.65 | 10.3 | -23.4 | 2.0 | 69.0% |
| Prakashan_Print_Fidelity_Handbook | 85.4 | -0.1 | -84.8 | 1.0 | 23.0% |
| one-page-rotated-180-degrees | 81.64 | 0.0 | 0.0 | 0.0 | 23.0% |
| checkbox-acroform-08 | 59.42 | 0.0 | 36.0 | 51.0 | 5.0% |
| 601_fillable_admission_form | 52.39 | 0.0 | 26.9 | 15.0 | 8.0% |
| 600_reviewed_invoice_with_annotati | 51.25 | 0.0 | 36.5 | 14.0 | 0.0% |
| 360_restaurant_menu | 50.18 | 0.0 | 0.0 | 0.0 | 16.0% |
| salary-slip-factory-wages | 35.15 | 0.0 | 0.0 | 0.0 | 0.0% |
| eq-fraction-03 | 31.83 | 1.0 | 0.0 | 1.0 | 0.0% |
| table-inside-two-column-page | 30.72 | 0.0 | 0.0 | 0.0 | 0.0% |
| text-held-twice-shadow-text | 29.15 | 0.0 | 0.0 | 0.0 | 28.0% |
| price-list-2col-dense-right-aligne | 27.89 | 0.0 | 9.6 | 7.0 | 0.0% |
| marksheet-university-consolidated | 27.14 | 0.0 | 0.0 | 0.0 | 0.0% |
| 75_merged_header_cell_three_column | 26.77 | 0.0 | 0.0 | 0.0 | 0.0% |
| eq-matrix-05 | 25.8 | -1.4 | -0.5 | 3.0 | 6.0% |
| 03_stamp_vertical_90deg | 23.28 | 0.0 | 0.0 | 0.0 | 0.0% |
| mobile-bill | 20.22 | 0.0 | -2.4 | 8.0 | 0.0% |
| scan-receipt-07 | 20.0 | 0.0 | -0.5 | 47.0 | 0.0% |
| itr-computation-with-slab-table | 17.08 | 0.0 | 0.0 | 0.0 | 0.0% |
| 71_invoice_space_aligned_no_rules | 14.32 | 0.0 | 0.0 | 0.0 | 0.0% |
| hand-note-ruled-01 | 14.23 | 0.0 | -0.5 | 43.0 | 0.0% |
| 41_coloured_headings_white_bg | 14.14 | 0.0 | -1.9 | 17.0 | 0.0% |
| 365_recipe_card | 13.84 | 0.0 | -3.8 | 2.0 | 0.0% |
| 363_warranty_card | 13.29 | 0.0 | 0.0 | 0.0 | 0.0% |
| price-list-right-aligned-amounts | 12.37 | 0.0 | 0.0 | 0.0 | 0.0% |
| 77_arabic_rtl_document | 11.57 | 0.5 | 63.4 | 6.0 | 9.0% |
| bus-timetable-station-left-times-r | 11.4 | 0.0 | 0.0 | 0.0 | 0.0% |
| 33_sans_nondefault_body | 10.73 | 0.0 | 0.0 | 0.0 | 6.0% |
| marksheet-subject-left-marks-right | 10.71 | 0.0 | 0.0 | 0.0 | 0.0% |


## images-mostly-missing (1 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| Prakashan_Print_Fidelity_Handbook | 85.4 | 9 | 300 | 33 | 23231 | 10999 | 1280 | 316 |

## rules-not-tables (3 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| checkbox-acroform-08 | 59.42 | 1 | 0 | 0 | 635 | 631 | 48 | 0 |
| checkbox-ticked-06 | 1.02 | 1 | 0 | 0 | 632 | 625 | 30 | 0 |
| 391_survey_questionnaire_grid | 0.11 | 1 | 0 | 0 | 556 | 562 | 81 | 0 |

## text-missing (13 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| eq-matrix-05 | 25.8 | 1 | 0 | 0 | 629 | 369 | 1 | 95 |
| eq-display-02 | 9.54 | 1 | 0 | 0 | 809 | 680 | 6 | 12 |
| 330_cad_drawing_sheet | 7.63 | 1 | 0 | 0 | 497 | 384 | 113 | 40 |
| eq-inline-01 | 6.16 | 1 | 0 | 0 | 1191 | 798 | 5 | 0 |
| academic-paper-ieee-2col-abstract | 5.92 | 2 | 0 | 0 | 6480 | 3410 | 14 | 24 |
| 311_fir_police_form | 5.59 | 1 | 0 | 0 | 1417 | 1139 | 62 | 60 |
| 390_wide_data_appendix | 3.23 | 1 | 0 | 0 | 2579 | 2176 | 400 | 399 |
| 352_certificate_ornate_border | 3.0 | 1 | 1 | 2 | 484 | 409 | 16 | 0 |
| 66_two_col_footnotes_bottom | 2.92 | 1 | 0 | 0 | 1802 | 1325 | 4 | 0 |
| magazine-2col-pullquote-spanning | 2.58 | 1 | 1 | 1 | 2426 | 205 | 4 | 0 |
| 69_two_col_legal_numbered_clauses | 2.53 | 1 | 0 | 0 | 2068 | 665 | 3 | 0 |
| policy-2col-spanning-section-headi | 2.36 | 1 | 0 | 0 | 3384 | 283 | 3 | 0 |
| 65_two_col_full_width_figure_capti | 1.75 | 1 | 0 | 0 | 1932 | 1260 | 49 | 0 |

## annotations-present (1 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| 600_reviewed_invoice_with_annotati | 51.25 | 1 | 0 | 0 | 776 | 730 | 23 | 50 |

## none-identified (100 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| 041122-Account_Opening_Form | 98.65 | 9 | 1 | 1 | 48837 | 48573 | 2534 | 659 |
| Account_Opening_Form_Fillable_fill | 98.65 | 9 | 1 | 1 | 48936 | 48649 | 2534 | 659 |
| one-page-rotated-180-degrees | 81.64 | 2 | 0 | 0 | 1951 | 1923 | 42 | 59 |
| 601_fillable_admission_form | 52.39 | 1 | 0 | 0 | 562 | 545 | 13 | 0 |
| 360_restaurant_menu | 50.18 | 1 | 0 | 0 | 1778 | 2116 | 45 | 82 |
| salary-slip-factory-wages | 35.15 | 1 | 0 | 0 | 1637 | 1541 | 49 | 92 |
| eq-fraction-03 | 31.83 | 1 | 0 | 0 | 824 | 787 | 25 | 9 |
| table-inside-two-column-page | 30.72 | 1 | 0 | 0 | 2522 | 2333 | 15 | 2 |
| text-held-twice-shadow-text | 29.15 | 1 | 0 | 0 | 2165 | 2122 | 16 | 28 |
| price-list-2col-dense-right-aligne | 27.89 | 1 | 0 | 0 | 4164 | 3972 | 85 | 246 |
| marksheet-university-consolidated | 27.14 | 1 | 0 | 0 | 1566 | 1404 | 54 | 151 |
| 75_merged_header_cell_three_column | 26.77 | 1 | 0 | 0 | 743 | 785 | 21 | 48 |
| 03_stamp_vertical_90deg | 23.28 | 1 | 0 | 0 | 1611 | 1467 | 23 | 108 |
| mobile-bill | 20.22 | 1 | 0 | 0 | 1659 | 1553 | 221 | 101 |
| scan-receipt-07 | 20.0 | 1 | 1 | 1 | 0 | 336 | 0 | 0 |
| itr-computation-with-slab-table | 17.08 | 1 | 0 | 0 | 2041 | 1881 | 61 | 130 |
| 71_invoice_space_aligned_no_rules | 14.32 | 1 | 0 | 0 | 1441 | 1464 | 2 | 58 |
| hand-note-ruled-01 | 14.23 | 1 | 1 | 1 | 0 | 427 | 0 | 0 |
| 41_coloured_headings_white_bg | 14.14 | 1 | 0 | 0 | 1031 | 997 | 2 | 24 |
| 365_recipe_card | 13.84 | 1 | 1 | 1 | 891 | 851 | 1 | 24 |
| 363_warranty_card | 13.29 | 1 | 0 | 0 | 1093 | 1067 | 222 | 16 |
| price-list-right-aligned-amounts | 12.37 | 1 | 0 | 0 | 2473 | 2320 | 42 | 152 |
| 77_arabic_rtl_document | 11.57 | 1 | 0 | 0 | 681 | 647 | 16 | 25 |
| bus-timetable-station-left-times-r | 11.4 | 1 | 0 | 0 | 1893 | 1726 | 36 | 165 |
| 33_sans_nondefault_body | 10.73 | 1 | 0 | 0 | 1469 | 1438 | 11 | 18 |
| ... 75 more | | | | | | | | |
