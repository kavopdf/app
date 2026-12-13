# 401's surplus sheet is EMPTY, and the trailing anchor paragraph is not what puts it there

**13 Dec 2026, fixer run 05:00 IST · STAGE A · engine in the tree `a8562a56bb5e7cb3`**

`pending.py` tells every run on this class to "MEASURE WHAT THE SURPLUS SHEET CARRIES BEFORE CHOOSING
THE ARM". This run measured it, for the two documents the mechanism map could not classify at all -
the ones whose model comes out UNDER the paper by thousands of twips and where no arm fires, yet
Google answers 2 pages.

## What the surplus sheet carries

Both rendered through Drive by `gpage.py` on the tree engine (unique name per arm, deletes its own
copies), exported to PDF and read page by page:

| document | source | Google | page 2 carries |
|:--|--:|--:|:--|
| 401_trifold_brochure | 1 | 2 | **nothing** - 0 characters, 1 block, a 0.5 pt wide mark at x 0.0, y 0.5-1.1 pt |
| script-devanagari-heavy-08 | 1 | 2 | **one line** - 73 characters, the exercise line `अभ्यास: उपर्युक्त शब्दोंं को तीन बार लिखिए...` |

Page 1 of 401 is landscape 842 x 596 pt and its text ends at **351.4 pt of 596** - half the sheet is
empty, so this is not a page that overflowed. An empty surplus sheet is a page-break defect, not a
height defect, and it is a different animal from the four documents the band-gap arm cleared.

## The first hypothesis, and its measurement

`401`'s body ends in a single paragraph carrying **21 anchored drawings** and nothing else
(`<w:p><w:pPr>…<w:spacing w:before="0" w:line="1" w:lineRule="exact"/>…` then 21 `wp:anchor`s), which
looked like the obvious culprit: an anchor-only paragraph after a full page.

**Probe: that paragraph removed from the emitted .docx and rendered through Drive. Google still
answers 2 pages.** So the trailing paragraph is not the cause and the next run should not start here.
The other five anchors sit in earlier paragraphs, all `relativeFrom="page"`, all with
`posOffset + extent` inside 596 pt, so none of them is off-sheet either.

## What is left to test, in order

1. **Bisect the drawings.** The probe above removed 21 of the 26 anchors and the sheet survived; remove
   all 26 in one arm and the empty sheet should disappear, which would localise the defect to an
   anchor rather than to a paragraph or a table. One upload, no engine build.
2. **Read page 2's mark.** It is 0.5 pt wide, at the very top-left of the sheet - the signature of a
   shape laid relative to a page origin, not of a line of text. Whatever anchor it is, its
   `positionV` is being honoured against the wrong page.
3. Only then choose a construct. Nothing measured this run supports an engine change for this
   document, and a change guessed from the XML would be the kind of blind move that costs a whole
   slot to unwind.

`script-devanagari-heavy-08` is the opposite case and should not be worked with 401: its surplus sheet
carries one real line, so it is a height defect of one line - the class this pipeline already knows how
to measure - and its LibreOffice page count is already 1.
