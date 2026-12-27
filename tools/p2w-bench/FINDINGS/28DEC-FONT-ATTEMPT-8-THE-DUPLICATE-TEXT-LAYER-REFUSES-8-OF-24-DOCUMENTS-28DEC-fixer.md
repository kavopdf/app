# 28 DEC — `defect-group-big:font` attempt 8/10: THE DUPLICATE TEXT LAYER (the last untried arm) — REFUTED, 8 of 24 documents REFUSED on page count

**Run:** fixer, 28 Dec 03:5x IST slot · **Row:** `defect-group-big:font` (7/10 -> 8/10) ·
**Outcome: REVERTED** · Engine `60d67bcd57378dc0` (before/after HEAD `04d72245eaacb503`).

## What was untried, and what this attempt changed

The 27 Dec font audit (`27DEC-FONT-NO-UNTRIED-TXBX-CONSTRUCT-…-agent.md`) closed every construct
around the anchor by measurement and left exactly one item: **a duplicate text layer** — keep the
`wps:txbx` shape exactly as it is and write the same runs a second time as ordinary flow runs, which
Google does export. Its nearest measurement was the annotation-note hoist (a net loss of one check),
and the record called it "untried-and-excluded".

This attempt built it, in the two places `DocxWriter` writes a text box:

1. `stampBox(...)` — after the anchor is written, a single-line box (`n == 1`) also appends a flow
   paragraph carrying the box's own runs (`<w:p><w:pPr><w:snapToGrid/><w:spacing before=0 line=240
   lineRule=auto/></w:pPr>` + `runXml` per run).
2. `anchorBox(...)` — the general text-box path (the one the 52 `w:txbxContent` documents use): the
   same duplicate paragraph is appended after `anchor(...)` for `b.runs`.

Built engine `60d67bcd57378dc0`; corpus 244/244 converted (3.9 min).

## Blast radius

`word/document.xml` moved on **39 of 244** against the committed manifest, of which 15 were already
moved by the kept attempts 5, 6 and 7 (601, checkbox-acroform-08, the six eq-*, salary-slip,
payslip, the two price-lists, newsletter-3col, script-gujarati-04, Account) — so this arm moved
**24 documents**: 041122-Account_Opening_Form, 06_rect_paid_stamp_red_transparent,
08_two_overlapping_stamps, 20_numbered_list_separate_column_txtpos, 311_fir_police_form,
322_mutual_fund_factsheet, 323_credit_card_statement, 330_cad_drawing_sheet, 331_pid_diagram,
353_admit_card, 400_comic_page_speech_bubbles, 65_two_col_full_width_figure_caption,
66_two_col_footnotes_bottom, 69_two_col_legal_numbered_clauses, 80_gstin_pan_cin_ifsc_table,
Prakashan_Print_Fidelity_Handbook, academic-paper-ieee-2col-abstract, admit-card,
gst-invoice-horizontal-rules-only, legal-lineno-table-04, legal-pleading-us-02,
magazine-2col-pullquote-spanning, newspaper-2col-fullwidth-headline,
policy-2col-spanning-section-heading.

## The measurement — Google, primary

`gh release p2w-txbxdup-28dec` (24 assets), `gcheck.py --suffix txbxdup28 --jobs 4`:
**16 of 24 scored, 8 REFUSED on page count.**

| document | source pages | arm rendered |
|---|---:|---:|
| 041122-Account_Opening_Form | 9 | **12** |
| 322_mutual_fund_factsheet | 1 | **2** |
| 330_cad_drawing_sheet | 1 | **2** |
| 65_two_col_full_width_figure_caption | 1 | **2** |
| 69_two_col_legal_numbered_clauses | 1 | **2** |
| Prakashan_Print_Fidelity_Handbook | 10 | **18** |
| legal-lineno-table-04 | 1 | **2** |
| magazine-2col-pullquote-spanning | 1 | **2** |

Google page-count refusals go **0 -> 8**. Stage A forbids that outright, and the final order is
explicit: Google is primary and a change that adds a refusal is not a fix.

The 16 scored documents: **58 Google check-instances gained, 29 lost**; and the losses are the same
family on nearly every document — `28_clipped_at_edge`, `43_within_10pt_x`, `47_margins`,
`42_justification_edges`, `23_line_pitch` — the duplicate paragraph pushing the flow below it.
Newly clean: none. `10_font_sizes` was gained on 3 documents (331_pid_diagram,
400_comic_page_speech_bubbles, policy-2col-spanning-section-heading) — the arm does put the box's
sizes into the export, and it costs more than it buys.

| document | Google HEAD | Google arm | lost |
|---|---:|---:|---|
| 20_numbered_list_separate_column_txtpos | 36/42 | **42/42 CLEAN** | none (6 gained) |
| academic-paper-ieee-2col-abstract | 38/47 | 43/47 | none |
| policy-2col-spanning-section-heading | 32/42 | 39/42 | 23_line_pitch, 26_text_overlap |
| 400_comic_page_speech_bubbles | 35/42 | 37/42 | 28, 42, 43, 47 |
| 331_pid_diagram | 33/42 | 35/42 | 23, 28, 42, 43 |
| 311_fir_police_form | 42/42 CLEAN | **41/42** | 28, 43, 47 |
| 66_two_col_footnotes_bottom | 35/42 | 34/42 | 23, 28, 42, 43, 47 |
| legal-pleading-us-02 | 39/42 | 37/42 | 28, 42, 43, 47 |
| gst-invoice-horizontal-rules-only | 32/42 | 33/42 | 28, 42 |
| 323_credit_card_statement | 36/42 | 39/42 | 28 |
| admit-card | 42/47 | 43/47 | 47_margins |
| newspaper-2col-fullwidth-headline | 39/42 | 40/42 | 42 |
| 80_gstin_pan_cin_ifsc_table | 35/42 | 36/42 | 28, 47 |
| 06_rect_paid_stamp_red_transparent | 38/42 | 40/42 | none |
| 353_admit_card | 42/47 | 44/47 | none |

(42-check and 47-check documents have different denominators; the table is the arm's own `failed`
lists, not a count.)

## Verdict

**REVERTED.** The duplicate text layer is not a lever: it adds 8 Google page-count refusals (one of
them Prakashan at 18 pages for 10) and loses a Google-clean document (`311_fir_police_form` 42/42 ->
41/42) while buying 3 `10_font_sizes` and 58 check-instances. NO DOCUMENT GETS WORSE and Stage A both
refuse it.

## State after the revert

Engine back at `04d72245eaacb503`; corpus reconverted 244/244; the Google and LibreOffice store
records for the 24 documents restored to HEAD. `gverify.py --report`: 244 verified, **30 pass every
check offered**, 0 refused Google, 0 refused LibreOffice; Google clean 30 of 244, LibreOffice 75 of
244.

`defect-group-big:font` is **8 of 10** attempts, still open (2 left). With the duplicate layer
measured, the font group's construct space is exhausted by measurement on the record: every construct
on the anchor (inline, behindDoc, wrap, rotation, width, VML, VML fallback, framePr, floating table)
was already refuted, the hoist family is closed at 10/10, and the one remaining untried arm is this
one — refuted here on page count.
