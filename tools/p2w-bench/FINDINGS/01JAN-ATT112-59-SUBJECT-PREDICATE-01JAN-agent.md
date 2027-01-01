# 01JAN — attempt 112 (table spacer in an auto line) and the SUBJECT of `59_shape_anchor`

**Verdict in one line:** predicate "no drawing/shape rectangle encloses the centre of any text
line of the source PDF" admits **87 of the 244** documents (86 by the check's own span-level
subject), **18 of the 131** documents the attempt-112 arm moved and **10 of the 45** documents whose
only failing Google check is `18_displacement`; it **does NOT separate the gainers from the 22
losers** — it admits the loser `bus-timetable-station-left-times-right` and refuses the gainer
`68_journal_wide_table_spanning`.

---

## 1. What was measured

| question | answer |
|---|---|
| the predicate | no drawing/shape rectangle of the source PDF contains the centre of any text line bbox (`verify_google._shapes` rectangles, `page.get_text("dict")` lines) |
| admission over the whole 244 corpus | **87** (86 by the check's own span subject, `verify_google.runs`) |
| admission over the 45 docs whose only failing Google check is `18_displacement` | **10** (10 by the span subject too) |
| admission over the 131 docs the attempt-112 arm moved | **18** |
| does it separate the 2 gainers from the 22 losers? | **NO** |

Why it fails, in both directions:

* `68_journal_wide_table_spanning` (a **gainer**, 40/42 -> 42/42) has 14 drawings that assemble into
  **2 shape rectangles** — (56.0, 344.0, 558.0, 363.0) and (56.0, 344.0, 558.0, 477.0), the table's
  own header band and body face — which enclose **49 of its 74 text lines**. The predicate REFUSES
  a document the arm gained a clean pass on.
* `bus-timetable-station-left-times-right` (a **loser**, 41 -> 40, `46_text_crossing_rule`) has 36
  drawings, none of which is a rectangle 8 pt or more on both sides, so `_shapes` returns **0
  shapes** and the predicate ADMITS a document the arm broke.
* `price-list-right-aligned-amounts` (a loser, 47_margins) is refused on a single 24 x 24 pt box at
  the page's top-left corner enclosing one line — right answer, unrelated reason.

So the rock is not "a drawing encloses text" either. A **shape** that encloses text is a table face
or a band (both gainers and losers have those); what `59_shape_anchor` needs is a shape **whose
text offset it can judge**, and the predicate as asked does not measure that.

### The predicate at the check's own granularity

`59_shape_anchor` anchors **text spans**, not lines. Re-run with the check's own `runs()` and
`_anchors()`/`_smallest_holding()` the answer is unchanged (113 of 131 enclosed, 18 admitted;
86 of 244; 10 of 45). The two granularities disagree on exactly one document of the corpus
(`checkbox-mixed-07`, line-level no / span-level yes).

---

## 2. The 131-document moved set — reproduced

Attempt 112's engine (b4d08bdae029e243) moved 131 of 244 `word/document.xml`. The HEAD engine
(84eaae32edcc7944, attempt 114) scopes the same emitter to documents with no `<w:drawing` and no
`<w:pict`, but **every branch of the emitter still writes `w:before + w:line == spacerTw`**
(`DocxWriter.java:10669-10704`: auto branch `spacerTw-27 + 27`; fold branch
`spacerTw-hair + hair`; else branch `0 + spacerTw`). So the sum predicate "a table spacer whose
`w:before + w:line` exceeds 27 tw" on the HEAD .docx reproduces the arm's gap for both scoped and
unscoped documents:

    documents: 244
    with a table spacer at all: 132
    with any spacer sum > 27 tw: 131     <- the arm's moved set, exactly

Cross-checks, all exact:

* the 131 names are **identical** to `tools/p2w-bench/21DEC-TABLEGAP-LO-SAFETY-131.csv`
  (131 = 131, 0 either way);
* all 2 gainers and all 22 losers from the attempt-112 note are inside the 131.

---

## 3. Per-document table (the 131 documents the attempt-112 arm moved)

`spacer gap` = max `w:before + w:line` over that document's table spacers, in twips.
`shape rects` = `verify_google._shapes()` rectangles on all pages. `lines enclosed` = text lines
whose bbox centre falls inside at least one shape rect. `spans enclosed` = the same count over the
check's own `runs()`.

| # | document | spacer gap (tw) | spacers | shape rects | text lines | lines enclosed | a drawing encloses text? | spans enclosed | attempt-112 class |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `01_stamp_rotated_15deg_upright` | 216 | 2 | 9 | 83 | 55 | **yes** | 55 | - |
| 2 | `02_stamp_rotated_15deg_upleft` | 382 | 2 | 7 | 88 | 70 | **yes** | 70 | - |
| 3 | `03_stamp_vertical_90deg` | 204 | 2 | 4 | 99 | 80 | **yes** | 80 | - |
| 4 | `041122-Account_Opening_Form` | 978 | 25 | 2399 | 1255 | 1255 | **yes** | 1344 | - |
| 5 | `04_stamp_180deg_upside_down` | 301 | 2 | 6 | 50 | 32 | **yes** | 32 | - |
| 6 | `06_rect_paid_stamp_red_transparent` | 194 | 1 | 5 | 109 | 91 | **yes** | 91 | - |
| 7 | `07_stamp_over_table` | 311 | 2 | 6 | 79 | 59 | **yes** | 59 | - |
| 8 | `08_two_overlapping_stamps` | 276 | 1 | 7 | 29 | 15 | **yes** | 15 | - |
| 9 | `10_stamp_as_image` | 231 | 1 | 4 | 52 | 36 | **yes** | 36 | - |
| 10 | `13_stamp_non_english` | 1107 | 1 | 4 | 27 | 14 | **yes** | 16 | - |
| 11 | `14_stamp_chars_positioned_td` | 311 | 1 | 3 | 51 | 36 | **yes** | 36 | - |
| 12 | `16_right_aligned_amounts_txtpos` | 93 | 1 | 0 | 64 | 0 | **no** | 0 | - |
| 13 | `22_invoice_four_columns_txtpos` | 215 | 2 | 0 | 71 | 0 | **no** | 0 | - |
| 14 | `23_timetable_grid_txtpos` | 477 | 1 | 9 | 66 | 56 | **yes** | 56 | - |
| 15 | `25_signature_block_underscores_txtpos` | 1253 | 2 | 0 | 39 | 0 | **no** | 0 | - |
| 16 | `29_dot_leaders_txtpos` | 317 | 1 | 0 | 52 | 0 | **no** | 0 | - |
| 17 | `300_prescription_rx` | 357 | 2 | 14 | 50 | 39 | **yes** | 39 | - |
| 18 | `301_lab_report_panel` | 357 | 1 | 15 | 74 | 50 | **yes** | 64 | - |
| 19 | `302_radiology_report` | 197 | 1 | 0 | 33 | 0 | **no** | 0 | - |
| 20 | `303_discharge_summary` | 227 | 1 | 8 | 45 | 22 | **yes** | 22 | - |
| 21 | `305_vaccination_certificate` | 217 | 1 | 16 | 85 | 74 | **yes** | 74 | - |
| 22 | `306_clinical_protocol_synopsis` | 378 | 2 | 21 | 75 | 74 | **yes** | 74 | LOSER |
| 23 | `30_mixed_font_sizes_one_baseline_txtpos` | 236 | 1 | 2 | 37 | 12 | **yes** | 12 | - |
| 24 | `311_fir_police_form` | 397 | 3 | 14 | 72 | 61 | **yes** | 61 | - |
| 25 | `314_tender_rfp_boq` | 189 | 3 | 18 | 79 | 68 | **yes** | 68 | LOSER |
| 26 | `316_contract_with_schedules` | 167 | 1 | 6 | 42 | 15 | **yes** | 15 | - |
| 27 | `318_court_summons_form` | 318 | 1 | 7 | 57 | 57 | **yes** | 57 | - |
| 28 | `320_balance_sheet_statutory` | 237 | 2 | 21 | 73 | 64 | **yes** | 64 | - |
| 29 | `322_mutual_fund_factsheet` | 198 | 3 | 26 | 87 | 71 | **yes** | 71 | LOSER |
| 30 | `323_credit_card_statement` | 257 | 2 | 18 | 85 | 62 | **yes** | 62 | - |
| 31 | `324_loan_amortisation_schedule` | 618 | 6 | 253 | 1496 | 1490 | **yes** | 1490 | - |
| 32 | `325_demat_holdings_statement` | 258 | 2 | 13 | 84 | 74 | **yes** | 74 | LOSER |
| 33 | `326_itr_computation` | 258 | 2 | 29 | 74 | 59 | **yes** | 59 | LOSER |
| 34 | `330_cad_drawing_sheet` | 1507 | 2 | 70 | 40 | 40 | **yes** | 40 | - |
| 35 | `332_bom_on_drawing` | 597 | 1 | 15 | 52 | 52 | **yes** | 52 | - |
| 36 | `333_datasheet_spec_tables` | 198 | 3 | 27 | 122 | 118 | **yes** | 118 | - |
| 37 | `335_msds_safety_data_sheet` | 418 | 1 | 9 | 47 | 23 | **yes** | 23 | - |
| 38 | `33_sans_nondefault_body` | 228 | 1 | 3 | 35 | 19 | **yes** | 19 | - |
| 39 | `340_bill_of_lading` | 1051 | 1 | 14 | 50 | 50 | **yes** | 50 | - |
| 40 | `341_shipping_manifest` | 378 | 1 | 26 | 304 | 302 | **yes** | 302 | - |
| 41 | `342_packing_list` | 156 | 1 | 7 | 52 | 40 | **yes** | 40 | LOSER |
| 42 | `343_air_waybill` | 622 | 1 | 12 | 39 | 39 | **yes** | 39 | - |
| 43 | `344_customs_declaration` | 378 | 2 | 12 | 65 | 58 | **yes** | 58 | LOSER |
| 44 | `353_admit_card` | 717 | 1 | 15 | 45 | 43 | **yes** | 43 | - |
| 45 | `35_four_typefaces_one_page` | 229 | 1 | 2 | 52 | 35 | **yes** | 35 | - |
| 46 | `360_restaurant_menu` | 2880 | 2 | 0 | 69 | 0 | **no** | 0 | - |
| 47 | `362_price_list_dense` | 304 | 1 | 0 | 258 | 0 | **no** | 0 | GAINER |
| 48 | `363_warranty_card` | 116 | 1 | 8 | 30 | 18 | **yes** | 18 | - |
| 49 | `364_event_ticket` | 397 | 1 | 3 | 21 | 18 | **yes** | 18 | - |
| 50 | `365_recipe_card` | 78 | 2 | 1 | 40 | 0 | **no** | 0 | - |
| 51 | `36_embedded_subset_font` | 268 | 1 | 1 | 29 | 14 | **yes** | 14 | - |
| 52 | `370_offer_letter` | 211 | 1 | 9 | 37 | 17 | **yes** | 17 | - |
| 53 | `372_timesheet_grid` | 378 | 1 | 8 | 68 | 65 | **yes** | 65 | - |
| 54 | `373_leave_application_form` | 557 | 2 | 9 | 32 | 32 | **yes** | 32 | - |
| 55 | `374_org_chart` | 1496 | 1 | 7 | 22 | 18 | **yes** | 18 | LOSER |
| 56 | `375_attendance_register` | 338 | 1 | 14 | 459 | 457 | **yes** | 457 | LOSER |
| 57 | `381_incident_report_timeline` | 159 | 2 | 13 | 65 | 50 | **yes** | 50 | - |
| 58 | `383_api_docs_page` | 198 | 3 | 16 | 58 | 50 | **yes** | 50 | - |
| 59 | `38_faux_bold_italic_synthesised` | 435 | 1 | 2 | 46 | 30 | **yes** | 30 | - |
| 60 | `390_wide_data_appendix` | 294 | 1 | 20 | 403 | 401 | **yes** | 401 | LOSER |
| 61 | `393_spectrum_peak_table` | 357 | 1 | 5 | 23 | 19 | **yes** | 20 | LOSER |
| 62 | `401_trifold_brochure` | 149 | 1 | 10 | 24 | 4 | **yes** | 4 | - |
| 63 | `402_calendar_month_grid` | 157 | 1 | 6 | 46 | 36 | **yes** | 36 | - |
| 64 | `403_crossword_puzzle` | 1439 | 1 | 169 | 28 | 12 | **yes** | 12 | - |
| 65 | `404_sudoku_grid` | 878 | 1 | 84 | 33 | 30 | **yes** | 30 | LOSER |
| 66 | `406_passport_mrz_page` | 677 | 2 | 2 | 31 | 31 | **yes** | 32 | - |
| 67 | `40_devanagari_shaping_font` | 335 | 1 | 7 | 30 | 14 | **yes** | 35 | - |
| 68 | `41_coloured_headings_white_bg` | 70 | 3 | 0 | 36 | 0 | **no** | 0 | - |
| 69 | `42_table_coloured_header_alternating_rows` | 224 | 1 | 5 | 61 | 48 | **yes** | 48 | - |
| 70 | `50_invoice_coloured_total_row` | 224 | 2 | 3 | 53 | 37 | **yes** | 37 | - |
| 71 | `52_one_cm_margin_wide_body` | 196 | 1 | 2 | 38 | 18 | **yes** | 18 | - |
| 72 | `56_table_indented_from_margin` | 929 | 1 | 2 | 51 | 36 | **yes** | 36 | - |
| 73 | `59_landscape_mixed_portrait` | 390 | 1 | 2 | 55 | 30 | **yes** | 30 | - |
| 74 | `600_reviewed_invoice_with_annotations` | 238 | 2 | 5 | 56 | 37 | **yes** | 37 | - |
| 75 | `64_newspaper_uneven_columns_ad_boxes` | 117 | 1 | 3 | 77 | 12 | **yes** | 12 | - |
| 76 | `68_journal_wide_table_spanning` | 2880 | 1 | 2 | 74 | 49 | **yes** | 49 | GAINER |
| 77 | `72_bank_statement_no_rules_right_amounts` | 366 | 1 | 0 | 80 | 0 | **no** | 0 | - |
| 78 | `73_marksheet_subject_marks_grade` | 334 | 1 | 0 | 64 | 0 | **no** | 0 | - |
| 79 | `74_balance_sheet_indented_subitems` | 66 | 2 | 0 | 54 | 0 | **no** | 0 | - |
| 80 | `75_merged_header_cell_three_columns` | 397 | 1 | 5 | 51 | 43 | **yes** | 43 | - |
| 81 | `76_devanagari_table` | 331 | 1 | 6 | 43 | 29 | **yes** | 51 | - |
| 82 | `77_arabic_rtl_document` | 355 | 1 | 9 | 39 | 22 | **yes** | 26 | - |
| 83 | `79_inr_indian_digit_grouping_table` | 258 | 1 | 2 | 47 | 33 | **yes** | 35 | - |
| 84 | `80_gstin_pan_cin_ifsc_table` | 454 | 5 | 5 | 73 | 65 | **yes** | 65 | - |
| 85 | `Account_Opening_Form_Fillable_filled` | 978 | 26 | 2399 | 1269 | 1269 | **yes** | 1358 | - |
| 86 | `Prakashan_Print_Fidelity_Handbook` | 2880 | 11 | 770 | 891 | 578 | **yes** | 756 | - |
| 87 | `academic-paper-ieee-2col-abstract` | 505 | 1 | 7 | 130 | 23 | **yes** | 24 | - |
| 88 | `admit-card` | 206 | 2 | 18 | 75 | 58 | **yes** | 58 | - |
| 89 | `balance-sheet-and-profit-loss` | 128 | 2 | 49 | 173 | 152 | **yes** | 152 | - |
| 90 | `balance-sheet-two-columns-of-figures` | 252 | 2 | 0 | 95 | 0 | **no** | 0 | - |
| 91 | `bank-statement-5-pages` | 324 | 5 | 195 | 585 | 520 | **yes** | 520 | - |
| 92 | `boq-tender-bill-of-quantities` | 204 | 1 | 27 | 157 | 144 | **yes** | 144 | LOSER |
| 93 | `bus-timetable-station-left-times-right` | 127 | 1 | 0 | 177 | 0 | **no** | 0 | LOSER |
| 94 | `delivery-challan` | 339 | 1 | 12 | 86 | 56 | **yes** | 56 | - |
| 95 | `electricity-bill` | 268 | 3 | 33 | 125 | 118 | **yes** | 118 | - |
| 96 | `eq-display-02` | 297 | 1 | 0 | 32 | 0 | **no** | 0 | - |
| 97 | `eq-fraction-03` | 301 | 1 | 0 | 56 | 0 | **no** | 0 | - |
| 98 | `eq-matrix-05` | 2100 | 2 | 0 | 87 | 0 | **no** | 0 | - |
| 99 | `eway-bill` | 371 | 3 | 30 | 129 | 123 | **yes** | 123 | - |
| 100 | `form16-part-b` | 168 | 2 | 33 | 114 | 80 | **yes** | 80 | - |
| 101 | `gst-invoice-3line-items` | 292 | 2 | 13 | 106 | 89 | **yes** | 89 | - |
| 102 | `gst-invoice-multipage-item-table` | 432 | 4 | 50 | 373 | 318 | **yes** | 318 | LOSER |
| 103 | `gst-invoice-with-qr-code` | 506 | 1 | 21 | 98 | 88 | **yes** | 88 | - |
| 104 | `insurance-policy-schedule` | 288 | 3 | 31 | 107 | 95 | **yes** | 95 | LOSER |
| 105 | `invoice-line-items-qty-rate-amount` | 428 | 1 | 14 | 87 | 61 | **yes** | 61 | - |
| 106 | `itr-computation-with-slab-table` | 160 | 4 | 40 | 114 | 97 | **yes** | 97 | - |
| 107 | `landscape-page-inside-portrait-document` | 310 | 1 | 12 | 122 | 86 | **yes** | 88 | - |
| 108 | `legal-lineno-table-04` | 204 | 1 | 1 | 57 | 18 | **yes** | 18 | - |
| 109 | `marksheet-subject-left-marks-right` | 394 | 3 | 12 | 107 | 61 | **yes** | 61 | - |
| 110 | `marksheet-university-consolidated` | 303 | 3 | 26 | 164 | 151 | **yes** | 151 | - |
| 111 | `mobile-bill` | 248 | 3 | 33 | 112 | 101 | **yes** | 101 | - |
| 112 | `mutual-fund-statement` | 124 | 4 | 44 | 255 | 233 | **yes** | 234 | - |
| 113 | `one-page-rotated-180-degrees` | 230 | 1 | 24 | 122 | 110 | **yes** | 110 | - |
| 114 | `payslip-label-left-amount-right` | 235 | 3 | 1 | 92 | 1 | **yes** | 1 | - |
| 115 | `price-list-right-aligned-amounts` | 108 | 1 | 1 | 163 | 1 | **yes** | 1 | LOSER |
| 116 | `property-tax-receipt` | 302 | 2 | 27 | 107 | 94 | **yes** | 94 | - |
| 117 | `purchase-order` | 348 | 1 | 14 | 106 | 79 | **yes** | 79 | LOSER |
| 118 | `question-paper-marks-right-margin` | 65 | 1 | 0 | 64 | 0 | **no** | 0 | - |
| 119 | `report-2col-table-spanning-both-columns` | 163 | 1 | 8 | 90 | 48 | **yes** | 48 | - |
| 120 | `salary-slip-corporate` | 352 | 3 | 22 | 138 | 94 | **yes** | 94 | - |
| 121 | `salary-slip-factory-wages` | 288 | 3 | 28 | 102 | 88 | **yes** | 88 | - |
| 122 | `script-devanagari-heavy-08` | 525 | 1 | 13 | 32 | 21 | **yes** | 33 | LOSER |
| 123 | `script-gujarati-04` | 399 | 2 | 15 | 49 | 25 | **yes** | 31 | - |
| 124 | `script-tamil-01` | 367 | 1 | 13 | 72 | 21 | **yes** | 21 | LOSER |
| 125 | `table-across-page-break-repeated-header` | 244 | 3 | 48 | 468 | 450 | **yes** | 450 | - |
| 126 | `table-with-merged-cells` | 327 | 1 | 13 | 87 | 76 | **yes** | 76 | LOSER |
| 127 | `table-with-no-header-row` | 247 | 1 | 26 | 215 | 208 | **yes** | 208 | - |
| 128 | `table-with-rotated-header` | 247 | 1 | 15 | 137 | 131 | **yes** | 131 | - |
| 129 | `text-held-twice-shadow-text` | 419 | 1 | 8 | 50 | 28 | **yes** | 28 | - |
| 130 | `two-tables-stacked-with-no-gap` | 247 | 1 | 16 | 72 | 65 | **yes** | 65 | LOSER |
| 131 | `very-long-single-column-table` | 237 | 3 | 102 | 513 | 495 | **yes** | 495 | - |

---

## 4. The check's subject, quoted

`tools/p2w-bench/verify_google.py`. The subject of `59_shape_anchor` is a **text run** (a span),
and the box it is measured against is the **smallest shape rectangle containing the run's bbox
centre** — from `_shapes()`, which is drawn rectangles at least 8 x 8 pt, faces assembled from
rule pairs, and placed image rects.

`_shapes()` — what counts as a shape (line 673):

```python
    for d in page.get_drawings():   # line 672
        r = d["rect"]
        if r.width >= 8 and r.height >= 8:      # line 673 - THE SUBJECT IS A RECT >= 8x8 PT
            out.append(r)
        elif r.width >= 8 and r.height < 8:
            hs.append(r)     # a horizontal rule (also a filled hairline)
        elif r.height >= 8 and r.width < 8:
            vs.append(r)     # a vertical rule
```

`_smallest_holding()` — the containment test that defines "encloses" (line 761):

```python
    for sh in shapes:
        if sh.x0 <= cx <= sh.x1 and sh.y0 <= cy <= sh.y1:     # line 761 - THE ENCLOSURE TEST
            key = (sh.width * sh.height, sh.width, sh.height, sh.y0, sh.x0)
            if best_key is None or key < best_key:
                best, best_key = sh, key
```

`_anchors()` — the point that is tested is the **run's bbox centre** (lines 812-819):

```python
    for r in rs:                                              # line 811
        cx, cy = (r["x"] + r["x1"]) / 2.0, (r["y"] + r["y1"]) / 2.0   # line 812 - THE POINT
        best, best_key = _smallest_holding(pool, cx, cy)             # line 813
        if best is None and pool is not shapes:
            best, best_key = _smallest_holding(shapes, cx, cy)
        if best is None:
            out.append(None)                       # nothing enclosed it
        else:
            out.append(((cx - best.x0) / max(1e-6, best.width),
                        (cy - best.y0) / max(1e-6, best.height), best))
```

and the check consumes it at line 2627, where `None` means "nothing enclosed it in the source
either" and the run is skipped:

```python
        sa = _anchors(sp, sruns, gshapes)          # line 2627
...
        for i, a in enumerate(sa):
            if a is None:
                continue          # nothing enclosed it in the source either
```

with the tolerances the check judges against (lines 2495-2496):

```python
    ANCHOR_TOL_PT = 3.0        # points, not a fraction of whatever box encloses the run
    ANCHOR_RECT_TOL = 2.0      # pt; the two boxes are the same object within this
```

So the predicate measured above is the check's own subject exactly: "does `_anchors` return
non-None for any run". The only difference in my primary measurement is that it tests **text line**
bbox centres against `_shapes()` rather than span bbox centres; §1 shows the span-level answer is
the same (113 / 18, 86 / 244, 10 / 45).

---

## 5. What was run

    cd /scratch/work/CS
    bash tools/p2w-bench/build-engine.sh          # engine built - ConvertAll ready (9s)
    bash tools/p2w-bench/corpus-fetch.sh          # corpus: 244 PDFs, 244 scored, 0 missing
    python3 tools/p2w-bench/corpus-convert.py --ensure -j 6 -q   # 244 converted in 2.2 min
                                                  # (engine 84eaae32edcc7944)

Read-only: no repo file was modified, nothing committed or pushed, no `.java` touched, no Drive or
Google call made.

### 5.1 `measure_spacer.py` — the 131 moved set

```python
#!/usr/bin/env python3
"""Step 2: identify documents carrying a table spacer whose w:before + w:line > 27 tw.

The table spacer is the empty <w:p> with <w:rPr><w:sz w:val="2"/></w:rPr> emitted
immediately before a <w:tbl>. Under attempt 114 (HEAD, engine 84eaae32edcc7944) the
spacer's before+line still equals spacerTw in every branch of the emitter
(DocxWriter.java:10669-10704): auto branch before=spacerTw-27,line=27; fold branch
before=spacerTw-hair,line=hair; else before=0,line=spacerTw. So the sum reproduces
the arm's gap for both scoped and unscoped documents.
"""
import glob, json, os, re, zipfile

OUT = "/scratch/work/p2w/out"

SPACER = re.compile(
    r'<w:p><w:pPr>(?:(?!</w:p>).)*?<w:spacing[^>]*?w:before="(\d+)"[^>]*?w:line="(\d+)"[^>]*?/>'
    r'(?:(?!</w:p>).)*?<w:sz w:val="2"/>(?:(?!</w:p>).)*?</w:p>(?=<w:tbl>)', re.S)


def spacers(docx):
    xml = zipfile.ZipFile(docx).read("word/document.xml").decode("utf8", "replace")
    out = []
    for m in SPACER.finditer(xml):
        out.append((int(m.group(1)), int(m.group(2)), m.group(0)))
    return out, xml


rows = []
for p in sorted(glob.glob(os.path.join(OUT, "*.docx"))):
    name = os.path.basename(p)[:-5]
    sp, xml = spacers(p)
    sums = [b + l for b, l, _ in sp]
    rule = [s for _, _, s in sp]
    armform = sum(1 for _, _, s in sp if 'w:lineRule="auto"' in s)
    rows.append({
        "document": name,
        "spacers": len(sp),
        "max_sum_tw": max(sums) if sums else None,
        "n_sum_gt27": sum(1 for s in sums if s > 27),
        "arm_form_spacers": armform,
        "has_drawing": "<w:drawing" in xml,
        "has_pict": "<w:pict" in xml,
    })

json.dump(rows, open("/scratch/work/spacer_rows.json", "w"), indent=1)
moved = [r for r in rows if r["n_sum_gt27"] > 0]
print("documents: %d, with a spacer: %d, with any spacer sum > 27 tw: %d"
      % (len(rows), sum(1 for r in rows if r["spacers"]), len(moved)))
json.dump([r["document"] for r in moved], open("/scratch/work/moved131.json", "w"), indent=1)
```

### 5.2 `measure_enclose.py` — the predicate (text-line level, brief's definition)

```python
#!/usr/bin/env python3
"""Step 3: does any drawing/shape rectangle ENCLOSE a text line of the source PDF?

Shapes are taken from the check's own _shapes() (verify_google.py:660), the function
59_shape_anchor anchors against: drawing rects with width>=8 and height>=8, assembled
faces from rule pairs, and placed image rects. Text is page.get_text("dict") lines,
whose bbox centre is the point _anchors()/_smallest_holding() test.

Also recorded: the span-level answer using the check's own runs() (its actual subject).
"""
import json, os, sys, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "/scratch/work/CS/tools/p2w-bench")
import fitz
import verify_google as VG

CORPUS = "/scratch/work/p2w/corpus"


def measure(name):
    path = os.path.join(CORPUS, name + ".pdf")
    doc = fitz.open(path)
    n_shape_rects = 0
    n_rects_enclosing_line = 0
    n_lines_enclosed = 0
    n_lines = 0
    for page in doc:
        shapes = VG._shapes(page)
        n_shape_rects += len(shapes)
        lines = []
        for blk in page.get_text("dict")["blocks"]:
            if blk.get("type") != 0:
                continue
            for ln in blk.get("lines", []):
                x0, y0, x1, y1 = ln["bbox"]
                if not any(sp.get("text", "").strip() for sp in ln.get("spans", [])):
                    continue
                lines.append(((x0 + x1) / 2.0, (y0 + y1) / 2.0))
        n_lines += len(lines)
        enclosing = set()
        for sh in shapes:
            for i, (cx, cy) in enumerate(lines):
                if sh.x0 <= cx <= sh.x1 and sh.y0 <= cy <= sh.y1:
                    enclosing.add(i)
        n_rects_enclosing_line += len(enclosing)
        n_lines_enclosed += len(enclosing)
    npages = doc.page_count
    doc.close()
    return {
        "document": name,
        "pages": npages,
        "shape_rects": n_shape_rects,
        "text_lines": n_lines,
        "text_lines_enclosed": n_lines_enclosed,
        "encloses_text": n_lines_enclosed > 0,
    }


if __name__ == "__main__":
    names = json.load(open("/scratch/work/moved131.json"))
    rows = []
    for i, n in enumerate(sorted(names)):
        try:
            rows.append(measure(n))
        except Exception as e:
            rows.append({"document": n, "error": "%s: %s" % (type(e).__name__, e)})
        if (i + 1) % 25 == 0:
            print("  %d/%d" % (i + 1, len(names)), flush=True)
    json.dump(rows, open("/scratch/work/enclose131.json", "w"), indent=1)
    ok = [r for r in rows if "error" not in r]
    print("measured %d of %d; encloses_text True %d False %d"
          % (len(ok), len(names),
             sum(1 for r in ok if r["encloses_text"]),
             sum(1 for r in ok if not r["encloses_text"])))
```

### 5.3 `measure_span.py` — the same predicate at the check's own span granularity

```python
#!/usr/bin/env python3
"""Span-level version of the same predicate, using the check's OWN subject:
verify_google.runs(page) -> the text spans 59_shape_anchor anchors, and
verify_google._anchors(page, runs) -> which of them are enclosed by a shape."""
import json, os, sys, time, warnings
warnings.filterwarnings("ignore")
sys.path.insert(0, "/scratch/work/CS/tools/p2w-bench")
import fitz
import verify_google as VG

CORPUS = "/scratch/work/p2w/corpus"


def span_measure(name):
    doc = fitz.open(os.path.join(CORPUS, name + ".pdf"))
    n_runs = n_anchored = 0
    for pno, page in enumerate(doc):
        rs = VG.runs(page, page_no=pno)
        shapes = VG._shapes(page)
        n_runs += len(rs)
        for r in rs:
            cx, cy = (r["x"] + r["x1"]) / 2.0, (r["y"] + r["y1"]) / 2.0
            best, _ = VG._smallest_holding(shapes, cx, cy)
            if best is not None:
                n_anchored += 1
    doc.close()
    return {"document": name, "runs": n_runs, "runs_anchored": n_anchored,
            "encloses_span": n_anchored > 0}


if __name__ == "__main__":
    names = json.load(open("/scratch/work/moved131.json"))
    rows, t0 = [], time.time()
    for i, n in enumerate(sorted(names)):
        try:
            rows.append(span_measure(n))
        except Exception as e:
            rows.append({"document": n, "error": "%s: %s" % (type(e).__name__, e)})
        if (i + 1) % 25 == 0:
            print("  %d/%d %.0fs" % (i + 1, len(names), time.time() - t0), flush=True)
    json.dump(rows, open("/scratch/work/span131.json", "w"), indent=1)
    ok = [r for r in rows if "error" not in r]
    print("measured %d/%d; encloses_span True %d False %d"
          % (len(ok), len(names), sum(1 for r in ok if r["encloses_span"]),
             sum(1 for r in ok if not r["encloses_span"])))
```

### 5.4 the admission counts

```python
line  = enclose244.json   # {doc: shape_rects, text_lines, text_lines_enclosed, encloses_text}
span  = span244.json      # {doc: runs, runs_anchored, encloses_span}
solo  = [d for d in benchmarks/gverify/*.json if d["failed"] == ["18_displacement"]]   # 45

admitted (line level)  244 corpus : 87
admitted (span level)  244 corpus : 86
admitted (line level)  131 moved  : 18
admitted (span level)  131 moved  : 18
admitted (line level)  solo-18    : 10
admitted (span level)  solo-18    : 10

solo-18 admitted by the predicate:
  16_right_aligned_amounts_txtpos
  22_invoice_four_columns_txtpos
  25_signature_block_underscores_txtpos
  302_radiology_report
  365_recipe_card
  417_rotate180_and_mirrored
  41_coloured_headings_white_bg
  73_marksheet_subject_marks_grade
  balance-sheet-two-columns-of-figures
  bus-timetable-station-left-times-right

losers admitted (the predicate's false admits):
  bus-timetable-station-left-times-right   (36 drawings, 0 shape rects >= 8x8 pt, 0 lines enclosed)

gainers refused (the predicate's false rejects):
  68_journal_wide_table_spanning           (2 shape rects, 49 of 74 lines enclosed)
```

---

## 6. Answer to the question asked

The predicate **does not separate** the 2 gainers from the 22 losers.

* over the 244 corpus it admits **87** documents (86 by the check's own span subject);
* over the 45 documents whose only failing Google check is `18_displacement` it admits **10**;
* over the 131 documents the attempt-112 arm moved it admits **18**, of which 1 is a loser and it
  excludes 1 of the 2 gainers.

Its one clean result: `362_price_list_dense` (the document attempt 114 kept) has 0 drawings, 0
shape rects and is admitted. But "no shape encloses text" is not the boundary the losses sit on —
`bus-timetable-station-left-times-right` loses `46_text_crossing_rule` with no shape at all, and
`68_journal_wide_table_spanning` gains two checks while two table faces enclose 49 of its lines.
