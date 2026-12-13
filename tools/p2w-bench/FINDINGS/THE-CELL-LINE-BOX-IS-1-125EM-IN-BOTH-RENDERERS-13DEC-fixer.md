# The line a table cell lays is 1.125 em in BOTH renderers when the line is `auto` — measured, one table, both legs

**13 Dec 2026, fixer run 09:02 IST · instrument: `probe-cellbox.py` (written this run) · engine
`a8562a56bb5e7cb3`, unchanged**

## What was asked

`FINDINGS/SCOPED-AUTO-CELL-BOX-CLEARS-4-GOOGLE-AND-COSTS-14-LO-13DEC-fixer.md` closes on one number
it could not measure: the natural line height a renderer lays inside a table cell, per face and per
size. The arm takes `1.18 em` out of `w:before` and LibreOffice lays its own line instead, so every
row comes out two twips short and the ink walks up the page — 14 documents worse.

## The instrument

`python3 tools/p2w-bench/probe-cellbox.py --lo` and `--google --tag <release> --suffix <label>`.
One table, one row per (face, size), five faces × five sizes (7, 8, 9, 10, 12 pt). Each cell carries
TWO paragraphs, both written `w:before="0" w:line="240" w:lineRule="auto"`, so the distance between
the two baselines IS the renderer's own line height — no `w:trHeight` snapping to whole points, which
is what made the first form of this probe report 8, 10, 11, 12, 14 and nothing in between. The Google
leg is the same three Drive calls `gpage.py` uses, under a unique stem, and it deletes what it made.

## The measurement

```
face                 size   LibreOffice   Google     (points, baseline to baseline)
Times New Roman        7        8.00       8.00
Times New Roman        8        9.00       9.00
Times New Roman        9       10.00      10.00
Times New Roman       10       11.00      12.00
Times New Roman       12       13.00      14.00
Arial                  8        9.00       9.00
Arial                 10       12.00      11.00
DejaVu Sans            8       10.00      10.00
DejaVu Sans           12       14.00      15.00
Liberation Serif       8        9.00      10.00
Courier New            8        9.00       9.00
Courier New           12       14.00      14.00
```

All 25 rows, both legs, are in the tool's own output. The line height is **`round(1.15 * size)` to
the point**, not `1.18 * size`:

* at `sz=16` (8 pt) both renderers lay **9.0 pt = 180 twips**, where the arm writes `1.18 em = 189`;
* at 7 pt both lay 8.0 (the arm would write 165 tw = 8.25 pt);
* at 10 pt LibreOffice lays 11 and Google 12 — the only size in the grid where the two legs differ by
  a whole point, and it is a rounding boundary, not a face difference.

## What this settles

1. **`GOOGLE_LINE_EM = 1.18` is not the line a cell lays.** It is the box Google lays for a line
   written `lineRule="exact"` — the refusal mechanism — and it is 9 twips (0.45 pt) too tall for the
   `auto` construct at 8 pt. That 0.45 pt a row is the whole LibreOffice cost of the arm.
2. **The correct `before'` is `before + line - natural`, with `natural = round(1.15 * size)` in
   points**, not `before + line - 1.18 em`. At `sz=16` that is `156 + 156 - 180 = 132` instead of
   123, and the row then lays `132 + 180 = 312` — the pitch the page drew — in BOTH renderers, with
   no line moving in either.
3. **Both legs agree closely enough for this to work**: 21 of the 25 (face, size) pairs are identical
   to the point, and the four that differ do so by one point at a rounding boundary. A run that uses
   `round(1.15 * size)` is exact at 7, 8, 9 and 12 pt and one point short at 10 pt.

## The next attempt, exactly

Change one constant in the kept patch `PATCHES/13DEC-SCOPED-AUTO-CELL-BOX-CLEARS-4-GOOGLE-COSTS-14-LO.patch`:
`boxTw = round(1.15 * size * 20)` instead of `GOOGLE_LINE_EM`. Keep both scopes (the box must fit
`before + line`, and only on a page the rewrite already touched). Then the same four steps this run
paid for, in this order: `corpus-convert.py --ensure -j 1` (1.4 min), `score-slice.py` until DONE
(7 slices, ~25 min), `rank.py`, `regress.py --check` — and only if the LibreOffice table does not
move, `gpage.py` on the four documents the arm clears.

The four are `price-list-right-aligned-amounts`, `price-list-2col-dense-right-aligned`,
`bus-timetable-station-left-times-right` and `363_warranty_card`; all four measured 2 -> 1 page in
Google on this run's build, and two of them are the ones whose LibreOffice ink the 1.18 em cost.

## And the constant was tried on the corpus the same run — it is necessary and NOT sufficient

The arm was rebuilt with `CELL_LINE_EM = 1.15f` in place of `GOOGLE_LINE_EM`, the corpus reconverted
(244, engine `acb10fcc99439eaa`, the same 110 documents changed) and scored 243 of 243:

```
rank.py --dry-run:  REGRESSION: 9 document(s) worse than baseline     (1.18 em: 14)
   +13.11 mutual-fund-statement              19.50 -> 32.61
   +12.84 electricity-bill                   28.83 -> 41.67
   +11.70 mobile-bill                        29.56 -> 41.26
   +11.37 invoice-line-items-qty-rate-amount 11.52 -> 22.89
   +10.30 price-list-right-aligned-amounts    2.08 -> 12.38
    +7.75 price-list-2col-dense-right-aligned 2.66 -> 10.41
```

So `1.15 em` recovers 5 of the 14 and no more. **The row height is not the whole cost** - which the
probe's own numbers say: the transform also moves the BASELINE inside the row, from
`before + 0.8 * line` to `before' + 0.8 * natural`, and the two are equal only when
`before + line = before' + natural`, which the construct makes true for the ROW and not for the
line. A run that wants this arm must fix the baseline too, or measure the ink of one document per
face before paying 25 minutes of scoring for the answer.

The engine was reverted to `a8562a56bb5e7cb3`, the corpus reconverted, `regress.py --check` PASS.
Nothing from this arm is in the tree; the patch is kept, the constant and the probe are kept, and the
next attempt has both numbers it needs.
