# AFTER THE SPACER FLOOR THE DOCX-LEVEL FIT REACHES 10, NOT 9 - AND THE SURPLUS IS NOW A BLANK SHEET

19 Dec 2026, relay slot (claimed 07:14 IST). Stage A. Engine `76ea28c21e01ef34` with the last-sheet
spacer floor landed (12 -> 11 on both Account Opening Forms, see
`19DEC-THE-LAST-SHEET-SPACER-FLOOR-IS-LANDED-12-TO-11-BOTH-FORMS-relay.md`).

This is the measurement the next run needs, and it changes its instruction. Every Google number is
Google's own export through `probe-docx.sh`, one Drive document per render.

## 1. The 11-page build, page by page, from the export itself

    page  1  681 words  last ink 660.5
    page  2  595        662.3
    page  3   99        400.5
    page  4  577        654.0
    page  5 1812        275.0
    page  6 1635        227.2
    page  7  483        686.6   Annexure-1 / FORM NO.60 table
    page  8  523        489.6   its spill: "Verification I, ____"
    page  9  436        733.1   Instruction:
    page 10  143        128.4   "(2) In case of a transaction in the name of a ..." - the Instruction's tail
    page 11  125        834.8   Details of Related Person

Source: 9 pages. **Two surplus sheets: the Annexure's spill (page 8) and the Instruction's 143-word
tail (page 10).** The third surplus - the inkless sheet the spacer floor removed - is gone.

## 2. The docx-level recipe, applied to the LANDED build

    python3 tools/p2w-bench/19DEC-pagefit.py --in <landed 041122>.docx --out fitted.docx
      margin paras 37, rows diffused 88, twips shaved 2641
    probe-docx.sh 041122-Account_Opening_Form --docx fitted.docx
      01_page_count  source=9  render=10        23/47 (the landed build is 24/47)

**10, not 9.** On the pre-spacer build the same script reached 9 (`19DEC-041122-REACHES-NINE-PAGES`
§3, arm E). The spacer floor moved the starting point and the two arms do not compose to the same
place. The 10-page export says why:

    page 7  540 words  last ink 837.4   Annexure, now on ONE sheet, to the very bottom
    page 8    0 words  last ink  16.2   AN EMPTY SHEET

So the shave put the Annexure back on one page and **a blank sheet appeared behind it** - the same
construct the spacer floor addresses, one carrier further on: a page whose table ends at 837.4 of 842
leaves no room for the block that follows, and the block that follows is a page-break carrier that
carries no ink. The spacer floor is scoped to a table SPACER on the LAST sheet; this one is a
BREAK CARRIER on an INTERIOR sheet, and neither arm's scope reaches it.

The recipe also costs one check (24/47 -> 23/47).

## 3. What the next run does, in order

1. **The break carrier after a full table page.** The subject is not "a tight page" - measured here,
   page 7 is tight and page 3 ends at 400.5 and is not. The subject is the carrier whose own line box
   cannot fit under a table that ends within one line box of the sheet's last rule: it is emitted,
   it does not fit, Google opens a sheet for it, the break then opens another. A carrier that fits on
   the sheet it is already on must not move, and a carrier that cannot fit must not be charged a
   sheet of its own. That is worth one page on each form and it is the whole of the difference
   between 10 and 9 in the fitted build.
2. **The Instruction's 143-word tail** is the second page and is a different construct: page 9 ends
   at 733.1 with 109 pt of paper left and the tail still moves. Find what cannot split - a
   `cantSplit` row, a kept-with-next paragraph - before shaving anything: the tail is 143 words and
   it is not a height problem at 109 pt of room.
3. Re-measure BOTH forms and `regress.py --check` on the full corpus, then commit. The byte radius of
   the docx-level fit is 88 rows diffused on every table, so an engine implementation of the row
   ladder is a corpus-wide change and must be gated to pages that overflow.

## 4. Numbers for the record

    landed build             Google 11 (refused, want 9)   LibreOffice 9
    + docx-level pagefit     Google 10 (refused, want 9)   not measured in LibreOffice
    10-page export           page 8 carries 0 words, last ink 16.2 pt
