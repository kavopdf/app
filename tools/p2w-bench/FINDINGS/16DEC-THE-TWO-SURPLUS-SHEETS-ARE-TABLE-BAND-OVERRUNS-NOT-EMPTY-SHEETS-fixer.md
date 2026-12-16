# 16 DEC (fixer) — THE TWO SURPLUS SHEETS THE ADVANCE ARM DID NOT MOVE ARE TABLE-BAND OVERRUNS, NOT EMPTY SHEETS

**Stage A, Google refused 9.** These are two of the six one-sheet refusals, measured on the engine in
the tree (`19282927258e6ed6`) through Google itself.

---

## What was measured

`gpage-local.py`, one document per process, HEAD's own `.docx` uploaded from this session:

    330_cad_drawing_sheet                 2 pages   lastpage_ink_bottom=106.7pt
    itr-computation-with-slab-table       2 pages   lastpage_ink_bottom= 53.6pt

Both are **1-sheet sources rendering at 2**. The export was kept and read with PyMuPDF, page 2 only.

## What is actually on page 2

**`330_cad_drawing_sheet`** — a landscape CAD sheet (842 × 596). Page 2 carries the **right-hand
column of the title block**, drawn as a table:

    text   'REVISION C / SCALE 1:200 / DATE 18-03-2024 / DRAWN BY S. BOSE / CHECKED BY R. IYER'
    blocks at x 546.8-682.2, y 23.6 -> 93.7   (five label/value pairs, 15.0 pt apart)
    rules  x 542.5, 632.5, 832.5, 842.5 vertical, y 19.5 -> 95.0 horizontal
    11 drawings, 1 image

**`itr-computation-with-slab-table`** — page 2 carries the **last two rows of the computation table**
plus the running header and footer:

    text   'Computation prepared on 12 August 2026 - AY 2027-28'
           'Less: advance tax paid            10,000.00'
           'Balance tax payable / (refundable) 13,427.20'
           'Page 1 of 1'
    blocks y 18.2 -> 50.1 ; last ink at y 53.6
    rules  x 45.5, 386.5, 551.5 vertical, y 19.5 and 37.5 horizontal

## What this settles, and what it rules out

* **These are not "empty surplus sheets".** Every character on the surplus page is real content the
  source drew on its single sheet: a title-block column and two table rows. Nothing here can be
  deleted to recover the page — the content has to be made to FIT, or the page count stays wrong.
  An arm that removes the construct creating the page would remove content.
* **The surplus is one table band, not a page.** The measured overrun is 76.7 pt on `330`
  (95.0 − 18.3) and 35.5 pt on `itr` (53.6 − 18.1). Both are inside a single table: the engine
  charged the rows above more height than the sheet has, so the last band fell to a new page.
* **This is the row-charge family, and it is the same arithmetic the 14 Dec row-charge probe and the
  16 Dec row-height finding measured** — a declared `w:trHeight` and a `w:before` that do not agree
  with what Google lays. `hRule="exact"` was built and refuted on 16 Dec
  (`ROW-HEIGHT-EXACT-16DEC-fixer.md`): Google MOVES a `cantSplit` row that cannot fit rather than
  clipping it, and it lays a declared height one 0.75 pt bucket ABOVE the declaration.
* **So the next arm must reduce the charge, not the declaration**: measure, per row, the height the
  engine charges against the height Google's own render takes (`-Dp2w.debugFlow` /
  `-Dp2w.colcharge`), and take out the difference on the rows ABOVE the band that overran. The two
  numbers to beat are 76.7 pt and 35.5 pt — a fix that does not move at least that much on each
  document cannot close it.

## Why this is worth a finding rather than a line in the report

`FIXER-BRIEF.md`'s register described the untried arm as "the empty surplus sheet ... `300` at 60 pt
had a second sheet with NO text block on it - a counter, not a sheet". That was true of `300` before
it was fixed. It is **not** true of the two refusals that remain at 2 pages under every arm tried so
far, and a run that goes looking for an empty sheet on them will not find one. The measured content
of each surplus page is above, so the next run starts from the band, not from a guess.
