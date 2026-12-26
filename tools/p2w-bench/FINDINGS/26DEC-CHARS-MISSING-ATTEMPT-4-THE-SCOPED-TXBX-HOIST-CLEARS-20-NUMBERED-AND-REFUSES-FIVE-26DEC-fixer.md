# 26 DEC — `defect-group-big:chars-missing` attempt 4/10: the scoped `wps:txbx` hoist with the stamp-path guard

26 Dec 2026, fixer (07:16 IST slot). Stage B, frozen row `defect-group-big:chars-missing` (3/10 -> 4/10).
Engine in the tree at HEAD: `108b18688a15b3fc`. The arm's engine: `a369942878d3bf83`.

## The arm this run carried

The 07 Dec ported text-box hoist (`FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch`, 6 hunks, still
applies at HEAD) with the one scope the 26 Dec agent read named and nobody had measured: the
`hoistable` flag, **false on the stamp path**. `anchorShape()` is the one site a label and a stamp
both reach, so the hook could not tell them apart. Change, on top of the port:

* `Ctx.inStamp` — set true around `stampBox()`'s own `anchorShape()` call (try/finally);
* the hoist gate becomes `rotDeg == 0f && vert == null && hoistOn() && !ctx.inHoist && !ctx.inStamp`.

Built (`build-engine.sh`, engine `a369942878d3bf83`), corpus converted 244/244 (3.9 min),
`corpus-changed.py --record`: **32 of 244** `word/document.xml` moved.

## Measured, Google (primary), all 32 moved documents

`gh release create p2w-txbxhoist-stampguard-26dec`, the 32 `.docx` uploaded as assets,
`gcheck.py --tag p2w-txbxhoist-stampguard-26dec --suffix hx26` — **32 of 32 measured**.

    041122-Account_Opening_Form                   26 -> 26  gained:- lost:-
05_round_company_seal_curved_text             37 -> 37  gained:- lost:-
20_numbered_list_separate_column_txtpos       36 -> 42  gained:04_chars_missing,17_matched_runs,18_displacement,23_line_pitch,44_header_footer,45_char_accuracy lost:-
305_vaccination_certificate                   39 -> 39  gained:- lost:-
311_fir_police_form                           42 -> 44  gained:23_line_pitch,45_char_accuracy lost:-
312_affidavit_stamp_paper                     37 -> 37  gained:- lost:-
318_court_summons_form                        40 -> 40  gained:- lost:-
322_mutual_fund_factsheet                     35 -> REFUSED 2 pages for 1
323_credit_card_statement                     36 -> 40  gained:23_line_pitch,25_invisible_text,43_within_10pt_x,47_margins lost:-
330_cad_drawing_sheet                         43 -> REFUSED 2 pages for 1
331_pid_diagram                               33 -> REFUSED 2 pages for 1
352_certificate_ornate_border                 37 -> 37  gained:- lost:-
353_admit_card                                42 -> 42  gained:- lost:-
371_experience_certificate                    36 -> 36  gained:- lost:-
400_comic_page_speech_bubbles                 35 -> 33  gained:- lost:34b_span_colour_match,53_embedded_faces
60_page_border                                39 -> 39  gained:- lost:-
65_two_col_full_width_figure_caption          34 -> 35  gained:44_header_footer,60_text_column_right_edge lost:53_embedded_faces
66_two_col_footnotes_bottom                   35 -> 36  gained:44_header_footer,60_text_column_right_edge lost:23_line_pitch
69_two_col_legal_numbered_clauses             31 -> 35  gained:10_font_sizes,13_text_colours,43_within_10pt_x,44_header_footer,47_margins lost:26_text_overlap
80_gstin_pan_cin_ifsc_table                   35 -> 37  gained:44_header_footer,45_char_accuracy lost:-
Account_Opening_Form_Fillable_filled          24 -> 24  gained:- lost:-
Prakashan_Print_Fidelity_Handbook             29 -> 29  gained:10_font_sizes lost:23_line_pitch
academic-paper-ieee-2col-abstract             38 -> 38  gained:- lost:-
admit-card                                    42 -> 42  gained:- lost:-
eq-inline-01                                  32 -> 32  gained:- lost:-
eq-matrix-05                                  31 -> REFUSED 2 pages for 1
gst-invoice-horizontal-rules-only             32 -> 35  gained:17_matched_runs,43_within_10pt_x,44_header_footer,47_margins lost:26_text_overlap
legal-lineno-table-04                         39 -> 38  gained:- lost:53_embedded_faces
legal-pleading-us-02                          39 -> 39  gained:- lost:-
magazine-2col-pullquote-spanning              33 -> REFUSED 2 pages for 1
newspaper-2col-fullwidth-headline             39 -> 39  gained:- lost:-
policy-2col-spanning-section-heading          32 -> 32  gained:10_font_sizes,44_header_footer lost:34b_span_colour_match,53_embedded_faces

**Google refusals 0 -> 5.** `322_mutual_fund_factsheet`, `330_cad_drawing_sheet`,
`331_pid_diagram`, `eq-matrix-05`, `magazine-2col-pullquote-spanning` are all 2 pages for 1 on the
arm's build and page-count clean at HEAD. That is a Stage A refusal and it ends the arm on its own.

**8 documents gain checks, 1 goes clean**: `20_numbered_list_separate_column_txtpos` **36 -> 42/42**
(04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 44_header_footer,
45_char_accuracy); `311_fir_police_form` 42 -> 44; `323_credit_card_statement` 36 -> 40;
`69_two_col_legal_numbered_clauses` 31 -> 35; `gst-invoice-horizontal-rules-only` 32 -> 35;
`80_gstin_pan_cin_ifsc_table` 35 -> 37; `66_two_col_footnotes_bottom` 35 -> 36;
`65_two_col_full_width_figure_caption` 34 -> 35. Two documents lose: `400_comic_page_speech_bubbles`
35 -> 33, `legal-lineno-table-04` 39 -> 38.

## And the gate refuses it a second way

`regress.py --check` on the arm's build: the google-safe ratchet reads

    041122-Account_Opening_Form: w:drawing 2677 now, the mark has 2653 for this document
    Account_Opening_Form_Fillable_filled: w:drawing 2680 now, the mark has 2656 for this document

+24 drawings each, and the same for `wp:anchor`. The hoist turns a box into flow lines, and a line
whose gap exceeds `gapCapTw` is ANCHORED again by `flowFromBox` (`DocxWriter.java` — the
`anchorBox` at the `edgeGap * TWIPS_PER_PT > gapCapTw` branch) — so one text box becomes several.
Non-negotiable 4: no construct Google ignores may spread.

LO leg: `score-slice.py` measured the changed manifest (`dist2`): `05_round_company_seal_curved_text`
share@5 **0.78 -> 3.18**. The remaining changed documents were not re-scored (rank.py needs all 243
on the arm's engine); the Google leg is the one that decides, and it already refuses.

## The mechanism the refusals come from — for the next attempt

The hoisted lines are written at the **end of the page**, after every block:

    DocxWriter.pageBody(): ... for (blocks) emitBlock(...) ... flushHoist(sb, ctx); flushShapes(...)

A page the source filled to the bottom therefore gains the hoisted lines *below* its last line: the
page's own fit budget never sees them, and Google pushes them onto a second sheet. The probe
(`-Dp2w.hoistDbg=1`, `ConvertAll` on the shard) counts the hoisted lines per document:

    322_mutual_fund_factsheet   16   REFUSED        magazine-2col-pullquote-spanning  74  REFUSED
    330_cad_drawing_sheet        ~8  REFUSED        eq-matrix-05                       38  REFUSED
    331_pid_diagram              25  REFUSED
    20_numbered_list_...          5  36 -> 42/42    69_two_col_legal_numbered_clauses  72  31 -> 35
    323_credit_card_statement    26  36 -> 40       policy-2col-spanning-...           61  32 -> 32
    65_two_col_full_width_...    50  34 -> 35       gst-invoice-horizontal-rules-only  20  32 -> 35

The count does not separate the gainers from the refused, and neither does the y band (bottom-band
`y > 631 pt` share: 322 4/16 refused, 69_two_col 14/72 gained, 323 2/26 gained, gst-invoice 20/20
gained). So the next attempt on this row is not a dose or a band — it is **putting the hoisted lines
into the page's own flow position and its fit budget** rather than appending them after the page's
last block. Nothing else in the port was wrong: it clears 04_chars_missing on 3 of the 32 and
44_header_footer on 6.

## State after the revert

Engine reverted to HEAD (`108b18688a15b3fc`), corpus reconverted 244/244, `corpus-changed.py
--record`: **0 changed**. `regress.py --check`: PASS — no document got worse in either format, the
google-safe mark intact. The 32 Google records were restored to their HEAD verdicts
(`git checkout -- benchmarks/`) because they described the arm's engine, not this one.

Row: `defect-group-big:chars-missing`, **attempt 4/10**, outcome `reverted`.

## The room below the page's ink does not separate them either — measured this run

The 26 Dec agent read named the room left below the page's lowest ink as the number to take
(`pageBudgetTw - round(pageInkBottomPt*20)`). Measured here from the source PDFs with PyMuPDF
(page height minus the lowest text/drawing y on page 1), with the hoisted line count from
`-Dp2w.hoistDbg=1`:

| document | verdict | room pt | hoisted lines |
|---|---:|---:|---:|
| 330_cad_drawing_sheet | REFUSED | 10.0 | ~8 |
| 331_pid_diagram | REFUSED | 10.0 | 25 |
| magazine-2col-pullquote-spanning | REFUSED | 26.6 | 74 |
| 322_mutual_fund_factsheet | REFUSED | 56.4 | 16 |
| eq-matrix-05 | REFUSED | 345.1 | 38 |
| gst-invoice-horizontal-rules-only | GAINED | 24.1 | 20 |
| 20_numbered_list_separate_column_txtpos | GAINED | 34.3 | 5 |
| 80_gstin_pan_cin_ifsc_table | GAINED | 34.3 | 6 |
| 69_two_col_legal_numbered_clauses | GAINED | 34.4 | 72 |
| 66_two_col_footnotes_bottom | GAINED | 34.4 | 16 |
| 65_two_col_full_width_figure_caption | GAINED | 34.4 | 50 |
| 323_credit_card_statement | GAINED | 46.0 | 26 |
| 311_fir_police_form | GAINED | 48.4 | 6 |

Neither the room nor the demand (`1.18 * size` summed over the hoisted lines) separates them:
eq-matrix-05 is refused with 345 pt of room, and 20_numbered_list is gained with 34.3 pt of room
against ~50 pt of hoisted line box. So the next attempt is not a dose, a band or a room test — it
is the in-place flush (see `hoist page-budget-26DEC-agent.md`).
