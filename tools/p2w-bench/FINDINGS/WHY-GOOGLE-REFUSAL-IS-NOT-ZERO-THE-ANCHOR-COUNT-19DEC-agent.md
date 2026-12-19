# Why Google's refusal is not zero: it is the anchor count, not the line height

> **CORRECTED 19 Dec 2026, fixer run claiming 09:56 IST. Two numbers in this file are wrong. The
> headline is refuted by this repo's own measurements, not by an opinion. The body is kept unchanged
> below, because a correction that erases what it corrects is the disease, not the cure.**
>
> 1. **`5306` double-counts the element.** `wp:anchor` matches the opening `<wp:anchor …>` and the
>    closing `</wp:anchor>`. The element count on the tree's own bytes is **2,653** `<w:drawing>`
>    for `041122-Account_Opening_Form`, **2,656** for the Fillable form, **502** for Prakashan
>    (measured 19 Dec: `zipfile … .count('<w:drawing')`). Every other finding in this repo already
>    uses 2,653 / 2,656 / 502; this file is the only place the doubled figure appears.
> 2. **The anchor count is not the lever, and that was measured twice before this file was written.**
>    `THE-MULTI-SHEET-FORMS-ARE-EMITTED-OVER-BUDGET-13DEC-relay.md` removed every `<w:drawing>`
>    (2,653 -> 0): **12 -> 11 pages**, not 9 — "the shape emission costs one page of the three".
>    `17DEC-MERGE-ARM-REFUTED` halved them (2,653 -> 1,393): **12 -> 12**, no movement. A quantity
>    whose zero still refuses, and whose half changes nothing, is not the payer.
> 3. **The proposal in §2 has a measured objection on record.** Routing form rules into `w:tbl`
>    borders was built corpus-wide and refused: `w:pgBorders` is dropped by Google outright
>    (`32_stroke_lines-CHECK-BLIND-TO-PICTURES-2340-f1x.md`), `w:pBdr` displaces the body by
>    +19.91 pt, and the floating-table carrier regressed 54 of 213 documents
>    (`32_stroke_lines-CARRIER-REGRESSION-IS-PAGE-OVERFLOW-0450-f1x.md`).
>
> What the 19 Dec run's own work did establish, and what is still true: the surplus pages are not
> text, and no vertical-space lever could have absorbed them. The measured payer is named in
> `THE-PAGE-FIT-MODEL-WAS-THE-BUG-AND-IT-STILL-CANNOT-CLEAR-041122-19DEC-agent.md`: a 4,630-twip
> `atLeast` + `cantSplit` row holding the Verification block, on a page with 152.7 pt left.

Investigated 19 Dec. Three documents are refused on Google. Every lever tried in the last two weeks
aimed at vertical space - line height, margins, spacing, the page-fit test, the charge. None of them
could have worked, because the surplus is not text.

## What is actually on the surplus pages

    041122-Account_Opening_Form              want 9  got 11
        page 10   143 words    5 drawings      0 images
        page 11   125 words  142 drawings    680 images
    Account_Opening_Form_Fillable_filled     want 9  got 11
        page 10   143 words    5 drawings      0 images
        page 11   125 words  142 drawings    680 images
    Prakashan_Print_Fidelity_Handbook        want 10 got 11
        page 11   170 words   23 drawings     41 images

The last page of each is image-and-drawing heavy, not text heavy. 143 words is about ten lines.

## The docx that is handed to Google

    document                        w:drawing   wp:anchor   w:tbl
    041122-Account_Opening_Form          5306        5306     364
    Account_Opening_Form_Fillable        5312        5312     364
    Prakashan_Print_Fidelity_Handbook    1004        1004     181

Every single drawing is an **anchored** drawing. Nothing is inline.

## The comparison that settles it

    refused docs : 5306, 5312, 1004 anchors
    clean docs   : median 4 anchors, max 12   (13 documents measured)

A refused document carries between four hundred and thirteen hundred times the anchored drawings of
a clean one. There is no overlap: the worst clean document has 12, the best refused has 1004.

**Google rasterises every `wp:anchor` and places it.** 5306 placements on a nine-page form is not a
spacing problem, and no adjustment to line height or page margins can absorb it. That is why every
vertical-space lever reverted: they were all aimed at the wrong quantity.

## What this means for the fixer

1. **The lever is the anchor count, and it is measurable in one line:**

       python3 -c "import zipfile,re; x=zipfile.ZipFile('/scratch/work/p2w/out/<name>.docx').read('word/document.xml').decode(); print(len(re.findall('wp:anchor',x)))"

   Before and after any attempt on these three, print that number. An attempt that does not move it
   cannot clear the refusal, whatever else it improves.

2. **A form's rules and boxes are not pictures.** 621 drawings on the source's last page are the
   table borders and field rules of an account-opening form. They belong in `w:tbl` borders and
   paragraph borders - constructs Google honours without rasterising - not as 5306 individual
   anchored shapes. The document already carries 364 tables; the fix is to route those rules into
   them rather than beside them.

3. **`Prakashan` is a different case and easier.** 1004 anchors, 30 images on its last page, and it
   is 1 page over. It is the closest of the three to landing.

4. **Do not touch the engine's spacing for these three.** The spacing is not what is over.

## Why this took two weeks to see

Every finding in `FINDINGS/` about these documents measures vertical space: `gapPts`, `w:before`,
`lineRule`, `trHeight`, the page-fit charge. All of those are real defects elsewhere in the corpus -
they cleared six single-page overflows between 17 and 19 Dec. But the three that remain are not
overflowing text; they are overflowing **shapes**, and a shape does not care what the line height is.
