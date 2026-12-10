# THE PAGE-COUNT CLASS IS THE FOOTER PARAGRAPH, AND A REAL FOOTER PART CLOSES IT

**10 Dec 2026, relay.** Hard rule 0 read `refused 2` on engine `1adc038aedfa2e32`, so this run took
page-count rows and nothing else. Five rows were re-measured through Google Drive; all five are still
refused, and on all five the ONLY thing on page 2 is the running foot. The cause is measured below,
and the fix is measured on one document — but it could not be landed: **this pod has no JVM**
(`verify_requirements` says `binary:java` unavailable, `binary:javac` unavailable), so no engine change
could be built, converted or regressed. The patch is in `PATCHES/10DEC-FOOTER-AS-A-REAL-FOOTER-PART.patch`.

## What was measured

Five page-count rows, one Drive round trip each (stage → upload → create as a Google Doc → download
the PDF → `gverify.py --collect`), all on engine `1adc038aedfa2e32`:

    01_stamp_rotated_15deg_upright   REFUSED 2 pages (source 1)  page 2: 13 words = the foot line
    02_stamp_rotated_15deg_upleft    REFUSED 2 pages (source 1)  page 2: 13 words = the foot line
    04_stamp_180deg_upside_down      REFUSED 2 pages (source 1)  page 2: 13 words = the foot line
    07_stamp_over_table              REFUSED 2 pages (source 1)  page 2: 10 words = the foot line
    08_two_overlapping_stamps        REFUSED 2 pages (source 1)  page 2: 11 words = the foot line

Not one of them is a stamp defect. The stamp renders on page 1; what spills is the footer.

## Where the height goes — measured line by line, source against Google

`01_stamp_rotated_15deg_upright`, source page 1 against the Google export, same rows:

    BILL TO / SHIP TO block    source 200.8 → 259.3 (5 lines, 11.7 pt pitch)
                               Google 207.0 → 300.8 (5 lines, ~20 pt pitch)      +41.5 pt
    invoice rows (6)           source 301.0 → 369.0 (17.0 pt pitch)
                               Google 357.6 → 449.8 (22.8 pt pitch)              +35.4 pt
    "Authorised Signatory"     source 530.8      Google 609.2                    +78.4 pt

22.8 pt per row against a declared `w:trHeight="340"` (17.0 pt) and a cell paragraph of
`w:before="262" w:line="12" w:lineRule="exact"`. 262 tw = 13.1 pt, and 13.1 + the natural line of an
8.5 pt Times New Roman (≈9.7 pt) = **22.8 pt — the number Google lays.** Google ignores
`lineRule="exact"` inside a table cell and lays the paragraph's natural line on top of `w:before`; the
engine's model charges the hairline (0.6 pt) instead. That is the same "Google charges both" defect
`DocxWriter.spacing()` already documents for flow paragraphs, and it is still open for cells.

So the body is 78.4 pt taller in Google than the model says. The foot line is a BODY paragraph whose
`w:before="5174"` (258.7 pt) is the page's own gap between the last body line (539.7 pt) and the foot
(798.8 pt). After the drift the body ends at ~620 pt, leaving 222 pt on the sheet, and 258.7 pt of
space-before does not fit — Google moves the paragraph to page 2. LibreOffice lets the space-before
overflow, which is why the LibreOffice leg has always been 1 page and the gate never saw this.

## The fix, measured on `01_stamp_rotated_15deg_upright`

Emit the foot-band line as a real footer part instead of a trailing body paragraph: move the paragraph
into `word/footer1.xml`, add the `footerReference` to `sectPr`, and set the section's `w:footer`
distance to `pageHeight − (footBottomY)`. The distance is what keeps LibreOffice's position exactly
where it was — the paragraph is placed by the section, not by a space-before that can overflow.

    LibreOffice   share5 4.05 -> 4.05 (identical), max_pt 10.08 -> 10.08, 1 page
                  foot line at y 797.1-808.1 (source 798.8-807.6)
    Google        1 page (was 2), foot line at y 795.2-808.0 (source 798.8-807.6)
                  verdict 36/42 instead of page_count_refused - it leaves the refused class

The 6 remaining Google failures on that document are the known separate classes and not this one:
`04_chars_missing` (the stamp's text sits in a floating text box Google does not read — 35 chars),
`35_rotation` (Google drops the shape's rotation), `23_line_pitch` (17.0 → 20.2, the cell line above),
`18_displacement`, `13_text_colours`, `59_shape_anchor`.

## Why it is a patch and not a commit

No `java` and no `javac` in this pod. The corpus in `/scratch/work/p2w` is the build the 06:1x run
stamped, so it can be measured but not rebuilt. An engine change that cannot be converted over the
corpus and cannot be put through `regress.py --check` is not a landing — it is a guess with a diff.
The patch carries the exact code shape and the numbers above; the next run with a JVM builds it,
converts all 244, and lands it only if `regress.py --check` is clean and the Google page count holds.

## What the next run should do

1. `bash tools/install-gate.sh`, then land `PATCHES/10DEC-FOOTER-AS-A-REAL-FOOTER-PART.patch`.
2. Convert the corpus. The change touches only documents whose last body paragraph is in the foot band
   (y > 0.90 × page height) — on this engine that is the single-page refused class.
3. `regress.py --check` must pass; then re-measure the refused documents in Google, footer ones first.
4. The cell-line drift (+5.8 pt/row) is the second lever and is separate: `w:before + natural line` is
   what Google lays in a cell, and no scoped construct for it has been measured yet.
