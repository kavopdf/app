# 29 Dec — the Arial auto line box in TABLE CELLS, and the w:sz probe

Two measured attempts this run, both reverted. Engine stays `3fd8de454c1d069e`; Google clean 36 of
244, LibreOffice clean 77 of 244, refusals 0 on both, snapshot CLEAR (Stage C).

## Attempt 61 — the Arial auto line box in table cells (engine, 41 documents moved)

The arm attempt 60 landed reaches FLOW paragraphs only: the two cell call sites of
`DocxWriter.spacing()` pass `autoCellBoxes()` (LINE_MODE == 2, off) and never `arialAutoFace()`.
But the table is where 18_displacement lives. 46 of the 48 documents whose ONLY failing Google check
is 18_displacement carry cell paragraphs whose `w:spacing` is an exact hairline — purchase-order's
6.5 pt cells are `w:before="186" w:line="10" w:lineRule="exact"`, a 9.8 pt pitch. Google ignores
lineRule="exact" and lays its own 1.15 em box PLUS `w:before` on top (16.8 pt), so every cell line
is ~7 pt too tall and the drift compounds down the table (purchase-order out_runs: dy 12 pt at row 6
to 105 pt at the last row).

The arm: `arialAutoCell(face, size)` = `arialAutoOn() && LINE_MODE == 0 && docSourcePages == 1 &&
size > 0 && arialFamily(faceName(face))`, used at both cell `spacing()` call sites. No anchor-free
restriction (the 46 carry page-anchored shapes; a measurement, not a claim). Size floor dropped for
cells — the cell population is 6-8 pt, below the flow arm's 9.5 pt floor (a first build with the
9.5 pt floor moved exactly 1 document).

Engine `0c308fdf91228329`, 41 of 244 `word/document.xml` moved, all one-sheet Arial table documents
(28 of them solo-18). Measured both renderers on all 41:

| | result |
|---|---|
| Google | **0 gained, 0 clean, 1 LOST** — `600_reviewed_invoice_with_annotations` gained `59_shape_anchor` |
| LibreOffice | 1 lost (`23_timetable_grid_txtpos` 47 -> 46), 2 gained (`80_gstin_pan_cin_ifsc_table` 41 -> 42, `gst-invoice-with-qr-code` 43 -> 44) |

The magnitude DID fall where the arm fired:

| document | med_dy | worst_dy | n_out |
|---|---:|---:|---:|
| purchase-order | 9.6 -> **3.1** | 105.4 -> **14.3** | 99 -> 75 |
| eway-bill | 27.1 -> **14.1** | 162.1 -> 170.0 | 115 |
| table-with-merged-cells | 15.5 -> **10.9** | 20.5 -> 15.0 | 82 |
| electricity-bill | 11.5 -> 11.7 | 65.2 -> 57.4 | 118 |

**REVERTED**: no document became clean and one got worse. What it proves: the cell line box IS part
of the 18_displacement mechanism, and after it the residual on the solo-18 tables is the ruled-row
0.75 pt sub-class (purchase-order worst 14.3 pt = ~19 ruled rows x 0.75).

## Attempt 62 — the w:sz border-width probe (byte arm, 1 document, refuted)

The record names `w:sz` as the one variable of the ruled-row construct never varied in Google
(25DEC-THE-BELOW-BUCKET-IS-REAL-AND-CLEARS-NOTHING-25DEC-fixer.md; row-pitch-constructs-23DEC).
Byte arm on the HEAD `341_shipping_manifest.docx` (25 rows, `w:trHeight 260 atLeast`,
`w:tblBorders sz=3`): every `w:sz` 3 -> 6 and 3 -> 1, one Google render each through gcheck
(releases `p2w-sz6-29dec`, `p2w-sz1-29dec`; suffixes `sz6probe`, `sz1probe`).

    sz=1 : med_dy 20.8  worst_dy 328.3  n_out 274   46/47  18_displacement
    sz=3 : med_dy 20.8  worst_dy 328.3  n_out 274   46/47  18_displacement   (HEAD)
    sz=6 : med_dy 20.8  worst_dy 328.3  n_out 274   46/47  18_displacement

**REFUTED**: Google's 0.75 pt per-ruled-row charge does not depend on the rule's width. `w:sz` is
out of the construct. The record for 341 was restored to HEAD after the probe (`git checkout`).

## What is left, from the record

The 29 Nov "net-of-rule-and-fill" construct (`18-DISPLACEMENT-RULED-PERROW-BORDER-29NOV.md`) is
the only ruled-row arm with measured Google wins still unlanded: `303_discharge_summary` and
`342_packing_list` 47/47, `320` med +7.2 -> +3.2, nothing probed worse; its own file says the gate
`pitchBinds && rowParts == 1 && !t.hasParas()` left 4 of 9 probed documents unengaged and the other
20 need "a fill per paragraph, not per cell". Next lever: widen that gate, rebuild, full convert,
`regress.py --check`.
