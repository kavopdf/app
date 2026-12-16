# Defect classes - round 1

Documents measured: **243 of 244** - 1 exempt (`416_many_tiny_pages`), counted in the total and never scored.

Grouped and ranked from `benchmarks/RANKING.csv` only. `signature` and `problem` are the
instrument's own mechanical names, not a judgement: `signature` reads the shape of the
tolerance sweep, `problem` reads loss against invention against distance. Ranked by damage;
within a class by share@5px descending. `max_pt` is reported and never ranks, because one
outlier pixel dominates it.

## Classes

| signature | problem | open | fixed |
|---|---|---|---|
| content-loss | content-missing-partly-replaced | 20 | 2 |
| content-loss | content-missing-nothing-in-its-place | 5 | 0 |
| mixed | content-partly-lost-and-displaced | 12 | 2 |
| mixed | content-partly-lost | 1 | 0 |
| displacement | content-present-wholly-displaced | 41 | 20 |
| displacement | content-present-partly-displaced | 16 | 16 |
| clean | single-element-far-out | 2 | 0 |
| clean | none | 0 | 106 |

`none` is `FIXED`: the document is below the 1 % bar and there is nothing to do on it.
Every other row is `OPEN` because the instrument still names a defect on it.

`single-element-far-out` holds one document (`370_offer_letter`). That is a document, not a
mechanism: it is listed and OPEN, but it buys no lever, so it is worked only after the
classes that hold a mechanism have been worked.

``391_survey_questionnaire_grid`` sits below the 1 % distance bar and is still OPEN, because its `problem` comes
from LOSS rather than distance - ink absent, nothing moved.

## Documents

| # | document | problem | share5 | max_pt | worst_page | status | note |
|---|---|---|---|---|---|---|---|
| 1 | `Prakashan_Print_Fidelity_Handbook` | content-missing-partly-replaced | 68.53 | 276.48 | 9 | OPEN | - |
| 2 | `69_two_col_legal_numbered_clauses` | content-missing-nothing-in-its-place | 2.53 | 12.48 | 1 | OPEN | - |
| 3 | `392_statistical_console_output` | content-missing-nothing-in-its-place | 1.61 | 4.32 | 1 | OPEN | - |
| 4 | `312_affidavit_stamp_paper` | content-partly-lost-and-displaced | 64.13 | 49.92 | 1 | OPEN | - |
| 5 | `391_survey_questionnaire_grid` | content-missing-partly-replaced | 17.98 | 11.04 | 1 | OPEN | ink absent, position clean |
| 6 | `041122-Account_Opening_Form` | content-missing-nothing-in-its-place | 99.02 | 929.76 | 9 | OPEN | - |
| 7 | `Account_Opening_Form_Fillable_filled` | content-missing-nothing-in-its-place | 99.02 | 929.76 | 7 | OPEN | - |
| 8 | `one-page-rotated-180-degrees` | content-present-partly-displaced | 43.32 | 60.48 | 2 | OPEN | - |
| 9 | `601_fillable_admission_form` | content-missing-partly-replaced | 0.00 | 2.40 | 1 | FIXED | no defect |
| 10 | `360_restaurant_menu` | content-partly-lost-and-displaced | 52.24 | 46.08 | 1 | OPEN | - |
| 11 | `text-held-twice-shadow-text` | content-missing-partly-replaced | 56.12 | 92.64 | 1 | OPEN | - |
| 12 | `77_arabic_rtl_document` | content-missing-partly-replaced | 73.12 | 42.72 | 1 | OPEN | - |
| 13 | `79_inr_indian_digit_grouping_table` | content-missing-nothing-in-its-place | 2.12 | 9.12 | 1 | OPEN | - |
| 14 | `406_passport_mrz_page` | content-missing-partly-replaced | 8.30 | 17.76 | 1 | OPEN | - |
| 15 | `journal-2col-with-footnotes` | content-present-wholly-displaced | 45.94 | 82.08 | 1 | OPEN | - |
| 16 | `23_timetable_grid_txtpos` | content-present-wholly-displaced | 10.51 | 46.56 | 1 | OPEN | - |
| 17 | `352_certificate_ornate_border` | content-present-wholly-displaced | 6.32 | 5.28 | 1 | OPEN | - |
| 18 | `11_stamp_with_signature_image` | content-missing-partly-replaced | 2.81 | 27.36 | 1 | OPEN | - |
| 19 | `38_faux_bold_italic_synthesised` | content-missing-partly-replaced | 25.18 | 9.12 | 1 | OPEN | - |
| 20 | `600_reviewed_invoice_with_annotations` | content-missing-partly-replaced | 8.22 | 6.72 | 1 | OPEN | - |
| 21 | `boq-tender-bill-of-quantities` | content-partly-lost-and-displaced | 2.01 | 12.96 | 1 | FIXED | no defect |
| 22 | `itr-computation-with-slab-table` | content-missing-partly-replaced | 80.12 | 37.92 | 1 | OPEN | - |
| 23 | `balance-sheet-and-profit-loss` | content-partly-lost-and-displaced | 2.79 | 6.24 | 2 | FIXED | no defect |
| 24 | `bank-statement-5-pages` | content-present-wholly-displaced | 0.73 | 10.08 | 2 | FIXED | no defect |
| 25 | `332_bom_on_drawing` | content-present-wholly-displaced | 10.67 | 7.68 | 1 | OPEN | - |
| 26 | `07_stamp_over_table` | content-missing-partly-replaced | 4.05 | 66.24 | 1 | OPEN | - |
| 27 | `31_times_body_arial_headings` | content-present-wholly-displaced | 4.28 | 15.84 | 1 | OPEN | - |
| 28 | `40_devanagari_shaping_font` | content-present-wholly-displaced | 55.64 | 23.04 | 1 | OPEN | - |
| 29 | `76_devanagari_table` | content-missing-partly-replaced | 12.25 | 32.16 | 1 | OPEN | - |
| 30 | `magazine-2col-pullquote-spanning` | content-partly-lost | 2.58 | 17.76 | 1 | OPEN | - |
| 31 | `61_two_col_abstract_spanning` | content-present-wholly-displaced | 22.18 | 15.36 | 1 | OPEN | - |
| 32 | `table-with-no-header-row` | content-present-wholly-displaced | 0.72 | 11.52 | 1 | FIXED | no defect |
| 33 | `very-long-single-column-table` | content-present-partly-displaced | 2.36 | 5.76 | 3 | OPEN | - |
| 34 | `electricity-bill` | content-present-wholly-displaced | 28.83 | 15.36 | 1 | OPEN | - |
| 35 | `salary-slip-factory-wages` | content-present-wholly-displaced | 34.21 | 12.48 | 1 | OPEN | - |
| 36 | `table-across-page-break-repeated-header` | content-present-wholly-displaced | 2.01 | 12.00 | 2 | FIXED | no defect |
| 37 | `table-inside-two-column-page` | content-present-wholly-displaced | 39.80 | 43.20 | 1 | OPEN | - |
| 38 | `mobile-bill` | content-present-wholly-displaced | 29.56 | 17.76 | 1 | OPEN | - |
| 39 | `price-list-2col-dense-right-aligned` | content-present-partly-displaced | 2.66 | 6.72 | 1 | OPEN | - |
| 40 | `mutual-fund-statement` | content-present-wholly-displaced | 19.50 | 5.76 | 1 | OPEN | - |
| 41 | `property-tax-receipt` | content-present-wholly-displaced | 32.49 | 18.24 | 1 | FIXED | no defect |
| 42 | `marksheet-university-consolidated` | content-present-wholly-displaced | 31.26 | 10.56 | 1 | OPEN | - |
| 43 | `71_invoice_space_aligned_no_rules` | content-present-wholly-displaced | 11.19 | 7.68 | 1 | OPEN | - |
| 44 | `75_merged_header_cell_three_columns` | content-present-wholly-displaced | 12.26 | 17.28 | 1 | OPEN | - |
| 45 | `form16-part-b` | content-present-wholly-displaced | 3.74 | 5.28 | 2 | FIXED | no defect |
| 46 | `insurance-policy-schedule` | content-present-partly-displaced | 3.65 | 8.64 | 1 | OPEN | - |
| 47 | `two-tables-stacked-with-no-gap` | content-present-wholly-displaced | 2.80 | 5.76 | 1 | FIXED | no defect |
| 48 | `purchase-order` | content-present-wholly-displaced | 18.44 | 14.88 | 1 | FIXED | no defect |
| 49 | `363_warranty_card` | content-present-wholly-displaced | 7.63 | 3.84 | 1 | OPEN | - |
| 50 | `invoice-line-items-qty-rate-amount` | content-present-wholly-displaced | 11.52 | 13.92 | 1 | FIXED | no defect |
| 51 | `bus-timetable-station-left-times-right` | content-present-wholly-displaced | 9.00 | 12.96 | 1 | FIXED | no defect |
| 52 | `payslip-label-left-amount-right` | content-present-partly-displaced | 9.27 | 4.32 | 1 | OPEN | - |
| 53 | `table-with-rotated-header` | content-present-wholly-displaced | 0.12 | 3.36 | 1 | FIXED | no defect |
| 54 | `35_four_typefaces_one_page` | content-present-wholly-displaced | 9.53 | 36.48 | 1 | OPEN | - |
| 55 | `374_org_chart` | content-present-wholly-displaced | 5.47 | 5.28 | 1 | OPEN | - |
| 56 | `73_marksheet_subject_marks_grade` | content-present-wholly-displaced | 0.42 | 2.88 | 1 | FIXED | no defect |
| 57 | `80_gstin_pan_cin_ifsc_table` | content-present-wholly-displaced | 5.41 | 13.44 | 1 | OPEN | - |
| 58 | `417_rotate180_and_mirrored` | content-present-wholly-displaced | 5.50 | 5.76 | 2 | OPEN | - |
| 59 | `14_stamp_chars_positioned_td` | content-present-wholly-displaced | 6.84 | 25.44 | 1 | OPEN | - |
| 60 | `68_journal_wide_table_spanning` | content-present-wholly-displaced | 16.37 | 11.52 | 1 | OPEN | - |
| 61 | `36_embedded_subset_font` | content-present-wholly-displaced | 0.01 | 2.88 | 1 | FIXED | no defect |
| 62 | `74_balance_sheet_indented_subitems` | content-present-wholly-displaced | 0.23 | 4.80 | 1 | FIXED | no defect |
| 63 | `eway-bill` | content-present-wholly-displaced | 0.19 | 4.80 | 1 | FIXED | no defect |
| 64 | `16_right_aligned_amounts_txtpos` | content-present-wholly-displaced | 0.03 | 2.88 | 1 | FIXED | no defect |
| 65 | `22_invoice_four_columns_txtpos` | content-present-partly-displaced | 0.32 | 3.36 | 1 | FIXED | no defect |
| 66 | `42_table_coloured_header_alternating_rows` | content-present-wholly-displaced | 0.00 | 2.88 | 1 | FIXED | no defect |
| 67 | `policy-2col-spanning-section-heading` | content-present-wholly-displaced | 2.36 | 14.40 | 1 | OPEN | - |
| 68 | `41_coloured_headings_white_bg` | content-present-wholly-displaced | 19.72 | 6.24 | 1 | OPEN | - |
| 69 | `marksheet-subject-left-marks-right` | content-present-wholly-displaced | 24.33 | 8.64 | 1 | OPEN | - |
| 70 | `364_event_ticket` | content-present-wholly-displaced | 0.25 | 2.88 | 1 | FIXED | no defect |
| 71 | `314_tender_rfp_boq` | content-present-wholly-displaced | 2.38 | 4.80 | 1 | OPEN | - |
| 72 | `72_bank_statement_no_rules_right_amounts` | content-present-wholly-displaced | 0.23 | 3.84 | 1 | FIXED | no defect |
| 73 | `302_radiology_report` | content-present-wholly-displaced | 0.00 | 2.40 | 1 | FIXED | no defect |
| 74 | `report-2col-table-spanning-both-columns` | content-present-wholly-displaced | 42.37 | 43.20 | 1 | OPEN | - |
| 75 | `03_stamp_vertical_90deg` | content-present-wholly-displaced | 22.64 | 6.72 | 1 | OPEN | - |
| 76 | `price-list-right-aligned-amounts` | content-present-partly-displaced | 2.08 | 5.76 | 1 | OPEN | - |
| 77 | `gst-invoice-multipage-item-table` | content-present-partly-displaced | 28.55 | 11.52 | 3 | FIXED | no defect |
| 78 | `33_sans_nondefault_body` | content-partly-lost-and-displaced | 41.24 | 36.00 | 1 | OPEN | - |
| 79 | `admit-card` | content-present-wholly-displaced | 31.93 | 19.20 | 1 | OPEN | - |
| 80 | `landscape-page-inside-portrait-document` | content-present-wholly-displaced | 1.25 | 14.88 | 2 | OPEN | - |
| 81 | `06_rect_paid_stamp_red_transparent` | content-present-wholly-displaced | 3.66 | 8.64 | 1 | FIXED | no defect |
| 82 | `academic-paper-ieee-2col-abstract` | content-partly-lost-and-displaced | 47.63 | 71.04 | 2 | OPEN | - |
| 83 | `311_fir_police_form` | content-present-partly-displaced | 0.00 | 2.40 | 1 | FIXED | no defect |
| 84 | `table-of-contents-dot-leaders` | content-partly-lost-and-displaced | 63.93 | 80.64 | 1 | OPEN | - |
| 85 | `330_cad_drawing_sheet` | content-missing-partly-replaced | 10.83 | 13.92 | 1 | OPEN | - |
| 86 | `10_stamp_as_image` | content-present-wholly-displaced | 15.76 | 4.80 | 1 | OPEN | - |
| 87 | `56_table_indented_from_margin` | content-present-wholly-displaced | 12.08 | 6.72 | 1 | OPEN | - |
| 88 | `02_stamp_rotated_15deg_upleft` | content-present-partly-displaced | 0.17 | 2.88 | 1 | FIXED | no defect |
| 89 | `404_sudoku_grid` | content-present-partly-displaced | 0.27 | 3.36 | 1 | FIXED | no defect |
| 90 | `59_landscape_mixed_portrait` | content-present-partly-displaced | 14.67 | 4.80 | 2 | FIXED | no defect |
| 91 | `390_wide_data_appendix` | content-present-partly-displaced | 4.84 | 4.80 | 1 | FIXED | no defect |
| 92 | `delivery-challan` | content-partly-lost-and-displaced | 43.86 | 16.32 | 1 | OPEN | - |
| 93 | `13_stamp_non_english` | content-present-partly-displaced | 0.01 | 3.36 | 1 | FIXED | no defect |
| 94 | `64_newspaper_uneven_columns_ad_boxes` | content-present-partly-displaced | 5.67 | 6.72 | 1 | OPEN | - |
| 95 | `annual-review-2col-uneven-columns` | content-present-wholly-displaced | 38.98 | 13.92 | 1 | OPEN | - |
| 96 | `66_two_col_footnotes_bottom` | content-present-partly-displaced | 2.92 | 8.16 | 1 | OPEN | - |
| 97 | `304_package_insert_small_print` | content-present-partly-displaced | 2.47 | 12.96 | 1 | OPEN | - |
| 98 | `brochure-3col-with-sidebar-box` | content-present-wholly-displaced | 21.73 | 21.12 | 1 | OPEN | - |
| 99 | `salary-slip-corporate` | content-present-wholly-displaced | 8.83 | 8.16 | 1 | OPEN | - |
| 100 | `315_gazette_notification` | content-present-partly-displaced | 4.23 | 8.64 | 1 | OPEN | - |
| 101 | `30_mixed_font_sizes_one_baseline_txtpos` | content-present-partly-displaced | 7.13 | 4.80 | 1 | FIXED | no defect |
| 102 | `65_two_col_full_width_figure_caption` | content-present-partly-displaced | 1.75 | 8.64 | 1 | OPEN | - |
| 103 | `78_mixed_english_devanagari_line` | content-missing-partly-replaced | 67.24 | 78.24 | 1 | OPEN | - |
| 104 | `27_two_column_left_short_txtpos` | content-present-wholly-displaced | 12.55 | 8.64 | 1 | OPEN | - |
| 105 | `balance-sheet-two-columns-of-figures` | content-present-partly-displaced | 2.10 | 6.24 | 1 | OPEN | - |
| 106 | `52_one_cm_margin_wide_body` | content-present-partly-displaced | 0.01 | 2.88 | 1 | FIXED | no defect |
| 107 | `326_itr_computation` | content-present-partly-displaced | 4.37 | 16.80 | 1 | OPEN | - |
| 108 | `table-with-merged-cells` | content-present-partly-displaced | 0.72 | 11.04 | 1 | FIXED | no defect |
| 109 | `365_recipe_card` | content-present-wholly-displaced | 14.75 | 6.24 | 1 | OPEN | - |
| 110 | `01_stamp_rotated_15deg_upright` | content-present-partly-displaced | 4.05 | 10.08 | 1 | FIXED | no defect |
| 111 | `333_datasheet_spec_tables` | content-present-partly-displaced | 0.08 | 6.24 | 1 | FIXED | no defect |
| 112 | `70_magazine_drop_cap_photo_caption` | content-partly-lost-and-displaced | 32.69 | 19.20 | 1 | OPEN | - |
| 113 | `08_two_overlapping_stamps` | content-present-partly-displaced | 0.90 | 11.04 | 1 | FIXED | no defect |
| 114 | `gst-invoice-3line-items` | content-present-wholly-displaced | 13.32 | 11.52 | 1 | OPEN | - |
| 115 | `306_clinical_protocol_synopsis` | content-present-partly-displaced | 0.00 | 2.40 | 1 | FIXED | no defect |
| 116 | `375_attendance_register` | content-present-partly-displaced | 2.03 | 7.20 | 1 | FIXED | no defect |
| 117 | `370_offer_letter` | single-element-far-out | 6.14 | 31.20 | 1 | OPEN | - |
| 118 | `344_customs_declaration` | none | 2.07 | 49.92 | 1 | FIXED | no defect |
| 119 | `04_stamp_180deg_upside_down` | none | 3.28 | 5.28 | 1 | FIXED | no defect |
| 120 | `34_monospace_document` | none | 51.54 | 46.56 | 1 | FIXED | no defect |
| 121 | `29_dot_leaders_txtpos` | none | 0.00 | 2.40 | 1 | FIXED | no defect |
| 122 | `gst-invoice-with-qr-code` | none | 9.99 | 29.76 | 1 | FIXED | no defect |
| 123 | `310_court_judgment` | none | 1.01 | 14.88 | 1 | FIXED | no defect |
| 124 | `362_price_list_dense` | none | 0.07 | 3.84 | 1 | FIXED | no defect |
| 125 | `383_api_docs_page` | none | 0.30 | 19.68 | 1 | FIXED | no defect |
| 126 | `67_two_col_with_sidebar` | none | 24.75 | 24.96 | 1 | FIXED | no defect |
| 127 | `50_invoice_coloured_total_row` | none | 0.10 | 3.36 | 1 | FIXED | no defect |
| 128 | `28_value_overflows_cell_txtpos` | none | 37.57 | 16.80 | 1 | FIXED | no defect |
| 129 | `39_small_caps_letter_spacing` | none | 57.37 | 11.52 | 1 | FIXED | no defect |
| 130 | `317_rti_response` | none | 0.65 | 15.84 | 1 | FIXED | no defect |
| 131 | `question-paper-marks-right-margin` | none | 13.04 | 12.96 | 1 | FIXED | no defect |
| 132 | `37_font_not_embedded_substitution` | none | 0.84 | 14.40 | 1 | FIXED | no defect |
| 133 | `300_prescription_rx` | none | 4.76 | 28.80 | 1 | FIXED | no defect |
| 134 | `product-catalogue-code-left-price-right` | none | 70.44 | 219.36 | 1 | FIXED | no defect |
| 135 | `newspaper-2col-fullwidth-headline` | none | 30.14 | 63.84 | 1 | FIXED | no defect |
| 136 | `403_crossword_puzzle` | none | 1.40 | 6.72 | 1 | FIXED | no defect |
| 137 | `413_tagged_pdf_actualtext` | none | 0.38 | 3.84 | 1 | FIXED | no defect |
| 138 | `gst-invoice-horizontal-rules-only` | none | 0.38 | 9.12 | 1 | FIXED | no defect |
| 139 | `321_auditors_report` | none | 0.41 | 6.72 | 1 | FIXED | no defect |
| 140 | `newsletter-3col-header-footer` | none | 6.31 | 75.36 | 1 | FIXED | no defect |
| 141 | `316_contract_with_schedules` | none | 2.60 | 7.20 | 1 | FIXED | no defect |
| 142 | `343_air_waybill` | none | 5.95 | 14.88 | 1 | FIXED | no defect |
| 143 | `372_timesheet_grid` | none | 0.00 | 0.96 | 1 | FIXED | no defect |
| 144 | `admission-form-labels-left-boxes-right` | none | 20.96 | 65.28 | 1 | FIXED | no defect |
| 145 | `05_round_company_seal_curved_text` | none | 0.78 | 5.28 | 1 | FIXED | no defect |
| 146 | `boq-horizontal-rules-only` | none | 49.69 | 49.44 | 1 | FIXED | no defect |
| 147 | `313_power_of_attorney` | none | 0.37 | 3.84 | 1 | FIXED | no defect |
| 148 | `350_question_paper` | none | 58.96 | 81.12 | 1 | FIXED | no defect |
| 149 | `bank-statement-horizontal-rules-only` | none | 47.74 | 24.96 | 1 | FIXED | no defect |
| 150 | `323_credit_card_statement` | none | 0.00 | 2.88 | 1 | FIXED | no defect |
| 151 | `340_bill_of_lading` | none | 27.66 | 18.72 | 1 | FIXED | no defect |
| 152 | `60_page_border` | none | 2.87 | 8.16 | 1 | FIXED | no defect |
| 153 | `45_coloured_callout_box` | none | 0.05 | 3.36 | 1 | FIXED | no defect |
| 154 | `12_stamp_across_page_break` | none | 62.76 | 7.68 | 2 | FIXED | no defect |
| 155 | `25_signature_block_underscores_txtpos` | none | 2.05 | 10.08 | 1 | FIXED | no defect |
| 156 | `15_stamp_on_scanned_page` | none | 0.03 | 3.36 | 1 | FIXED | no defect |
| 157 | `401_trifold_brochure` | none | 0.03 | 10.56 | 1 | FIXED | no defect |
| 158 | `20_numbered_list_separate_column_txtpos` | none | 0.02 | 2.88 | 1 | FIXED | no defect |
| 159 | `301_lab_report_panel` | none | 1.11 | 11.04 | 1 | FIXED | no defect |
| 160 | `44_coloured_underlined_hyperlinks` | none | 0.03 | 3.36 | 1 | FIXED | no defect |
| 161 | `26_footnote_marker_bottom_note_txtpos` | none | 0.00 | 2.40 | 1 | FIXED | no defect |
| 162 | `351_omr_answer_sheet` | none | 0.98 | 20.64 | 1 | FIXED | no defect |
| 163 | `393_spectrum_peak_table` | none | 0.01 | 3.36 | 1 | FIXED | no defect |
| 164 | `46_chart_coloured_labels_body_text` | none | 7.30 | 4.80 | 1 | FIXED | no defect |
| 165 | `09_stamp_font_not_embedded` | none | 0.00 | 3.36 | 1 | FIXED | no defect |
| 166 | `17_three_column_widths_txtpos` | none | 0.00 | 2.88 | 1 | FIXED | no defect |
| 167 | `18_centred_heading_left_body_txtpos` | none | 0.66 | 3.36 | 1 | FIXED | no defect |
| 168 | `19_hanging_indent_txtpos` | none | 0.00 | 2.40 | 1 | FIXED | no defect |
| 169 | `21_form_labels_x60_values_x300_txtpos` | none | 1.49 | 3.36 | 1 | FIXED | no defect |
| 170 | `24_address_block_indents_txtpos` | none | 0.01 | 2.88 | 1 | FIXED | no defect |
| 171 | `303_discharge_summary` | none | 0.00 | 2.40 | 1 | FIXED | no defect |
| 172 | `305_vaccination_certificate` | none | 0.75 | 2.88 | 1 | FIXED | no defect |
| 173 | `318_court_summons_form` | none | 0.00 | 2.88 | 1 | FIXED | no defect |
| 174 | `320_balance_sheet_statutory` | none | 5.04 | 175.20 | 1 | FIXED | no defect |
| 175 | `322_mutual_fund_factsheet` | none | 0.00 | 1.92 | 1 | FIXED | no defect |
| 176 | `324_loan_amortisation_schedule` | none | 0.00 | 2.40 | 1 | FIXED | no defect |
| 177 | `325_demat_holdings_statement` | none | 0.55 | 4.32 | 1 | FIXED | no defect |
| 178 | `32_serif_nondefault_body` | none | 1.06 | 3.36 | 1 | FIXED | no defect |
| 179 | `331_pid_diagram` | none | 0.00 | 2.40 | 1 | FIXED | no defect |
| 180 | `334_patent_document` | none | 43.13 | 12.00 | 1 | FIXED | no defect |
| 181 | `335_msds_safety_data_sheet` | none | 0.00 | 2.88 | 1 | FIXED | no defect |
| 182 | `341_shipping_manifest` | none | 5.80 | 169.92 | 1 | FIXED | no defect |
| 183 | `342_packing_list` | none | 0.27 | 3.84 | 1 | FIXED | no defect |
| 184 | `353_admit_card` | none | 1.22 | 10.56 | 1 | FIXED | no defect |
| 185 | `361_product_catalogue_grid` | none | 0.00 | 1.92 | 1 | FIXED | no defect |
| 186 | `371_experience_certificate` | none | 0.00 | 2.40 | 1 | FIXED | no defect |
| 187 | `373_leave_application_form` | none | 0.00 | 2.40 | 1 | FIXED | no defect |
| 188 | `380_runbook_terminal_output` | none | 0.00 | 0.96 | 1 | FIXED | no defect |
| 189 | `381_incident_report_timeline` | none | 1.43 | 4.80 | 1 | FIXED | no defect |
| 190 | `382_architecture_diagram` | none | 9.88 | 13.92 | 1 | FIXED | no defect |
| 191 | `394_map_with_legend` | none | 25.06 | 49.44 | 1 | FIXED | no defect |
| 192 | `400_comic_page_speech_bubbles` | none | 0.00 | 1.44 | 1 | FIXED | no defect |
| 193 | `402_calendar_month_grid` | none | 3.94 | 4.32 | 1 | FIXED | no defect |
| 194 | `405_sheet_music_lyrics` | none | 1.93 | 4.80 | 1 | FIXED | no defect |
| 195 | `407_id_card_front_back` | none | 0.00 | 3.36 | 1 | FIXED | no defect |
| 196 | `410_form_xobject_reused` | none | 0.00 | 0.96 | 1 | FIXED | no defect |
| 197 | `411_nested_xobject_transforms` | none | 0.00 | 1.44 | 1 | FIXED | no defect |
| 198 | `412_page_labels_roman` | none | 0.00 | 0.00 | 1 | FIXED | no defect |
| 199 | `414_transparency_softmask` | none | 0.00 | 0.00 | 1 | FIXED | no defect |
| 200 | `415_inline_images` | none | 0.00 | 0.00 | 1 | FIXED | no defect |
| 201 | `43_red_stamp_over_black_text` | none | 0.01 | 3.36 | 1 | FIXED | no defect |
| 202 | `47_grey_body_black_headings` | none | 0.00 | 2.40 | 1 | FIXED | no defect |
| 203 | `48_form_coloured_border_coloured_values` | none | 0.00 | 1.92 | 1 | FIXED | no defect |
| 204 | `49_coloured_background_block_paragraph` | none | 0.00 | 2.88 | 1 | FIXED | no defect |
| 205 | `51_two_cm_margins` | none | 0.01 | 2.88 | 1 | FIXED | no defect |
| 206 | `53_single_space_body_15_headings` | none | 13.10 | 6.24 | 1 | FIXED | no defect |
| 207 | `54_two_column_body_full_width_header_footer` | none | 0.00 | 2.88 | 1 | FIXED | no defect |
| 208 | `55_sidebar_box_beside_body` | none | 27.54 | 6.72 | 1 | FIXED | no defect |
| 209 | `57_centred_title_page_left_body_pages` | none | 8.46 | 4.32 | 1 | FIXED | no defect |
| 210 | `58_header_rule_footer_rule` | none | 0.04 | 2.88 | 1 | FIXED | no defect |
| 211 | `602_bookmarked_annual_report` | none | 0.00 | 0.96 | 1 | FIXED | no defect |
| 212 | `62_two_col_newsletter_pull_quote` | none | 0.14 | 3.36 | 1 | FIXED | no defect |
| 213 | `63_three_column_brochure` | none | 0.00 | 2.40 | 1 | FIXED | no defect |
| 214 | `checkbox-acroform-08` | content-missing-partly-replaced | 0.32 | 3.36 | - | FIXED | no defect |
| 215 | `checkbox-blank-05` | none | 0.00 | 0.96 | - | FIXED | no defect |
| 216 | `checkbox-mixed-07` | none | 50.91 | 34.08 | - | FIXED | no defect |
| 217 | `checkbox-ticked-06` | content-partly-lost-and-displaced | 34.88 | 48.96 | - | OPEN | - |
| 218 | `eq-display-02` | content-missing-partly-replaced | 59.82 | 71.04 | - | OPEN | - |
| 219 | `eq-fraction-03` | content-missing-partly-replaced | 57.10 | 64.80 | - | OPEN | - |
| 220 | `eq-inline-01` | content-missing-partly-replaced | 6.16 | 30.72 | - | OPEN | - |
| 221 | `eq-integral-04` | content-missing-partly-replaced | 58.77 | 65.76 | - | OPEN | - |
| 222 | `eq-matrix-05` | content-missing-partly-replaced | 23.67 | 39.84 | - | OPEN | - |
| 223 | `eq-mixed-06` | content-missing-partly-replaced | 70.67 | 47.04 | - | OPEN | - |
| 224 | `hand-note-mixed-03` | none | 0.60 | 31.68 | - | FIXED | no defect |
| 225 | `hand-note-plain-02` | single-element-far-out | 7.14 | 36.48 | - | OPEN | - |
| 226 | `hand-note-ruled-01` | content-present-partly-displaced | 13.88 | 19.20 | - | OPEN | - |
| 227 | `hand-note-stamp-04` | content-present-partly-displaced | 1.91 | 14.88 | - | OPEN | - |
| 228 | `legal-indian-court-03` | none | 71.50 | 32.64 | - | FIXED | no defect |
| 229 | `legal-lineno-table-04` | none | 0.00 | 2.40 | - | FIXED | no defect |
| 230 | `legal-pleading-us-01` | none | 44.10 | 52.32 | - | FIXED | no defect |
| 231 | `legal-pleading-us-02` | none | 64.03 | 55.20 | - | FIXED | no defect |
| 232 | `scan-form-clean-05` | content-partly-lost-and-displaced | 1.06 | 57.60 | - | OPEN | - |
| 233 | `scan-form-shadow-06` | none | 0.84 | 27.84 | - | FIXED | no defect |
| 234 | `scan-receipt-07` | content-partly-lost-and-displaced | 20.00 | 10.08 | - | OPEN | - |
| 235 | `scan-tilted-08` | none | 0.17 | 28.80 | - | FIXED | no defect |
| 236 | `script-bengali-02` | content-present-wholly-displaced | 2.84 | 24.48 | - | OPEN | - |
| 237 | `script-devanagari-heavy-08` | content-present-partly-displaced | 1.69 | 21.12 | - | OPEN | - |
| 238 | `script-gujarati-04` | none | 0.01 | 2.88 | - | FIXED | no defect |
| 239 | `script-kannada-05` | content-partly-lost-and-displaced | 8.47 | 39.84 | - | OPEN | - |
| 240 | `script-malayalam-06` | content-present-wholly-displaced | 5.29 | 27.36 | - | OPEN | - |
| 241 | `script-mixed-indian-07` | content-partly-lost-and-displaced | 6.39 | 38.40 | - | OPEN | - |
| 242 | `script-tamil-01` | content-missing-partly-replaced | 71.03 | 53.28 | - | OPEN | - |
| 243 | `script-telugu-03` | content-present-wholly-displaced | 3.67 | 27.84 | - | OPEN | - |

