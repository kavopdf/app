# The cell growth belongs in the squeeze ladder — it fixes the TEXT and leaves the DRAWING

**10 Dec 2026 · fixer run 13:58–15:30 IST · attempts 1–3 on `[page-count]`, the 57 refused**

Hard rule 0 put this run on a `[page-count]` row and nothing else. `gverify.py --report` on the
engine in the tree at 13:57 read **57 refused**, 244 verified. No other kind of row was touched.

The patch is in `10DEC-CELL-GROWTH-IN-THE-LADDER-TEXT-FIXED-DRAWING-LEFT.patch`. It is **not
committed**: it does not clear a single refusal in Google, and it moves 14 documents that Google
renders correctly today. Both numbers are below.

## What the class is, restated by this run's own measurement

`07_stamp_over_table` is the worst of the 57 (+1711 pt over its own sheet in the 13:00 run's census).
On HEAD the writer's own debug line is:

    FOOTERGAP grow=1701 gave=14 auto=16167 budget=16836
    AUTOPAGE exact=16031 google=19433 extra=3402 budget=16836 auto=16167
    FLOW page=1 flowTw=16176 budgetTw=16836 overTw=-660 writtenTw=16167 f=1.0

Read the three numbers together. The page's flow is **660 twips UNDER** its paper, so the writer
believes it fits and emits it. Google lays `exact + googleExtraTw` = 19433, **2597 over**. The
rewrite fires and brings the model to 16167 — still under the paper, so the squeeze ladder never
runs. The only thing that then tries to pay the difference is `shaveLastGap`, which is asked for
1701 twips of cell growth and finds **14** in the last gap.

So the page is emitted at 16167 while Google has 1701 twips of table growth still to lay:
16167 + 1701 = 17868 against 16836. **The rewrite is never told about the growth.**

## Attempt 1 — put the growth in the rewrite trigger. REFUTED, scope.

`writtenTw + googleExtraTwSeen + cellGrowSeen > pageBudgetTw`. It fires on 81 documents that Google
renders on one sheet today: a page whose flow clears the paper but whose table would push it over
is **not** a refused page, so rewriting it buys nothing on the renderer the user opens and spends
its LibreOffice score for nothing. Reverted. The trigger stays HEAD's trigger.

## Attempt 2 — charge the whole growth to the rewrite's budget. REFUTED, double-count.

Subtracting `cellGrowSeen` from `ctx.budgetTw` **and** leaving `shaveLastGap` in place charges the
same twips twice. Measured on `01_stamp_rotated_15deg_upright`, which Google renders on one sheet:

| | auto (model) | writtenTw | f |
|:--|--:|--:|--:|
| HEAD | 14915 | 14915 | 1.0 |
| growth charged twice | 13929 | 13929 | 1.0 |

A page that was never in danger got 986 twips shorter. 72 documents moved. Reverted.

## Attempt 3 — only the residue the shave could not pay, and only while the page is still over.

The rule the two failures point at:

* the shave pays what it can, as it does today;
* `cellResidualTw = cellGrowTw - gaveTw`, and only when `autoTw + cellResidualTw > pageBudgetTw`;
* `fitBudgetTw = pageBudgetTw - cellResidualTw` is what the squeeze ladder and `shaveToFit` target.

Two code errors were found and fixed while measuring, and both are in the patch:

1. `shaveToFit`'s target was still `pageBudgetTw - fitReserveTw`, not `fitBudgetTw - fitReserveTw`.
   With the reduced budget in the ladder and the full paper in the shave, the shave gave back
   exactly what the ladder had taken. Measured on `07_stamp_over_table`: `SHAVE over=418 left=0
   writtenTw=14749` after the fix, against `writtenTw=16436` before it.
2. The residual was computed before the "is it still over" test, so every page whose shave failed
   by a twip was squeezed. Gating it on `autoTw + residueTw > pageBudgetTw` is what takes the
   non-refused set from 72 to 14.

### Scope, measured by hashing every unpacked `.docx` entry, all 244

    REFUSED changed      32 of 57
    NON-REFUSED changed  14

The 14 are documents where the shave leaves a residue and the page is still over the paper in the
model, yet Google lays one sheet: the growth is over-estimated there. That is the remaining defect
in this arm and the reason it is not committable.

### Google, measured with a real Drive round trip on the worst document

`07_stamp_over_table`, Google Docs → PDF export → `gverify.py --collect`:

| build | Google pages | page 2 contents |
|:--|:--|:--|
| HEAD | 2 of 1 | **10 words**, 1 drawing, 18 images |
| this patch | 2 of 1 | **0 words**, 1 drawing, 18 images |

**The text overflow is gone. The page still refuses, and what is left on the surplus sheet is the
stamp drawing.** That is the finding: the 3402 twips of `googleExtraTw` on this document were the
flow, the ladder now pays them, and the residual is an anchored shape, not a line box. No arm in
this class has ever measured the drawing separately, and the 13:00 run's census could not see it
because it summed `w:before + w:line + w:trHeight` and a drawing is none of those.

## Why it is not committed

1. **It clears no refusal.** 07_stamp_over_table still renders two sheets, so the number the user
   asked for (`refused` to zero) does not move. A patch that cannot show one document leaving the
   class is a FINDING, not a success.
2. **It moves 14 documents that pass today** and the LibreOffice leg of those 14 was not measured
   this run (a full score is ~43 minutes and the conversion alone took the first hour). Committing
   it would be committing an unmeasured trade.

## What the next `[page-count]` run should do

1. **Measure the drawing.** On `07_stamp_over_table` the surplus sheet now carries exactly one
   drawing and 18 images and no text. The question is whether an anchored shape on a rewritten page
   is placed by a `w:before` the ladder can reach, or whether it sits in `ctx.media` at an absolute
   `wp:anchor` y that no text construct can pull up. Two documents in the class are stamps at
   `want 1 got 2` and this is the first time the surplus sheet has been empty of text.
2. **Then re-test this patch on the documents whose surplus sheet is text only.** The 32 refused
   documents it moves are the ones to try; the 14 it moves that pass today are the ones to exclude,
   and the exclusion is a measurement of `cellGrowTw` being over-estimated, not a guard.
3. **Do not re-open the 08 Dec cell-half.** That arm (`autoCellBoxes() || ctx.autoPage`) is a
   different change and is still refuted for the reason it gives: the row height is derived from the
   cell's line box. This arm never touches the cell's construct — only the budget the flow is fitted
   into — which is why it is a trade in the opposite direction.

## State of the tree

`DocxWriter.java` reverted to HEAD. `benchmarks/gverify/07_stamp_over_table.json` restored to the
record the 13:00 run wrote, because the two probes above were taken on a build that is not in the
tree and a verdict must not credit an engine that did not produce the bytes. Nothing was deleted.
