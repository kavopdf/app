# Document-level predicates vs 300_prescription_rx (attempt 88, 31 Dec 2026)

**Question.** Is there a general document-level predicate, computable from the source PDF and/or the
built .docx, that separates `300_prescription_rx` (the one Google page-count refusal at attempt 88)
from the other 35 documents that took the DejaVuSans auto-branch box-exact construct?

**Answer: no.** Every mechanism-shaped predicate catches other documents too; the only
zero-false-positive predicates are `max font >= 25 pt` (source) / `max w:sz >= 50-52 half-points`
(docx) and `anchor in a late paragraph`, which are coincidences of 300's 26 pt "Rx" glyph and its
last-paragraph anchor, not the spill mechanism.

## What was measured

* 36 stems = the 36 `word/document.xml` files in release `p2w-att88-dvs-nolo-31dec`
  (asset names match the list in the question exactly, incl. `checkbox-ticked-06`).
* Source PDFs: `/scratch/work/p2w/corpus` (244 PDFs, fetched with `tools/p2w-bench/corpus-fetch.sh`,
  "corpus: 244 PDFs, 244 scored in RANKING.csv, 0 missing"). PyMuPDF 2.3.
* Built .docx: the 36 att88 assets themselves (the exact files Google rendered).
* All 36 sources are **1 page** (so the page-count refusal is possible on every one of them).
* Ink = text span bboxes + drawing rects (full-page backgrounds excluded) + image blocks.
  "Free space below last ink" = page height - lowest ink bottom on the last page, in pt.
* Corpus-wide column = the same source-side predicate applied to all 244 PDFs.

## (a) Free space below the source's last ink on its last page

| | value |
|---|---|
| **300_prescription_rx** | **39.4 pt** (page 841.9 pt, lowest ink bottom 802.5 pt; the "787.0" in the finding is the *top* of the last text block, not the ink bottom) |
| 35 others | min **4.6** (`350_question_paper`), q1 36.3, **median 58.3**, q3 68.4, max 239.5 |
| 300's rank | 11th of 36 ascending — **10 of the other 35 have less free space than 300** |

So page fullness does not single out 300. `350_question_paper` has 4.6 pt of free space and did not
refuse; `361_product_catalogue_grid` has 38.4 pt, its last ink at 803.5 pt (lower than 300's 802.5)
and a trailing 1 pt anchor paragraph — and did not refuse.

## (b)-(h) Predicate table

| # | predicate | docs selected (of 36) | 300 in it? | other docs in it | corpus-wide (of 244, source-side only) |
|---:|---|---:|:--:|---|---:|
| 1 | (a) source: free space below last ink on last page < 40 pt | 11 | yes | 332_bom_on_drawing, 340_bill_of_lading, 341_shipping_manifest, 343_air_waybill, 350_question_paper, 351_omr_answer_sheet, 361_product_catalogue_grid, 375_attendance_register, 390_wide_data_appendix, 394_map_with_legend | 149 |
| 2 | (a) source: free space below last ink < 30 pt | 6 | no | 332_bom_on_drawing, 340_bill_of_lading, 341_shipping_manifest, 343_air_waybill, 350_question_paper, 394_map_with_legend | 66 |
| 3 | (a) source: free space below last ink < 25 pt | 3 | no | 332_bom_on_drawing, 341_shipping_manifest, 350_question_paper | 56 |
| 4 | (a) source: free space below last ink < 20 pt | 3 | no | 332_bom_on_drawing, 341_shipping_manifest, 350_question_paper | 23 |
| 5 | (a) source: free space below last ink < 10 pt | 1 | no | 350_question_paper | 17 |
| 6 | (b) source: page count > 1 | 0 | no | - | 25 |
| 7 | (b) source: page count == 1 | 36 | yes | 301_lab_report_panel, 302_radiology_report, 303_discharge_summary, 314_tender_rfp_boq, 315_gazette_notification, 320_balance_sheet_statutory, 325_demat_holdings_statement, 326_itr_computation, 332_bom_on_drawing, 333_datasheet_spec_tables, 334_patent_document, 340_bill_of_lading, 341_shipping_manifest, 342_packing_list, 343_air_waybill, 350_question_paper, 351_omr_answer_sheet, 360_restaurant_menu, 361_product_catalogue_grid, 363_warranty_card, 365_recipe_card, 370_offer_letter, 373_leave_application_form, 374_org_chart, 375_attendance_register, 381_incident_report_timeline, 382_architecture_diagram, 390_wide_data_appendix, 391_survey_questionnaire_grid, 394_map_with_legend, 402_calendar_month_grid, 403_crossword_puzzle, 405_sheet_music_lyrics, 406_passport_mrz_page, checkbox-ticked-06 | 219 |
| 8 | (b) source: pages with < 40 pt free ink, count >= 1 | 11 | yes | 332_bom_on_drawing, 340_bill_of_lading, 341_shipping_manifest, 343_air_waybill, 350_question_paper, 351_omr_answer_sheet, 361_product_catalogue_grid, 375_attendance_register, 390_wide_data_appendix, 394_map_with_legend | n/a |
| 9 | (b) source: pages with < 40 pt free ink, count >= 2 | 0 | no | - | n/a |
| 10 | (c) docx: max w:sz >= 52 half-points (26 pt) | 1 | yes | - | n/a |
| 11 | (c) docx: max w:sz >= 48 half-points (24 pt) | 3 | yes | 360_restaurant_menu, 405_sheet_music_lyrics | n/a |
| 12 | (c) docx: any w:sz >= 52 half-points | 1 | yes | - | n/a |
| 13 | (c) source: max font size >= 26 pt | 1 | yes | - | 7 |
| 14 | (c) source: max font size >= 24 pt | 3 | yes | 360_restaurant_menu, 405_sheet_music_lyrics | 11 |
| 15 | (c) source: max font size >= 20 pt | 5 | yes | 360_restaurant_menu, 365_recipe_card, 402_calendar_month_grid, 405_sheet_music_lyrics | 25 |
| 16 | (d) docx: n_anchor (page-relative anchors) == 0 | 0 | no | - | n/a |
| 17 | (d) docx: n_anchor <= 43 | 16 | yes | 302_radiology_report, 303_discharge_summary, 315_gazette_notification, 334_patent_document, 342_packing_list, 350_question_paper, 363_warranty_card, 365_recipe_card, 370_offer_letter, 373_leave_application_form, 374_org_chart, 382_architecture_diagram, 394_map_with_legend, 406_passport_mrz_page, checkbox-ticked-06 | n/a |
| 18 | (d) docx: n_tbl == 0 | 7 | no | 334_patent_document, 350_question_paper, 382_architecture_diagram, 391_survey_questionnaire_grid, 394_map_with_legend, 405_sheet_music_lyrics, checkbox-ticked-06 | n/a |
| 19 | (d) docx: n_p < 30 | 9 | no | 334_patent_document, 343_air_waybill, 374_org_chart, 382_architecture_diagram, 391_survey_questionnaire_grid, 394_map_with_legend, 403_crossword_puzzle, 405_sheet_music_lyrics, checkbox-ticked-06 | n/a |
| 20 | (d) docx: n_tr == 0 | 7 | no | 334_patent_document, 350_question_paper, 382_architecture_diagram, 391_survey_questionnaire_grid, 394_map_with_legend, 405_sheet_music_lyrics, checkbox-ticked-06 | n/a |
| 21 | (e) docx: last body paragraph is text-less and carries a drawing | 6 | yes | 303_discharge_summary, 315_gazette_notification, 361_product_catalogue_grid, 363_warranty_card, 365_recipe_card | n/a |
| 22 | (e) docx: last body paragraph is 1 pt exact-line (sz=2, line=1) | 6 | yes | 303_discharge_summary, 315_gazette_notification, 361_product_catalogue_grid, 363_warranty_card, 365_recipe_card | n/a |
| 23 | (f) docx: layout model height > page height | 0 | no | - | n/a |
| 24 | (g) source free ink < 40 AND trailing anchor paragraph | 2 | yes | 361_product_catalogue_grid | n/a |
| 25 | (g) source free ink < 40 AND max w:sz >= 52 | 1 | yes | - | n/a |
| 26 | (g) docx: anchor in a late paragraph (index >= 48) | 1 | yes | - | n/a |
| 27 | (h) LibreOffice render of att88 docx: page count > 1 | 0 | no | - | n/a |
| 28 | (h) LibreOffice render: free ink on page 1 < 40 pt | 7 | yes | 332_bom_on_drawing, 340_bill_of_lading, 343_air_waybill, 351_omr_answer_sheet, 361_product_catalogue_grid, 394_map_with_legend | n/a |

Notes to the table:
* row 3/4/5: no threshold on free space that includes 300 also excludes the other 35; every
  threshold tight enough to exclude 300 (i.e. < 40 pt) also selects 10 other documents.
* row 10/12: the zero-false-positive docx atoms. `max w:sz = 52` half-points is the single 26 pt
  "Rx" run in 300; 300's own body face is 8 pt. `360_restaurant_menu` and `405_sheet_music_lyrics`
  have 24 pt headings and did not refuse, so the predicate is not the mechanism.
* row 21/22: the mechanism-shaped structural fact — the trailing text-less 1 pt exact-line paragraph
  that anchors the signature picture — is shared by 5 other documents (303, 315, 361, 363, 365), so
  it is not a separator either. Its anchored object's positionV is not unique either: 303's trailing
  anchor sits at 681.9 pt (81% of page height), lower than 300's 647.9 pt (77%).
* row 23: a static docx layout model (sum of w:spacing line+before+after over body paragraphs, with
  table rows taken from trHeight or their tallest cell) puts 300 at 752.9 pt of an 841.9 pt page —
  10th largest of the 36, and no document exceeds the page. Not a separator.
* row 27: LibreOffice renders all 36 att88 .docx to **1 page**, so the refusal is Google-only and
  LibreOffice cannot be used as a proxy for this predicate.
* row 28: LibreOffice free ink < 40 pt selects 7 including 300 — same failure as the source measure.

## What actually differs (measured, but not a document feature)

The post-construct displacement is a *render* quantity, not a document property:

| | HEAD Google med_dy | after attempt 88 | source free space |
|---|---:|---:|---:|
| 300_prescription_rx | 65.5 pt | **+28.4 pt** | 39.4 pt |
| the 35 others (HEAD, from `benchmarks/gverify/*.json`) | -55.8 .. +45.1 | -4.4 .. +16.7 (per the att88 finding) | 4.6 .. 239.5 pt |

300 has the largest HEAD med_dy of the 36 (65.5; next is 360_restaurant_menu at 45.1), and the
largest residual drift after the construct. After the construct its last text block's bottom sits
at ~830.9 pt of 841.9 (11 pt of space), and the trailing 1 pt paragraph still spilled — so the
spill needs only ~11 pt of Google line box on a paragraph whose w:line is 1 twip. The predicate
that would catch it is therefore `free space < residual drift + trailing paragraph line box`, i.e.
it needs the Google render, not a static document measurement. **The residual drift itself is not
explained by any of the 47 static features I measured.**

## Verdict

**No general predicate excludes 300 and nobody else (or 300 and very few) on a mechanism-shaped
basis.** Three atoms select 300 alone — `source max font >= 25 pt`, `docx max w:sz >= 50 half-points`
(= 52 in 300), and `last anchored paragraph index >= 48` — and they are coincidence, not mechanism
(they would not fire on a 1-page document that spilled for the same reason without a 26 pt glyph).
The tightest mechanism-shaped guard, `trailing 1 pt anchor-only paragraph AND < 40 pt free below
last ink`, still catches `361_product_catalogue_grid`. A workable guard would have to be
render-based (residual drift), or a hard "never write the construct on a document whose last body
paragraph is a text-less anchor paragraph" — which would cost 5 of the 34 improving documents.
