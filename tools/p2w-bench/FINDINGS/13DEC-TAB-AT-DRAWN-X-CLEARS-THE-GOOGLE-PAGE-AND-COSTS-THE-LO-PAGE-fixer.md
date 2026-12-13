# The tab-at-the-drawn-x merge clears the Google page and costs the LibreOffice page - closed

**13 Dec 2026, fixer slot (12:57 IST). STAGE A. Attempt 3/5 on `page-count:eq-matrix-05`.**

Stage A, read live at the start of the run:

    python3 tools/p2w-bench/gverify.py --report | head -4
      244 verified | 13 pass every check offered | 215 fail at least one | 16 refused (page count)
      on the engine in the tree (a8562a56bb5e7cb3): google 244 of 244, libreoffice 244 of 244
    python3 tools/p2w-bench/pagecount.py
      Google refused 16, LibreOffice refused 7, refused by both 4, Google-only 12

So `[page-count]` was the only kind of row this run could take. 12 of the 16 are one page that
Google renders as two.

## What was built

The arm `12DEC-THE-FRAGMENT-MERGE-CLEARS-THE-PAGE-AND-COSTS-FOUR-DOCUMENTS` named as the next step
and did not build: **one paragraph, a tab stop at the x the page drew each fragment.** Three edits:

1. `PdfToWord.touching(prev, next, pageWidth)` - a fragment whose gap to the one before it is
   `[-1.0, max(1.5, 0.15 em))`, on `isRow`'s own baseline tolerance, same column, not rotated, not
   past the paper. `sameRow` cannot accept this pair by construction: it demands a gap wide enough to
   become a tab stop.
2. `toParagraphs` joins a touching line into the row before it, guarded by `isRow(group)` so a group
   this accepts is still a row to the writer.
3. `DocxWriter.flowRow` writes the stop at the drawn x for a touching pair - the 0.4 em clearance
   (which exists because a substituted face is wider than the embedded one) has no room here and
   lands the fragment 4 pt right of where the page drew it. The stop is repeated in 0.5 pt steps so a
   small overrun costs 1.5 pt instead of a jump to the next default stop 36 pt away. No space run is
   emitted before the tab, and `buildPara` does not invent a space in the `.txt`.

## Measured

`eq-matrix-05`, HEAD (`a8562a56bb5e7cb3`) against the arm, one Google render each through
`gmeasure.py`, and the LibreOffice render scored with `p2w.position()`'s share@5px:

| | Google pages | LO share@5px |
|:--|--:|--:|
| HEAD | **2** (refused) | 25.48 |
| merge + auto row line | **1 - CLEARED** | 45.70 |
| merge + hairline `exact` row line | - | 42.20 |

The page count is cleared for the first time on this document. **The document is still worse**, and
the reason is mechanical: `flowRow` writes a row's line as an automatic 1.15 em box, and the four
fragments were previously four paragraphs each charged a hairline `exact` line (0.65 pt) and spaced
by `before` gaps. Merged, one line becomes 1.15 em tall in LibreOffice, the page grows 153 pt over
26 lines, and every line below the first matrix moves. Writing the merged row with the hairline
`exact` line instead recovers only part of it (45.70 -> 42.20): the rest is the tab stop landing a
point or two off the drawn x, because a stop that lands behind the text before it is skipped and the
ladder's next stop is 0.5 pt further right.

## Blast radius, measured

The 12 other refused documents were converted and rendered on the same arm. Eleven are
**byte-identical** in score (300_prescription_rx 2.61, 330_cad_drawing_sheet 1.65, 363_warranty_card
1.87, itr-computation-with-slab-table 79.88, price-list-right-aligned-amounts 7.43,
script-devanagari-heavy-08 0.90, 59_landscape_mixed_portrait 0.56/1.44,
newsletter-3col-header-footer 95.73, newspaper-2col-fullwidth-headline 80.30) - `touching` does not
fire on them at all. **So this class is not one defect.** The one-page-to-two refusals are not all
fragment splits, and a fragment merge could never have cleared more than one of the 16.

## Why it cannot land

`regress.py --check` refuses a document whose share5 went up. `eq-matrix-05` goes 25.48 -> 42.20 on
the arm. Per the user's rule a fix that damages one document is a trade nobody authorised, so the
engine is reverted to HEAD and the arm is recorded as attempt 3/5.

## What this closes, and what it opens

**Closed, on measured renders:**

* `w:tabs` at the drawn x as a page-count fix for touching fragments - it clears the Google page and
  costs more than it buys on the LibreOffice page.
* The hypothesis that the one-page-to-two refusals are one class. Eleven of the twelve are untouched
  by a fragment merge; they need their own mechanism. Any run that treats "16 Google refusals" as one
  class will spend its slot on a fix that can reach one document.

**Open, and named:**

* `flowRow` charges an automatic 1.15 em line where `flowFromBox` charges a hairline `exact` line.
  That asymmetry is what turned a merge that should have been height-neutral into a 153 pt growth.
  A run that wants this class should first make the row path height-compatible with the single-box
  path, and measure that alone on the corpus - it is a change with its own blast radius.
* A tab stop placed at the drawn x is skipped by both LibreOffice and Word when the text before it
  ends past it. Measured on a synthetic two-run document: stop at 295.05 pt with `a` ending at 295.2
  lands the next run at 324.1 pt, the next default stop. There is no construct that puts a run at a
  drawn x inside a paragraph without this hazard, which is why the 0.4 em clearance exists.
