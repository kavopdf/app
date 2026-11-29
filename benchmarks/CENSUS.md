# Census - what was lost, and where

Every document the ranking calls defective, with what the SOURCE holds beside
what the OUTPUT holds. The counts are facts. The `signal` is a candidate
mechanism and it is deliberately conservative: it fires only when the evidence
is unambiguous. `none-identified` means the counts do not point at one cause,
and that is a real answer - a wrong mechanism sends the fixer after a patch
that cannot work.

**32 defective documents censused.**

| signal | documents | total share@5 | worst document |
|---|---|---|---|
| text-missing | 3 | 13.5% | 311_fir_police_form 5.6%@5 p1 |
| none-identified | 29 | 267.1% | 041122-Account_Opening_Form 98.7%@5 p9 |

## Where the ink went, in points

`dx` positive = the output ink sits right of the source; `dy` positive = below it.
A whole page shifted one way is an offset or margin bug. Signs scattered is a
layout bug. `moved_gt20` is the share of ink that moved more than 20 pt.

| document | share@5 | dx | dy | explains | still >20pt |
|---|---|---|---|---|---|
| 041122-Account_Opening_Form | 98.65 | 38.6 | -39.8 | 1.0 | 70.0% |
| 360_restaurant_menu | 50.18 | 0.0 | 0.0 | 0.0 | 3.0% |
| 03_stamp_vertical_90deg | 34.38 | 0.0 | 0.0 | 0.0 | 0.0% |


## text-missing (3 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| 311_fir_police_form | 5.59 | 1 | 0 | 0 | 1417 | 1139 | 62 | 60 |
| 330_cad_drawing_sheet | 4.91 | 1 | 0 | 0 | 497 | 384 | 113 | 40 |
| 352_certificate_ornate_border | 3.0 | 1 | 1 | 2 | 484 | 409 | 16 | 0 |

## none-identified (29 documents)

| document | share@5 | worst page | src img | docx img | src chars | docx chars | src draws | docx cells |
|---|---|---|---|---|---|---|---|---|
| 041122-Account_Opening_Form | 98.65 | 9 | 1 | 1 | 48837 | 48623 | 2534 | 659 |
| 360_restaurant_menu | 50.18 | 1 | 0 | 0 | 1778 | 2116 | 45 | 82 |
| 03_stamp_vertical_90deg | 34.38 | 1 | 0 | 0 | 1611 | 1467 | 23 | 108 |
| 33_sans_nondefault_body | 10.73 | 1 | 0 | 0 | 1469 | 1438 | 11 | 18 |
| 35_four_typefaces_one_page | 9.1 | 1 | 0 | 0 | 1175 | 1127 | 12 | 35 |
| 06_rect_paid_stamp_red_transparent | 6.9 | 1 | 0 | 0 | 1500 | 1403 | 20 | 84 |
| 23_timetable_grid_txtpos | 5.58 | 1 | 0 | 0 | 909 | 847 | 26 | 56 |
| 14_stamp_chars_positioned_td | 5.45 | 1 | 0 | 0 | 956 | 873 | 14 | 35 |
| 10_stamp_as_image | 4.68 | 1 | 1 | 1 | 1179 | 1133 | 14 | 35 |
| 16_right_aligned_amounts_txtpos | 3.83 | 1 | 0 | 0 | 1292 | 1240 | 17 | 65 |
| 02_stamp_rotated_15deg_upleft | 3.68 | 1 | 0 | 0 | 1430 | 1338 | 23 | 65 |
| 22_invoice_four_columns_txtpos | 3.49 | 1 | 0 | 0 | 1394 | 1331 | 4 | 56 |
| 13_stamp_non_english | 3.0 | 1 | 0 | 0 | 897 | 827 | 13 | 12 |
| 332_bom_on_drawing | 2.83 | 1 | 0 | 0 | 650 | 598 | 58 | 42 |
| 11_stamp_with_signature_image | 2.77 | 1 | 1 | 1 | 1107 | 1043 | 4 | 0 |
| 07_stamp_over_table | 2.75 | 1 | 0 | 0 | 1221 | 1128 | 19 | 63 |
| 304_package_insert_small_print | 2.47 | 1 | 0 | 0 | 2272 | 2238 | 0 | 0 |
| 315_gazette_notification | 1.91 | 1 | 0 | 0 | 1325 | 1319 | 5 | 2 |
| 30_mixed_font_sizes_one_baseline_t | 1.9 | 1 | 0 | 0 | 1170 | 1150 | 12 | 12 |
| 27_two_column_left_short_txtpos | 1.62 | 1 | 0 | 0 | 1946 | 1933 | 3 | 8 |
| 314_tender_rfp_boq | 1.59 | 1 | 0 | 0 | 1808 | 1729 | 79 | 66 |
| 326_itr_computation | 1.36 | 1 | 0 | 0 | 1329 | 1275 | 288 | 55 |
| 302_radiology_report | 1.36 | 1 | 0 | 0 | 1228 | 1195 | 2 | 16 |
| 01_stamp_rotated_15deg_upright | 1.27 | 1 | 0 | 0 | 1471 | 1383 | 19 | 42 |
| 333_datasheet_spec_tables | 1.23 | 1 | 0 | 0 | 1282 | 1160 | 132 | 131 |
| ... 4 more | | | | | | | | |
