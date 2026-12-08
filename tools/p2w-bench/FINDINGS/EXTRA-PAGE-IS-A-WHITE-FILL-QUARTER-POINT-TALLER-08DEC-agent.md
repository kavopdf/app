# The extra page: a full-page white fill 0.25 pt taller than the page

08 Dec 2026 · agent · measured on the engine in the tree (cf218caa), Google round-trip

## The class, with numbers

82 records on the current engine: **24 scored, 0 clean, 58 refused** - 71 percent refused for
page count. Six stamp documents and five shipping/patent documents are among them. This is
the single largest defect in the tool and it now has a number instead of a memory.

## What is on page 2

Measured, not assumed:

```
33_sans_nondefault_body   page2: 11 words  "BMR/SIG/DSN/2025/0447 Rev C · Bengaluru Metro ..."
340_bill_of_lading        page2:  1 word   "SHJ202400871"
01_stamp_rotated_15deg    page2: 18 words  "Authorised Signatory / SF/2025-26/0417 · ..."
```

The overflow is the footer line, every time. So the footer is what lands on page 2 - but that
is the symptom, not the cause.

## Two levers measured and refused

**1. The footer paragraph's space-before.** On `01_stamp` it is `w:before="5347"` (267 pt), on
`33_sans` it is 269. Set to 0 in both, round-tripped through Google:

```
01_stamp    before=5347 -> 2 pages ; before=0 -> 2 pages
33_sans     before=269  -> 2 pages ; before=0 -> 2 pages
```

**Refuted twice, on two documents.** The gap is not the lever.

**2. A real page footer instead of a body paragraph.** The engine writes no
`w:footerReference` at all. Built a real `word/footer1.xml` with the relationship,
content-type override and `w:footerReference`, removed the paragraph from the body:
still 2 pages.

## What the render actually shows

Page geometry from the Google export of `33_sans_nondefault_body`:

```
page height            842.0 pt
pgMar                  top/right/bottom/left all 0
page1 text  max y      705.7
page1 images max y     793.9
page1 drawings max y   842.2      <- 0.25 pt past the page
```

The drawing is a **filled white rectangle**, `('re', Rect(0.0, 0.0, 595.5, 842.25))`, fill
`(1,1,1)`, no stroke. It covers the whole sheet and runs a quarter-point past its foot. The
footer paragraph that follows it is pushed to page 2 by that quarter point, which is why
changing the footer's own spacing does nothing - the page is already full before the footer
is considered.

That rectangle is not a `v:rect`, not a `w:pict`, not a `w:pBdr`, and its height is not a
round twip value in `document.xml`. The next run should find which construct emits it - the
shading path, a table cell, or a header part - rather than guessing. `w:shd` on a table row
and a `wps` shape are the two candidates not yet eliminated.

## What the next run should do

1. Do not retry the two footer levers. Both are recorded here with their numbers, on two
   documents each.
2. Find the emitter of the full-page white fill and clamp it to the page: 842.0, not 842.25.
   One quarter point is the whole class.
3. Re-measure the 58 refused documents after the clamp. If the class is this one rectangle,
   the refusal count should fall by most of 58 in a single pass.
