# 18_displacement — 417_rotate180_and_mirrored: the rotated frame is NOT the cause

**01 Jan 2027, fixer slot 19:55, sub-agent `18_d417-frame-01`.** Read-only: nothing was modified.

417_rotate180_and_mirrored — the rotated/mirrored reading frame is NOT the cause

The census called this "steep per-line drift +12.35 pt/line, untouched by any attempt".
It is neither a line-order error nor a line-pitch error.

* The docx emits all four lines of each page **in the source's own reading order, at the
  source's own pitch**. Cumulative `w:before + w:line` = 62.00 / 102.00 / 120.00 / 138.00 pt
  against the source's own baselines (PyMuPDF) 61.89 / 101.89 / 119.89 / 137.89 — a constant
  **+0.11 pt**, not a drift.
* The step of **12.00 pt per line** is `1.1499 x 11 - 0.6485`: every one of the eight paragraphs
  is written `w:line="13" w:lineRule="exact"` (a 0.6485 pt hairline box) and Google ignores it,
  laying its own **1.1499 em Arial box** per line. The excess accumulates one box per line.
  The 16 pt heading adds one 13.06 pt step, which is what makes the slope read 12.35.
* The sign flip that looks like a frame failure is a **second, separate term**: page 2 = page 1
  minus **61.35 pt exactly** (14.42 -> -46.93, 27.48 -> -33.87, 39.48 -> -21.87, 51.47 -> -9.88).
  Google drops page 2's page-top `w:before="1227"`.
* No mirror geometry is involved: the document carries no `w:tbl`, no `w:drawing`, no
  `wp:anchor`, no `rotate`, no `flipV`, no `w:textDirection`. The mirror is `w:ind w:left` only.

**No construct.** The box-exact arm that would repair term 1 (`w:before = pitch - 1.1499*size`,
`w:line = 1.1499*size`) already exists and was already measured on 417: Google unchanged at
41/42, LibreOffice share@5 5.50 -> 13.06. Term 2 is unreachable in flow — a page-top gap written
as `w:before` is suppressed, and as a spacer Google charges it 12.65 pt under the same rule.
