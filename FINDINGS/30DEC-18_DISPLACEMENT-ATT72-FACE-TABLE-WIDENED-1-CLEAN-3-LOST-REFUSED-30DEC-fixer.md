# 18_displacement attempt 72 — the box-exact FLOW arm's face table widened to Arial / Times New Roman / Courier New: 16 moved, 1 CLEAN gained, 3 documents lost a check, GATE REFUSED, reverted

**30 Dec 2026 · fixer slot 16:19 IST · Stage C** (Google refused 0 of 244, LibreOffice refused 0 of
244, snapshot CLEAR; Google clean 40 of 244, LO 76 of 244, .txt 243 of 244 at the start)
· engine in the tree `617f6a1e08ffe11c` → arm `a1f993a2f1309230` → **REVERTED**

## Why this row

`snapshot.py` CLEAR, both refusal counts 0 → Stage C. `classpick.py` suggested 18_displacement
(195 documents). Its flow arm's face table was DejaVu only (`boxExactExactEm`: DejaVuSerif 1.2002,
DejaVuSans 1.215, DejaVuSansMono 1.215), so a paragraph whose tallest run is Arial could never
receive the construct.

A sub-agent census of the 1629 listed `out_runs` over the 50 documents that fail ONLY
18_displacement: **Arial 700 runs (17 documents dominant), DejaVuSans 502, Times New Roman 340,
DejaVuSerif 36, Courier New 35, DejaVuSansMono 16, and 0 runs on any other face.** 32 of the 50
have a majority of their out-of-tolerance runs on a non-DejaVu face; 18 are DejaVu-only and the
construct already reaches them (their residual is not the face table). Of the 32, 23 are
pitch-majority (810 pitch runs vs 274 hairline) — the flow arm's site.

## The change (one file, `DocxWriter.java`)

`boxExactExactEm()` returned 0 for every face outside the DejaVu three. Added the three substituted
faces the corpus carries, with the Google line boxes measured 03 Dec
(FINDINGS/18disp-B-FINDINGS-03DEC-agent.md — the same table attempt 67 put on the CELL arm):

    Arial 1.1499 · Times New Roman 1.1499 · Courier New 1.1328

The `eb >= 0` guard in `spacing()` is unchanged; the document scope is unchanged (this arm is not
document-scoped). Attempt 67's cell-arm whitelist was refuted (0 clean, 1 lost); the flow arm is a
different site — it writes body paragraphs, where the pitch-majority runs sit.

## Measured

Engine `a1f993a2f1309230`, 244/244 converted (2.0 min), **16 of 244 `word/document.xml` moved**.
All 16 measured in Google and LibreOffice (release `p2w-att72-faceexact-30dec`, suffix
`att72faceexact30decA`, 0 refused):

| document | before | after |
|---|---|---|
| checkbox-blank-05 | 39/42 | **42/42 CLEAN** |
| 20_numbered_list_separate_column_txtpos | 36/42 | 38/42 (-18_displacement, -23_line_pitch) |
| 411_nested_xobject_transforms | 39/42 | 40/42 (-18_displacement) |
| 412_page_labels_roman | 39/42 | 41/42 (-23_line_pitch, -44_header_footer) |
| 416_many_tiny_pages | 39/42 | 41/42 (-23_line_pitch, -44_header_footer) |
| 602_bookmarked_annual_report | 39/42 | 40/42 (-23_line_pitch) |
| 69_two_col_legal_numbered_clauses | 31/42 | 33/42 (-43_within_10pt_x, -47_margins) |
| gst-invoice-horizontal-rules-only | 32/42 | 34/42 (-17_matched_runs, -43_within_10pt_x) |
| 417 / 66 / academic-paper / policy-2col | — | unchanged |
| **600_reviewed_invoice_with_annotations** | 39/44 | **38/44 (+59_shape_anchor)** |
| **65_two_col_full_width_figure_caption** | 34/42 | **33/42 (+23_line_pitch)** |
| **magazine-2col-pullquote-spanning** | 33/42 | **32/42 (+47_margins)** |
| legal-lineno-table-04 | 39/47 | 39/47 (+59_shape_anchor, -43_within_10pt_x) |

Google clean 40 → 41 would have been the gain; three documents fail more checks than HEAD.
`regress.py --check`: **REFUSED — "3 document(s) fail MORE of Google's 42 checks than the committed
results"**.

## What was tried to narrow it, and why it could not be narrowed

No structural quantity separates the 3 losers from the winners:

* scope: losers are `wide` (600) and `excluded` (65, legal-lineno, magazine); winners are `docok`
  (412, 416, 417, 602), `wide` (checkbox-blank-05) and `excluded` (20_numbered, 411, 69, gst) —
  no split.
* face: 600 is Arial-only; 65 is TNR+Arial; legal-lineno is TNR+Courier; magazine is TNR+Arial;
  winners are Arial-only (416, 412, 417, checkbox-blank-05, 602) and TNR-only (69) — no split.
  An Arial-only variant loses the 69 and 20_numbered gains and keeps all three losers.
* size: losers 6.5–20 pt, winners 7–16 pt — overlap everywhere.
* the checks the losers gained are three different checks (59_shape_anchor ×2, 23_line_pitch,
  47_margins) — no single site to exempt.

## Reverted

`DocxWriter.java` restored, engine `617f6a1e08ffe11c` rebuilt (7 s), 244/244 reconverted (1.9 min),
**0 of 244 `word/document.xml` differ from HEAD**, `benchmarks/gverify` and `benchmarks/gverify-lo`
restored from git, `gverify.py --report`: **Google clean 40 of 244, LO 76 of 244, refused 0/0
both**.

## What this proves

1. The face table IS a real lever on the flow arm: 16 documents moved and 8 gained checks from it,
   one of them to CLEAN (checkbox-blank-05, Arial 10.5 pt body). The census's 32 documents are not
   all reachable — only the ones whose pitch clears the `eb >= 0` guard move (16 of the 97 the
   static estimate named).
2. It is not one-directional: for these faces the construct's first-line shift also costs
   59_shape_anchor on two documents, 23_line_pitch on one and 47_margins on one. The direction of
   the shift is not predicted by the face or the size, so an unscoped extension cannot be landed.
3. A future attempt at this arm needs a per-paragraph direction guard (does HEAD place the
   paragraph's first line BELOW the source position?), not a wider face table.

## Sub-agents deployed this run (2)

* **A — face census of the 50 solo-18 documents.** 1629 listed out_runs → Arial 700, DejaVuSans
  502, Times New Roman 340, DejaVuSerif 36, Courier New 35, DejaVuSansMono 16, other 0. 32 of 50
  majority non-DejaVu; 18 fully DejaVu-only (the construct already reaches them → their residual is
  elsewhere); of the 32, 23 pitch-majority. Evidence: out_runs are capped at 40 per document, so
  the tallies cover 1629 of 3785 n_out.
* **B — why 300_prescription_rx grew a page under attempt 66's auto-branch arm.** Not explained by
  the construct's arithmetic (it adds 19.4 pt net / 30.6 pt gross against 39.4 pt of bottom spare
  space); 300 is a bottom-filled page Google already lays 65–102 pt too tall at HEAD (med_dy 65.5,
  worst 102.5). It has 13 auto paragraphs, 0 widgets, 2 tables, 43 anchors; 364_event_ticket has
  0 auto paragraphs and 388 pt of spare. Candidate predicate: exclude a document from the
  auto-branch arm iff auto_para_count > 0 AND spare_pt(source pdf) < 40 AND delta_pt > 20 — it
  fires on 300 only among the 52 documents with a docx+pdf in the bundle (precision against the
  other 36 movers is unmeasured).
