# 18_displacement is a TABLE ROW-PITCH DRIFT in Google, not a clipped line box

**04 Dec 2026, fixer slot 09:59 IST. Measured on Google exports, not LibreOffice.**

## What the previous run's lead predicted, and what the measurement says

The 03 Dec census handed this run a mechanism: 2,038 of 2,243 text paragraphs carry a
CLIPPED EXACT LINE BOX (`w:spacing w:line` of 9-13 tw under 8-13 pt text, the vertical
offset carried in `w:before`), and the hypothesis was that Google draws the baseline at a
different place inside that box, so every line lands off by `(ascent - 0.069) * size` —
a CONSTANT offset per line with the pitch preserved.

That model is refuted by the render. Three documents that fail `18_displacement` and
nothing else were staged, converted in Google and exported, and the displacement was
measured against the source by an independent script (PyMuPDF line pairing, not
`verify_google.py`'s own matcher):

| document | med_dy | n_out / runs | budget | dy at top of page | dy at bottom |
|---|---:|---:|---:|---:|---:|
| `303_discharge_summary` | +1.8 | 17 / 45 | 3 | +0.3 | +5.9 |
| `320_balance_sheet_statutory` | +10.1 | 62 / 73 | 4 | +0.2 | +20.9 |
| `341_shipping_manifest` | -5.8 | 273 / 304 | 16 | +0.3 (title), -13.0 (first row) | -1.5 |

The displacement is **not constant**. It is a RAMP in page position: near zero at the top
of the block and growing monotonically downward. A constant baseline-in-box offset cannot
do that; a per-line ADVANCE error must.

Measured directly, as source pitch against render pitch on neighbouring lines:

| document | size | source pitch | render pitch | drift per line |
|---|---:|---:|---:|---:|
| `303_discharge_summary` | 8.0 pt | 15.00 | 15.75 | +0.75 |
| `320_balance_sheet_statutory` | 7.5 pt | 14.00 | 15.00 | +1.00 |
| `341_shipping_manifest` | 6.0 pt | 13.00 | 13.50 | +0.50 |

In all three the drifting lines are TABLE ROWS, and the source pitch is exactly the
`w:trHeight` the engine wrote (341: 260 tw = 13.0 pt; 320: 280 tw = 14.0 pt; 303: 300 tw
= 15.0 pt). The drift is in the ROW HEIGHT Google renders, not in the paragraph inside it.

## Two probes that refute the obvious knobs

`341_shipping_manifest` carries 25 rows at `w:trHeight 260 hRule="atLeast"`, one line per
cell, `w:before="165" w:line="9" exact`. Two variants were built from its own `.docx`,
uploaded, converted in Google and exported:

| arm | change | rendered row pitch |
|---|---|---:|
| control | none | 13.5 (alternating 13 / 14) |
| A | `w:trHeight` 260 -> 250 | **13.5, unchanged** |
| B | cell `w:before` 165 -> 150 | **13.5, unchanged** |

Neither knob moves the rendered row height. So the row height Google produces here is
neither the declared `trHeight` nor the cell paragraph's declared pitch — it is a function
of the cell's CONTENT, and the content is not being changed by either construct.

## What this means for the next run

- The `18_displacement` population is not one mechanism. Three documents with one check
  left have three different shapes: a ramp inside a table (all three measured here), and
  the census's constant offset (which these documents do not show).
- A fix aimed at `w:line` will not move `303`, `320` or `341`: their drift is in the row.
- The row height is content-driven in Google and inert to `trHeight` and `w:before` at the
  values tried. The next experiment is the CELL MARGIN and the row's border: the rendered
  row is `trHeight + 0.5` on 341 and `trHeight + 1.0` on 320, and both tables carry
  `insideH` borders at `sz=3` (0.375 pt). `w:tblCellMar` is the next knob to try, on the
  same one-document, one-variable probe.

## Reproduce

    python3 tools/p2w-bench/gverify.py --stage 341_shipping_manifest
    # upload /scratch/output/341_shipping_manifest.docx, copy as a Google Doc, export PDF
    python3 tools/p2w-bench/verify_google.py /scratch/work/p2w/corpus/341_shipping_manifest.pdf \
        <export>.pdf --docx /scratch/work/p2w/out/341_shipping_manifest.docx
