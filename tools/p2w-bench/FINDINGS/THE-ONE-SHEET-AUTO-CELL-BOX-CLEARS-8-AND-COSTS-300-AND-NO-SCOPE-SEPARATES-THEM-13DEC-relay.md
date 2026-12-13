# THE ONE-SHEET AUTO CELL BOX CLEARS 8 OF 20 GOOGLE REFUSALS, AND THE SAME CELLS COST 300 ITS LO PAGE

**13 Dec 2026, relay slot, engine `30b5fab92ee3657c` (tree engine, gate PASS at the end of the run).
Six variants built, converted, and measured through Drive with `gpage.py` (unique stems, deletes its
own copies). Nothing landed. Every number below is from `gpage.py` for Google and from `soffice` +
PyMuPDF page counts for LibreOffice, on the same documents, HEAD against the arm.**

---

## 0. The instrument

`refresh-google.py` resolves a stem with `fs[0]` and the staging folder is never emptied, so a second
upload of the same name is never rendered - measured 13 Dec, three builds reported the same counts
because all three exported the FIRST upload. Every Google number here is `gpage.py`, which uploads as
`<stem>__<suffix>`, finds exactly that name, exports it, counts pages, and deletes what it made. The
control for the four non-refused documents that the arms also changed was measured the same way,
HEAD against arm: 1, 1, 3, 2 both times, so the arms add no refusal there.

## 1. The variants and what each measured

| # | arm | Google refused | LO refused | page-count regressions |
|:--|:--|--:|--:|:--|
| - | HEAD | **20** | **7** | - |
| A | shave the gap that places a band under a table (first paragraph after the last `</w:tbl>`) | 16 | 7 | none |
| B | one-sheet auto line box, flow **and** cells | 12 | 8 | 300 LO 1->2 |
| B1 | one-sheet auto, flow only | 19 | 7 | none |
| B2 | one-sheet auto, cells only where the box does not exceed the drawn pitch | 19 | 7 | none |
| B3 | B + charge the emitted cell box + charge the row the renderer actually lays | 18 | **6** | none |

Google counts, B3 vs HEAD on the 20 (source in brackets): 363 [1] 2->1, script-devanagari [1] 2->1;
the other 18 unchanged. LibreOffice: newsletter-3col-header-footer [1] 2->1, everything else equal.

## 2. What the numbers say, and the trap

**The wins and the cost are the same population.** B2 asked whether the construct could be scoped to
cells whose auto box does not exceed the drawn pitch - cells that cannot make a row grow. That scope
keeps LibreOffice untouched and clears **one** document, not eight. The eight wins all come from cells
drawn tighter than a line: the exact hairline box LO honours, Google ignores.

**Charging the model the truth gives back most of the wins.** B3 charges the row the renderer lays
(`rowContentTw` over the charged pitch, added to `writtenRowsTw`), which makes the writer's own sum
honest - it is what turns 300's LO render from two pages back to one, and it clears newsletter in LO.
It also makes the writer squeeze pages Google fits, and Google then answers 2 pages on six of the
eight. Google 20 -> 18 with LO 7 -> 6, but the ink is not free:

    363_warranty_card           share5  7.63 -> 11.31
    script-devanagari-heavy-08  share5  1.69 -> 93.31     <- the whole arm dies here
    320_balance_sheet_statutory share5  0.00 ->  3.28
    newsletter-3col-header-footer 90.37 -> 7.02
    300_prescription_rx          share5  4.76 ->  4.76

`script-devanagari-heavy-08` at 93.31 is not a trade, it is a broken document.

**Arm A's price is on the LO ink, not the page count.** It puts the band at the right y in Google and
170 pt too high in LibreOffice, because LO does not grow the rows (LO's body ends at 409 pt where
Google's ends at 579). One `w:before` cannot be right for both renderers.

    320 0.00 -> 5.04   341 4.35 -> 5.80   360 38.79 -> 52.24   375 2.03 -> 2.40

## 3. Why nothing landed

Every variant is a trade, and the gate refuses a trade. The tree is back on `30b5fab92ee3657c` and
`regress.py --check` PASSes: *"nothing got worse in both formats, and the table matches this engine."*

The patches are kept, not deleted:

    tools/p2w-bench/PATCHES/13DEC-BANDGAP-AFTER-LAST-TABLE-REFUTED-ON-LO-INK.patch
    tools/p2w-bench/PATCHES/13DEC-ONE-SHEET-AUTO-PLUS-ROWCHARGE-REFUTED-ON-INK.patch
    branch fixer/bandgap-after-table-13dec (arm A, committed)

## 4. What the next run should do

The model and the renderers cannot be reconciled by moving a gap: the writer's sum is between a
renderer that clips (LO, `lineRule="exact"`) and one that does not (Google, 1.18 em per line). The
open question the six variants narrow to one line is **`flowParagraph` writes no `w:spacing` for the
cell's own paragraph in the multi-paragraph cell path, and the row's `w:trHeight` is written before
the cells that decide it** - so the honest height exists only after the row is on the page. A run that
wants the eight Google refusals should move the row height decision after the cell measurement (a
second pass per table, or a `w:trHeight` written from `rowContentTw`), not charge the flow afterwards:
B3 is that charge applied too late, and it costs `script-devanagari-heavy-08` 1.69 -> 93.31.

Until then the class stays open with 20 Google and 7 LibreOffice refusals.
