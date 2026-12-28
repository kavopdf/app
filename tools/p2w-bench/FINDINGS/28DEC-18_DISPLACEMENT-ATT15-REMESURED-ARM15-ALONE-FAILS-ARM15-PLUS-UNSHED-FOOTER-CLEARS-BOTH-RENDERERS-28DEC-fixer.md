# 18_displacement attempt 44 (re-measure of 22 Dec attempt 15 on engine 2adf93eb9e144e04) — arm 15 alone still fails; arm 15 + the un-shaved footer gap clears the document on BOTH renderers

**28 Dec 2026, fixer slot `:50`, Stage C** (snapshot CLEAR, Google refused 0 of 244, LibreOffice
refused 0 of 244; Google clean 30 of 244, LibreOffice clean 75 of 244). Engine in the tree
`2adf93eb9e144e04`, **unchanged by this run**. Every number below came out of a live Google Docs
render through `gcheck.py` (release → Drive → export → `gverify.collect`) and, for the LO leg,
`soffice --headless` + `verify_google.py`.

## 1. Arm 15 re-measured alone: it removes the drift and clears nothing

Byte edit on the HEAD `.docx` of `table-with-no-header-row` (release `p2w-att15-28dec`, suffix
`att15-28dec`): `w:tblBorders/w:insideH` → `val="none"`, every cell's last paragraph in every row
but the last gets `<w:pBdr><w:bottom w:val="single" w:sz="4" w:color="9B9B9B"/></w:pBdr>`, and the
empty spacer above the table `w:before 172 -> 55`.

    HEAD   46/47  fail 18_displacement  n_out 196  med_dy 11.1  worst_dy 371.7
    arm 15 46/47  fail 18_displacement  n_out   4  med_dy -1.2  worst_dy 216.1

The drift and the table-top offset are both gone (the 22 Dec finding reproduced to the digit on
today's engine). The check still fails on its **tail clause**: `worst_over_tolerance 96.46` — the
four remaining out-runs are the page footer, at dy −216.07.

Same arm on five more solo-18 ruled-table documents (release `p2w-att15b-28dec`, suffix
`att15b-28dec`): `365_recipe_card`, `29_dot_leaders_txtpos`, `73_marksheet_subject_marks_grade`,
`16_right_aligned_amounts_txtpos`, `22_invoice_four_columns_txtpos` — **n_out and med_dy identical
to HEAD on all five**, and `402_calendar_month_grid` **loses 59_shape_anchor** (46/47 → 45/47).
So the arm is a regression on one document and a gain on none. Recorded as attempt 44
(`reverted`, 0 of 244 moved); the class is back at 44 attempts and SKIPPED.

## 2. The footer gap is the whole of the remaining −216 pt, and the shave is what put it there

`DocxWriter.java:2932` FOOTERGAP, with `-Dp2w.debugFlow -Dp2w.debugBudget` on this document:

    BUDGET written=16310 flow=16590 extra=1003 pinned=228 cellGrow=4264 budget=16836
    FOOTGATE grow=4264 pinned=1086 footBottomPt=816.47 autoTw=16480 budget=16836
    FOOTERGAP grow=4264 gave=4264 auto=12216 budget=16836

The engine charges `cellGrowTw` 4264 tw (26 rows × 164 tw of Google cell line box) and shaves all
of it out of the footer's `w:before`, leaving 98. Measured in Google by byte-editing only that
value (release `p2w-unshave-28dec`, suffix `unshave-28dec`):

    w:before 98   (HEAD, shaved)   footer dy -191.5
    w:before 4362 (un-shaved)      footer dy  +21.7   page still 1 page, n_out unchanged 196

The shave of 4264 tw is 213.2 pt and −191.5 → +21.7 is exactly 213.2 pt. The un-shaved gap is
21.7 pt too low, so the correct shave for this document is ~434 tw, not 4264.

## 3. Arm 15 + the un-shaved footer gap: 47/47 in Google AND 47/47 in LibreOffice

Release `p2w-att15d-28dec`, suffix `att15d-28dec` (both edits, nothing else):

    GOOGLE 47/47 PASS  pages 1  n_out 0  med_dy -1.2
    LIBRE  47/47 PASS  n_out 2 of budget 11  worst_pt 2.47  med_dy -0.0   (soffice, same docx)

`table-with-no-header-row` is clean on both renderers with this pair of byte edits. Neither half
does it alone (arm 15 alone: 46/47 both; un-shaved alone: 46/47 Google, 196 out-runs).

LO's passing window for the footer `w:before` is about **4322–4500 tw** (4320 fails at −4.57,
4411 passes, 4500 passes, 3928 fails at 24.17 pt high). 4362 sits inside it.

## 4. Why it is not landed in the engine this run

Two engine changes are needed and neither is a one-liner:

1. `insideH` → per-cell `w:pBdr/w:bottom` (the table writer, `DocxWriter.tbl`), which on this
   evidence also **loses 59_shape_anchor on 402_calendar_month_grid** and changes no other
   measured document — so it may not land alone.
2. The FOOTERGAP shave must stop taking 4264 tw here. `cellGrowPinnedTw` is 1086 (25.5 % of the
   charge), the real Google growth is ~434 tw, and the SHAVECAP branch at :2904 does not fire
   because it tests the strict complement (`pinned*4 < grow`; 4344 ≥ 4264). A shave of the pinned
   amount (1086) or of the band bound (508) puts the footer at −32.6 / −3.7 pt and **outside**
   LO's 4322–4500 window; only "no shave" passes both. No construct-based condition that skips
   this document and keeps the four landed FOOTERGAP wins (320 pinned 52 %, 341 38 %, 360 84 %,
   390 57 %) was found or measured this run.

Both edits are recorded here with their exact bytes and their measured verdicts, so the next run
can implement them in the engine and measure the moved set.

## 5. Restored

All measurement stores are back at HEAD (`benchmarks/gverify`, `benchmarks/gverify-lo`), the
corpus build is unchanged (engine `2adf93eb9e144e04`), and no engine file differs from HEAD.
