# THE ROW RUNG IS A GOOGLE STAIRCASE TRICK, AND IT LOSES HEIGHT IN EVERY RENDERER THAT HONOURS THE DECLARATION

07 Dec 2026, fixer. Landed in `fa45d2ba`.

## What the rung is

`DocxWriter.table()` declares a pitch-bound row's `w:trHeight` ten twips under the page's own
pitch:

```java
if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW) rowHeightTw -= ROW_RUNG_UNDER_TW;
```

The reason is real and measured. Google does not lay a declared row height at the declaration; it
lays it at `laidTw(d) = (round(d / 15) + 1) * 15` twips, a staircase one 0.75 pt bucket above the
declaration. A row the page drew at a 360 tw pitch (18.00 pt) declared at 360 is laid at 375 tw
(18.75 pt) — one pixel too tall, every row, for as long as the table runs. Declaring 350 lands the
staircase on 360 exactly.

## What it costs

LibreOffice and Word honour the declaration itself under `hRule="atLeast"`. They lay the row at
`max(declared, content)`, and where the content is shorter than the pitch — which is the case the
rung is written for, because that is what `footRoom` tests — they lay it at the **declaration**.
So every runged row is laid `ROW_RUNG_UNDER_TW` = 10 tw = 0.5 pt **short** of the page's pitch, and
the shortfall ACCUMULATES down the table.

The pixel metric scores a text pixel wrong at 5 pt. `5 pt / 0.5 pt per row = 10 rows`. Past ten
rows the rung has, by arithmetic, pushed the foot of the table out of tolerance in the renderer
that honours the declaration.

## The measurement

`very-long-single-column-table`, 99 rows over 3 pages, one instrument (`p2w.measure_doc`), one
document, three arms:

| arm | change | share5 | median_pt | max_pt |
|---|---|---|---|---|
| HEAD | the rung, as committed by `8fb4f503` | **38.84** | 3.84 | 15.36 |
| A1 | `ROW_RUNG_UNDER_TW = 0` | **2.36** | 0.96 | 5.76 |
| A2 | `rowLineTw += ROW_RUNG_UNDER_TW` when the rung fires | 38.84 | 3.84 | 15.36 |
| A3 | rung refused when `keepRows > 10` | **2.36** | 0.96 | 5.76 |

- **A1 proved the rung is the whole regression.** 36.48 share points, on one constant.
- **A2 proved the obvious compensation does not reach the content.** These cells are written
  through the single-paragraph path, whose box is not `rowLineTw`; giving the ten twips back there
  changed nothing at all — byte-identical measurement, 38.84.
- **A1 was not landable** and that is the point of A3: a sub-agent two-arm corpus build with only
  that constant zeroed found **20 documents worse in LibreOffice**. The rung is free on a short
  table and expensive on a long one, and a constant cannot tell them apart. `keepRows` can.

## The landing

`ROW_RUNG_MAX_ROWS = 10`, derived from the tolerance rather than chosen. A table of ten rows or
fewer keeps the rung unchanged, so the Google staircase it was written for is still paid there.

Full corpus, 243 of 243 scored on engine `7937e17cfa17d32a`:

- **25 documents better, 0 worse** than the previously published table.
- documents still worse than the 15 Nov baseline: **84 -> 63**.
- `rank.py` verdict: `OK: no regressions against baseline`.
- `regress.py --check`: `PASS - nothing got worse in both formats`.
- txt: 244 scored, 244 unchanged, 233 of 244 clean.

Worst movers: `table-with-no-header-row` 46.58 -> 0.61 (its 15 Nov baseline), `boq-tender-bill-of-quantities`
41.48 -> 0.63, `very-long-single-column-table` 38.84 -> 2.36, `balance-sheet-and-profit-loss`
36.69 -> 0.21, `table-across-page-break-repeated-header` 33.52 -> 0.54, `electricity-bill`
36.78 -> 6.32.

## What this does NOT establish

**The Google leg is BLIND for this commit.** `regress.py --check` says so in its own words: no
Google result in the store is newer than the engine source, so the PASS covers the LibreOffice leg
only. The rung was introduced *for* Google, so removing it on long tables could cost a Google check
on some of the 25 documents. The prior store readings do not suggest it does on the worst one —
`very-long-single-column-table` was 42/47 with `worst_dy` 656.7 on the 25 Nov engine (no rung) and
43/47 with `worst_dy` 650.5 on 26 Nov (with rung), i.e. the rung moved one check and 6 pt on a
document whose dominant error is 650 pt — but one document is not 25.

**The next run must collect the Google results for the 25 documents in
`benchmarks/DOCX-CHANGED.json` before believing this.** If any of them loses a Google check, the
guard's number is wrong and `ROW_RUNG_MAX_ROWS` must come down, not the finding.

## The constructive form of the fix, for whoever takes it further

There IS a declaration that satisfies both renderers, and it is not a different rung value — it is
content binding. If the cell's own content reaches the pitch, both renderers lay the pitch:
Google at `max(staircase(d), content)` and LibreOffice at `max(d, content)`. So the row would be
declared at the pitch *and* carry content of the pitch, and the staircase would stop mattering.
The arithmetic rules out every declaration-only answer: to land the staircase on 360 the
declaration must lie in `[337.5, 352.5)` tw, and every value in that band is below 360, so
LibreOffice loses between 0.4 and 1.1 pt per row whatever number is chosen. A2 is the evidence that
this engine's cell path does not currently let the content carry the pitch; making it do so is the
real fix, and it is a bigger change than this guard.
