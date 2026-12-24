# 24 DEC (fixer) - ATTEMPT 3 on open:401_trifold_brochure: the natural line box clears 23_line_pitch in Google and holds LibreOffice; it does NOT close the row, and it is left as a patch because the gate wants a full-corpus measurement

Row: `open:401_trifold_brochure` (frozen Stage-B row, attempts 2 of 3 at entry).
HEAD at the time: engine `f909929be1cbc03c`.

## What the row looked like at HEAD

Google `benchmarks/gverify/401_trifold_brochure.json`: 35/42, failing
`04_chars_missing, 17_matched_runs, 18_displacement, 23_line_pitch, 45_char_accuracy,
59_shape_anchor, 60_text_column_right_edge`; `18_displacement` med_dy **74.9 pt**, worst **99.4**.
LibreOffice `benchmarks/gverify-lo/401_trifold_brochure.json`: 41/42, failing `18_displacement`.

## The construct

`-Dp2w.lineBox=natural` (patch `patches/24DEC-linebox-natural-attempt3-401-trifold.patch`):
write the face's natural box in `w:line` (`20 * 1.20 * size` twips, `lineRule` stays `exact`) and take
exactly that box out of `w:before`, so `before + line/20` is invariant. A reader that honours `exact`
lays the page it laid at HEAD; Google, which ignores `exact` and charges `before` on top of its own
box, stops over-advancing by `(r*size - hairline)` per line.

Attempts 2 and 3 of this row (23 Dec) refuted the same construct in two forms on LibreOffice: the
correction ADDED on page-first paragraphs (LO mean |dy| 2.80 vs HEAD 1.22) and added on every
paragraph (7.13). This attempt measures the SIGN: the correction is SUBTRACTED, and the flow/cell
site is passed to `spacing()` so a cell paragraph is never corrected.

## Measured, one document, both renderers, same build

| arm | Google | LO |
|---|---|---|
| HEAD | 35/42 | 41/42 |
| correction added, every flow paragraph | not measured | 39/42 - refuted |
| correction subtracted, every flow paragraph | 38/42, med_dy 8.8 | 40/42 - refuted (LO loses 59_shape_anchor) |
| correction subtracted, page-first only | **36/42**, med_dy **15.0** | **41/42** |
| no correction | 36/42, med_dy 15.0 | 41/42 |

The landed form of the arm is the page-first subtraction: Google **35/42 -> 36/42**, `23_line_pitch`
cleared (source 13.5, render 13.4), `18_displacement` med_dy **74.9 -> 15.0 pt** and worst
**99.4 -> 16.0**, LibreOffice **41/42 unchanged**.

## Why it is a patch and not a landed change

`regress.py --check` (the pre-commit gate) refuses it: the engine fingerprint moves, 242 of 244
Google results and 1 of 244 LibreOffice results carry the engine in the tree, and two documents
(`Prakashan_Print_Fidelity_Handbook`, `eq-matrix-05`) have no verdict on the bytes this build emits.
That is the gate working: an engine change needs the corpus re-measured, and 244 Google renders do
not fit this slot. The patch is committed, the engine is reverted, and the row is recorded.

## What the next run should do with it

The arm is opt-in (`-Dp2w.lineBox=natural`, default off) and the patch changes no default byte.
To land it: apply the patch, build, `corpus-slice.py`, `corpus-changed.py --record`,
`grestamp.py --stamp`, `score-slice.py`, `gverify.py --lo-stale`, then the Google leg for the moved
documents. The document that must not be allowed to lose a check is any that is clean at HEAD: the
construct lowers every line's declared box, so a document whose pitch is already tight is the risk.

The row is at its 3-attempt limit with this attempt; the document is still 6 checks from clean, so
the row closes by limit, not by a fix.
