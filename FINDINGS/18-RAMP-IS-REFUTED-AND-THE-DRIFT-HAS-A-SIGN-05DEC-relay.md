# `18_displacement`: the per-row ramp is REFUTED on the one document it moves, and the drift has a sign

**05 Dec 2026 · relay/fixer · engine `ef0f3dc7` · one arm measured in Google against a same-engine control**

## What was asked

`FINDINGS/18-ROW-RUNG-RUNGS-ARE-COARSE-AND-THE-BOX-IS-LIVE-BUT-NOT-LINEAR-04DEC-fixer.md` closed with:

> the remaining construct is a **per-row** compensation that ramps across the table: the running laid
> height must be tracked against the page's own cumulative row edges, and each row's box charged the
> difference between them, not a constant.

That was built this run and it is wrong. The measurement below is why, and it also names the missing
input the ramp never had.

## The construct, exactly as built

`DocxWriter`, in the row loop, immediately after the existing "declare a pitch-bound row one rung
under" line. Laid heights are multiples of 15 tw (`laidTw(d) = (round(d/15) + 1) * 15`, the constant
this file already carries), so the declaration that lays a target `L` is exactly `L - 15`.

```java
int curLaid = laidTw(rowHeightTw);
int hiLaid  = (int) (Math.ceil(pitchTwHere / 15.0) * 15);
int loLaid  = hiLaid - 15;
// Bresenham: take whichever rung leaves the smaller RUNNING error
int eCur = Math.abs(rowCumErrTw + curLaid - pitchTwHere);
int eHi  = Math.abs(rowCumErrTw + hiLaid  - pitchTwHere);
int eLo  = Math.abs(rowCumErrTw + loLaid  - pitchTwHere);
...
rowCumErrTw += laidTw(rowHeightTw) - pitchTwHere;   // carried across the table's rows
```

Guards kept from the tree: `pitchBinds`, `rowCapTw <= 0`, `ctx.squeeze == 1f`, `decl >= rowLineTw`,
`decl >= typeFloorTw`, and a rung may only be taken DOWN when `footRoom`. The old constant 5-twip
"charge the excess" block is switched off when the ramp fires, so the two do not double-charge.

## Structural result: it fires on one document in five

Five pitch-bound documents were converted with the ramp and their `w:trHeight` sequences compared
with the same documents converted by the tree's own engine:

| document | rows | `w:trHeight` sequence |
|:--|--:|:--|
| two-tables-stacked-with-no-gap | 13 | **CHANGED** 350,350,370,350,370,... -> 345,345,360,345,375,... |
| marksheet-university-consolidated | 21 | identical |
| 72_bank_statement_no_rules_right_amounts | 18 | identical |
| 342_packing_list | 5 | identical |
| bus-timetable-station-left-times-right | 33 | identical |

**Four of five do not move a twip.** The reason is the `decl >= rowLineTw` floor: on those tables the
declaration is already at the row's own line box, so the lower rung is refused and the row's laid
height is set by its CONTENT, not by `w:trHeight`. A shorten-only construct cannot fire on a row whose
text is already as tall as its pitch. That is not a guard to relax - relaxing it clips the text - it is
a fact about where the drift lives: on those four documents the excess is in the cell's `w:line`, not
in `w:trHeight` (the same split the file already records at the `w:trHeight`-and-`w:line` note).

## Google result: 5 out -> 25 out on the one document that moved

`probe-docx.sh`, both arms uploaded and exported in this slot, same engine, same source PDF,
`18_displacement` read from `verify_google.py`'s own detail.

| arm | `.docx` | passed | `n_out` | budget | med_dy | worst_pt |
|:--|:--|:--|--:|--:|--:|--:|
| **control** | `/scratch/work/p2w/out/` (tree's engine) | 46/47 | **5** | 4 | **-1.2** | 2.9 |
| **ramp** | `/scratch/work/p2w/ramp/` (this change) | 46/47 | **25** | 4 | **-2.2** | 4.08 |

The ramp makes the document **five times worse** and pushes `med_dy` from -1.2 to -2.2. It is refused.

## What the control says that nothing in the tree says

**The control's `med_dy` is already NEGATIVE: -1.2 pt.** The engine's rows on this document are laid
too HIGH, not too low. Every construct in the 18_displacement lineage - the 10-twip rung, the 5-twip
excess charge, the ±100 twip box arms, this ramp - is a SHORTENING construct, and shortening a table
that is already 1.2 pt high can only move it further from the page.

The 04 Dec finding's premise ("the ten tall rows are 0.58 pt each too tall") is true of
`table-with-no-header-row` and is **not a property of the class**. The sign is per document, and it is
readable before anything is written: `writtenRowsTw` (what the table declares) against the page's own
table extent (`rowEdge[last] - rowEdge[0]`, in twips). A construct that does not read that sign first
will help half the class and hurt the other half, which is what every arm measured so far looks like
from outside.

## The next construct, with its test stated

Before any per-row compensation: compute `signTw = writtenRowsTw - (rowEdge[keepRows] - rowEdge[0]) * 20`
for the table, and only shorten when it is positive, only lengthen when it is negative, and skip the
table when `|signTw| < 15`. That is one subtraction from numbers the loop already has, and it is the
input every arm so far has been missing.

Acceptance, unchanged from the 04 Dec run: on `two-tables-stacked-with-no-gap` (control 5 out, budget
4) any candidate must read `n_out <= 4` in Google; and it must not take `72_bank_statement_no_rules_
right_amounts` or `price-list-2col-dense-right-aligned` below 46/47.

## Cost

One Java change, one 38 s build, five `ConvertOne` runs, two `probe-docx.sh` arms (16 s and 12 s after
the export). The engine is reverted and rebuilt to the tree's own code; `regress.py --check` PASS; the
corpus and the published tables are untouched.

## Kept

Nothing was landed as an engine change: the arm is refuted, and the engine is back on `ef0f3dc7`. What
lands is this file - the refutation, the four-of-five structural result, and the sign rule above.
