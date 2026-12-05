# THE COLUMN FIX, MEASURED ON ALL 244 - it does not land yet, and here is exactly why

Written 05 Dec by the fixer run that applied it. The patch in
`FINDINGS/TXT-COLUMN-REORDER-FIXED-05DEC-agent.patch` was applied to HEAD, built, and converted over
the whole corpus. So was a second, guarded version. Neither passes the gate. The numbers are below
and the two remaining defects are named.

## THE MEASUREMENT THAT WAS MISSING

The handoff's "30-document regression better=0 same=29 worse=0" was measured on a 30-document slice.
On all 244, against a HEAD engine built and converted in the same run:

    patch as delivered      244 compared   0 improved   10 REGRESSED
    guarded (this run)      244 compared   0 improved    8 REGRESSED

Both were measured with `txt-gate/gate_metrics.py` + `gate_compare.py`, HEAD as the baseline, so the
engine is the only variable. `regress-txt-gate.sh` against the committed `baseline.json` is NOT the
right before/after here: HEAD itself fails that file on 173 documents, so the committed baseline is
stale and any comparison against it says nothing about the patch.

## DEFECT 1 - A FULL-WIDTH HEADER OR FOOTER IS TORN IN TWO (fixed in the guarded patch)

`sideLines` classifies a line by its START x. A header or footer is drawn as a left piece and a
right-aligned piece on ONE baseline, so the right piece is pulled out of the header and into the
right column.

    61_two_col_abstract_spanning  footer y=805.9
        left  "IJAE - Volume 80, Number 3 - Abstract spans both columns, body runs in two"
        right "Page 1"          -> moved into the right column, footer came apart
    journal-2col-with-footnotes   masthead "VOL. 41, NO. 2, PP. 118-131, 2026"
        present at HEAD on line 1; after the patch it is on line 64

Guard added: the page's two extreme distinct baselines are held on the left, in place.
`setEdgeBand` / `inEdgeBand` in the guarded patch. This cleared 61, 66, journal-2col and 54's rows.

## DEFECT 2 - A VALUE COLUMN AND A THIRD COLUMN READ AS PROSE (partly fixed)

    48_form_coloured_border_coloured_values  right=15 left=18 aligned=14/15
        the right side is a VALUE column - "Shanthamma Rangappa", "14-03-1968", "Female"
        rows intact 19/19 -> 5/19: nineteen labels, then nineteen values
    fix: rightIsProse wpl 2.5 -> 4.0   (running text is 8-13 words a line). 48 now unchanged.

    63_three_column_brochure   right=24 left=21   rows intact 10/16 -> 0/16
    17_three_column_widths_txtpos right=20 left=22  rows 12/19 -> 7/19
        both are THREE columns; the reorder splits at one gutter and merges the other two.
    fix: rightLines must not exceed leftLineCount. 63 now unchanged, 17 still reorders.

    17 still regresses because 20 <= 22. The discriminating number for a three-column page is not
    known yet: 63 was 24/21 and 17 is 20/22, so the count ratio does not separate them from
    journal-2col at 14/60. `aligned == rightLines` (17: 20/20, 63: 24/24) is the candidate.

## WHAT THE GUARDED PATCH STILL REGRESSES - 8 of 244

    17_three_column_widths_txtpos      rows   three columns, reordered as two
    315_gazette_notification           rows   header row y=72 broken by the same header tear
    54_two_column_body_full_width...   t08    verdict pass -> fail
    27_two_column_left_short_txtpos    t08    population 33 -> 29
    55_sidebar_box_beside_body         t08    population 41 -> 39
    67_two_col_with_sidebar            t08    population 47 -> 45
    annual-review-2col-uneven-columns  rows+t08
    legal-pleading-us-01               rows+t08  page 2 gutter=73 - the pleading's LINE-NUMBER
                                                 column is being read as a text column

The t08 population drops are the reorder removing partner pairs from the judged set, not a count
changing: the pair is no longer on one line because the two sides were separated. A page whose left
side is a line-number margin (legal-pleading page 2, gutter - minX = 25 pt against 224 pt on
journal) needs `gutter - minX >= 40` as a guard.

## VERDICT

Do not land either patch as it stands. The guarded one is saved at
`FINDINGS/TXT-COLUMN-FIX-GUARDED-05DEC-agent.patch` (279 lines, applies to HEAD) and is strictly
better than the delivered one: 10 regressions -> 8, and journal-2col, 61, 66 and 48 unchanged-to-fixed.
The reading order it produces is visibly correct where it fires (journal-2col: left column, then right
column, 704 words before and after, nothing lost). The three remaining guards are named above with the
number each one needs.
