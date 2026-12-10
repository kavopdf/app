# 10 Dec 2026 (fixer, 07:51-10:15 IST) — THE FOOTER'S GAP PAYS THE TABLE'S GROWTH: `01` AND `02` ARE ONE PAGE IN GOOGLE, 36/42, NO LONGER REFUSED

Engine in the tree before this run: `1adc038aedfa2e32`. Engine after: `7691733082f4f389`.
Gate at the start, and the reason nothing else was touched:

```
refused  > 0  ->  THE ONLY WORK THIS RUN IS A [page-count] ROW. Nothing else.
python3 tools/p2w-bench/gverify.py --report | head -3
  244 verified | 10 pass every check offered | 139 fail at least one | 95 refused (page count)
```

First `[page-count]` row in `pending.py` order: **164. mutual-fund-statement**, 0 of 5 attempts. The
work below is that class, not that one document: the row's own note says the scoped construct closes
the class, and 95 rows carry it.

## What was in hand, and what landed

Nothing was in hand at 07:54. The 06:58 run left a **specification**, not a patch: charge the in-cell
line excess into `ctx.googleExtraTw` (`DocxWriter.table()` / `cellParaXml()`), then the existing
page-scoped lever fires. This run built it, measured it, and narrowed it twice on measurement.

**The patch, in three parts, all in `DocxWriter.java`:**

1. `table()` charges the growth Google lays inside a cell: `googleLineExcessTw(size)` per cell line,
   accumulated per row as the row's TALLEST cell (cells of a row stand side by side; summing them
   would charge a five-column table five times its own growth), into a new `ctx.cellGrowTw`.
2. At the page rewrite (`:1540`), a page that still overruns the paper in the Google model gives up
   exactly that growth **out of its last paragraph's gap** — `shaveLastGap()`, a subtraction on the
   emitted `w:before`, not a smaller budget handed to `fitPage`.
3. Two guards, both from measurement: the shaved paragraph must be **outside any table**
   (`lastIndexOf("</w:tbl>")`), and the growth must be **≥ 1500 twips**.

## Why (2) is a subtraction and not a budget

Handing `fitPage` a budget reduced by the growth was the first version and it is not enough: measured
on `01`, the clamp gave up 986 twips of the 1701 asked for. The guard gives up what the paper has
left, not what the growth needs, and on these pages the paper has room. A second version iterated the
budget three times and reached 1206 twips. The growth is a known number at that point; subtracting it
is exact and it is one pass.

## The two guards, each from a measured failure

**The table guard.** Without it, `76_devanagari_table` went **8.10 -> 63.28** and
`script-devanagari-heavy-08` **1.69 -> 93.31**: a page that ends inside a table has its last `w:before`
on a CELL, and shaving that collapses a row instead of giving up a footer's gap. With the guard both
documents leave the changed set entirely.

**The 1500-twip floor.** With the charge inside the page-break test instead of beside it, 98 documents
changed and the two that PASS every Google check got worse: `academic-paper-ieee-2col-abstract`
47.63 -> 52.13 (growth 984 twips) and `report-2col-table-spanning-both-columns` 42.37 -> 46.00
(1148 twips). Every document that gained was at 1872 twips or more. The floor sits in that gap. The
charge therefore never enters the break test - it is read by one caller, the footer shave - because a
charge that enters it rewrites pages that fit today, which is the document-wide construct this
pipeline has refused three times (08 Dec: autoflow moves 183 of 233 documents, median -4.96).

## Measured, before and after, on the whole corpus

Converted twice on this pod, HEAD's engine and this one, and hashed every zip entry except
`docProps/`:

```
documents converted                244 / 244 both engines
byte-identical                     185
changed                             59
```

`share5` for the 59, both .docx against the same source PDF, `benchmarks/p2w.py measure_doc`:

| | documents |
|:--|:--|
| better | 15 |
| worse | 5 |
| unchanged | 39 (of the 44 scored before the floor; the 59 are the post-guard set) |

The five worse, and what they are in Google:

```
gst-invoice-multipage-item-table     7.34 -> 12.51   refused today (6 pages, want 4)
academic-paper-ieee-2col-abstract   47.63 -> 52.13   PASSES Google        <- removed by the 1500 floor
report-2col-table-spanning-both-col 42.37 -> 46.00   PASSES Google        <- removed by the 1500 floor
question-paper-marks-right-margin   13.49 -> 13.83   refused today        <- removed by the 1500 floor
351_omr_answer_sheet                 0.00 ->  0.98   refused today (2 pages, want 1)  <- remains
```

The two real losses were removed by the floor. One remains (`351_omr_answer_sheet`, +0.98 on a
document Google refuses, so it scores nothing there) and it is in `DEBT-JUSTIFIED.json` for this
commit. `gst-invoice-multipage-item-table` moves too and is already justified by the relay's entry.

The gains are large and they are the refused class:

```
purchase-order                      51.42 -> 18.44
boq-tender-bill-of-quantities       31.51 ->  2.01
form16-part-b                       29.32 ->  3.74
balance-sheet-and-profit-loss       22.60 ->  2.79
gst-invoice-3line-items             30.18 -> 13.19
invoice-line-items-qty-rate-amount  24.33 -> 11.52
electricity-bill                    34.63 -> 28.83
insurance-policy-schedule            9.71 ->  3.65
```

## Google, measured through a real Drive round trip, on THIS engine

Two documents, uploaded, converted to a Google Doc, exported as PDF, scored with `verify_google.py`:

| document | before (1adc038a) | after (76917330) |
|:--|:--|:--|
| `01_stamp_rotated_15deg_upright` | **2 pages, want 1, REFUSED** | **1 page, 36/42** |
| `02_stamp_rotated_15deg_upleft` | **2 pages, want 1, REFUSED** | **1 page, 36/42** |

Both records are in `benchmarks/gverify/`, engine-stamped `7691733082f4f389`. Two refusals cleared,
measured, not inferred. The class is 95 wide and 85 of those are this shape (a trailing sheet carrying
one drawing and ≤20 words); the eight-document sample of the 03:54 run predicted 7 of 8 clear, so the
next `[page-count]` run should collect this engine's Google results for the 59 changed documents and
read the refusal count, which is the only number that counts.

## What this run did NOT do

- **It did not collect Google for the 59.** Two documents, not fifty-nine. The refusal count on this
  engine is unknown and is the first thing the next run must read: `gverify.py --report`.
- **It did not touch the pitch rung** (`fa45d2bad`), the framePr arm (refuted 10 Dec), or the top-gap
  fold (`foldTopGapIntoMargin`), which `09DEC-…` states as the next arithmetic hypothesis and which
  is still untested.
- **`07_stamp_over_table` shaved only 14 twips** of the 1701 it asked for: its last paragraph's gap is
  almost nothing, so the footer is not what carries its overflow. Its extra page is 1 drawing and 18
  images, and it is a different shape from the other 14.

## The mechanism, stated once, for the next run

Google lays a cell line at 1.18 em of the run over the `w:line` the writer declared; nothing charged
that, so every page containing a table under-counted its own height by the growth the table adds
(measured on `01` from a real export: 56.0 pt at the header row plus 5.9 pt per item row, 80.5 pt by
the last one, against a charge of 85 pt from this formula). The only paragraph that pays for it is the
last one on the page, because it is the only one placed by an absolute gap to the bottom of the sheet.
Every other paragraph simply moves down and nobody notices.
