# 18_displacement: attempt 2 on the whole-row charge - the patch is arithmetically exact and still a trade, because the residual is the TABLE TOP, not the cell charge

**06 Dec 2026 · fixer slot 23:57 IST · engine 00af61aaa2cdc786 (HEAD, unchanged) · NOT LANDED, REVERTED**

The 06:56 run measured the 05 Dec patch on all 243 documents: **8 fixed, 6 regressed**, and named the
next step as "refuse to fire when the cell is the last row's content, or when deficitTw is more than
half rowHeightTw". This run took that step, measured the fire point on the 14 documents that matter,
and found both of those discriminators dead before paying for a corpus pass.

## What is live, and what the patch changes

Live fire point, `DocxWriter.java:7412-7416` (HEAD):

```java
int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
        && !rungToPitch && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
    cellBeforeTw = rowHeightTw - cellBoxTw;      // charge the whole shortfall ABOVE the baseline
}
```

The 05 Dec patch leaves `cellBeforeTw` where the page put it and pays `deficitTw` BELOW the text as a
trailing empty paragraph. It applies clean to HEAD (4 hunks, offset 211) and builds in 37 s.

## Discriminator 1 - "deficitTw > half rowHeightTw": cannot fire, the bound is a quarter

The fire condition already requires `deficitTw * 4 <= rowHeightTw`, i.e. deficit <= 0.25 of the row.
A test for `deficitTw > rowHeightTw / 2` is therefore true on ZERO cells. The 06:56 note's first
suggestion is dead arithmetic, not a measurement.

## Discriminator 2 - the fire-point numbers do not separate the two sets

Instrumented at the fire point and run on the 8 fixed and the 6 regressed documents (`-Dp2w.wrdbg=1`):

| document | deficit tw | rowH tw | deficit/rowH | cellBox tw | rowH/pitch |
|:--|--:|--:|--:|--:|--:|
| price-list-2col-dense (FIXED) | 46 / 63 / 33 / 64 | 240 / 328 / 328 / 328 | .19 / .19 / .10 / .20 | 9 / 11 / 164 / 10 | 1.42 / 1.00 |
| bus-timetable (FIXED) | 63 / 64 | 328 | .19 / .20 | 11 / 9 | 1.00 |
| 363_warranty_card (FIXED) | 38 / 54 / 51 | 200 / 280 / 213 | .19 / .19 / .24 | 10 / 12 / 12 | 1.47 / 0.81 |
| marksheet (REGRESSED) | 54 / 28 | 280 | .19 / .10 | 11 / 140 | 1.00 |
| 68_journal_spanning (REGRESSED) | 74 | 380 | .195 | 11 | 1.00 |
| salary-slip (REGRESSED) | 62 / 48 | 320 / 252 | .194 / .19 | 9 / 11 | 0.85 / 1.00 |
| 326_itr (REGRESSED) | 54 | 280 | .193 | 11 | 1.00 |

Every ratio in the regressed set also occurs in the fixed set. The written row height equals the page's
own row pitch on 5 of 6 regressed documents AND on 5 of 8 fixed ones, so "the row is written taller
than the page drew it" is not the discriminator either.

## What the render actually does - and why the patch cannot be narrowed

Rendered HEAD and patched `.docx` to PDF for one fixed and one regressed document and compared every
word's position against the source PDF:

    marksheet   source y=355.15   HEAD y=352.10 (3.05 high)   patched y=349.40 (5.75 high)
    68_journal  source y=?        HEAD 3.05 low               patched 3.70 high

The patched text moves UP by exactly `deficit` (2.70 pt = 54 tw, 3.70 pt = 74 tw) - the patch does
exactly what it says. Then check the arithmetic against the page's own measured baseline (`cellY`,
which is the source's `origin[1]`, verified: marksheet 361.35 = source 361.35; 363 124.00 = source
124.00):

    marksheet  rowTop 350.15  true baseline 361.35  = 11.20 pt into a 14 pt row
               patched places  10.75 + 0.8*0.55 = 11.19   -> 0.01 pt error
    363        rowTop 116.00  true baseline 124.00  =  8.00 pt into a 10 pt row
               patched places   7.60 + 0.8*0.50 =  8.00   -> 0.00 pt error

**The patch is exact on both.** It still renders 2.70 pt high on marksheet. The only way both are
true is that the TABLE does not render at `rowTopPagePt`: on marksheet it renders 2.70 pt above it,
and HEAD's foot-charge of 2.70 pt was cancelling that offset by accident. On 363 the table renders
where the model says, so the patch is right there.

**So the defect the patch fixes is not in the cell charge - it is in the vertical offset of the whole
table, and the cell charge has been hiding it.** No test on `deficitTw`, `rowHeightTw`, `spanTw`,
`cellBoxTw` or `r` can separate a table that renders at its model top from one that does not, because
the number that differs is a table-level quantity that is not in scope at a cell.

## State left behind

`DocxWriter.java` is at HEAD, engine rebuilt from it (`docx fp 00af61aaa2cdc786`), corpus converted
244/244 on that engine and 237/243 scored. Nothing of this attempt is in the tree.

## What the next attempt must measure first

Print, for a table as a whole, `t.rowTopPt` and the y of the first row's rendered text in the
converted PDF, and compare that offset to `deficitTw/20`. If the offset is the deficit on the documents
that regress and 0 on the documents that improve, the fix belongs where the table is placed in the flow,
not in the cell charge - and it moves both legs, so it needs the corpus pass either way.

Numbers to beat: the 05 Dec patch fixes 8 (price-list 27.89 -> 2.69, bus-timetable 11.40 -> 0.27,
74_balance_sheet 4.80 -> 0.03, 302_radiology 1.36 -> 0.00, 362_price_list 0.82 -> 0.03, 403_crossword
0.38 -> 0.00) and regresses 6 (marksheet 10.71 -> 17.93, 68_journal 5.29 -> 9.60).
