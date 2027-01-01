# ATTEMPT 115 — ARIAL / TIMES NEW ROMAN / COURIER NEW IN THE CELL FACE-BOX ARM. REFUTED: 0 CLEAN GAINED, 2 CHECKS LOST, 17 OF 21 DOCUMENTS WORSE IN LIBREOFFICE.

**Verdict in one line:** the arm does what it was built to do — it rewrites the hairline cell
paragraph `w:before`/`w:line` to the face's box while keeping `before + line == pitch` to the twip
— and it lowers Google displacement on 12 of the 21 documents it moves, but it gains **0 clean
documents**, **loses 2 checks** (one document worse in Google) and makes **17 of 21 documents worse
in LibreOffice**. Reverted; engine, corpus and store are back on HEAD 84eaae32edcc7944.

---

## 0. What was built

`DocxWriter.boxExactCellEm` (the cell face-box arm landed by attempt 69, DejaVu only, 9.5 pt cap,
hairline cells only) gained the three substituted faces at the em values `boxExactExactEm` already
carries (attempt 81):

    else if ("Arial".equals(fn) || "Times New Roman".equals(fn)) rg = 1.1499f;
    else if ("Courier New".equals(fn)) rg = 1.1328f;

Same `CELLBOX_MAX_PT = 9.5` cap, same `lineTw > 0.5 * boxTw` hairline test, same `cellBoxSpacing`
(`before = pitch - round(em*size*20)`, `before + line == pitch`). Patch saved at
`PATCHES/01JAN-ATT115-CELL-FACE-BOX-REFUTED-01JAN-fixer.patch`.

Engine `4034b593022b3923`, 244/244 converted (1.9 min), **21 of 244 `word/document.xml` moved**
(benchmarks/DOCX-CHANGED.json).

## 1. Measurement

All 21 moved documents measured in **Google** (release `p2w-att115-cellface-01jan`, renders in
`/scratch/work/renders115`, every verdict written by `gverify.py --collect` so it carries
`displacement`) and in **LibreOffice** (`measure-parallel.py --only <the 21>`, records in
`p2w/dist2`).

### Google — 0 clean gained, 0 clean lost, 2 checks lost

    Google clean  47 -> 47 of 244
    Google refused 0 -> 0
    checks gained 4, checks lost 2

Gained: `59_shape_anchor` on bank-statement-5-pages, form16-part-b,
table-across-page-break-repeated-header; `23_line_pitch` on 600_reviewed_invoice_with_annotations.
Lost: `59_shape_anchor` on 600_reviewed_invoice_with_annotations; `23_line_pitch` on
balance-sheet-and-profit-loss (46/47 -> 45/47, the one document that is worse in Google).

Nine of the 45 one-check documents were among the 21 (`balance-sheet-and-profit-loss`,
`electricity-bill`, `eway-bill`, `gst-invoice-3line-items`, `insurance-policy-schedule`,
`purchase-order`, `salary-slip-corporate`, `table-with-merged-cells`,
`two-tables-stacked-with-no-gap`). **None of them went clean.**

### The displacement did move the right way — and it is not enough

    purchase-order             med_dy  9.6 ->  3.1   worst 105.4 ->  14.3
    table-with-rotated-header  med_dy 16.7 ->  9.2   worst  37.9 ->  30.3
    two-tables-stacked         med_dy 14.5 ->  9.3   worst  50.5 ->  17.3
    23_timetable_grid_txtpos   med_dy 21.7 -> 12.4   worst  61.7 ->  15.1
    insurance-policy-schedule  med_dy 19.0 -> 11.4   worst  93.8 ->  51.5
    gst-invoice-3line-items    med_dy 23.7 -> 16.5   worst  98.3 ->  91.1
    boq-tender-bill-of-quantities med_dy 16.7 -> 10.4
    mutual-fund-statement      med_dy 10.1 ->  3.4
    table-with-merged-cells    med_dy 15.5 -> 10.9
    eway-bill                  med_dy 27.1 -> 22.0

but `balance-sheet-and-profit-loss` went the other way (med_dy -11.9 -> -17.5, worse) and every
one of the nine still sits above the check's tolerance. The residual on these documents is a block
offset **above** the table (median 12.1 pt at the top-most displaced row, sub-agent measurement of
01 Jan), which a per-cell correction of ~0.85 pt/row cannot close.

### LibreOffice — the arm is NOT neutral, 17 of 21 are worse

`before + line == pitch` keeps the *advance* identical, but under `w:lineRule="exact"` LibreOffice
places the baseline at the ascent inside the line box, so moving 156 tw from `w:before` into
`w:line` moves the cell's text inside the same row. share@5px, before -> after:

    23_timetable_grid_txtpos   10.51 -> 13.70      form16-part-b            3.74 -> 10.75
    electricity-bill           28.83 -> 36.30      insurance-policy-schedule 3.65 ->  8.63
    mutual-fund-statement      19.50 -> 34.80      purchase-order          18.44 -> 29.94
    gst-invoice-3line-items    13.32 -> 17.89      boq-tender-bill-of-quantities 2.01 -> 2.61
    gst-invoice-multipage-item-table 28.55 -> 29.91  property-tax-receipt 32.49 -> 33.74
    ... 17 of 21 above the 0.05 threshold; the 4 that hold are 600 (-0.50),
    itr-computation (-0.96), salary-slip-corporate (-0.06), two-tables-stacked (-0.11).

So even if the Google leg had been clean, `regress.py --check` would have refused it on the
LibreOffice leg.

## 2. What this proves about the construct

* The `before+line == pitch` invariant does **not** make the arm LO-neutral when it moves a large
  amount of the pitch out of `w:before` and into `w:line` (156 tw here against 12 tw at HEAD). The
  DejaVu arm (attempt 69) only survived because its hairline cells were already mostly `w:before`
  small. **Any widening of this arm must be measured on the LO leg, not argued from the invariant.**
* The Google gain from the arm is real but small: +0.85 pt per row on the documents it touches,
  against a 9-15 pt block offset that sits above the table. **18_displacement's residual on the 45
  one-check documents is not the cell line box.**
* Next: attack the block offset above the table (the space between the paragraph before the table
  and the table's first row), not the in-cell pitch.

## 3. State left behind

Engine, corpus, `benchmarks/gverify/*`, `benchmarks/gverify-lo/*`, `benchmarks/DOCX-CHANGED.json`,
`benchmarks/DOCX-HASHES.json`, `benchmarks/STATE.json` all reverted to HEAD `84eaae32edcc7944`.
Release `p2w-att115-cellface-01jan` and `/scratch/work/renders115` are kept as the measurement
record (never deleted).
