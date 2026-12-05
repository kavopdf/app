# All 8 documents measured on words AND joined tokens: 150-strip helps 6, destroys 1, so it cannot go in

This is the measurement the previous finding said was needed before any change. It settles it.

## The table

    doc                    120 full (words / joined)   150 x 3 strips (words / joined)
    hand-note-mixed-03     25w 2j                       28w 1j     better
    hand-note-plain-02     49w 1j                       43w 0j     fewer words, no joins
    hand-note-ruled-01     41w 1j                       42w 0j     better
    hand-note-stamp-04     25w 1j                       27w 0j     better
    scan-form-clean-05     32w 2j                       26w 3j     worse
    scan-form-shadow-06    32w 3j                       35w 1j     better
    scan-receipt-07        20w 0j                       18w 0j     equal, slightly fewer
    scan-tilted-08         49w 3j                        9w 6j     CATASTROPHIC

## The one that kills it

`scan-tilted-08`: **49 words become 9.** Forty words of content disappear. The document is tilted, and
splitting it into three horizontal strips at 150 DPI appears to lose most of each strip - the tilt
means each strip cuts across lines rather than along them.

So the change that recovers the footer on `hand-note-mixed-03` (0/4 -> 4/4 terms) deletes 82% of the
words on `scan-tilted-08`.

That is the exact trade the user's own rule forbids: "kuch delete bhi nahi karenge". A footer recovered
on one document is not worth forty words lost on another.

## What the measurement actually shows

    joined tokens     better on 5 of 8, worse on 2, equal on 1
    word count        better on 3, worse on 4, equal on 1
    worst case        49 words -> 9 words

So 150-strip is not a general improvement. It is a partial improvement with one catastrophic failure,
and the failure is on the document whose geometry (tilt) the tiling does not respect.

## The conclusion

**150-strip cannot be adopted.** Neither can 120 as it stands, because it loses the footer. The tool
needs a third thing, not a choice between these two:

    1. keep the full-page render (it respects tilt and keeps words separate)
    2. add a SECOND pass over the bottom strip only, at higher DPI, to recover small footer text
    3. add the box-geometry word splitter so merged words are separated

Step 2 is what the earlier test accidentally proved works: a bottom strip at higher DPI is a small
image, so it fits in memory where a full page at that DPI does not, and it does not disturb the body.

Step 1 stays because the full page is the only setting that survived the tilted document.

## Status

Nothing changed. Six findings today on the OCR path, and the honest result is that the current
implementation has two real defects - a lost footer and 2.3% merged words - and neither of the two
settings available fixes both. The next change must add a bottom-strip pass and a word splitter, and
be measured on all 8 documents including the tilted one.
