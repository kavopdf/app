# The Google excess the engine does not charge: `anchorShape`'s carrier paragraph

Written 18 Dec 2026 by the `:50` fixer run from a read-only sub-agent's measurement, reproduced
against the tree's own engine. **No change was built from it this run** - it is the next arm, with
its numbers, so the next run does not have to find it again.

## The symptom

`eq-matrix-05` is refused by Google at 2 pages against a 1-page source. The engine's own budget
model says the page fits:

    -Dp2w.debugBudget=1 on eq-matrix-05
      BUDGET written=8447 flow=8425 extra=4560 pinned=3904 cellGrow=3904 budget=16836

`written + extra = 13007` against a 16836 budget - 191.45 pt of slack - while the live Google render
puts content at 841.58 pt inside a 759.45 pt body. **About 190 pt of Google's real charge is in
neither `extra` nor `pinned`.**

## What the counter is short of

`googleLineExcessTw(size)` is added to `ctx.googleExtraTw` at exactly two sites - `DocxWriter.java:6233`
(a tab-row carrier) and `:7197` (a flow line). `extra=4560` on this document is exactly the sum over
its 20 flow paragraphs (13 × exc(10.91) + 6 × exc(7.97) + 1 × exc(14.35)), so that part is sound.

The page's 57 body paragraphs census as `flow=15 row=6 anchor=35 anchorRule=1 tbl=2`, and **35 of
them are `anchorShape` carriers**, emitted at `DocxWriter.java:8486`:

    <w:p><w:pPr><w:snapToGrid w:val="0"/>
      <w:spacing w:before="0" w:after="0" w:line="1" w:lineRule="exact"/>
      <w:rPr><w:sz w:val="2"/><w:szCs w:val="2"/></w:rPr></w:pPr>
      <w:r><w:drawing> ... <wp:anchor .../>

Each holds one anchored drawing and no text, so the engine charges it 1 twip and **zero** Google
excess. Google lays every paragraph it imports at a line box of its own - the file's own comment at
`:8478` says so - and the repo measured the real cost per carrier at **13.3-23.0 pt** on this
document on 16 Dec.

| emitter | paragraphs on eq-matrix-05 p1 | charged now | missing |
|---|--:|--:|--:|
| `anchorShape` `:8486` | 35 (30 at 10.5 pt, 5 at 7.5 pt) | 35 tw | **7885 tw = 394.25 pt** |
| table spacer `:9003` | 2 | 2944 tw, 0 extra | 158 tw = 7.9 pt |
| **total** | 37 | | **8043 tw = 402.15 pt** |

The same shape appears at `:5316`, `:4996`, `:1816`, `:2339`, `:9003` and `:10484` - every one writes
the same one-twip carrier and none adds to the budget.

## The change, and why it is not simply `googleLineExcessTw(1f)`

The obvious one-liner charges the carrier at the paragraph mark's own size (1 pt) and yields
`35 × 79 = 2765 tw`, which leaves `13007 + 2765 = 15772 <= 16836` - no page moves. That is exactly
the arm the repo already built and measured inert (five Drive renders, 12/12/12/2/2 unchanged). The
charge has to be the size of the **line the box carries**, i.e. the max `w:sz` inside the drawing:

    if (!ctx.autoPage) ctx.googleExtraTw += googleLineExcessTw(maxSzPt(inner));

## What it would cost

With the carrier charge, `13007 + 7885 = 20892 > 16836`, the fits test fails and the per-page
`autoPage` rewrite stops being abandoned. The rewrite lays the page in the auto construct, and that
construct moves ink: measured on this document's own bytes, the ink bottom goes 485.0 -> 612.7 pt and
the median matched text line moves +73.9 pt. The corpus-level measurement of the same construct is
this run's attempt 144/145 and the 17 Dec arm: **182 of 243 documents worse on the pixel leg.**

So the arm is a trade, not a free win, and it is only worth building if the rewrite can be made to
cost less ink than the refused page costs correctness - which is a judgement this run did not have
the measurement to make.

## Two caveats that decide whether it is worth building at all

1. **Which artefact Google scored is not settled in the repo.** `corpus-convert.py` runs
   `merge-anchor-carriers.py` after the write; on eq-matrix-05's own output it folds 32 of the 35 body
   carriers, leaving 3. The engine owes 7885 tw; the *benchmark* file carries 3 carriers = 705 tw, and
   `13007 + 705 = 13712` is still under budget. So the engine-side charge may move nothing at all in
   the stored verdict. **Settle that first** - it is a hash comparison, not a build.
2. **The blast radius is 78 of 244 documents** carrying 1505 body carriers in total
   (`Prakashan` 383, `Fillable` 194, `041122` 191, `eq-matrix-05` 35). Only 2 documents would newly
   rewrite a page (`eq-matrix-05` 1 of 1, `Prakashan` 2 of 10); the other 76 already have the flow over
   budget on the pages that carry carriers, so the charge changes no decision there.

## What would overturn this

A Google render of the merged benchmark file (3 carriers) that still refuses at 2 pages would prove
the carrier charge is not the missing term and this arm should be dropped.
