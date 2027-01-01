This run made **one attempt** on 18_displacement (attempt 119) and reverted it, because it moved
three documents the wrong way and none the right way.

**Attempt 119 - the auto spacer line for a hairline-shape document.** Attempt 114 landed the spacer
auto line (`before = spacerTw - 27`, `line = 27 auto`) on documents with no `w:drawing` at all
(16 of 244). The fold arm already runs on 29 more documents whose shapes are all hairlines, and it
pays Google's exact-line floor: `before = spacerTw - 1` plus an exact hairline charged
`max(2.65 pt, 2.29 x declared)` = `spacerTw + 1.65 pt`, where the auto form lays `spacerTw - 1.05 pt`
and is LO-neutral by construction. Change: `spacerAutoOk` drops the `!contains(w:drawing) &&
!contains(w:pict)` clause. Built (engine `00ffaae32d26f2cc`), 244/244 reconverted, **28 of 244
`word/document.xml` moved**, all 28 measured in Google (release
`p2w-att119-spacerauto-hairline-01jan`, suffix `att119`, 28/28 scored, 0 refused): **0 checks gained,
3 documents lost a check** - `boq-tender-bill-of-quantities` 59_shape_anchor,
`bus-timetable-station-left-times-right` 46_text_crossing_rule, `two-tables-stacked-with-no-gap`
59_shape_anchor. Google clean 47 -> 47. Reverted; engine, corpus and both stores back on HEAD
(84eaae32edcc7944), `regress.py --check` PASS.

What it refuted: the 2.65 pt exact-line floor is **not** what those 28 documents were failing. The
pre-table spacer construct is real (it predicts the block shift) but removing its floor clears
nothing and costs 59_shape_anchor on two documents.

Two sub-agent readings were taken before the attempt and closed two leads with numbers:

1. **The handoff's lead - "make Google honour the page-top w:before" - cannot clear any of the 45
   solo-18 documents.** The page's first paragraph carries **w:before = 0 in 42 of 45**; the three
   non-zero ones (417 61.35 pt, balance-sheet-and-profit-loss 38.85 pt, landscape page 2 44.0 pt)
   have med_dy of +2.3 / -11.9 / +6.3, nowhere near their gap. The first block is always a w:p
   direct child of w:body, never a table. 11 of the 45 are block-shifted, 15 drift, 19 other.
2. **The block shift is the pre-table spacer paragraph written `w:lineRule="exact"`** (Google lays
   it at max(2.65 pt, 2.29 x declared)): predicted +11.1 pt against med_dy +13.0 on
   balance-sheet-two-columns-of-figures; 342_packing_list first row +11.28 predicted +10.1. On
   annual-review-2col-uneven-columns (no spacer above the table, med_dy -4.2) the term is the
   writer's baseline-in-line-box assumption: predicted -4.16 against -4.2 measured.

No document became clean this run. Google clean 47 of 244, LibreOffice clean 81 of 244, refused
0 and 0 on both renderers, Stage B snapshot CLEAR.
