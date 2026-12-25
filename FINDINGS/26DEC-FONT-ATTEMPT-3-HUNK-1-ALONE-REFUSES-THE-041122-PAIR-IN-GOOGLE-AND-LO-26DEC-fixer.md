# defect-group-big:font attempt 3/10 — hunk 1 alone (the glyph-field scaling) refuses the 041122 pair in Google AND LibreOffice

26 Dec 2026, fixer (owner of the pipeline). Stage B, frozen row `defect-group-big:font`
(own check `10_font_sizes`, 5 documents).

## What was left untried

`FINDINGS/22DEC-041122-THE-TEXT-IS-WRITTEN-AT-1PT-BECAUSE-Tf-IS-NOT-THE-SIZE-22DEC-relay.patch`
has three hunks: the glyph-field scaling (`if (g.size > 0f && g.sizePt >= 2f * g.size) g.size = g.sizePt;`),
a `drawnPt()` helper, and three emission sites in `runsOf`/`textOf`.

Attempt 2 (25 Dec) applied the emission half only (hunks 2 and 3, hunk 1 removed): Google flat-to-+1
on the pair, LibreOffice refusals 0 -> 2. Hunk 1 alone had never been measured.

## The attempt

One line added in `PdfToWord`'s glyph parse loop (after `g.size = tp.getFontSize() ...`), nothing else.
Built engine `dec7cec8506b7c36`, corpus converted 244/244 in 3.3 min.

`word/document.xml` against the manifest: **exactly 2 of 244 moved** —
`041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`.

### Google — both REFUSED

`gcheck.py --tag p2w-fonthunk1-25dec --suffix fonth1-26dec`, 2 of 2 measured, both refused:

    041122-Account_Opening_Form            rendered to 12 page(s), the source has 9
      page 10: 579 word(s) ...  page 11: 125 word(s) ...  page 12: 0 word(s)
    Account_Opening_Form_Fillable_filled   rendered to 12 page(s), the source has 9

Google page-count refusals go **0 -> 2**. Stage A forbids that outright.

### LibreOffice — both page_count_refused

| document | HEAD | hunk 1 |
|---|---:|---:|
| 041122-Account_Opening_Form | 29 / 47 | 29 / 47, `page_count_refused` |
| Account_Opening_Form_Fillable_filled | 28 / 47 | 27 / 47, `page_count_refused` |

041122 swaps four checks for four: gains `23_line_pitch`, `25_invisible_text`,
`34a_span_size_match`, `42_justification_edges`; loses `01_page_count`, `14_filled_shapes`,
`32_stroke_lines`, `55_orientation_mix`. LO refusals **0 -> 2**.

## Verdict

The whole 22DEC patch is not a page-fit lever at any dose: emission alone refuses LO (attempt 2),
field scaling alone refuses both renderers (this attempt). Reverted — `PdfToWord.java` and the four
store records restored from HEAD, engine rebuilt at `108b18688a15b3fc`, corpus reconverted 244/244,
`regress.py --check` PASS, Google 28 of 244, LibreOffice 75 of 244, refused 0/0.

Row is at 3 of 10 attempts. Do not rebuild either subset of this patch again.
