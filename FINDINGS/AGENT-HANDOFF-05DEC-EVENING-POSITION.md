# Handoff: the position work, what is proved, what is left

Everything below is measured, not proposed. Read this before touching the .txt writer.

## PROVED: the position defect is word-gap collapse

Hand check of ten words on `406_passport_mrz_page`: nine exact, one off by a column. The position
probe (`tools/p2w-bench/txt-position.py`) is therefore VALIDATED - its 212-of-213 failure was real.

The drift has one shape. The first word of a line is exact; every word after it sits further left,
and the error grows along the line:

    REPUBLIC  x=40.0   expected 11   actual 11   +0
    OF        x=98.5   expected 27   actual 20   -7
    INDIA     x=117.3  expected 33   actual 23  -10

The same page's MRZ lines are monospace with no wide gaps, and they are EXACT (x=44.0 -> 12, got
12, twice). Same page, same ruler, same writer. So the ruler is right and the GAP HANDLING is wrong.

Scale on that one document: **93.85% of words displaced, median 12 columns**, worst phrases 17-22
columns from where the page drew them.

## Where the fix is, and where it is NOT

`PdfToWord.textOf()` line ~4669 has `sb.append(' ');` - ONE space for every gap, whatever the gap
was. Replacing it with `round(gap / cell)` spaces was PATCHED, BUILT AND TESTED, and the output did
not change: `REPUBLIC OF INDIA` still came out with single spaces.

**So `textOf()` is not the path that builds those lines.** `txtTextOf()` returns `line.text`
unchanged for any non-dingbat font, so `line.text` is built elsewhere. Finding that place is the
first job - do not re-patch `textOf`, it was tried and it is a no-op for this document.

`PdfToWord.java:1550` has `line.text = textOf(rest);` which is one site, but there are other
assignments (`this.text = text`, line 382, line 2123). One of those is the live path.

## What the fix must do

A gap wider than one character becomes MORE THAN ONE SPACE - `round(gap / (0.6 * size))` spaces,
minimum one. The grid already knows every word's column; the loss happens when consecutive words are
joined with a single separator instead of being placed at their own columns.

## PROVED: column interleaving is G545, and three fixes failed

`pageOrderByColumn`'s guard `if (rightParas < 3) return natural;` is what blocks
`journal-2col-with-footnotes` - instrumented, it reports `G545 rp=2`. The page has 20 right-column
baselines but the engine groups them into only 2 paragraphs.

Three attempts, all failed, all reverted:

    A1  prose test on the right column          fixed 66_two_col, journal-2col unchanged
    A2  paragraph count -> line count           BROKE 66_two_col, journal-2col unchanged
    A3  isColumnMajor test at G545              BROKE 66_two_col again, journal-2col unchanged

`journal-2col` never changed in any of them. That means the REORDER ITSELF does not produce
column-major output - no guard is blocking it. `hoistLastPara` was instrumented and is NOT the
re-sorter; it receives interleaving, it does not create it.

Next: instrument `return out` in `pageOrderByColumn` - print the `out` list's line xs and compare
with the `Piece` list. If `out` is column-major and the .txt is not, the fault is downstream. If
`out` is interleaved, the fault is in `sideLines` or in how `Piece` splits a paragraph's lines.

## PROVED: 23 documents had no .txt at all and now do

Coverage went from 213 to **236 of 244**. The 8 still empty are scans and handwriting:
`hand-note-mixed-03`, `hand-note-plain-02`, `hand-note-ruled-01`, `hand-note-stamp-04`,
`scan-form-clean-05`, `scan-form-shadow-06`, `scan-receipt-07`, `scan-tilted-08`.

`ConvertAll` reports `images=0 imagesFailed=0 imagesRecovered=0` on all eight - it never saw the page
as an image to OCR. The engine's OCR fallback exists and is not firing.

## Also proved: drawn-but-not-text content is dropped entirely

`391_survey_questionnaire_grid` draws 8 ticked checkboxes. The .txt has 0 tick symbols, and the PDF
has 0 tick characters and 0 annotations - the ticks are VECTOR PATHS. Eight survey answers are lost.
Same class as the 8 zero-byte documents: a page whose meaning is drawn rather than typed arrives
empty, with no error.

## Rules that still hold

No engine change lands without a full-corpus regression. Three engine changes are pending and all
three need it: the gap fix, the G545 reorder, and drawn-mark capture. None fits a 300-second call.
Do them one at a time, measure the whole corpus, then commit.
