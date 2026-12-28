# arm15 blast radius over the 244-document corpus

Read-only research on `https://github.com/kavopdf/app` (shallow clone, HEAD `d496dd9ea60e`, 28 Dec 2026).
Nothing in the clone was modified, committed or pushed. Every number below was measured this run from the
bytes on disk, not quoted from the repo's prose.

**What arm15 is** (from the repo's own record, `tools/p2w-bench/FINDINGS/28DEC-18_DISPLACEMENT-ATT15-REMESURED-ARM15-ALONE-FAILS-ARM15-PLUS-UNSHED-FOOTER-CLEARS-BOTH-RENDERERS-28DEC-fixer.md`):
replace `w:tblBorders/w:insideH` with a per-cell `w:pBdr/w:bottom` on every cell's last paragraph in
every row but the last (the 22 Dec version also changed the empty spacer above the table `w:before`
172 -> 55). Its measured effect on `table-with-no-header-row`: `18_displacement` out-runs 196 -> 4
(still failing, on the page-footer run). On `402_calendar_month_grid` it **lost** `59_shape_anchor`.

## 0. How the .docx population was obtained and checked

| step | what was done |
|---|---|
| engine | `tools/p2w-bench/build-engine.sh` (fetched a JDK 17, compiled `app/src/main/java/com/kavopdf/app/engine` at HEAD) - built clean |
| corpus | `tools/p2w-bench/corpus-fetch.sh` - 244 PDFs, 244 scored in `benchmarks/RANKING.csv`, 0 missing |
| built .docx | release asset `p2w-restamp7-27dec` (244 `.docx`, one per document), cross-checked against `benchmarks/DOCX-HASHES.json` (refreshed 2026-12-28T07:36:57) |
| cross-check | 228 of 244 `word/document.xml` sha256 match the store exactly; 16 do not (stale release bytes). Those 16 were re-converted with the HEAD engine via `ConvertOne` and re-scanned |
| result of the re-conversion | the drawn-`insideH` classification is **identical** on all 16 (4 drawn, 12 not drawn) - the 82-document set does not depend on the stale bytes |

Caveat: the committed Google store is not one engine - 217 of 244 records carry engine `dc5072e4a11656a6`,
the rest sit on five other engine ids (of the 82: 74 / 6 / 2 across three ids), and 16 records' `docxml`
no longer equals `benchmarks/DOCX-HASHES.json`. That is the store as committed; it does not change the
failure lists used below.

## 1. Documents whose built .docx carries `w:tblBorders/w:insideH` with a drawn value

**82 of 244 documents.** Measured by parsing every `word/document.xml` for
`w:tbl/w:tblPr/w:tblBorders/w:insideH` and taking `@w:val` outside `{nil, none}`.

Across the corpus the 310 `w:tblBorders/w:insideH` elements read: `single` 191, `nil` 95, `none` 24.
The 82 documents hold those 191 drawn elements (1-27 per document, 1-28 tables per document).
No document carries a drawn `insideH` together with a per-cell `w:pBdr` already (`w:pBdr` count is 0 on
all 82), so the arm's edit is always a fresh addition on this corpus.

The prior agent's figure of 82 is confirmed exactly. The companion figure is **55**, not 54: 55 of the 82
have no `word/footer1.xml` part (27 have one). No document has a footer part without a `footerReference`
or a `footerReference` without a part - the split is a clean 27 / 55.

## 2. `18_displacement` in the Google store, on those 82

| quantity | count |
|---|---:|
| drawn-`insideH` documents | 82 |
| ... that fail `18_displacement` (Google store) | **82** (all of them) |
| ... that fail `18_displacement` **ALONE** (would become clean if only 18 cleared) | **26** |
| ... already clean in Google | 0 |
| ... that do NOT fail `18_displacement` | 0 |

So the upside ceiling of a corpus-wide arm15 is **26 documents** (30 clean now -> at most 56), and no
document can be made worse than it already is by losing "clean" status, because none of the 82 is clean.

LibreOffice store, same 82: 59 fail `18_displacement`, 24 of them fail it alone
(`300_prescription_rx`, `301_lab_report_panel`, `316_contract_with_schedules`, `320_balance_sheet_statutory`,
`325_demat_holdings_statement`, `330_cad_drawing_sheet`, `341_shipping_manifest`, `381_incident_report_timeline`,
`64_newspaper_uneven_columns_ad_boxes`, `76_devanagari_table`, `admit-card`, `delivery-challan`, `eway-bill`,
`gst-invoice-3line-items`, `insurance-policy-schedule`, `invoice-line-items-qty-rate-amount`,
`landscape-page-inside-portrait-document`, `marksheet-subject-left-marks-right`, `marksheet-university-consolidated`,
`property-tax-receipt`, `purchase-order`, `report-2col-table-spanning-both-columns`, `salary-slip-factory-wages`,
`table-with-no-header-row`).

### The 26 solo-`18_displacement` documents (the group the arm could plausibly make clean)

| document | tables | drawn insideH | footer1 | n_out | med_dy | anchors | anchors/cell |
|---|---:|---:|:--:|---:|---:|---:|---:|
| `301_lab_report_panel` | 1 | 1 | no | 86 | 17.6 | 108 | 1.54 |
| `303_discharge_summary` | 1 | 1 | no | 37 | 15.0 | 23 | 1.15 |
| `316_contract_with_schedules` | 1 | 1 | no | 30 | 7.6 | 1 | 0.07 |
| `320_balance_sheet_statutory` | 2 | 2 | no | 72 | 18.3 | 80 | 1.01 |
| `325_demat_holdings_statement` | 2 | 2 | yes | 82 | 12.1 | 74 | 1.03 |
| `341_shipping_manifest` | 1 | 1 | no | 274 | 20.8 | 301 | 1.00 |
| `342_packing_list` | 1 | 1 | no | 50 | 17.4 | 37 | 1.06 |
| `370_offer_letter` | 1 | 1 | no | 26 | 12.8 | 1 | 0.06 |
| `381_incident_report_timeline` | 2 | 2 | yes | 60 | 13.5 | 49 | 1.02 |
| `402_calendar_month_grid` | 1 | 1 | yes | 36 | 9.1 | 48 | 1.14 |
| `balance-sheet-and-profit-loss` | 2 | 2 | no | 168 | -11.9 | 4 | 0.02 |
| `electricity-bill` | 3 | 3 | yes | 118 | 11.5 | 15 | 0.13 |
| `eway-bill` | 3 | 2 | no | 124 | 27.1 | 19 | 0.16 |
| `gst-invoice-3line-items` | 2 | 1 | no | 103 | 23.7 | 9 | 0.10 |
| `insurance-policy-schedule` | 3 | 3 | yes | 97 | 19.0 | 16 | 0.16 |
| `invoice-line-items-qty-rate-amount` | 1 | 1 | yes | 82 | 8.0 | 5 | 0.07 |
| `landscape-page-inside-portrait-document` | 1 | 1 | no | 92 | 9.7 | 6 | 0.07 |
| `marksheet-subject-left-marks-right` | 3 | 1 | yes | 85 | 17.0 | 5 | 0.06 |
| `marksheet-university-consolidated` | 3 | 3 | no | 150 | 15.6 | 5 | 0.03 |
| `mobile-bill` | 3 | 3 | no | 107 | 10.4 | 15 | 0.15 |
| `purchase-order` | 1 | 1 | yes | 99 | 9.6 | 5 | 0.05 |
| `report-2col-table-spanning-both-columns` | 1 | 1 | yes | 19 | 1.7 | 2 | 0.04 |
| `salary-slip-corporate` | 3 | 2 | yes | 150 | 10.8 | 13 | 0.11 |
| `table-with-merged-cells` | 1 | 1 | yes | 82 | 15.5 | 3 | 0.03 |
| `table-with-no-header-row` | 1 | 1 | no | 196 | 11.1 | 2 | 0.01 |
| `two-tables-stacked-with-no-gap` | 1 | 1 | yes | 67 | 14.5 | 8 | 0.12 |

(`n_out`, `med_dy` from `benchmarks/gverify/<doc>.json` -> `displacement`; anchors = `wp:anchor` count in
`word/document.xml`; anchors/cell = anchors / `w:tc` count.)

## 3. What OTHER checks those 82 documents fail (top 10 by count)

| rank | check | documents |
|---:|---|---:|
| - | `18_displacement` | 82 |
| 1 | `59_shape_anchor` | 26 |
| 2 | `04_chars_missing` | 20 |
| 3 | `23_line_pitch` | 19 |
| 4 | `60_text_column_right_edge` | 17 |
| 5 | `47_margins` | 16 |
| 6 | `44_header_footer` | 14 |
| 7= | `45_char_accuracy` | 13 |
| 7= | `17_matched_runs` | 13 |
| 9 | `25_invisible_text` | 12 |
| 10 | `43_within_10pt_x` | 11 |

(Next: `66_table_cell_width` 7, `13_text_colours` 7, `26_text_overlap` 6, `63_table_rows` 5,
`62_table_columns` 4, `38_list_markers` 4, `32_stroke_lines` 4.)

`59_shape_anchor` being second is the important one: 26 of the 82 already fail it, and **56 of the 82 pass
it** - that is the population that can lose it, the way `402_calendar_month_grid` did.

## 4. Verdict

**A large-blast-radius arm, not a 1-document arm.**

* The byte edit's precondition is met on **82 of 244 documents (33.6% of the corpus)** - every one a ruled
  table, every one currently failing `18_displacement`. Any corpus-wide landing of arm15 changes the bytes
  of all 82.
* The **measured upside is one document's number and zero documents closed**: on `table-with-no-header-row`
  `n_out` 196 -> 4 and the check still fails (the page-footer run). No document has yet been shown to become
  clean from this arm alone, so the 26 solo documents above are a *ceiling*, not a prediction.
* The **measured downside is one document losing a check**: `402_calendar_month_grid`, 46/47 -> 45/47
  (`59_shape_anchor`), and it is itself one of the 26 solo documents - the arm takes a document that was one
  check from clean and moves it two away. 56 of the 82 pass `59_shape_anchor` and are exposed to the same
  failure mode; only one of them has been measured.
* The repo's own record adds that the same border arm costs `60_text_column_right_edge` on `370_offer_letter`
  (also one of the 26, also one check from clean).

### Is there a construct that separates the helped document from the hurt one?

**No - I found none in the built bytes.** What was tested across the 82 (all computed from
`word/document.xml` and the zip listing):

| construct | `table-with-no-header-row` (helped: n_out 196->4) | `402_calendar_month_grid` (hurt: lost 59) | does it separate? |
|---|---|---|---|
| tables | 1 | 1 | no |
| cells (`w:tc`) | 208 | 42 | no - median 64, 58 of 82 have >= 40 |
| `wp:anchor` drawings | 2 | 48 | no - median 19, 33 of 82 have >= 40, max 2656 |
| anchors per cell | 0.01 | 1.14 | no - 39 of 82 are >= 0.5; 402 ranks 20th of 82 |
| anchored shapes carrying text | 0 | 0 | no - 0 of 82 carry text in an anchor |
| anchored shapes inside a `w:tc` | 0 | 0 | no - 0 of 82 |
| `word/footer1.xml` part | absent | present | no - 27 of 82 have one |
| `w:vAlign` | absent | `top` (5 cells) | no - 12 of 82 have it, 2 of the 26 solo |
| `w:trHeight` | 26 | 6 | no - all 82 have it |
| `w:gridSpan` / `w:vMerge` | 0 / 0 | 0 / 0 | no |
| `w:tblLayout` | present | present | no - all 82 |
| `w:pBdr` already present | 0 | 0 | no - 0 of 82 |

Two things the data *does* say about the asymmetry, and neither is a usable gate:

1. The harm is a check (`59_shape_anchor`) that is **already failing on 26 of the 82 and passing on 56** -
   the risk is spread over the majority of the group, not confined to one construct. 402's only visible
   distinguishing marks (`w:vAlign top`, a footer part, 48 page-anchored rectangles drawn `behindDoc`)
   are each shared by many of the other 81.
2. The five documents the earlier measurement found "unchanged" (`365_recipe_card`, `29_dot_leaders_txtpos`,
   `73_marksheet_subject_marks_grade`, `16_right_aligned_amounts_txtpos`, `22_invoice_four_columns_txtpos`)
   are **not in the 82 at all**: their `insideH` is `val="nil"`. So that five-document null result is not
   evidence that the arm is inert - it is evidence that the arm's `insideH` half has nothing to remove there.
   The only real measurements of the arm's effect are the one document it moved and the one document it broke.

Bottom line: 82 documents are in the arm's blast radius, 26 of them are one check from clean (the only place
a clean can come from), and the one measured harm is inside that same 26. The data separates the two measured
outcomes by nothing measurable in the .docx, so the arm cannot be scoped by construct on this corpus - it
would have to be measured on all 82.

---

## Appendix: all 82 documents with drawn `w:tblBorders/w:insideH`

| document | tables | tables with drawn insideH | word/footer1.xml | failed checks (Google) | 18 alone? |
|---|---:|---:|:--:|---|:--:|
| `041122-Account_Opening_Form` | 26 | 26 | no | 04_chars_missing, 05_chars_extra, 10_font_sizes, 14_filled_shapes, 17_matched_runs, 18_displacement, 23_line_pitch, 32_stroke_lines, 34a_span_size_match, 37_super_subscript, 38_list_markers, 42_justification_edges, 43_within_10pt_x, 44_header_footer, 45_char_accuracy, 47_margins, 59_shape_anchor, 60_text_column_right_edge, 62_table_columns, 65_table_span_down, 66_table_cell_width |  |
| `23_timetable_grid_txtpos` | 1 | 1 | yes | 18_displacement, 59_shape_anchor |  |
| `300_prescription_rx` | 2 | 1 | no | 18_displacement, 59_shape_anchor |  |
| `301_lab_report_panel` | 1 | 1 | no | 18_displacement | YES |
| `303_discharge_summary` | 1 | 1 | no | 18_displacement | YES |
| `305_vaccination_certificate` | 1 | 1 | no | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 34b_span_colour_match, 34c_span_weight_match, 43_within_10pt_x, 45_char_accuracy |  |
| `306_clinical_protocol_synopsis` | 2 | 2 | no | 18_displacement, 23_line_pitch, 25_invisible_text |  |
| `311_fir_police_form` | 3 | 3 | no | 04_chars_missing, 18_displacement, 23_line_pitch, 45_char_accuracy, 60_text_column_right_edge |  |
| `314_tender_rfp_boq` | 3 | 1 | yes | 18_displacement, 42_justification_edges, 63_table_rows |  |
| `316_contract_with_schedules` | 1 | 1 | no | 18_displacement | YES |
| `318_court_summons_form` | 1 | 1 | yes | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 45_char_accuracy, 59_shape_anchor, 60_text_column_right_edge |  |
| `320_balance_sheet_statutory` | 2 | 2 | no | 18_displacement | YES |
| `322_mutual_fund_factsheet` | 3 | 3 | no | 04_chars_missing, 13_text_colours, 17_matched_runs, 18_displacement, 23_line_pitch, 25_invisible_text, 44_header_footer, 45_char_accuracy, 59_shape_anchor, 60_text_column_right_edge |  |
| `323_credit_card_statement` | 2 | 2 | no | 04_chars_missing, 17_matched_runs, 18_displacement, 45_char_accuracy, 66_table_cell_width |  |
| `324_loan_amortisation_schedule` | 6 | 6 | no | 18_displacement, 23_line_pitch, 25_invisible_text, 44_header_footer |  |
| `325_demat_holdings_statement` | 2 | 2 | yes | 18_displacement | YES |
| `326_itr_computation` | 2 | 1 | yes | 18_displacement, 63_table_rows |  |
| `330_cad_drawing_sheet` | 2 | 2 | no | 04_chars_missing, 18_displacement, 45_char_accuracy, 59_shape_anchor |  |
| `332_bom_on_drawing` | 1 | 1 | yes | 18_displacement, 47_margins, 60_text_column_right_edge |  |
| `333_datasheet_spec_tables` | 3 | 2 | yes | 18_displacement, 66_table_cell_width |  |
| `335_msds_safety_data_sheet` | 1 | 1 | no | 18_displacement, 23_line_pitch, 25_invisible_text, 59_shape_anchor |  |
| `340_bill_of_lading` | 1 | 1 | no | 18_displacement, 59_shape_anchor |  |
| `341_shipping_manifest` | 1 | 1 | no | 18_displacement | YES |
| `342_packing_list` | 1 | 1 | no | 18_displacement | YES |
| `343_air_waybill` | 1 | 1 | yes | 18_displacement, 59_shape_anchor |  |
| `344_customs_declaration` | 2 | 2 | no | 04_chars_missing, 13_text_colours, 18_displacement, 60_text_column_right_edge |  |
| `353_admit_card` | 1 | 1 | no | 04_chars_missing, 18_displacement, 26_text_overlap, 44_header_footer, 59_shape_anchor |  |
| `370_offer_letter` | 1 | 1 | no | 18_displacement | YES |
| `372_timesheet_grid` | 1 | 1 | no | 18_displacement, 23_line_pitch, 25_invisible_text |  |
| `373_leave_application_form` | 2 | 2 | yes | 18_displacement, 59_shape_anchor |  |
| `375_attendance_register` | 1 | 1 | no | 18_displacement, 43_within_10pt_x, 47_margins |  |
| `381_incident_report_timeline` | 2 | 2 | yes | 18_displacement | YES |
| `383_api_docs_page` | 3 | 1 | no | 18_displacement, 23_line_pitch, 25_invisible_text, 43_within_10pt_x, 47_margins, 60_text_column_right_edge, 66_table_cell_width |  |
| `393_spectrum_peak_table` | 1 | 1 | no | 18_displacement, 23_line_pitch |  |
| `402_calendar_month_grid` | 1 | 1 | yes | 18_displacement | YES |
| `404_sudoku_grid` | 1 | 1 | no | 18_displacement, 23_line_pitch, 43_within_10pt_x, 47_margins |  |
| `40_devanagari_shaping_font` | 1 | 1 | no | 18_displacement, 47_margins |  |
| `600_reviewed_invoice_with_annotations` | 2 | 1 | no | 18_displacement, 23_line_pitch, 47_margins, 60_text_column_right_edge, 62_table_columns |  |
| `64_newspaper_uneven_columns_ad_boxes` | 1 | 1 | no | 18_displacement, 59_shape_anchor |  |
| `75_merged_header_cell_three_columns` | 1 | 1 | yes | 18_displacement, 59_shape_anchor, 64_table_span_across |  |
| `76_devanagari_table` | 1 | 1 | no | 18_displacement, 23_line_pitch |  |
| `77_arabic_rtl_document` | 1 | 1 | no | 17_matched_runs, 18_displacement, 26_text_overlap, 43_within_10pt_x, 47_margins, 59_shape_anchor, 60_text_column_right_edge |  |
| `Account_Opening_Form_Fillable_filled` | 28 | 27 | no | 04_chars_missing, 05_chars_extra, 10_font_sizes, 14_filled_shapes, 17_matched_runs, 18_displacement, 23_line_pitch, 32_stroke_lines, 34a_span_size_match, 37_super_subscript, 38_list_markers, 42_justification_edges, 43_within_10pt_x, 44_header_footer, 45_char_accuracy, 47_margins, 51_field_values, 59_shape_anchor, 60_text_column_right_edge, 62_table_columns, 63_table_rows, 65_table_span_down, 66_table_cell_width |  |
| `Prakashan_Print_Fidelity_Handbook` | 13 | 9 | no | 04_chars_missing, 05_chars_extra, 10_font_sizes, 17_matched_runs, 18_displacement, 25_invisible_text, 26_text_overlap, 32_stroke_lines, 37_super_subscript, 38_list_markers, 43_within_10pt_x, 44_header_footer, 45_char_accuracy, 47_margins, 52_outline, 59_shape_anchor, 60_text_column_right_edge |  |
| `academic-paper-ieee-2col-abstract` | 1 | 1 | no | 04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 26_text_overlap, 44_header_footer, 45_char_accuracy, 47_margins |  |
| `admit-card` | 2 | 2 | yes | 04_chars_missing, 13_text_colours, 18_displacement, 45_char_accuracy, 59_shape_anchor |  |
| `balance-sheet-and-profit-loss` | 2 | 2 | no | 18_displacement | YES |
| `bank-statement-5-pages` | 5 | 5 | no | 18_displacement, 25_invisible_text, 44_header_footer, 59_shape_anchor |  |
| `boq-tender-bill-of-quantities` | 1 | 1 | no | 18_displacement, 60_text_column_right_edge |  |
| `delivery-challan` | 1 | 1 | yes | 04_chars_missing, 13_text_colours, 18_displacement, 26_text_overlap |  |
| `electricity-bill` | 3 | 3 | yes | 18_displacement | YES |
| `eway-bill` | 3 | 2 | no | 18_displacement | YES |
| `form16-part-b` | 2 | 2 | no | 18_displacement, 44_header_footer, 59_shape_anchor |  |
| `gst-invoice-3line-items` | 2 | 1 | no | 18_displacement | YES |
| `gst-invoice-multipage-item-table` | 4 | 4 | no | 18_displacement, 25_invisible_text, 44_header_footer |  |
| `gst-invoice-with-qr-code` | 1 | 1 | yes | 18_displacement, 26_text_overlap, 59_shape_anchor, 66_table_cell_width |  |
| `insurance-policy-schedule` | 3 | 3 | yes | 18_displacement | YES |
| `invoice-line-items-qty-rate-amount` | 1 | 1 | yes | 18_displacement | YES |
| `itr-computation-with-slab-table` | 4 | 3 | no | 18_displacement, 32_stroke_lines, 63_table_rows |  |
| `landscape-page-inside-portrait-document` | 1 | 1 | no | 18_displacement | YES |
| `legal-lineno-table-04` | 1 | 1 | no | 04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 43_within_10pt_x, 45_char_accuracy, 47_margins, 60_text_column_right_edge |  |
| `marksheet-subject-left-marks-right` | 3 | 1 | yes | 18_displacement | YES |
| `marksheet-university-consolidated` | 3 | 3 | no | 18_displacement | YES |
| `mobile-bill` | 3 | 3 | no | 18_displacement | YES |
| `mutual-fund-statement` | 4 | 4 | no | 18_displacement, 25_invisible_text, 44_header_footer, 59_shape_anchor, 66_table_cell_width |  |
| `one-page-rotated-180-degrees` | 2 | 1 | no | 18_displacement, 43_within_10pt_x, 60_text_column_right_edge, 62_table_columns, 63_table_rows |  |
| `property-tax-receipt` | 2 | 2 | yes | 04_chars_missing, 13_text_colours, 18_displacement |  |
| `purchase-order` | 1 | 1 | yes | 18_displacement | YES |
| `report-2col-table-spanning-both-columns` | 1 | 1 | yes | 18_displacement | YES |
| `salary-slip-corporate` | 3 | 2 | yes | 18_displacement | YES |
| `salary-slip-factory-wages` | 3 | 3 | no | 18_displacement, 59_shape_anchor |  |
| `script-devanagari-heavy-08` | 1 | 1 | no | 04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 47_margins, 59_shape_anchor |  |
| `script-gujarati-04` | 2 | 1 | no | 04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 25_invisible_text, 43_within_10pt_x, 44_header_footer, 47_margins, 59_shape_anchor, 60_text_column_right_edge |  |
| `script-tamil-01` | 1 | 1 | no | 04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 38_list_markers, 53_embedded_faces, 60_text_column_right_edge |  |
| `table-across-page-break-repeated-header` | 3 | 3 | no | 18_displacement, 44_header_footer, 59_shape_anchor |  |
| `table-inside-two-column-page` | 2 | 1 | yes | 18_displacement, 23_line_pitch |  |
| `table-with-merged-cells` | 1 | 1 | yes | 18_displacement | YES |
| `table-with-no-header-row` | 1 | 1 | no | 18_displacement | YES |
| `table-with-rotated-header` | 1 | 1 | yes | 04_chars_missing, 18_displacement, 45_char_accuracy, 47_margins, 59_shape_anchor |  |
| `text-held-twice-shadow-text` | 1 | 1 | no | 18_displacement, 25_invisible_text, 47_margins, 60_text_column_right_edge |  |
| `two-tables-stacked-with-no-gap` | 1 | 1 | yes | 18_displacement | YES |
| `very-long-single-column-table` | 3 | 3 | no | 18_displacement, 44_header_footer |  |

---

## Files and lines read

* `tools/p2w-bench/FINDINGS/28DEC-18_DISPLACEMENT-ATT15-REMESURED-ARM15-ALONE-FAILS-ARM15-PLUS-UNSHED-FOOTER-CLEARS-BOTH-RENDERERS-28DEC-fixer.md` (whole file - arm15's measured effect, the 6-document trial, the LO window)
* `tools/p2w-bench/FINDINGS/28DEC-AGENT-18_DISPLACEMENT-NO-UNTRIED-GOOGLE-SAFE-LEVER-ON-THE-53-SOLO-DOCS-28DEC-agent.md` (sections 0-4 - the 53 solo / 30 clean corpus counts, the `insideH`->`pBdr` row, the `60_text_column_right_edge` cost on `370_offer_letter`)
* `benchmarks/gverify/*.json` (244 records: `failed`, `displacement`, `docxml`, `engine`, `at`)
* `benchmarks/gverify-lo/*.json` (244 records: `failed`)
* `benchmarks/DOCX-HASHES.json` (`at`, 244 `word/document.xml` sha256)
* `benchmarks/RANKING.csv` (244 scored documents - the corpus fetch's completeness check)
* `tools/p2w-bench/build-engine.sh`, `tools/p2w-bench/corpus-fetch.sh`, `tools/p2w-bench/corpus-slice.py`, `tools/engine-verify/ConvertOne.java`
* `tools/p2w-bench/verify_google.py:2680-2766` (`59_shape_anchor`: anchored-run comparison, `ANCHOR_TOL_PT`, `anchor_bad_pages`)
* `tools/p2w-bench/gverify.py:168-268` (`_engine_now`; the docxml-keyed store and its mixed-engine caveat)
* release assets: `p2w-restamp7-27dec` (244 `.docx`), `corpus-v1` (5 PDF zips)
