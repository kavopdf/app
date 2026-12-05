# Scanned .docx - problem log from the user's screenshots

The user is sending the .docx and the original PDF, one document at a time. Every problem is recorded
here as it is seen, including small ones. When all have been collected:

    small / immediately fixable   -> fixed here, with the fix measured
    everything else               -> handed to the fixer with this log

## Documents under review

    hand-note-mixed-03
    hand-note-plain-02
    hand-note-ruled-01
    hand-note-stamp-04
    scan-form-clean-05
    scan-form-shadow-06
    scan-receipt-07
    scan-tilted-08
    15_stamp_on_scanned_page

## Problems found so far

### P1 - the OCR text and the page image occupy the same space  [CONFIRMED]

Every scanned .docx contains the recognised text as ordinary paragraphs at the top of the page AND the
full-page raster placed after it. In the render the two overlap: the text runs across the top of the
image and the image's own lettering shows through underneath.

Seen on hand-note-mixed-03: "SUNRISE ENGINEERING WORKS" appears twice, once from the text and once from
the image, on top of each other. The footer line lands in the middle of the page where the text block
ends.

This is the largest defect and it makes every scanned .docx unusable as a document.

### P2 - OCR text is garbage on 4 of 9  [CONFIRMED]

    scan-form-clean-05         55% real words
    scan-form-shadow-06        51%
    scan-receipt-07            44%
    15_stamp_on_scanned_page   50%

scan-receipt-07 reads "pensar skis pray fy 4 1 1902061834" where the receipt says
"Paracetamol 500mg 2 x 42.00".

### P3 - every .docx carries a 7-8 MB page image  [CONFIRMED]

A one-page letter becomes a 7.8 MB .docx because the full-page PNG travels inside it.

### P4 - "Phase Il" on hand-note-mixed-03  [CONFIRMED]

The page says "Phase II"; the OCR reads a capital I as a lowercase l. Every lever tested - both models,
dictionary flags, five DPI levels. 200 dpi gets it right while 300 and 600 do not, so it is a coin flip.

### P5 - signature squiggle becomes junk text  [CONFIRMED]

hand-note-mixed-03 emits two junk lines ("i" and "~") where the hand-drawn signature is. Tesseract reads
the stroke as characters.

## Still to be reviewed

The screenshots for the remaining documents will be added below as they arrive.

## Placeholder for the rest

(awaiting screenshots)
