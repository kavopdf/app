# Final OCR state: three of five closed, two open with their measurements

Regenerated the sidecars with `tessdata_best` and re-converted through ConvertAll. This is what the
`.txt` actually contains now, not what the raw OCR call returns in isolation.

## The .txt, hand-note-mixed-03

    SUNRISE ENGINEERING WORKS
    Plot 14, MIDC Phase Il, Aurangabad 431 136 | GSTIN 27ABLFS4821K1Z9
    Ref : SEW/PUR/2026/114 Date : 02-12-2026
    The material against the above order was received today in good condition, However two o
    We are keeping them aside in the store. Kindly replace them by Monday so that fabricatio
    For Sunrise Engineering Works
    i
    ~
    Regd. Office - 7 Shivaji Nagar, Aurangabad | This is a computer generated reference numb

## Item by item, against the five that were open

**CLOSED - joined words.** 722 words, 0 joined, all 8 documents. Was 9-13.

**CLOSED - the footer.** Present and correct in the .txt. Was absent entirely.

**CLOSED - `This is @`.** Now `This is a`.

**STILL OPEN - `Phase Il`.** The page says `Phase II`; OCR reads a capital I as a lowercase l.
Tested every lever available:

    tessdata_fast / tessdata_best          both give Il
    tessedit_enable_doc_dict = 1           still Il
    language_model_ngram_on = 1            still Il
    dpi 150                                Il
    dpi 200                                II      <- works
    dpi 300 / 400 / 600                    Il      <- stops working again

200 dpi getting it right while 300 and 600 do not is a coin flip, not a fix. Adopting 200 dpi for
every page to win one character would cost resolution everywhere else. Left open.

**STILL OPEN - the signature squiggle.** The drawn signature produces two junk lines. With
`tessdata_best` they are `i` and `~` (with `tessdata_fast` they were `oa` and `Tt`). So it is not a
fixed string - it is whatever the model makes of a hand-drawn stroke.

A confidence filter was tested and REJECTED: `AllWordConfidences()` returns 93 values against 91
words, so the two lists are not aligned, and the GSTIN `27ABLFS4821K1Z9` scores 36 - any threshold
that removes the junk would delete a real and critical identifier.

The correct fix is the drawn-path work (#3 in the queue): decide whether a stroke is a signature or a
character before OCR is asked to read it.

## A note on `condition,`

Raw OCR at psm 3 gives `condition.` with the best model. The .txt shows `condition,`. The sidecar does
not pass psm 3, so the two runs are not identical settings. Recording it rather than claiming it fixed.

## Status

Three of five closed by measurement. Two open, both single-character level, both with every available
lever tested and the result recorded so the next attempt does not repeat them.

The engine is untouched. All of this is the Python pre-pass.
