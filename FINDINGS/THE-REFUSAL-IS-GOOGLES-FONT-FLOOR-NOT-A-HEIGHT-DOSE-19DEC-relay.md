# THE REFUSAL IS GOOGLE'S FONT-SIZE FLOOR, NOT A HEIGHT DOSE

19 Dec 2026, relay slot (04:13 IST). Stage A. Google refused **3 of 244**, LibreOffice **0 of 244**
before this run and after it. Nothing was landed. What this run produced is the measurement that
closes the height-arm family and names the construct that can actually clear the class.

The previous finding (`THE-LAST-PAGE-IS-COLUMN-GEOMETRY-NOT-THE-ROW-STAIRCASE-19DEC-fixer.md`)
asked the next run to prove its attribution rather than build on it. This run proved something
upstream of it, and it changes which quantity the work is about.

## The measurement: same bytes, two sizes

`041122-Account_Opening_Form` at HEAD, exported from Google, page 4, the same document LibreOffice
renders locally. Every line below is the same `.docx`:

    LibreOffice   font size 1.00 pt   'Nomination under section 45ZA...'  x1 = 77.8   17 lines to y=264.5
    Google Docs   font size 2.25 pt   'Nomination under section 45ZA...'  x1 = 140.3  17 lines to y=503.7

The document declares `w:sz 2` (1 pt) on **1,445 runs**; 40,143 of its 50,206 characters are at 1 pt
against a source drawn at 6 pt (the `TextPosition.getFontSize()` vs `getYScale()` bug the last run
located at `PdfToWord:2231`). LibreOffice honours 1 pt. **Google Docs does not lay text below
2.25 pt: it clamps the declaration up.** The text is 1.80x wider, every cell wraps taller, and every
page that was fitted at 1 pt overflows.

The clamp is exact, measured across five builds that differ ONLY in `w:sz` (all `2` -> N):

    declared    Google renders   Google pages   LibreOffice pages   source
    1.0 pt      2.25 pt                 12                9              9
    2.0 pt      2.25 pt                 10               10              9
    2.5 pt      2.50 pt                 10               10              9
    4.0 pt      4.00 pt                 13               10              9
    6.0 pt      6.00 pt                 15               12              9

Two things fall out of that table and neither was in the repo before:

1. **The page count is U-shaped in the emitted size, with its minimum at 2.0-2.5 pt, and the minimum
   is 10 in both renderers.** No size reaches the source's 9. So the size is not the whole defect and
   a size dose cannot clear the refusal - but it is the reason the two renderers disagree at HEAD.
2. **At 2.0-2.5 pt the two renderers AGREE.** Measured on the twin as well:
   `Account_Opening_Form_Fillable_filled` 2.0 pt -> Google 10, LibreOffice 10; 2.5 pt -> 10, 10. At
   HEAD's 1 pt that document is Google 12, LibreOffice 9.

## What the residual sheet is, at the size where the renderers agree

At 2 pt both renderers give 10 and both spend the surplus sheet in the same place: section 7
(`FORM NO.60`, table `@400`, 24 rows). LibreOffice at 2 pt ends page 7 at **834.9** of 841.9 pt and
pushes the last row onto page 8, which carries **one word**. The table's content is ~104 pt taller
than the sheet at that size - not 8.6 pt.

That kills the row-staircase arm a second time, independently of the 19 Dec corpus measurement:
`w:trHeight` here is `hRule="atLeast"` on all 88 rows, so the rows are **content-floored** and
lowering the declaration changes nothing. Built and measured: `w:trHeight := 15*round(v/15) - 8` on
all 88 rows at 2 pt - **LibreOffice still 10**, the same page, the same one-word sheet. The lattice
can only shorten a declaration the content already exceeds.

## Why nothing was landed

The size alone is a regression on the LO leg and clears nothing on Google:

    HEAD             Google 12 (refused)   LibreOffice  9 (clean)
    2.0 pt           Google 10 (refused)   LibreOffice 10 (refused)   <- LO 0 -> 3 refusals

Google at 10 is still not 9, so the refusal does not clear, and three documents that were clean in
LibreOffice become refused. `regress.py` would refuse it and it should.

## What is NOT this defect

`Prakashan_Print_Fidelity_Handbook` (Google 11, LibreOffice 10) has only **36 runs at 1 pt** of 1,319
- its sizes are 6-10 pt - and its two renderers disagree at those sizes. So the clamp explains the
two Account forms and not the handbook; and **LibreOffice is not a general proxy for Google**: on
Prakashan, at normal sizes, LO 10 against Google 11.

## The construct that can clear the class

Not a height. Not a size. **The true drawn size (`getYScale`) and a table whose content fits the
sheet at that size, in the same change.** At 2 pt the residual sheet is the FORM NO.60 table's content
height, and at 6 pt - the source's own size - both renderers overflow badly (15 / 12), so the columns
do not hold the source's text at the source's size. The last run measured the same thing from the
other end (`Google 12 -> 29, LibreOffice 9 -> 23` with the true sizes) and concluded the two fixes
must arrive together. This run confirms it with a size curve in both renderers and locates the
residual sheet.

**A free instrument for that work, with its limit stated.** On the two Account forms, at 2.0-2.5 pt,
LibreOffice's page count equals Google's on the same build, so geometry work on those documents can be
iterated locally for nothing instead of at ~1,000 Drive calls a corpus. It is not a proxy in general
(Prakashan, above), so it must be re-confirmed per document before it is trusted.

## Numbers this run measured, for the record

    HEAD control, Google, one fresh Drive name:  041122 = 12 pages   (store also says 12, want 9)
    041122 sz2/sz4/sz5/sz8/sz12 in Google:       12 / 10 / 10 / 13 / 15
    041122 sz2/sz3/sz4/sz5/sz6/sz8/sz10/sz12 in LibreOffice: 9 / 10 / 10 / 10 / 10 / 10 / 10 / 12
    Fillable sz4 / sz5:                          Google 10 / 10   LibreOffice 10 / 10
    rendered size in the Google export:          sz2 -> 2.25 pt, sz4 -> 2.25 pt, sz5 -> 2.50 pt,
                                                 sz8 -> 4.00 pt, sz12 -> 6.00 pt
