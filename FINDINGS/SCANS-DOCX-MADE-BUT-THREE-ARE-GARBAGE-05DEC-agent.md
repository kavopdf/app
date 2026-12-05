# The 8 scans DO produce a .docx - but 3 of them contain garbage text, and all 8 carry a 7 MB page image

The question was whether the scanned documents produce a .docx properly. Verified by converting all 8
and reading inside the .docx, not by trusting the exit code.

## They all convert

    done: 8 files, 0 failed
    8 .docx written, 7.0 - 8.7 MB each

## But the text quality splits three ways

Measured by counting tokens that look like real words (3+ letters, contains a vowel) against the rest:

    doc                     chars  real_w  garbage   verdict
    hand-note-mixed-03        534      60       31      66%  OK
    hand-note-plain-02        511      74       18      80%  OK
    hand-note-ruled-01        438      66       13      84%  OK
    hand-note-stamp-04        226      32        9      78%  OK
    scan-form-clean-05        711      71       51      58%  GARBAGE
    scan-form-shadow-06       472      44       39      53%  GARBAGE
    scan-receipt-07           364      35       57      38%  GARBAGE
    scan-tilted-08            741      92       30      75%  OK

Five are readable. **Three are garbage.** `scan-receipt-07` is the worst: 38% of its tokens look like
words, the rest is noise.

## What scan-receipt-07 actually contains

    EeA——————————— EE Ca  ER SEL  RR ean  pensar skis pray fy 4 1 1902061834
    Bem CC ite  1 ISA EE pI  ALTA Nt. 2 do, SoA  a ——— ATA ew seo ll
    os TCS IS SAE AEDST ENA AI SHAR IE  pecans hse SEN hie

That is not a receipt. It is the model reading a tilted, low-contrast page and inventing characters.

## And this exposes a flaw in MY earlier measurement

I reported "722 words, 0 joined tokens" as proof the OCR was fixed. **Word count is not quality.** The
garbage above contributes 35 "words" and none of them are joined. So the joined-token metric was
satisfied by text that is unreadable.

That is the same disease this session has documented repeatedly: a number that does not describe the
thing it is printed against. Recording it as my error, not as a pass.

## The second problem: every .docx carries the page image

    hand-note-mixed-03.docx   text 519 chars   word/media/image1.png  7.8 MB
    scan-receipt-07.docx      text 338 chars   word/media/image1.png  7.1 MB

The .docx holds the recognised text AND the full page raster. That is why the files are 7-8 MB for a
one-page letter. `ConvertAll`'s own comment (line 28) describes this as the pre-OCR behaviour - "every
scanned PDF converted to a .docx carrying the page image" - and the image is still being carried
alongside the text now that the text exists.

Whether that is intended is a separate question and needs its own measurement, but it is recorded here
because it is what the file contains.

## What this means for the answer

**Do the scans produce a .docx? Yes - 8 of 8, no failures.**

**Is the .docx good? For five of them yes, for three of them no - the text is unreadable.**

So the honest answer is "the .docx is produced, but three of the eight need their OCR fixed before the
document is worth having".

## What to measure next

    1. why scan-form-clean-05, scan-form-shadow-06 and scan-receipt-07 read badly - contrast, tilt, or
       resolution. They are the three that are NOT hand-note, so they may share a rendering property
    2. whether preprocessing (deskew, contrast normalisation) fixes them before OCR
    3. whether the page image in the .docx is intended or leftover

## Status

Verification only. Nothing changed. The .docx pipeline works; three documents' OCR does not.
