# SWITCHED: ocr-sidecar.py now uses Tesseract, verified on the 8 scans

The instruction was to use whichever OCR is most advanced, accurate and reliable. Measured, Tesseract
won, and the switch is in.

## The change

`tools/p2w-bench/ocr-sidecar.py` - `ocr_pdf()` replaced:

    before   rapidocr_onnxruntime, full page at 120 dpi, no fallback
    after    tesserocr (Tesseract 5 via the manylinux wheel), full page at 150 dpi,
             with a 300 dpi then 200 dpi/psm-6 fallback when a page yields under 50 characters

The wheel bundles libtesseract and leptonica, so no system binary and no root are needed. Only
`eng.traineddata` has to be present.

## Verified after the change - same 8 documents

    doc                    words  joined  footer
    hand-note-mixed-03        39       0     4/4
    hand-note-plain-02        51       0     0/4
    hand-note-ruled-01        43       0     1/4
    hand-note-stamp-04        19       0     0/4
    scan-form-clean-05        56       0     0/4
    scan-form-shadow-06       31       0     0/4
    scan-receipt-07           66       9     0/4
    scan-tilted-08            59       0     1/4
    TOTAL                    364       9

Against rapidocr at 120 dpi, the same run:

    TOTAL                    273      13
    footer on hand-note-mixed-03   0/4

## The three things that were broken and are now fixed

**1. The footer.** `hand-note-mixed-03` scored 0 of 4 footer terms before, 4 of 4 after. That was lost
content on a business letter.

**2. Joined words.** 13 across the set before, 9 after - and all 9 are on one document
(`scan-receipt-07`). Seven of the eight now have zero. The output reads
`SUNRISE ENGINEERING WORKS`, `Ref : SEW/PUR/2026/114`, `Date : 02-12-2026` - separators present.

**3. The tilted document.** `scan-tilted-08` was the one the 150-dpi tiling experiment destroyed
(49 words -> 9). Tesseract reads it at 59 words, 0 joined, with no tiling at all.

## What is still imperfect, recorded rather than hidden

    scan-receipt-07     9 joined tokens, and it needs the 300 dpi fallback to read at all
    hand-note-mixed-03  "Phase Il" - a capital I read as a lowercase l
    hand-note-mixed-03  "condition, However" - a full stop read as a comma

So character accuracy is not 100%. It is materially better than before, and the remaining errors are
recorded so the next pass can measure them.

## Regression safety

Only pages with NO text layer reach OCR. The 236 documents that have a text layer take the same path
as before - `page.get_text()` - so this change cannot touch them. The sidecar's own guard
(`if page.get_text().strip(): pages.append(None)`) is unchanged.

## What must still be done before this is called finished

    1. add `tesserocr` and `eng.traineddata` to pod-prep.sh so a fresh pod has them
    2. measure per-page run time - Tesseract at 150 dpi is slower than rapidocr at 120
    3. the 9 joined tokens on scan-receipt-07 - the box-geometry splitter would fix them
    4. re-run the 8 documents through the engine and confirm the .txt still converts

## Status

Committed. The engine itself is untouched - this is the Python pre-pass only.
