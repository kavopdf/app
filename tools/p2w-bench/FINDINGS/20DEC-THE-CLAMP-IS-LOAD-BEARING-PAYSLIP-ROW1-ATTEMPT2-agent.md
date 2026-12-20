# THE CLAMP IS LOAD-BEARING — payslip row 1, attempt 2, refuted by the full corpus

**Run:** fixer `:50`, 20 Dec (started 04:50 IST).
**Row:** `pending.py` row 1, `regression:payslip-label-left-amount-right` (attempt 2 of 5).
**Engine measured:** `e453f33a7cd64d96` (tree with the patch), against HEAD `76ea28c21e01ef34`.
**Verdict: REFUTED, reverted in the same run, `regress.py --check` PASS on the reverted tree.**

---

## What the row is

`share5 5.59 -> 9.27` in LibreOffice, and Google `38/42` failing
`17_matched_runs, 18_displacement, 47_margins, 53_embedded_faces`. `47_margins` is the one that
arrived: on 11 Dec (`f8fab324`) the failing set was `17, 18, 23_line_pitch, 53`; from 15 Dec
(`574f5e4b`, commit `21aa6c2e2`) it is `17, 18, 47_margins, 53`. Across the whole store, diffing
the `failed` sets of all 244 documents between those two engines, this is the **only** document
that gained a check — the commit closed `23_line_pitch` on 49 others and is a large net gain.

## The mechanism, from the code

`DocxWriter.java:10352-10361` — "A ROW GOOGLE WOULD GROW GETS THE BOX GOOGLE ITSELF LAYS":

```java
int googleBoxTw = (int) Math.max(1L, Math.round(GOOGLE_LINE_EM * cellSz * TWIPS_PER_PT));
if (googleBoxTw > cellBoxTw && googleBoxTw <= rowLineTw
        && cellBeforeTw + googleBoxTw > rowHeightTw) {
    int shift  = Math.round(LINE_BASE * (googleBoxTw - cellBoxTw));
    int roomTw = Math.max(0, rowHeightTw - googleBoxTw);
    cellBeforeTw = Math.max(0, Math.min(cellBeforeTw - shift, roomTw));   // <-- the clamp
    cellBoxTw = googleBoxTw;
}
```

The arm's identity is `before + LINE_BASE * box = const`, so the baseline does not move. When the
clamp binds, the identity no longer holds and the baseline rises by `0.2 * (googleBox - cellBox)`.
On payslip's YTD table (six single-line rows, 11.6 pt pitch, 8 pt cell): `googleBox = 189 tw`,
hairline `11 tw`, `shift = 142 tw`, `before = 221 tw` from the fill arm, `roomTw = 232 - 189 = 43`.
`221 - 142 = 79 > 43`, the clamp binds on all six rows, and the baseline rises `36 tw = 1.8 pt` —
which is the sign and size of the measured LibreOffice `med_dy = -2.4 pt` and of `47_margins`
failing in Google.

## The change that was tried, and why it is wrong

Drop the clamp, keep the box Google's, and let `w:before` keep the baseline:

```java
cellBeforeTw = Math.max(0, cellBeforeTw - shift);   // no min(..., roomTw)
cellBoxTw = googleBoxTw;
```

The reasoning that made it look safe: a row is written `hRule="atLeast"`, so a row that cannot hold
`before + box` grows instead of clipping, and LibreOffice and Google then lay the same
`before + 1.18 em` — the two renderers agreeing by construction.

**It is wrong, and the measurement says so.** The engine's page-height model charges a table by
`w:trHeight` alone (`spacingTw()`, `DocxWriter.java:654-662`). Letting `before + box` pass
`w:trHeight` makes the row grow **in the renderer** while the model still believes the page is the
height it declared — so every row below the table moves down, cumulatively, and the page is no
longer the page the engine laid out.

## The measurement — full corpus, both engines, 243 of 243 documents

`P2W_ENGINE_SRC=<tree> python3 benchmarks/p2w.py --budget 240` until `measured 243/243`, on
`e453f33a`. Compared against `benchmarks/RANKING.csv` (HEAD, `76ea28c2`):

| document | share5 HEAD | share5 patched | delta |
|---|---|---|---|
| 302_radiology_report | 0.00 | 33.46 | **+33.46** |
| table-across-page-break-repeated-header | 2.01 | 32.40 | **+30.39** |
| balance-sheet-two-columns-of-figures | 2.10 | 32.32 | **+30.22** |
| 363_warranty_card | 7.63 | 35.47 | **+27.84** |
| payslip-label-left-amount-right | 9.27 | 34.58 | **+25.31** |
| 362_price_list_dense | 0.07 | 14.41 | +14.34 |
| 02_stamp_rotated_15deg_upleft | 0.17 | 11.65 | +11.48 |
| 406_passport_mrz_page | 8.30 | 18.29 | +9.99 |
| eway-bill | 0.19 | 4.83 | +4.64 |
| 01_stamp_rotated_15deg_upright | 4.05 | 8.45 | +4.40 |
| 03_stamp_vertical_90deg | 22.64 | 24.98 | +2.34 |
| itr-computation-with-slab-table | 77.77 | 79.00 | +1.23 |
| 403_crossword_puzzle | 1.40 | 2.28 | +0.88 |
| 300_prescription_rx | 4.76 | 5.55 | +0.79 |
| price-list-2col-dense-right-aligned | 2.66 | 3.28 | +0.62 |
| salary-slip-corporate | 8.83 | 9.07 | +0.24 |

**16 worse, 2 better** (`gst-invoice-3line-items` 13.32 -> 12.83, `purchase-order` 18.44 -> 18.26).
The document the change was written for got **three and a half times worse**, not better. Under
OWNERSHIP 4d this is not a trade to be weighed: it is reverted in the run that made it, which is
what was done.

## What this now proves, and what it rules out

1. **The clamp is load-bearing.** It is not a defensive bound on a theoretical overflow; it is what
   keeps `w:trHeight` an honest declaration of the page height the engine laid out. Any future arm
   that wants the baseline back must pay for it *inside* `w:trHeight` — by declaring a taller row —
   and must then be measured against the page count, because a taller row is page height.
2. **The arm-off variant is ruled out by arithmetic, not needing a run.** Turning the arm off where
   the clamp binds restores `23_line_pitch` (the hairline box is a lie about the pitch) in exchange
   for `47_margins`. That is a swap of one failing check for another on the same document, and a
   regression against the current verdict — it cannot land.
3. **The remaining honest angle for this row** is the row's own declared height: payslip's YTD rows
   declare 232 tw (11.6 pt) and Google's line box is 189 tw (9.45 pt) with the baseline at 230 tw,
   so `before + box` cannot fit at the PDF's baseline by 36 tw. The fix has to be a *taller row*
   charged to the page, not a smaller `before` — and that is a page-height change, which is the
   class the 07-10 Dec runs measured and refused document-wide. Attempt 3 should start from the
   page's foot room on this document, not from `w:before`.

## The number this run leaves behind

Nothing landed. `regress.py --check` on the reverted tree:

```
PASS - nothing got worse in both formats, and the table matches this engine.
```

The corpus cache and the published `RANKING.csv` were never published from the patched engine:
`rank.py` was not run, `benchmarks/RANKING.csv` is unchanged, and the patched corpus was restored
from a byte copy taken before the patch.

---

# ATTEMPT 3 — the arm-off guard, measured on one document

The arm-off variant (where the `roomTw` clamp would bind, leave the row untouched) was built and
measured on `payslip-label-left-amount-right` with `measure1.py`, the same tool on both engines:

| engine | share5 | share10 | median pt | max pt | recall |
|---|---:|---:|---:|---:|---:|
| HEAD `76ea28c2` | **9.27** | 0.00 | 1.44 | 4.32 | 100.00 |
| arm-off guard | **8.28** | 0.00 | 1.44 | 4.32 | 100.00 |

`9.27` is exactly `benchmarks/RANKING.csv`'s row for this document, so the instrument and the table
agree, and the `0.99` gained is entirely in the `>5 px` tail: median and max are unchanged.

**It still cannot land.** The guard puts the cell's box back to the hairline (0.069 em), and that is
precisely what `23_line_pitch` detects — so it buys `47_margins` with `23_line_pitch` on the Google
leg. That is one check worse on the same document, which the 19 Dec hard rule forbids, so it was not
carried to the full corpus and the tree was reverted.

## The structural obstacle for attempt 4, written down so nobody rediscovers it

The only fix that satisfies both checks is: keep Google's box (pitch correct), keep the baseline
(`before = before0 - shift`), and declare the row TALLER by the overflow so the engine's own page
model stays true — the model charges a table by `w:trHeight` alone (`spacingTw()`,
`DocxWriter.java:654-662`), which is why attempt 2 moved everything below the table.

That is not a three-line change today: `w:trHeight` is emitted at `DocxWriter.java:9894`, inside
`<w:trPr>`, **before** the cell loop that computes `cellSz`, `cellBoxTw`, `cellBeforeTw` and
therefore the overflow, at `10352-10361`. The arm has to be hoisted into the row pre-pass (or the
row height deferred until after the cells are laid) before it can pay for itself. Any run that tries
this must then measure the page count on the full corpus, because a taller row is page height.
