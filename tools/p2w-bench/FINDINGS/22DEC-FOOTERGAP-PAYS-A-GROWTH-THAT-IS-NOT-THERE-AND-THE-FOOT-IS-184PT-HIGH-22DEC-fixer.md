# 22 Dec: the FOOTERGAP shave pays a growth the renderer never applies — 21 documents measured in Google, 0 gained, 2 lost one check. Reverted.

**Run:** fixer, 22 Dec 16:50–18:10 IST · **Row:** `open:balance-sheet-and-profit-loss`, row 1 of
`pending.py`, attempt 1 of 3 · **Outcome:** reverted, measured on the primary renderer.

---

## The mechanism, measured to the twip on the engine in the tree

`balance-sheet-and-profit-loss` is 45/47 in Google and fails exactly `18_displacement` and
`44_header_footer`. Its committed verdict records the foot band at **dy -184.09 pt** on page 2 and
**-178.12 pt** on page 1 — 184 pt high on an 841.9 pt sheet, which is both checks.

`DocxWriter` with `-Dp2w.debugBudget=1 -Dp2w.debugFlow=1` on the tree's engine:

    page 1: BUDGET written=16314 flow=16584 extra=1250 pinned=62 cellGrow=4000 budget=16836
            FOOTERGAP grow=4000 gave=4000 auto=12707 budget=16836
    page 2: BUDGET written=16319 flow=16549 extra=1704 pinned=57 cellGrow=3520 budget=16836
            FOOTERGAP grow=3520 gave=3520 auto=13443 budget=16836

`cellGrowPinnedTw` is the part of the charge a row's own `w:trHeight` cannot absorb — i.e. the growth
the renderer will actually apply. It is **62 twips on page 1 and 57 on page 2**, against a charge of
4000 and 3520. So the arm gave up **4000 twips (200 pt) of the footer's gap to pay a growth of 62
twips**, 1.6 % of the charge — the same ratio `375_attendance_register` was measured at on 13 Dec and
called an invented growth (`DocxWriter.java:2776-2783`).

The footer's `w:before` on page 2 of the tree's build is **1294 twips = 64.7 pt** against the source's
own 248.2 pt gap. 248.2 − 64.7 = 183.5 pt, against the measured 184.09. The shave *is* the displacement.

The CELLGAP arm at `DocxWriter.java:2640` has been scoped by `cellGrowPinnedTw` since 11 Dec with that
measurement in its comment. The FOOTERGAP arm at `:2763` predates the distinction and shaves the raw
charge.

## The arm

One guard, the file's own measured quarter (`pinned * 4 >= charge`, the same expression already at
`:2784`):

```java
boolean growIsReal = ctx.cellGrowPinnedTw * 4 >= cellGrowTw;
if (growIsReal && cellGrowTw >= FOOTER_SHAVE_MIN_TW && autoTw + cellGrowTw > pageBudgetTw) {
```

The four page-count refusals this arm cleared on 10 Dec are 320 (1814 of 3507 pinned, 52 %), 341
(1300 of 3450, 38 %), 360 (1960 of 2336, 84 %) and 390 (1311 of 2280, 57 %) — every one over the line,
so the guard keeps every refusal the arm ever cleared.

## Blast radius, measured, not reasoned

Every document converted one at a time on the tree's engine with both debug properties; the pages where
`FOOTERGAP` paid something with `pinned * 4 < cellGrow`:

    78 pages paid before the patch; the quarter bound removes it on 10 pages in 21 documents

`375_attendance_register` (26/1612), `402_calendar_month_grid` (0/1634), `balance-sheet-and-profit-loss`
(62/4000, 57/3520), `bank-statement-5-pages` (0/3775 ×5), `boq-tender-bill-of-quantities` (20/4056),
`electricity-bill` (172/3700), `form16-part-b` (36/2560, 36/2400), `gst-invoice-multipage-item-table`
(0/1963 ×3), `insurance-policy-schedule` (158/3496), `invoice-line-items-qty-rate-amount` (212/2028),
`landscape-page-inside-portrait-document` (95/1804), `marksheet-university-consolidated` (294/3360),
`mobile-bill` (266/3904), `mutual-fund-statement` (0/3087, 98/1560), `one-page-rotated-180-degrees`
(95/1804), `purchase-order` (156/1872), `salary-slip-factory-wages` (314/3720),
`table-across-page-break-repeated-header` (0/3171 ×2), `table-with-no-header-row` (228/4264),
`two-tables-stacked-with-no-gap` (227/2132), `very-long-single-column-table` (390/5740 ×2, 320/4756).

## The measurement: all 21 through Google Docs, before vs after

Release `fix22dec-footgap-quarter`, assets published from this build, `gcheck.py --tag
fix22dec-footgap-quarter --suffix fgq1 --stems-from <the 21> --jobs 4`: **21 of 21 measured, 0
refused-or-failed.** The record each one wrote was compared against `HEAD:benchmarks/gverify/<stem>.json`.

| document | before | after | checks gained | checks lost | pages |
|---|---|---|---|---|---|
| `balance-sheet-and-profit-loss` | 45/47 | **44/47** | — | `23_line_pitch` | 2 → 2 |
| `boq-tender-bill-of-quantities` | 45/47 | **44/47** | — | `23_line_pitch` | 1 → 1 |
| `375_attendance_register` | 44/47 | 44/47 | — | — | 1 → 1 |
| `402_calendar_month_grid` | 46/47 | 46/47 | — | — | 1 → 1 |
| `bank-statement-5-pages` | 43/47 | 43/47 | — | — | 5 → 5 |
| `electricity-bill` | 46/47 | 46/47 | — | — | 1 → 1 |
| `form16-part-b` | 45/47 | 45/47 | — | — | 2 → 2 |
| `gst-invoice-multipage-item-table` | 43/47 | 43/47 | — | — | 4 → 4 |
| `insurance-policy-schedule` | 46/47 | 46/47 | — | — | 1 → 1 |
| `invoice-line-items-qty-rate-amount` | 46/47 | 46/47 | — | — | 1 → 1 |
| `landscape-page-inside-portrait-document` | 46/47 | 46/47 | — | — | 3 → 3 |
| `marksheet-university-consolidated` | 46/47 | 46/47 | — | — | 1 → 1 |
| `mobile-bill` | 46/47 | 46/47 | — | — | 1 → 1 |
| `mutual-fund-statement` | 42/47 | 42/47 | — | — | 2 → 2 |
| `one-page-rotated-180-degrees` | 42/47 | 42/47 | — | — | 2 → 2 |
| `purchase-order` | 46/47 | 46/47 | — | — | 1 → 1 |
| `salary-slip-factory-wages` | 45/47 | 45/47 | — | — | 1 → 1 |
| `table-across-page-break-repeated-header` | 44/47 | 44/47 | — | — | 3 → 3 |
| `table-with-no-header-row` | 46/47 | 46/47 | — | — | 1 → 1 |
| `two-tables-stacked-with-no-gap` | 46/47 | 46/47 | — | — | 1 → 1 |
| `very-long-single-column-table` | 45/47 | 45/47 | — | — | 3 → 3 |

**0 documents gained a check. 2 lost one. 0 page counts moved. 0 new refusals.** OWNERSHIP 4d refuses
it at that measurement, so the engine was reverted, the corpus reconverted at `bd92cc904b0c3beb`, and
`regress.py --check` prints PASS.

## What the measurement actually found — the half that is worth more than the arm

1. **The shave is real and it is most of the displacement.** With the shave gone,
   `balance-sheet-and-profit-loss` moves from `med_dy -14.4 / worst 184.1` to `med_dy -8.0 / worst
   63.9`, and `18_displacement` stops being a 184 pt page move. 120 of the 184 pt was the shave.

2. **The shave is not the row's root cause.** After it, `n_out` is still 168 of 172 and the worst run
   is still 63.9 pt on page 2 (page budget 5). The page's flow is genuinely ~64 pt longer than the
   source's, and that is `23_line_pitch`'s and `18_displacement`'s shared residual — a body-flow
   question, not a gap question. **A gap shave can only place the foot; it cannot shorten the flow.**

3. **Removing the shave ENGAGES the auto rewrite, and the rewrite costs a check.** The shave existed
   to make the page fit; with it gone the page is over the budget on the model's own terms and the
   AUTO construct rewrites every line box (`FLOW page=2 ... f=0.98974824`). That is where
   `23_line_pitch` comes from on both documents that lost a check. So the two are coupled: any arm
   that returns the gap must also keep the page under the budget, or it buys a gap and pays a line
   pitch.

## What the next attempt on this row should do

Not a fifth gap shave. `18_displacement` on this document is a **flow-length** defect: the render's
content is 64 pt longer than the source's on page 2 and the shave was hiding it behind a 184 pt foot.
The measurable next step is to compare the Google render's per-paragraph line count and pitch against
the source's on this document (the instrument exists: `-Dp2w.debugFlow` prints `writtenTw` and `f` per
page), and to state whether the 64 pt is lines or pitch before touching a gap again.

The 20 documents that did not move at all are the useful control: the quarter bound changes their
bytes and their Google score is identical, so `cellGrowPinnedTw` is a correct description of the
growth on them and an arm aimed at the growth itself has a clean 20-document base to be measured on.
