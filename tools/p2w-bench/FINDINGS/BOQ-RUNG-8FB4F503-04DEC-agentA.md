# boq-tender-bill-of-quantities — the commit that regressed it, and the minimal change that restores it

Investigation only. No engine change was committed; the working tree is clean at `6e544f5b` and
every experimental edit was made in a throwaway `git worktree` (`/scratch/work/wt`) and reverted.

Baseline engine for the 15 Nov table is `ead0d0e` (per `f6ab6874`: "the only state that reproduces
the 15 Nov ranking exactly").

## 1. The commit

**`8fb4f503` — "p2w fixer 27nov: table gap spent as w:before (70%), pitch-bound rows declared 10
twips under, gated on 5 pt of room under the row's own text" (27 Nov 2026).**

`app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, the table row loop:

```java
// added by 8fb4f503, constants at line 54-58
private static final int ROW_RUNG_UNDER_TW = 10;   // 0.5 pt
private static final int FOOT_ROOM_MIN_TW  = 100;  // 5 pt

boolean pitchBinds = rowLineTw <= rowTwHere;       // the pitch, not the content, lays the row
...
boolean footRoom = ...;                            // the row's lowest baseline leaves >= 5 pt below
if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW)
    rowHeightTw -= ROW_RUNG_UNDER_TW;              // <-- declared w:trHeight drops 10 twips
```

Before: a pitch-bound row was declared at its own height. After: every pitch-bound row with 5 pt of
foot room is declared 10 twips (0.5 pt) shorter. The same commit also changed the table-gap spend
from `Math.min(wantTw, roomTw)` to `Math.round(0.70f * wantTw)` — that half is irrelevant to this
document (measured: share1 is identical with the rung at 0, so only the row height moved).

Why it moves a bill of quantities: boq is a **26-row, uniform, ruled table** whose source pitch is
exactly **18.40 pt on every row** (measured from the source PDF's horizontal rules: 26 consecutive
gaps of 18.40 pt). The rung subtracts 0.5 pt from each row, and the error is **cumulative** — there
is nothing in the row loop that bounds the running total. The `.docx` shows it directly: the same
26 rows are declared `360/380` at `ead0d0e` and at HEAD-with-rung-0, and `350/370` (plus three
`365`s, where `89263eab`'s excess charge takes another 5) at HEAD.

## 2. Measured share5 (all LibreOffice — the same renderer RANKING.csv is measured on)

Measured with `benchmarks/p2w.py` `measure_doc()` on one-page renders of the document, engine built
per commit from a worktree, `ConvertOne` per document per JVM.

| engine | commit | share5 | share1 | median_pt | max_pt |
|---|---|---:|---:|---:|---:|
| 15 Nov baseline | `ead0d0e` | **7.10** | 17.23 | 1.44 | 28.80 |
| parent of the rung | `c11b57a8` | **0.62** | 11.46 | 0.96 | 12.96 |
| the rung lands | `8fb4f503` | **41.95** | 57.04 | 4.80 | 15.84 |
| day before the 04 Dec engine commit | `2f614db6` | **41.95** | 57.04 | 4.80 | 15.84 |
| HEAD | `89263eab` | **41.48** | 57.04 | 4.80 | 16.32 |
| `8fb4f503` + `ROW_RUNG_UNDER_TW=0` | — | **0.62** | 11.46 | 0.96 | 12.96 |
| HEAD + `ROW_RUNG_UNDER_TW=0` | — | **0.62** | 11.46 | 0.96 | 12.96 |

The instrument is calibrated at both ends: 7.10 is the `RANKING-BASELINE.csv` row and 41.48 is the
`RANKING.csv` row, both reproduced digit for digit.

Reading the ladder: `8fb4f503` alone is **+41.33** of the rise (0.62 -> 41.95). Everything between
27 Nov and 03 Dec moved the document by **zero** (41.95 at `2f614db6`). `89263eab` (04 Dec) moved it
**-0.47** (41.95 -> 41.48), which its own finding records. Nothing else in the range contributes.

`ead0d0e` (7.10) is *worse* than the state immediately before the rung (0.62): the 15 Nov baseline was
not this document's best state, so removing the rung lands **below** the baseline, not merely back on it.

Mechanism, confirmed in the render: LibreOffice lays `w:trHeight` about 1:1. Rendering the two docx
and reading the rule positions of the produced PDF gives, for the rung engine, row spacings
17.5/18.5 pt (declared 350/370), and for the rung-0 engine 18.0/19.0 pt (declared 360/380), against a
source pitch of 18.40 pt. The rung engine's rows average 18.0 pt — 0.4 pt short per row, ~13 pt at
the foot of the table, which is the displacement share5 is counting.

## 3. Ranked candidates

1. **`8fb4f503`** — the cause. Proved by bisect, above.
2. `89263eab` (04 Dec, "bound a table's cumulative row excess, with a row-class ceiling") — adds
   `ROW_EXCESS_BUDGET_TW = 120`, `ROW_RUNG_DOWN_TW = 5`, `ROW_EXCESS_MIN_ROWS = 4` and charges a tall
   row the lower rung when a table carries more than 120 twips over its short rung. It **improves**
   this document (41.95 -> 41.48) and is the commit that took boq 45/47 -> 46/47 in Google. It is a
   partial bound on exactly the accumulation `8fb4f503` introduced, but it bounds the excess of tall
   rows, not the shortfall of the rung. Not a cause.
3. `33863086` (27 Nov, "a single-line cell is written at its row's height") — touches `w:trHeight`
   for single-line cells, and is a plausible candidate on inspection, but is **measured neutral**
   here: the document is 41.95 both at `8fb4f503` and at `2f614db6`, which spans it.
4. `9f0a8207`, `5e0af50d`, `0554e8ca`, `cf2f9c6f` etc. (16–26 Nov) — inside `c11b57a8`, which
   measures 0.62, i.e. they **improved** this document. The font renames (`b66d1cba`/`49afd2ea`) and
   the foot-box change (`925d76b9`/`5b0480b2`) were reverted and are not in HEAD's engine.

## 4. Minimal change that restores it

**One line**, `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java:54`:

```java
private static final int ROW_RUNG_UNDER_TW = 10;   ->   private static final int ROW_RUNG_UNDER_TW = 0;
```

Measured: boq 41.48 -> **0.62** at HEAD (below the 15 Nov baseline of 7.10).

What else it touches, measured at HEAD, rung 10 -> rung 0 (LibreOffice share5):

| document | rung 10 | rung 0 |
|---|---:|---:|
| `boq-tender-bill-of-quantities` | 41.48 | **0.62** |
| `table-with-no-header-row` | 47.48 | **0.61** |
| `electricity-bill` | 36.78 | **1.33** |
| `mobile-bill` | 30.09 | **1.55** |
| `marksheet-subject-left-marks-right` | 8.69 | **0.32** |
| `price-list-2col-dense-right-aligned` | 2.69 | 2.69 (unchanged) |
| `table-inside-two-column-page` | 30.72 | 35.87 (worse, +5.15) |

The repo's own 28 Nov full-corpus rung-0 table (`FINDINGS/RANKING-rung0-FULL-CORPUS-28NOV.csv`,
engine `b6485949`, 213 rows) says rung-0 was 64 better / 57 worse against the 15 Nov baseline on that
tree. Two of its named casualties have since stopped mattering: `price-list-2col-dense-right-aligned`
(2.69 -> 27.89 there) is **unchanged** at HEAD, and `marksheet-subject-left-marks-right` (5.21 there)
**improves** at HEAD. `table-inside-two-column-page` is still a casualty.

### The catch, stated plainly

The rung is not a bug in Google's terms. It exists because Google lays a declared `w:trHeight` about
1.5x the declaration's change — on a page whose pitch is 18.40 pt, a declared 360 lays 19.15 pt and a
declared 350 lays 18.40 pt exactly (27 Nov, four declarations, one document, measured through Drive).
LibreOffice lays 1:1, so the same declaration is right for Google and 0.5 pt/row wrong for LibreOffice.

The repo's own Google records, which I read but did **not** measure:

* boq is **45/47 both immediately before the rung (26 Nov, `a4d8fca4`) and after it (27 Nov,
  `a05b20eb`)** — the rung is invisible to Google's 47 checks on this document, and the 46/47 arrives
  only on 04 Dec with `89263eab`.
* `mobile-bill` and `electricity-bill` went **46/47 -> 47/47 exactly at the rung** and are 47/47 now.

So the one-line revert buys back the LibreOffice number (which is the regression gate's metric) and
would very likely cost `mobile-bill` and `electricity-bill` one Google check each. If that trade is
unacceptable, the change that keeps both is not a constant but a per-row quantity: subtract the rung
only where the declaration stands over the row's measured source pitch (the row loop already computes
that pitch as `rowEdge[r+1] - rowEdge[r]` in the `footRoom` block). That is the shape the 28 Nov
finding also names; it is a few lines, and **I did not build or measure it**.

## 5. Not determined

* Any Google measurement of the change. `boq` is 46/47 on the current engine per the store; whether
  rung-0 moves that number, in either direction, needs Drive exports I could not run.
* Whether `60_text_column_right_edge` would clear. It is a **horizontal** failure — source right edge
  472.29 pt against the render's 451.54 pt, -20.74 pt — driven by font/column width, not row height
  (`FINDINGS/60-COLUMN-RIGHT-EDGE-0137-27NOV.md`), and it has been failing since at least 19 Nov
  (boq 43/47 then). The rung change should not touch it; unverified.
* A full 244-document rung-0 pass at HEAD. Only six documents were re-measured; the corpus-wide
  claim above is the 28 Nov table, labelled as such.
