# Every scanned .docx contains the OCR text AND the page image, and they collide

Nine scanned documents were converted with the latest engine and rendered, then compared against the
original page by eye. The result is worse than the text-quality numbers suggested.

## What the .docx actually contains

    hand-note-mixed-03.docx   519 chars of text + word/media/image1.png (7.8 MB)
    scan-receipt-07.docx      338 chars of text + word/media/image1.png (7.1 MB)

The recognised text is laid out as ordinary paragraphs at the top of the page, and the full-page raster
is placed after it. In the render the two overlap: the text runs across the top of the image, and the
image's own lettering shows through underneath.

So the .docx is not "the page, with text behind it". It is **the text block, plus the page picture
dropped below it, with the two occupying the same vertical space.**

## Seen in the render, hand-note-mixed-03

Original: a clean letter - heading, address line, ref/date, three body paragraphs, signature.

.docx: the OCR text printed as flat paragraphs across the top ("SUNRISE ENGINEERING WORKS / Plot 14,
MIDC Phase II... / The material against the above order was received today..."), the page image placed
underneath starting at the same height, and the image's own heading "SUNRISE ENGINEERING WORKS" showing
THROUGH the text. The footer line sits in the middle of the page where the text block ends.

## Seen in the render, scan-receipt-07

Original: a clean medical receipt - SHREE SAI MEDICAL, Bill No 4471, Paracetamol 500mg 2 x 42.00,
TOTAL Rs 461.00.

.docx: seventeen lines of garbage above the image ("EeA——————————— EE Ca / ER SEL / RR ean pensar skis
pray fy 4 1 1902061834"), then the receipt image. The receipt is legible only because the image is
there; the text above it is noise.

## Two separate defects, both real

**1. The text and the image occupy the same space.** Whatever the intent - text for editing, image for
fidelity - placing both without one displacing the other produces a document that is worse than either
alone.

**2. The OCR text is garbage on 4 of the 9.** scan-receipt-07 reads 38-44% real words; the receipt
clearly says "Paracetamol 500mg 2 x 42.00" and the OCR produced "pensar skis pray fy 4 1".

## Why the text-quality table understated this

A character count cannot see layout. `hand-note-mixed-03` scored 64% "OK" on real-word share, and its
.docx is still unreadable because the text sits on top of the image. The number described the words,
not the document.

## What a correct .docx for a scanned page should be

One of these, decided deliberately, not both at once:

    text only        the OCR text laid out to match the page, no image
    image only       the page picture, for a scan where OCR is not trustworthy
    text + image     only if the text is positioned in a separate region, or the image is a background
                     with the text sized to sit inside it

The current output is none of these.

## Status

Verification only. Nothing changed. The 9 originals and the 9 generated .docx are delivered together so
the difference can be seen directly.
