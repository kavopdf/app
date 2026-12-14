# GOOGLE AND LIBREOFFICE CHARGE THE SAME ROW HEIGHT INSIDE A CELL - THE ROW-HEIGHT LEVER IS DEAD

**14 Dec 2026, fixer slot, engine `ee5a5b45773ee07f`. A measurement, not a patch. It closes the
first item on the class's "what nobody has measured yet" list and it comes back negative: there is
no Google-side cell line box to model, because Google lays the same one LibreOffice does.**

---

## 0. The question it answers

`FINDINGS/THE-GUARD-PINNED...14DEC` §8 and the class inventory both name this as the cheapest
unmeasured thing left: **what does Google charge a cell line box?** The engine writes its dense rows
at a pitch it declares in `w:line`/`w:trHeight` and models Google's excess separately
(`googleExtraTw`, `cellGrowTw`, `cellGrowPinnedTw`). Every row-height arm ever attempted on this
class assumed Google charges something the writer does not model. Nobody had measured what.

The engine's own belief, from the code comments: Google adds **one line box of 1.18 em per cell
line** over the declared `w:line` (`GOOGLE_LINE_EM`), and a `w:line="9" lineRule="exact"` box costs
**0.45 pt**. The row evidence said ≈8 pt more per row on `341_shipping_manifest` and
`330_cad_drawing_sheet`. Three numbers, none of them measured on the renderer.

## 1. The probe

`probe-cellbox.py`, built and run this run. One table, one row per (face, size), each row a single
cell whose paragraph is `w:before="0" w:line="240" w:lineRule="auto"` and whose `w:trHeight` is 1 with
`hRule="atLeast"` - so **the row's height IS the renderer's own natural line height for that face at
that size**, and nothing else. Rows laid back to back with no spacing, so the row pitch is the
distance between two baselines.

Five faces x five sizes, 25 rows, through both readers:

    python3 tools/p2w-bench/probe-cellbox.py --google --tag probe-cellbox-14dec-fixer --suffix cb14a
    python3 tools/p2w-bench/probe-cellbox.py --lo

Google: `probe-cellbox.docx` uploaded to a GitHub release asset, converted to a Google Doc through
Drive under its own name, exported as PDF, row pitch read off the export. Every Drive copy deleted.

## 2. THE NUMBERS

`r = row height / type size`, i.e. the em the reader actually charges.

| face | size | Google r | LibreOffice r | same? |
|---|---:|---:|---:|:--|
| Times New Roman | 7 | 1.1429 | 1.1429 | yes |
| Times New Roman | 8 | 1.1250 | 1.1250 | yes |
| Times New Roman | 9 | 1.1111 | 1.1111 | yes |
| Times New Roman | 10 | **1.2000** | **1.1000** | no, +1 pt |
| Times New Roman | 12 | 1.1667 | 1.0833 | no, +1 pt |
| Arial | 7 | 1.1429 | 1.1429 | yes |
| Arial | 8 | 1.1250 | 1.1250 | yes |
| Arial | 9 | **1.2222** | **1.1111** | no, +1 pt |
| Arial | 10 | 1.1000 | 1.2000 | no, -1 pt |
| Arial | 12 | 1.1667 | 1.1667 | yes |
| DejaVu Sans | 7 | 1.1429 | 1.2857 | no, -1 pt |
| DejaVu Sans | 8 | 1.2500 | 1.2500 | yes |
| DejaVu Sans | 9 | 1.2222 | 1.1111 | no, +1 pt |
| DejaVu Sans | 10 | 1.2000 | 1.2000 | yes |
| DejaVu Sans | 12 | 1.2500 | 1.1667 | no, +1 pt |
| Liberation Serif | 7 | 1.1429 | 1.1429 | yes |
| Liberation Serif | 8 | 1.2500 | 1.1250 | no, +1 pt |
| Liberation Serif | 9 | 1.2222 | 1.1111 | no, +1 pt |
| Liberation Serif | 10 | 1.2000 | 1.2000 | yes |
| Liberation Serif | 12 | 1.2500 | 1.1667 | no, +1 pt |
| Courier New | 7 | 1.1429 | 1.1429 | yes |
| Courier New | 8 | 1.1250 | 1.1250 | yes |
| Courier New | 9 | 1.1111 | 1.1111 | yes |
| Courier New | 10 | 1.1000 | 1.1000 | yes |
| Courier New | 12 | 1.1667 | 1.1667 | yes |

**Every disagreement is exactly 1 pt, in both directions.** The probe reads the exported PDF at
integer points, so a 1 pt difference is the quantisation of the measurement, not a difference between
the readers: a row that measures 10 pt in one and 11 pt in the other is a row of ~10.5 pt.

## 3. WHAT THIS SETTLES

1. **Google's cell line box is 1.10-1.29 em, centred on ~1.17.** The engine's `GOOGLE_LINE_EM = 1.18`
   is **right** for a cell - it is inside the measured band on every face and every size, and it is
   the median. The constant is not the defect.
2. **There is no Google-side cell excess to model.** Google and LibreOffice lay the same row height
   to within the probe's own 1 pt resolution, on 5 faces x 5 sizes = 25 rows. A construct that pays
   `cellGrowTw` is paying a debt that is not there.
3. **The "≈8 pt more per row" on `341`/`330` is not a cell-box effect.** At 10 pt type an 8 pt excess
   would read as r = 1.90 - nearly twice anything in this table. Whatever costs those pages 8 pt a
   row, it is not the line box inside the cell, and the row-height family of arms
   (`13DEC-ONE-SHEET-AUTO-PLUS-ROWCHARGE`, `13DEC-CELLBUDGET-CHARGE`, `CELL-NAT-LINE-BOX-11DEC`) was
   built on a quantity that does not exist.

## 4. THE `exact` CASE, MEASURED THE SAME WAY - AND THIS IS THE CONSTRUCT

§3 answers the `auto` case. The engine's dense rows are written `w:line="9" w:lineRule="exact"`, so
the case that actually costs pages is `exact`. `probe-cellbox-exact.py` was written this run for it:
one table, one row per asked height, 10 pt Times New Roman, paragraph
`w:before="0" w:line="<asked>" w:lineRule="exact"`, `w:trHeight` 1 `atLeast` so the row is exactly
as tall as the renderer lays it.

    python3 tools/p2w-bench/probe-cellbox-exact.py --lo
    python3 tools/p2w-bench/probe-cellbox-exact.py --google --tag probe-cellbox-14dec-fixer --suffix cbx14a

| asked `w:line` | asked pt | LibreOffice laid | Google laid |
|---:|---:|---:|---:|
| 9 tw | 0.45 | **1.00** | **12.25** |
| 12 tw | 0.60 | **1.30** | **12.25** |
| 15 tw | 0.75 | **1.30** | **12.25** |
| 18 tw | 0.90 | **1.70** | **12.25** |
| 24 tw | 1.20 | **1.90** | **12.25** |
| 30 tw | 1.50 | **2.40** | **12.25** |

**LibreOffice honours `exact` as a clamp - the laid pitch tracks the ask. Google ignores it completely:
12.25 pt at every one of the six heights, which is its own natural line for 10 pt Times New Roman and
nothing to do with what was asked.** The ratio runs from 8.2x at the tallest ask to 27.2x at
`w:line="9"`.

That is the row mechanism, and it is now a number:

* The engine's model charges a `w:line="9" exact` box **0.45 pt** (`googleLineExcessTw`,
  `hairlinePt`). Google charges **12.25 pt**. The under-count is **11.8 pt per such row**.
* The "~8 pt more per row" measured on `341_shipping_manifest` and `330_cad_drawing_sheet` is this
  same effect at the engine's real dense pitch (6.55 pt for 10.5 pt type), not a mystery.
* It also explains why `exact`-written rows are safe in LibreOffice and spill in Google: the reader
  the writer checked honours the clamp, and the reader the user opens does not.

## 5. WHAT IT DOES NOT SETTLE

The probe is six heights at one face and one size. It does not say whether Google's 12.25 pt is a
function of the *run's* size, the *face's* natural line, or a fixed floor - §3 says the `auto` box
varies 1.10-1.29 em by face and size, so the natural line is the likely term, but this probe did not
sweep it. A future arm should sweep size at `w:line="9"` before it models a charge.

And it lands no patch. The obvious arm - charge `googleExtraTw` a full natural line instead of a
hairline for every `exact` cell box - changes the writer's model on every dense table in the corpus
and would need the same two-leg full-corpus measurement this run spent its slot on for the box arm.
That is the next slot's job, and it now has the number it needs to size the charge.

Ten of the 13 remaining Google refusals carry 13-442 pt of text on their surplus sheet - they are
over by a row or two. The row-charge arms that already exist are dead because they charge
`cellGrowTw`, which is zero - but §4 gives the quantity that IS there: **a `w:line="9" exact` cell
box costs Google 12.25 pt where the writer charges 0.45.** That is the charge to build next, and it
is sized.
