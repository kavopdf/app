# THE EXACT-LINE-BOX PASS ON TODAY'S ENGINE: 18 DOCUMENTS GAIN A CHECK, 10 LOSE ONE. NOT LANDED.

**01 Jan 2027, fixer, attempt 117 on `18_displacement`. Reverted.**

## What was measured

`tools/p2w-bench/linebox.py` is the post-pass that raises a text paragraph's exact line box
(`w:line`, `w:lineRule="exact"`) to Google's floor `1.15 x size` and pays the surplus out of
`w:before`, so `before' + line' == before + line` and no baseline moves in a renderer that honours
`w:line` exactly. It is dormant: `enabled()` reads `P2W_LINEBOX`, default `0`.

On 25 Dec it was measured at corpus scale and refused for 4 Google losses (35 gain / 4 lose).
The engine has moved a long way since (attempts 95-116), so the arm was re-measured from scratch.

* Pass applied to the HEAD corpus build: **90 of 244 `word/document.xml` moved, 5258 paragraphs**.
  154 documents byte-identical.
* All 90 measured in **Google** through release `p2w-att117-linebox-01jan`, suffix `att117`,
  `gcheck.py --build-from /scratch/work/lbout`, 90 of 90 scored, **0 refused**.
* Compared against the HEAD store (`git show HEAD:benchmarks/gverify/<stem>.json`).

## The result

| | HEAD | this pass |
|---|---:|---:|
| Google clean, whole corpus | 47 | 48 |
| documents gaining a check (of the 90) | - | **18** |
| documents losing a check (of the 90) | - | **10** |
| page-count refusals | 0 | 0 |

**Gained (18):** 03_stamp_vertical_90deg, 20_numbered_list_separate_column_txtpos,
412_page_labels_roman (x2), 416_many_tiny_pages (x2), **41_coloured_headings_white_bg**
(`18_displacement` -> CLEAN), 600_reviewed_invoice_with_annotations, 602_bookmarked_annual_report,
72_bank_statement_no_rules_right_amounts, bank-statement-5-pages, form16-part-b,
gst-invoice-horizontal-rules-only, legal-lineno-table-04, script-bengali-02,
script-devanagari-heavy-08, script-gujarati-04 (x2), script-kannada-05,
script-tamil-01, table-across-page-break-repeated-header.

**Lost (10):**

| document | check lost |
|---|---|
| 322_mutual_fund_factsheet | 59_shape_anchor |
| 404_sudoku_grid | 59_shape_anchor |
| 600_reviewed_invoice_with_annotations | 59_shape_anchor |
| legal-lineno-table-04 | 59_shape_anchor |
| balance-sheet-and-profit-loss | 23_line_pitch |
| 76_devanagari_table | 47_margins |
| script-bengali-02 | 34a_span_size_match, 60_text_column_right_edge |
| script-devanagari-heavy-08 | 25_invisible_text |
| script-tamil-01 | 25_invisible_text |
| script-telugu-03 | 34a_span_size_match |

## Why it did not land

**NO DOCUMENT GETS WORSE.** Ten documents lose a check on **five different checks**, so no single
scope predicate removes them.

* **The Indic half is the 1.15 floor and is fixable.** 76_devanagari_table (NotoSansDevanagari),
  script-telugu-03 (NotoSansTelugu), script-bengali-02 (NotoSerifBengali),
  script-devanagari-heavy-08 (NotoSerifDevanagari) and script-tamil-01 (NotoSerifTamil) are written
  in faces whose Google line box is 1.24-1.56 em, not 1.15. The pass raises the box to 1.15 and
  takes `(1.15*size - L)` out of `w:before`, but Google still lays the face's own larger box - so
  the paragraph is moved UP by the surplus it did not need. Measured per-face boxes are in
  `FINDINGS/18_dlinebox-em-01-GOOGLE-LINE-BOX-PER-FACE-AND-SIZE-50-CELLS-01JAN-agent.md`
  (NotoSerifDevanagari 1.5550, NotoSansTelugu 1.3520, NotoSans 1.3620, NotoSansDevanagari 1.3040,
  NotoSansTamil 1.2400, NotoSerifTamil 1.5610). A face-keyed floor would remove these five.
* **The Latin half is NOT, and it is the blocker.** A scope restricted to the Latin faces
  (Arial / Times New Roman / Courier New / DejaVu*) leaves 5 losers standing -
  322_mutual_fund_factsheet and 404_sudoku_grid and 600 (59_shape_anchor),
  legal-lineno-table-04 (59_shape_anchor), balance-sheet-and-profit-loss (23_line_pitch).
  The anchored-drawing predicate was tested and refuted: of the 10 losers only 2
  (322, legal-lineno-table-04) have a `wp:anchor` inside a rewritten paragraph; 404 and 600 have
  **0**. So the 59_shape_anchor loss is not the anchor riding the paragraph.

## What the next attempt should do

Do not re-measure this pass unscoped - the number is above and it is refused for the same reason
as 25 Dec. The two open questions it leaves:

1. **Why does a Latin document lose 59_shape_anchor when its text moves to where the source page
   drew it?** That is a question about the check's own comparison, not about the pass: the shapes
   did not move, the text did, and it moved towards the source. Read `59_shape_anchor`'s detail on
   404_sudoku_grid and 600 before and after - the store keeps it.
2. **balance-sheet-and-profit-loss loses 23_line_pitch with 75 Arial paragraphs rewritten.** It is
   one of the 45 documents that fail ONLY `18_displacement`; the pass made it worse. Its own
   `w:line` / `w:before` pattern is the smallest case in the corpus.

## Instrument note

`gcheck.py --build-from <dir>` is what makes an arm measurable without touching
`/scratch/work/p2w/out`: the record's `docxml` is the arm's own hash and `_foreign_asset` compares
the release asset against the arm's build, not against OUT. Measured this run: 90 documents,
4 chunks, `--jobs 7`, ~20 s a document at worst and ~5 s when the Drive round trip is fast.

---

# ATTEMPT 118 - THE SAME PASS WITH A PER-FACE FLOOR. REFUSED TOO.

The one lead attempt 117 left was arithmetic: five of its ten losers are Indic, and Google lays
those faces at 1.24-1.56 em, not 1.15, so raising the box to 1.15 and paying the surplus out of
`w:before` moves the paragraph UP by a surplus it never needed.

Change: `linebox.py` gained `FACE_EM` (15 faces, every value a Google measurement), `face_of()`
(the tallest run's `w:rFonts/@w:ascii`, the engine's own `tallestFace` rule) and `floor_tw_face()`;
a face with **no** measured box is skipped entirely. Switch `P2W_LINEBOX_FACE=1`.

* 108 of 244 `word/document.xml` moved, 5531 paragraphs (against 90 for the flat floor).
* All 108 measured in Google, release `p2w-att118-lineboxface-01jan`, suffix `att118`,
  108 of 108 scored, 0 refused.

| | HEAD | flat floor (117) | per-face floor (118) |
|---|---:|---:|---:|
| documents gaining a check | - | 18 | **13** |
| documents losing a check | - | 10 | **8** |
| Google clean | 47 | 48 | 48 |

**What it proved and what it refuted.**

* It cleared 3 of attempt 117's 10 losers outright - `322_mutual_fund_factsheet`,
  `script-bengali-02`, `script-tamil-01` no longer move at all (their paragraphs are above their
  face's measured floor).
* **It refuted the em hypothesis for the other two Indic losers.** `76_devanagari_table` still
  loses `47_margins` and `script-telugu-03` still loses `34a_span_size_match` **at their measured
  1.3040 / 1.3520 floor**. So the Indic loss is not the em value being wrong.
* It cost two new losses: `402_calendar_month_grid` (`59_shape_anchor`) and
  `gst-invoice-multipage-item-table` (`14_filled_shapes`).

**REFUSED: no document gets worse, 8 documents lose a check on five different checks.**
Reverted - store and corpus at HEAD, `gverify --report` 244 verified / 47 clean / 0 refused.
`linebox.py` keeps `FACE_EM` and the switch, dormant (`P2W_LINEBOX_FACE` default 0), so no
document's bytes move.

## Where that leaves the class

Two full-corpus Google measurements of the same construct, 18/10 and 13/8, and the remaining
losses are not the floor value. The next question is not "what number" but "what does
`59_shape_anchor` compare": four of the ten losses in 117 and three of the eight in 118 are
`59_shape_anchor`, on documents whose text moved and whose shapes did not. Read that check's
detail on `404_sudoku_grid` before and after (the store keeps it) before writing another floor.
