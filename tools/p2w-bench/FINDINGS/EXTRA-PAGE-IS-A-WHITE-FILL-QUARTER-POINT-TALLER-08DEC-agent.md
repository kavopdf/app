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

The drawing is a filled white rectangle, `('re', Rect(0.0, 0.0, 595.5, 842.25))`, fill
`(1,1,1)`, no stroke - a quarter point past the 842 pt sheet.

**REFUTED the same hour.** It is present in a ONE-page render too:

```
gv-410_form_xobject_reused (1 page)  full-page rect y1=842.25, fill (1,1,1)
t-fb0                     (2 pages)  full-page rect y1=842.25, fill (1,1,1)
```

So that rectangle is Google's own page background and it pushes nothing. It is not a
`v:rect`, not a `w:pict`, not a `w:pBdr`, `w:shd` count is 0, the single `wps` shape is
483 x 18 pt, and the single table is six rows of 380 tw - none of them is the sheet.

Do not chase it. Three levers are now refuted on this class and none of them is the cause.

## Where the difference actually is

Page-1 content extent, same two renders:

```
1 page    text max y 633.5   drawings -      images -
2 pages   text max y 705.7   drawings 448.5  images 793.9
```

The 2-page document carries an image whose bottom is at 793.9 pt. The footer follows it and
needs about 15 pt, which would end near 809 - still inside 842. Google sends it to page 2
anyway, so the space it reserves after an image is larger than the image's own box, or the
footer paragraph carries height the XML does not show. That is the next measurement, and it
should be taken on the render rather than inferred from the .docx.

## What the next run should do

1. Do not retry the two footer levers. Both are recorded here with their numbers, on two
   documents each.
2. Find the emitter of the full-page white fill and clamp it to the page: 842.0, not 842.25.
   One quarter point is the whole class.
3. Re-measure the 58 refused documents after the clamp. If the class is this one rectangle,
   the refusal count should fall by most of 58 in a single pass.

## The measurement that narrows it further

The footer paragraph carries nothing that could add height:

```
<w:pPr><w:snapToGrid w:val="0"/><w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
        w:before="0" w:after="0" w:line="11" w:lineRule="exact"/>
        <w:ind w:left="1120" w:right="0" w:firstLine="0"/></w:pPr>
```

before 0, after 0, an 11-twip exact line. And on the render the footer is 12.7 pt tall
(y 0.7 to 13.4 on page 2). Page 1's lowest body text ends at 705.7 and its lowest image at
793.9. 793.9 + 12.7 = 806.6, which is 35 pt inside an 842 pt sheet.

**So the footer fits and Google moves it anyway.** That is the fact the next run has to
explain, and it is not any of the three levers already refused: not the space-before, not
the body-paragraph footer, not the white rectangle. The two candidates left are the space
Google reserves after an inline image, and a paragraph between the image and the footer that
the text extraction does not show because it holds no words.
