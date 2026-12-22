# THE FOOTERGAP FALLBACK PAYS GROWTH THE BAND ARM HAS ALREADY REFUSED

**22 Dec, relay (fixer slot). Attempt 1 on `open:balance-sheet-and-profit-loss`, outcome `reverted`.
Engine reverted, corpus reconverted to `bd92cc904b0c3beb`, `regress.py --check` back to "no document
got worse".**

---

## 1. The defect, in one paragraph

`DocxWriter.java:2784` pays a page's estimated table growth out of the page's own footer gap, and it
refuses to do so when the growth is *invented* - `ctx.cellGrowPinnedTw * 4 >= cellGrowTw`, the
quarter rule the comment at `:2772` derives from a measurement on `375_attendance_register`
(26 twips of 1612, 1.6 percent). **The fallback 12 lines below it, `shaveLastGap` at `:2789`, never
reads that discriminator.** So on a page where the band arm correctly refuses the charge, the
fallback takes the same charge off the footer's gap, and the footer lands wherever the subtraction
leaves it instead of at the y the page drew it at.

## 2. The measurement, from the engine's own instrumentation

`-Dp2w.debugFlow=1 -Dp2w.debugBudget=1`, `ConvertOne` on the source PDF, at HEAD:

```
BUDGET written=16314 flow=16584 extra=1250 pinned=62 cellGrow=4000 budget=16836
FOOTERGAP grow=4000 gave=4000 auto=12707 budget=16836
FLOW page=1 flowTw=16584 budgetTw=16836 overTw=-252 needTw=16584 writtenTw=12707
BUDGET written=16319 flow=16549 extra=1704 pinned=57 cellGrow=3520 budget=16836
FOOTERGAP grow=3520 gave=3520 auto=13443 budget=16836
FLOW page=2 flowTw=16549 budgetTw=16836 overTw=-287 needTw=16549 writtenTw=13443
```

* `pinned=62` against `cellGrow=4000` is **1.55 percent** - the same reading the code already calls
  "the growth is invented" on `375_attendance_register`.
* `62 * 4 >= 4000` is **false**, so `shaveBandGap` returned 0 and the arm refused the charge.
* `shaveLastGap` then returned the whole 4000 twips, and `writtenTw` fell from 16584 to 12707.
* Both pages were **under** the budget before the shave (`overTw=-252`, `-287`). There was nothing
  to pay for.

## 3. Why the 4000 twips cannot be real

The document's tables are 25 and 22 rows, every one `w:trHeight w:val="360" w:hRule="atLeast"`
(18 pt), and every cell paragraph carries `w:line="10" w:lineRule="exact"` at `w:sz="14"` (7 pt).
`googleLineExcessTw(7 pt)` charges Google's box (7 x 1.15 = 8.05 pt) less the 10-twip exact line,
i.e. ~151 twips a row, and `table()` sums it as `cellGrowTw` - 25 x 151 = 3775, 22 x 139 = 3520.
**A row already declared `atLeast` 360 twips cannot grow by 151 twips for an 8 pt line.** The growth
is charged, never applied. That is exactly what `cellGrowPinnedTw` is for, and it computes 62 here.

## 4. What the change did, measured in Google on both builds

The change was one condition:

```java
// DocxWriter.java:2789
- if (gaveTw == 0) {
+ if (gaveTw == 0 && ctx.cellGrowPinnedTw * 4 >= cellGrowTw) {
      gaveTw = shaveLastGap(pg, cellGrowTw);
  }
```

Same PDF, same instrument, both builds through Drive (`gmeasure.py --drive`, then
`gverify.py --collect`):

| | HEAD `bd92cc904` | patched `dd2570e9` |
|---|---|---|
| pages source -> Google | 2 -> 2 | 2 -> 2 |
| checks (Google) | **45 / 47** | **44 / 47** |
| checks (LibreOffice) | 45 / 47 | 45 / 47 |
| `18_displacement` med_dy | -14.4 pt | **-8.0 pt** |
| `18_displacement` worst_dy | 184.09 pt | **63.87 pt** |
| footer run dy, page 1 | -184.09 pt | **-42.49 pt** |
| footer run dy, page 2 | -184.09 pt | **-63.87 pt** |
| Google ink, page 1 bottom | 646.4 pt | **776.3 pt** (source 817.8) |
| Google ink, page 2 bottom | 640.4 pt | **754.9 pt** (source 817.8) |
| emitted footer `w:before` | 530 / 1294 tw | **3128 / 3574 tw** |
| failing checks | 18, 44 | 18, 44, **23_line_pitch** |

The footer moves **130 pt** back towards the y the page drew it at and the page count does not
change - and the document **loses one check**. `23_line_pitch` reads the median of paired
within-column line gaps and passes only at `<= 1.0 pt` (`verify_google.py:6617`); moving one gap
from -207 pt to -77 pt changes which lines pair into a column and moves that median over the line.

**So it is reverted. No document gets worse, and 45 -> 44 is worse.**

## 5. What is left, and it is one number

The footer still lands 42 pt high (page 1) and 64 pt (page 2) because the page's *own* budget cannot
hold it even with the shave refused:

```
flow=16584  budget=16836   -> 252 twips of slack, the footer fits
google=17564 (exact 16314 + extra 1250)  ->  728 twips OVER, and fitPage spends those 728 twips
                                              out of the footer's gap, which is why dy is -42 pt
```

`googleExtraTw=1250` is the same family of charge as `cellGrowTw`: a body-line line-box excess that
is charged to the page's height. The body's own displacement after the change is `med_dy -8.0`, so
the 1250 twips (62.5 pt) is largely not applied by Google on this document either. **The next
attempt on this row is not another footer arm - it is the same `pinned` question asked of
`googleExtraTw` on body lines** (`DocxWriter.java:6337`, `:7301`), measured the same way: does the
document's `med_dy` scale with the charge, or not.

## 6. Blast radius, measured

`corpus-changed.py --record` on the patched build: **13 of 244 `.docx` changed** - the arm reaches
only pages that (a) carry a table with a charged cell growth, (b) have a last paragraph gap to take
it from, and (c) sit on a page whose estimated Google height overruns the budget. A 13-document
population is cheap to measure in Google; it was not measured beyond the one document because the
one document already decided the outcome.

## 7. Reproduction

```
bash tools/p2w-bench/pod-prep.sh
cd tools/engine-verify && java -Dp2w.debugFlow=1 -Dp2w.debugBudget=1 \
  -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
  ConvertOne /scratch/work/p2w/corpus/balance-sheet-and-profit-loss.pdf /scratch/work/one
```
Then `gmeasure.py --drive <docx> <s3key> --as balance-sheet-and-profit-loss` and
`gverify.py --collect balance-sheet-and-profit-loss /scratch/work/exp/<render>.pdf`.
