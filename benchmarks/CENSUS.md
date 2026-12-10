# Census - what was lost, and where

Every document the ranking calls defective, with what the SOURCE holds beside
what the OUTPUT holds. The counts are facts. The `signal` is a candidate
mechanism and it is deliberately conservative: it fires only when the evidence
is unambiguous. `none-identified` means the counts do not point at one cause,
and that is a real answer - a wrong mechanism sends the fixer after a patch
that cannot work.

**99 defective documents censused.**

| signal | documents | total share@5 | worst document |
|---|---|---|---|
| images-mostly-missing | 1 | 100.0% | Prakashan_Print_Fidelity_Handbook 100.0%@5 p9 |
| rules-not-tables | 2 | 1.1% | checkbox-ticked-06 1.0%@5 p1 |
| text-missing | 10 | 58.5% | eq-matrix-05 23.7%@5 p1 |
| annotations-present | 1 | 8.2% | 600_reviewed_invoice_with_annotati 8.2%@5 p1 |
| none-identified | 85 | 802.5% | 041122-Account_Opening_Form 98.7%@5 p9 |

## Where the ink went, in points

`dx` positive = the output ink sits right of the source; `dy` positive = below it.
A whole page shifted one way is an offset or margin bug. Signs scattered is a
layout bug. `moved_gt20` is the share of ink that moved more than 20 pt.

| document | share@5 | dx | dy | explains | still >20pt |
|---|---|---|---|---|---|
| Prakashan_Print_Fidelity_Handbook | 100.0 | 45.4 | -14.9 | 0.0 | 26.0% |
| 041122-Account_Opening_Form | 98.65 | 38.6 | -39.4 | 1.0 | 70.0% |
| Account_Opening_Form_Fillable_fill | 97.62 | 38.5 | -39.2 | 1.0 | 70.0% |
| 360_restaurant_menu | 43.78 | 0.0 | 0.0 | 0.0 | 16.0% |
| salary-slip-factory-wages | 35.15 | 0.0 | -2.4 | 7.0 | 0.0% |
| table-inside-two-column-page | 30.72 | 0.0 | -5.3 | 8.0 | 3.0% |
| text-held-twice-shadow-text | 29.15 | 0.0 | -2.4 | 4.0 | 43.0% |
| marksheet-university-consolidated | 27.14 | 0.0 | 0.0 | 0.0 | 0.0% |
| eq-matrix-05 | 23.67 | -1.4 | -0.5 | 2.0 | 2.0% |
| 03_stamp_vertical_90deg | 22.32 | 0.0 | 0.0 | 0.0 | 0.0% |
| mobile-bill | 20.22 | 0.0 | -2.4 | 7.0 | 0.0% |
| one-page-rotated-180-degrees | 20.07 | 0.0 | 0.2 | 2.0 | 23.0% |
| scan-receipt-07 | 20.0 | 0.0 | -0.5 | 47.0 | 0.0% |
| itr-computation-with-slab-table | 17.08 | 0.0 | -23.5 | 10.0 | 1.0% |
| marksheet-subject-left-marks-right | 16.8 | 0.0 | -1.9 | 7.0 | 0.0% |
| 41_coloured_headings_white_bg | 14.14 | 0.0 | -1.9 | 10.0 | 0.0% |
| hand-note-ruled-01 | 13.88 | 0.0 | -0.5 | 43.0 | 0.0% |
| 365_recipe_card | 13.84 | 0.0 | 0.0 | 0.0 | 0.0% |
| 68_journal_wide_table_spanning | 12.09 | 0.0 | 0.0 | 0.0 | 0.0% |
| 77_arabic_rtl_document | 11.57 | 0.5 | 49.0 | 14.0 | 5.0% |
| 363_warranty_card | 10.58 | 0.0 | 0.0 | 0.0 | 0.0% |
| eq-integral-04 | 10.52 | 4.8 | -1.4 | 1.0 | 16.0% |
| 40_devanagari_shaping_font | 10.09 | 0.5 | 11.5 | 12.0 | 2.0% |
| admit-card | 9.31 | 0.0 | -2.9 | 1.0 | 0.0% |
| 370_offer_letter | 8.58 | 0.0 | 0.0 | 0.0 | 0.0% |
| eq-mixed-06 | 8.25 | -1.9 | 9.6 | 4.0 | 15.0% |
| 600_reviewed_invoice_with_annotati | 8.22 | 0.0 | 0.0 | 0.0 | 0.0% |
| 76_devanagari_table | 8.1 | 0.0 | -1.4 | 13.0 | 0.0% |
| 56_table_indented_from_margin | 7.82 | 0.0 | 0.0 | 0.0 | 0.0% |
| 75_merged_header_cell_three_column | 7.74 | 0.5 | 0.0 | 2.0 | 0.0% |


## images-mostly-missing (1 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| Prakashan_Print_Fidelity_Handbook | 100.0 | 9 | 300 | 33 | 23231 | 10999 | 1280 | 316 |

## rules-not-tables (2 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| checkbox-ticked-06 | 1.02 | 1 | 0 | 0 | 632 | 625 | 30 | 0 |
| 391_survey_questionnaire_grid | 0.11 | 1 | 0 | 0 | 556 | 562 | 81 | 0 |

## text-missing (10 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| eq-matrix-05 | 23.67 | 1 | 0 | 0 | 629 | 369 | 1 | 95 |
| 330_cad_drawing_sheet | 7.63 | 1 | 0 | 0 | 497 | 384 | 113 | 40 |
| eq-inline-01 | 6.16 | 1 | 0 | 0 | 1191 | 798 | 5 | 0 |
| academic-paper-ieee-2col-abstract | 5.92 | 2 | 0 | 0 | 6480 | 3410 | 14 | 24 |
| 352_certificate_ornate_border | 3.0 | 1 | 1 | 2 | 484 | 409 | 16 | 0 |
| 66_two_col_footnotes_bottom | 2.92 | 1 | 0 | 0 | 1802 | 1325 | 4 | 0 |
| magazine-2col-pullquote-spanning | 2.58 | 1 | 1 | 1 | 2426 | 205 | 4 | 0 |
| 69_two_col_legal_numbered_clauses | 2.53 | 1 | 0 | 0 | 2068 | 665 | 3 | 0 |
| policy-2col-spanning-section-headi | 2.36 | 1 | 0 | 0 | 3384 | 283 | 3 | 0 |
| 65_two_col_full_width_figure_capti | 1.75 | 1 | 0 | 0 | 1932 | 1260 | 49 | 0 |

## annotations-present (1 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| 600_reviewed_invoice_with_annotati | 8.22 | 1 | 0 | 0 | 776 | 722 | 23 | 50 |

## none-identified (85 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| 041122-Account_Opening_Form | 98.65 | 9 | 1 | 1 | 48837 | 48573 | 2534 | 659 |
| Account_Opening_Form_Fillable_fill | 97.62 | 7 | 1 | 1 | 48936 | 48815 | 2534 | 699 |
| 360_restaurant_menu | 43.78 | 1 | 0 | 0 | 1778 | 2116 | 45 | 82 |
| salary-slip-factory-wages | 35.15 | 1 | 0 | 0 | 1637 | 1541 | 49 | 92 |
| table-inside-two-column-page | 30.72 | 1 | 0 | 0 | 2522 | 2333 | 15 | 2 |
| text-held-twice-shadow-text | 29.15 | 1 | 0 | 0 | 2165 | 2122 | 16 | 28 |
| marksheet-university-consolidated | 27.14 | 1 | 0 | 0 | 1566 | 1404 | 54 | 151 |
| 03_stamp_vertical_90deg | 22.32 | 1 | 0 | 0 | 1611 | 1467 | 23 | 108 |
| mobile-bill | 20.22 | 1 | 0 | 0 | 1659 | 1553 | 221 | 101 |
| one-page-rotated-180-degrees | 20.07 | 2 | 0 | 0 | 1951 | 1923 | 42 | 59 |
| scan-receipt-07 | 20.0 | 1 | 1 | 1 | 0 | 336 | 0 | 0 |
| itr-computation-with-slab-table | 17.08 | 1 | 0 | 0 | 2041 | 1881 | 61 | 130 |
| marksheet-subject-left-marks-right | 16.8 | 1 | 0 | 0 | 1294 | 1221 | 24 | 80 |
| 41_coloured_headings_white_bg | 14.14 | 1 | 0 | 0 | 1031 | 997 | 2 | 24 |
| hand-note-ruled-01 | 13.88 | 1 | 1 | 1 | 0 | 427 | 0 | 0 |
| 365_recipe_card | 13.84 | 1 | 1 | 1 | 891 | 851 | 1 | 24 |
| 68_journal_wide_table_spanning | 12.09 | 1 | 0 | 0 | 1779 | 1723 | 14 | 49 |
| 77_arabic_rtl_document | 11.57 | 1 | 0 | 0 | 681 | 647 | 16 | 25 |
| 363_warranty_card | 10.58 | 1 | 0 | 0 | 1093 | 1067 | 222 | 16 |
| eq-integral-04 | 10.52 | 1 | 0 | 0 | 688 | 667 | 7 | 0 |
| 40_devanagari_shaping_font | 10.09 | 1 | 0 | 0 | 891 | 865 | 12 | 14 |
| admit-card | 9.31 | 1 | 0 | 0 | 1506 | 1390 | 36 | 60 |
| 370_offer_letter | 8.58 | 1 | 0 | 0 | 1052 | 1016 | 13 | 16 |
| eq-mixed-06 | 8.25 | 1 | 0 | 0 | 826 | 829 | 12 | 0 |
| 76_devanagari_table | 8.1 | 1 | 0 | 0 | 919 | 876 | 13 | 30 |
| ... 60 more | | | | | | | | |
