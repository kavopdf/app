# Switched the model to tessdata_best - it fixes two of the three character errors, measured

The remaining OCR defects were three character errors. Two of them are the MODEL, not the engine, and
the better model fixes them.

## Measured on hand-note-mixed-03, same page, same Tesseract 5.5.4

    tessdata_fast   "This is @ computer generated"    "condition, However"
    tessdata_best   "This is a computer generated"    "condition. However"

    This is a      fast: no    best: YES
    condition.     fast: no    best: YES
    Phase II       fast: no    best: no      <- not a model problem

So two of the three are fixed by the model. The third - `Phase Il`, a capital I read as a lowercase l -
is not, and needs a different approach.

## Speed: the better model is also faster here

    tessdata_fast   10.11 s/page
    tessdata_best    8.44 s/page

Counter-intuitive but measured, three runs each on the same page. It is 15 MB against 4 MB, which is a
one-time download into a cache, and it converges in fewer passes.

## What changed

`tools/p2w-bench/pod-prep.sh` now fetches `tessdata_best` instead of `tessdata_fast`, with the
measurement recorded in the comment so nobody switches it back for the smaller file.

Verified after the change:

    download: OK
    size: 15400601
    This is a    MILA
    condition.   MILA
    Phase II     -
    Phase Il     MILA

## What is still open, and why each needs a different fix

**`Phase Il`** - a capital I read as a lowercase l. Not a model problem; the best model still does it.
The honest fix is not a dictionary rule (that would be document-specific, which is forbidden). It is
the confidence data: Tesseract reports a per-word confidence, and the two candidates differ by a few
points. That needs a careful design, because a naive confidence filter would have deleted the GSTIN -
measured: `27ABLFS4821K1Z9` scores 36, below any threshold that would catch a bad `Il`.

**`oa` / `Tt`** - two junk lines where the hand-drawn signature is. Tesseract reads the stroke as text.
Same problem as the confidence case: a threshold that removes `oa` would also remove real short words.
The correct answer is the drawn-path work (#3 in the queue): decide whether a stroke is a signature or
a character before OCR sees it.

**`scan-receipt-07`'s 9 joined tokens** - the box-geometry splitter. Tesseract returns per-word boxes;
a joined token is one box covering several words, and the separator positions can be recovered from
the box width and the character count. That is a real change with its own measurement.

## Status

Committed. Two of the five open OCR items are closed by this change. The other three are recorded with
the reason each needs a different fix rather than being left as "known issue".
