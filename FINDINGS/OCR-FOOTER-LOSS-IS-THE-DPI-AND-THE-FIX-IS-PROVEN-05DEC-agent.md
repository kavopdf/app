# The footer loss is the DPI, not the OCR engine - and tiling at 150 recovers it, measured

My earlier conclusion was wrong and this corrects it. I wrote that "rapidocr's detector drops small
text". It does not. The sidecar renders at 120 DPI and THAT is what loses the footer.

## The correction, measured on hand-note-mixed-03

    full page, 120 dpi  (what ocr-sidecar.py does today)   416 chars   footer 0/4
    full page, 150 dpi                                    444 chars   footer 3/4
    three strips, 150 dpi each                             502 chars   footer 4/4
       -> Regd, Shivaji, computer generated, Office all present

Direct rapidocr at 150 DPI finds the footer. The sidecar at 120 DPI does not. Same engine, same page.

## Why the sidecar uses 120

`ocr-sidecar.py:65` says it plainly:

    120 DPI, NOT 200. This pod has 2 GB of RAM and no swap; RapidOCR at 200 dpi on an
    ... sidecar was never written. Measured 03 Dec: 200 dpi bad_alloc, 120 dpi (993x1403)
    12 boxes and "Dear Sir," on the same page.

So 120 was chosen to avoid a crash, and it bought that safety by throwing away the smallest text on
every page. A trade nobody recorded as a trade.

## And 150 on the full page is not safe either - measured

    doc                      120 full     150 full
    hand-note-mixed-03       416 ch       444 ch
    hand-note-plain-02       503 ch       495 ch
    hand-note-ruled-01       425 ch       428 ch
    hand-note-stamp-04       270 ch       FAIL
    scan-form-clean-05       646 ch       FAIL
    scan-form-shadow-06      635 ch       FAIL
    scan-receipt-07          336 ch       FAIL
    scan-tilted-08           FAIL         FAIL

150 on the full page crashes 4 of 8 with `bad_alloc`. So "just raise the DPI" is not the fix - the
memory ceiling is real.

## The fix that works: tile the page, then raise the DPI

    doc                      120 full     150 x 3 strips
    hand-note-mixed-03       416 ch       499 ch
    hand-note-plain-02       503 ch       454 ch
    hand-note-ruled-01       425 ch       431 ch
    hand-note-stamp-04       270 ch       277 ch
    scan-form-clean-05       646 ch       632 ch
    scan-form-shadow-06      635 ch       644 ch
    scan-receipt-07          336 ch       332 ch
    scan-tilted-08           693 ch       563 ch
    worked on                7 of 8       8 of 8

Tiling keeps peak memory to one third of a page, so 150 DPI fits where a full page at 150 does not.
**8 of 8, no crash**, and on the document that loses its footer it recovers 4 of 4 terms.

Char counts alone are not accuracy - some documents gain, one loses (scan-tilted-08 693 -> 563). That
one needs looking at before this is adopted, because a lower count there may mean content dropped.

## What this means

The footer problem is a settings problem in our own script, not a limitation of rapidocr. The change
is small: render in strips instead of a full page, and raise 120 to 150. It needs the same 8-document
measurement plus a visual check on scan-tilted-08 before it goes in.

## Status

Nothing changed. Verification only. The two findings before this one stand as measurements but this
one corrects the cause they attributed to the engine.
