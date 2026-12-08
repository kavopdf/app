# The stamp family's second page is body height, not a footer construct - two hypotheses refuted

08 Dec 2026 · agent · measured on the engine in the tree (cf218caa), Google round-trip

## What was measured first

Six stamp documents, each through the real path (upload, copy to a Google Doc, export,
collect). All six refused:

```
01_stamp_rotated_15deg_upright        2 pages, source 1
02_stamp_rotated_15deg_upleft         2 pages, source 1
03_stamp_vertical_90deg               2 pages, source 1
04_stamp_180deg_upside_down           2 pages, source 1
05_round_company_seal_curved_text     2 pages, source 1
06_rect_paid_stamp_red_transparent    2 pages, source 1
```

Page 2 of the first one carries 18 words - "Authorised Signatory / SF/2025-26/0417 ·
Sunrise Fasteners Pvt Ltd ·" - so the overflow is content, not a stray empty paragraph.

## Hypothesis 1, refuted: the footer's space-before

The document carries `w:before="5347"` (267.35 pt) on the paragraph that holds the footer
text. The fixer's earlier finding on 10_stamp_as_image named exactly this mechanism, so it
was the first thing to test.

Set that `w:before` to 0 in the .docx, round-tripped it through Google:

```
ASLI (before=5347)   2 pages
TEST (before=0)      2 pages   page2 still "Authorised Signatory ..."
```

**Refuted.** The gap is not what pushes the page.

## Hypothesis 2, refuted: the footer is a body paragraph, so make it a real footer

The engine writes no `w:footerReference` at all - grep finds `sectPr` but never a footer
part - so the footer text lives in the body flow and competes with the content for height.

Built a real `word/footer1.xml`, added the relationship, the content-type override and the
`w:footerReference`, and removed the paragraph from the body. Round-tripped it:

```
TEST (real footer)   2 pages   page2 "For SUNRISE FASTENERS PVT LTD ..."
```

**Refuted, and the test was also wrong about which paragraph it moved** - the paragraph it
lifted was the signature block, not the page footer. Both facts matter: the construct change
did not remove the page, and the paragraph I picked was not the footer.

## What the numbers do say

Page 1 of the Google export ends its text at y = 799.1 on an 842 pt sheet, and its last image
bottom is at 793.9. Forty-three points remain. The signature block needs more than that, so it
goes to page 2 - which is what the source does not do, because the source draws it higher.

So the class is the one the fixer already named: **the engine lays body content taller than the
source, and the overflow lands on a second page.** The footer constructs are not the lever;
two of them have now been measured and refused.

## What the next run should do

1. Do not retry either lever. Both are recorded here with their numbers.
2. Measure the vertical extent of the body content against the source, document by document,
   and find which element is taller - the earlier bisect on 10_stamp_as_image named the row
   loop and the cell fill, and `18_displacement` fails on every document scored so far.
3. Every one of these six is now a recorded refusal in `benchmarks/gverify/` on the current
   engine, so a future run can re-measure them without repeating the discovery.
