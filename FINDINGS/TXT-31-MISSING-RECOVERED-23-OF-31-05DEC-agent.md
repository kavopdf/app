# 31 documents had no .txt; 23 of them were recoverable and are now present

The corpus has 244 PDFs. Only 213 had a `.txt`, and nothing anywhere said so - every .txt number
this pipeline prints was over 213 documents while claiming 244.

Converted the 31 that were missing on the current engine:

    done: 31 files, 0 failed
    .txt produced:        31
    .txt with content:    23
    .txt zero bytes:       8

The 23 are now in the corpus .txt store. Coverage is **236 of 244**, up from 213.

## The 8 that are still empty are the drawn-but-not-text defect, not unmeasurable documents

    hand-note-mixed-03      hand-note-plain-02     hand-note-ruled-01     hand-note-stamp-04
    scan-form-clean-05      scan-form-shadow-06    scan-receipt-07        scan-tilted-08

These are scans and handwriting: the page is an image, so there are no text runs to write. The
engine's OCR fallback is the path for them, and `ConvertAll` reports `images=0 imagesFailed=0
imagesRecovered=0` on them - meaning it did not see the page as an image to OCR at all.

That is a real defect with a known shape: the writer keeps only text blocks, so a page whose entire
content is drawn or scanned produces a zero-byte file and no error. Same class as `391_survey`'s
eight lost ticks.

## Why this matters more than it looks

Every percentage this pipeline reports for the .txt leg had a denominator of 213 while the corpus is
244. The 23 recovered documents now enter every measurement for the first time, so the clean count
will move - and it may move DOWN, because these documents have never been checked before. That is
not a regression; it is the first honest measurement of them.

## What is left

    the 8 scans  -> need the OCR fallback to fire; that is an engine change
    nothing else -> 236 of 244 have a .txt
