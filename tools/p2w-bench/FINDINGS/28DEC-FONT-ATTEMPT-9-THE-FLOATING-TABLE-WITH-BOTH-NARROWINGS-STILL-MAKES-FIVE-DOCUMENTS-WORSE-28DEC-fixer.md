# 28 DEC — `defect-group-big:font` attempt 9/10: the floating table (`w:tblpPr`) WITH BOTH named narrowings still makes five documents worse

Fixer slot, 28 Dec 2026 (claimed 04:22 IST). Stage B, frozen row `defect-group-big:font`,
ledger **8 -> 9 of 10**. Outcome: **reverted**.
Tree at HEAD engine `04d72245eaacb503`. Before: Google clean 30 of 244, LO 75, refused 0/0.

## The arm (the one untried narrowing the 27/28 Dec audits named)

The 21 Dec wholesale swap (`DocxWriter.anchorTable()`, never committed — the change was reverted
before the commit) moved 26 of 244 and measured **WORSE 7 / BETTER 1 / SAME 18** on the LibreOffice
leg. Its finding named two narrowings it could not try:

1. **widen the cell** so the line cannot wrap at a box narrower than the substituted face;
2. **convert only where the page has room below the box**.

This attempt rebuilt `anchorTable()` from that finding and applied both:

* `DocxWriter.tableEligible(ctx, b, yTopPt, hPt)` — upright only (`!b.rotated && b.angle == 0`),
  not inside a table cell (`!ctx.inColumn`), one floating table per page (`ctx.pageTableSeq`,
  reset in the per-page reset block), and the box must end above the foot band
  (`yTopPt + hPt <= FOOT_BAND_FRACTION * pageHeightPt`, 0.90). `-Dp2w.txbxTable=0` switches it off.
* `DocxWriter.anchorTable(...)` — `<w:tbl><w:tblPr><w:tblpPr ... vertAnchor="page" horzAnchor="page"
  tblpX/tblpY>` (schema order: tblpPr before tblW; tblCellMar after tblLayout), nil borders,
  fixed layout, one cell, the line as its `<w:p>`, and a one-twip carrier paragraph after the table
  (LibreOffice drops a floating table that is the last block in the body).
* **cell width** = `max(boxWidth, chars * size * 0.60 + 2 * size)` — the character-count estimate
  of the line, not the box's 12 % slack.

Reached from `anchorBox` (the text-box path), not from `anchor()`.

## The measurement

Built engine `5f9792da8c20cae5`; corpus 244/244 converted (3.9 min); `docx-moved.py`: **31 of 244**
`word/document.xml` moved, **25** floating tables written.

LibreOffice `share@5` for all 31 moved documents (`p2w.measure_doc`, before = `benchmarks/RANKING.csv`):

| verdict | | document | before | after | delta |
|:--|--:|:--|--:|--:|--:|
| **WORSE** | +3.73 | `20_numbered_list_separate_column_txtpos` | 0.02 | **3.75** | +3.73 |
| **WORSE** | +3.25 | `69_two_col_legal_numbered_clauses` | 17.71 | **20.96** | +3.25 |
| **WORSE** | +0.88 | `eq-inline-01` | 33.09 | **33.97** | +0.88 |
| **WORSE** | +0.46 | `policy-2col-spanning-section-heading` | 6.38 | **6.84** | +0.46 |
| **WORSE** | +0.08 | `eq-matrix-05` | 33.40 | **33.48** | +0.08 |
| BETTER | | — | | | |
| SAME | 0.00 | 26 documents | | | |

**WORSE 5, BETTER 0, SAME 26.** No page was added (`pages_ours == pages_src` on all 31).

## Why it failed, and what the widening proved

The widening **did not change the outcome**: `20_numbered_list_separate_column_txtpos` emits a
486 pt wide floating table (`tblW 9728`) holding "I have read and understood the above terms and
conditions and accept them in full." at `tblpY 12625` (631 pt on an 842 pt page) and still lands at
**exactly** the 21 Dec number, 0.02 -> 3.75. So the drift is not a wrapped line: it is the floating
table as a **block in the body flow**, as the 21 Dec finding itself said. The "room below the box"
test at the 0.90 foot band did not exclude it (631 pt < 758 pt).

## Reverted

Engine back to `04d72245eaacb503`; corpus reconverted 244/244; `regress.py --check` PASS;
`gverify.py --report`: Google clean 30 of 244, LibreOffice 75, refused 0/0.

## What is left on this row

`defect-group-big:font` is **9 of 10**. Every construct named in the 27/28 Dec audits has now been
measured: the txbx hoist (10/10, skipped), every construct on the anchor, the duplicate text layer
(attempt 8), the floating table wholesale (21 Dec) and now with both narrowings (this attempt).
The only formally untried remnant is the drawn-size + page re-fit combination on the two Account
forms (attempts 2/3 refused the emission half on page count) — one attempt left, and it is
attempt-limit work.
