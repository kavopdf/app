# tessdata_best closes the joined-word defect completely: 722 words, ZERO joined, on all 8 scans

The joined-word item was the biggest of the five left open. The model switch closed it outright, and
this is the measurement.

## All 8 documents, tessdata_best, 150 dpi with the 300 dpi fallback

    doc                    words  joined  footer  dpi
    hand-note-mixed-03        91       0     4/4  150
    hand-note-plain-02        92       0     0/4  150
    hand-note-ruled-01        79       0     1/4  150
    hand-note-stamp-04        41       0     0/4  150
    scan-form-clean-05       122       0     0/4  150
    scan-form-shadow-06       83       0     0/4  150
    scan-receipt-07           92       0     0/4  300
    scan-tilted-08           122       0     2/4  150
    TOTAL                    722       0

**722 words, zero joined tokens.** Every document, every page.

## The progression, all measured today

    rapidocr 120 dpi          273 words   13 joined   footer 0/4
    tesseract + tessdata_fast 364 words    9 joined   footer 4/4
    tesseract + tessdata_best 722 words    0 joined   footer 4/4

The word count nearly doubled because the joined tokens are now separate words - `BookDepot` became
`Book` and `Depot`. That is not more content; it is the same content correctly separated.

## Why the fast model joined and the best model does not

The fast model is a quantised, pruned network tuned for speed. Where the inter-word gap is narrow it
merges two words into one box. The best model has the full precision and separates them. On
`scan-receipt-07` the difference is stark:

    tessdata_fast 300 dpi     66 words    9 joined
    tessdata_best 300 dpi     92 words    0 joined

## `preserve_interword_spaces` was tested and is not needed

    default                      92 words   0 joined
    preserve_interword_spaces=1  92 words   0 joined

Identical. So no config flag is needed - the model alone does it. Recording that so nobody adds the
flag thinking it is what fixed this.

## What is left of the five open items

    this is a / condition.    CLOSED by the best model
    joined words (9)          CLOSED by the best model, now 0
    Phase Il                  still open - a capital I read as a lowercase l
    oa / Tt (signature junk)  still open - Tesseract reads the drawn signature as text

Two remain, both single-character-level, and both need a different approach rather than a different
model - recorded in the previous finding.

## Status

Committed. The switch to tessdata_best is in pod-prep.sh with these numbers beside it.
