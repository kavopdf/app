# The position defect is WORD-GAP COLLAPSE, and the probe is now validated

The position probe was marked "not validated" because it failed 212 of 213 documents. A hand check
of ten words on `406_passport_mrz_page` settles it: **the probe is right, and the corpus really is
displaced.**

## The hand check

    word          x     expected col   actual col   diff
    REPUBLIC      40.0       11            11        +0
    PASSPORT      40.0       11            11        +0
    PHOTOGRAPH    83.9       23            23        +0
    Surname      190.0       53            53        +0
    RAO          190.0       53            53        +0
    Given        380.0      106           106        +0
    names        399.3      111           112        +1
    ANANYA       380.0      106           106        +0
    Nationality  190.0       53            53        +0
    Z4471820     190.0       53            53        +0

Nine of ten exact, one off by a single column. The probe measures what it claims to measure.

## And the drift has one shape: words collapse toward the left within a line

    line 0:  REPUBLIC  x=40.0   expected 11   actual 11   diff  +0
             OF        x=98.5   expected 27   actual 20   diff  -7
             INDIA     x=117.3  expected 33   actual 23   diff -10

The first word of the line is exact. Every word after it sits further left than the page drew it,
and the error grows along the line. That is **inter-word gap collapse**: the page draws a wide gap
between `REPUBLIC` and `OF`, the .txt collapses it to one space, and everything after it shifts
left by the gap it lost.

## Proof that it is the gap and not the ruler

The MRZ lines of the same page are monospace with no wide gaps, and they are EXACT:

    P<INDRAO<<ANANYA   x=44.0   expected 12   actual 12   diff +0
    Z44718204IND9007   x=44.0   expected 12   actual 12   diff +0

Same page, same ruler, same writer. Where the page's spacing matches the monospace cell, the writer
is perfect. Where the page has wider gaps, the writer loses them. So the ruler is right and the gap
handling is wrong.

## The scale of it

`406_passport_mrz_page`, a document the user's own screenshot shows as broadly correct:

    93.85% of words displaced, median 12 columns

Worst offenders are whole phrases pushed 17-22 columns from where they were drawn:

    line    exp 37  got 59   d 22
    this    exp 34  got 54   d 20
    below   exp 29  got 48   d 19
    Republic exp 30 got 48   d 18

## What this means

This is the user's exact complaint - "idhar udhar displacement" - and it is one mechanism, not many.
A word that is 22 columns from where the page drew it is not a rounding difference; it is in a
different part of the line.

The fix is in the writer's line assembly: a gap wider than one character must become MORE THAN ONE
SPACE, not one space. The grid already knows each word's column - the loss happens when consecutive
words are joined with a single separator instead of being placed at their own columns.

## Probe status: VALIDATED

The 212-of-213 failure was real, not a ruler artefact. The probe may now be used as a check. Its
threshold needs one calibration pass - a flat 3-column bound flags `names` at +1 as fine and `OF` at
-7 as displaced, which is correct, so the flat bound is the right one after all; the proportional
tolerance added earlier should be removed.

## The fix was attempted twice and produced NO output change - here is exactly how far it got

The defect is proved (above). The fix is not done, and these are the two attempts, both reverted:

    A1  textOf()'s `sb.append(' ')` -> round(gap/cell) spaces    output UNCHANGED
    A2  same, re-applied and verified present in the file        output UNCHANGED

Both builds succeeded, both were confirmed in the file by grep, and `406_passport_mrz_page` line 0
still came out `REPUBLIC OF INDIA` with single spaces at columns 11, 20, 23 - identical to the
tree's own engine.

## What was measured about the call path

    textOf() IS called on this document            93 calls (instrumented)
    but no call carried the text "REPUBLIC"        instrumented per-glyph, nothing matched

So the body line is built from individual glyphs, and `textOf` runs 93 times without producing that
line's text. Either the body line does not go through `textOf` at all, or it goes through it and is
then overwritten.

The body text is collected by `GlyphCollector extends PDFTextStripper` (PdfToWord.java:1983) and
`processTextPosition` (line 2189) - so the glyph stream is PDFBox's, not a hand-built one.

The four `line.text = textOf(...)` sites are 3887, 4154, 4279, 4356. One of them is live for the
body and the instrumented run did not identify which.

## The precise next step

Put the same instrumentation on each of the four `textOf` call sites separately - print a site
number - and run `406_passport_mrz_page`. The site that prints while the line contains REPUBLIC is
the live one. Patch the space emission THERE, not in `textOf` itself.

That is a ten-minute instrumented run, and it ends the guessing. Do not re-patch `textOf` - two
attempts, both no-ops.

## Where the body line is built - narrowed, and one contradiction left open

By structure, the body path is `PdfToWord.java:4154`:

    for (List<Glyph> segment : segments) {
        ...
        Line line = new Line();
        line.glyphs.addAll(segment);
        line.text = textOf(segment);      <- 4154
        line.x = segment.get(0).x;

and `stampLineOf` (3887) is stamps only, so it is not the body.

But instrumenting `textOf` itself and printing every glyph's text showed **93 calls and not one
carrying the string "REPUBLIC"**, on `406_passport_mrz_page`. A per-glyph print would have shown
`[REPUBLIC OF INDIA@40]` if that line had reached it.

So one of these is true, and this turn did not settle which:

    1. the passport's body lines do not go through textOf at all, and 4154 serves some other path
    2. the debug property did not reach the JVM in that run (it did print 93 lines, so it did)

The 93 calls are real, so `textOf` runs - it just never sees this document's body text.

## Do not repeat these

    patching textOf's sb.append(' ')          two attempts, both no-ops, both reverted
    instrumenting by line number                line numbers shift as soon as you insert

## The cheap test that ends it

Put the print INSIDE the 4154 loop, not inside textOf:

    for (List<Glyph> segment : segments) {
        if (System.getProperty("p2w.site") != null)
            System.err.println("[4154] " + segment.size() + " " + segment.get(0).text);

Run `406_passport_mrz_page`. If `[4154]` lines appear carrying REPUBLIC, the body path is confirmed
and the gap fix belongs in `textOf` after all - which would mean the two earlier attempts failed for
a reason still unseen, most likely that the whole phrase arrives as ONE glyph whose internal spaces
are never seen by the gap logic.

If `[4154]` never carries REPUBLIC, the body comes from a third place and the search continues from
`p.lines.add(t)` at 4469 and `p.lines.add(tt)` at 5672.

That is one instrumented run and it is the whole remaining question.

## THE ROOT CAUSE IS THE RULER, NOT THE GAP - measured, and it changes the whole diagnosis

The gap fix was applied a third time, this time correctly and with the `!endsWithSpace` guard
removed so a wide gap after a space glyph would still be honoured. Build succeeded, ran
`406_passport_mrz_page`, and the output was UNCHANGED: REPUBLIC 11, OF 20, INDIA 23.

So the gap was never wide. Measuring the actual glyph advances settles it:

    REPUBLIC   x=40.0   x1=95.0   width=55.0   8 chars -> 6.88 pt per character
    OF         x=98.5   x1=113.8  width=15.3
    INDIA      x=117.3  x1=149.2  width=31.9
    PASSPORT   x=40.0   x1=82.0   width=42.0

    the writer's ruler:  0.6 x 6 pt  =  3.60 pt per character

**The page advances 6.88 pt per character. The writer uses 3.60.** The .txt packs characters at
almost half the page's width, so every character after the first sits left of where it was drawn,
and the error compounds along the line. That is exactly the observed drift: REPUBLIC exact (it
starts the line), OF 7 columns left, INDIA 10 columns left.

`gap` between REPUBLIC and OF is 98.5 - 95.0 = 3.5 pt, which is under one cell - so no gap logic
could ever have fixed this. Three attempts at the gap were chasing the wrong quantity.

## Why the MRZ lines are exact while the body drifts

The MRZ is monospace at a size where 0.6 em happens to equal the real advance. The body is drawn at
a larger size, and `documentCharWidth()` picks ONE dominant size for the whole document, so the
ruler is right for whichever size won the weighting and wrong for every other size on the page.

## What this means for the user's requirement

"Har cheez apni exact position par" is **not achievable with one character width per document** when
the document draws text at more than one size. The .txt format has one ruler; a page has many.

The honest options, in order of cost:

    1. Per-LINE ruler: each line is padded using its own size. A line's column then means "cells at
       this line's own width", which is what a reader of the .txt actually sees. Cheapest and it
       fixes the drift for every mixed-size document.
    2. Per-RUN ruler inside a line: exact, but a line then has no single column grid and the row
       assembler breaks.
    3. Accept one ruler and state it: the .txt is a reflow, not a facsimile. This is what the tool
       does today, silently.

Option 1 is the one that matches the user's requirement without breaking the row model.

## Status

Third gap attempt reverted. The tree is at HEAD. This file now records that the gap hypothesis was
WRONG and the ruler is the cause - do not spend another attempt on `textOf`'s space emission.
