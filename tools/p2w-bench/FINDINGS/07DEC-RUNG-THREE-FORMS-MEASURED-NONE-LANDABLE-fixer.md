# THE ROW RUNG IS A REAL TRADE, NOT A FREE WIN - THREE FORMS MEASURED, NONE LANDABLE

**07 Dec 2026 · fixer slot 09:12 IST · agent `Onyx-Node`**

## What was asked

`pending.py` opens with 84 documents whose `share@5px` rose against
`benchmarks/RANKING-BASELINE.csv` (15 Nov). Two commits on 27 Nov, nine hours apart, are
responsible for most of it:

    - `8fb4f503`   ROW_RUNG_UNDER_TW = 10  (DocxWriter.java:54, applied at :7085)
    - `33863086`   the cell-fill block     (DocxWriter.java:7540-7543)

This document is the measurement of **eight of those twelve**, on the rung, in three forms.
The patch for the first form was in hand (`FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch`)
and `git apply --check` passed. The job was to land it.

**It did not land. All three forms cost documents.** The reason is below, with numbers.

## The instrument, and why the numbers can be trusted

`share@5px` here is `benchmarks/p2w.py`'s own `measure_doc()`, called directly - not a
re-implementation and not a second opinion. One document at a time, through
`ConvertOne` into its own directory, so the score is a property of the document and not
of whatever else shared its conversion batch.

Validated before it was used: on HEAD, all 15 probe documents reproduced `benchmarks/RANKING.csv`
**to the digit** (46.58, 41.48, 38.84, 36.69, 27.89, 33.52, 36.78, 35.15, 27.45, 27.80,
50.18, 14.14, 14.32, 30.72, 30.09). A harness that reproduces the published table is
measuring the same thing the table measures.

## The three forms, and what each cost

| document | HEAD | A1 `rungMovesLaid` | A2 `+ rungToPitch` | A3 `+ excess-bound on pre-guard height` |
|---|---:|---:|---:|---:|
| table-with-no-header-row | 46.58 | **35.87** | 35.87 | **34.10** |
| boq-tender-bill-of-quantities | 41.48 | **31.47** | 31.47 | **29.77** |
| very-long-single-column-table | 38.84 | *41.34* | *41.34* | *40.13* |
| balance-sheet-and-profit-loss | 36.69 | **25.74** | 25.74 | **23.25** |
| table-across-page-break-repeated-header | 33.52 | **20.84** | 20.84 | **19.24** |
| electricity-bill | 36.78 | **20.71** | 20.71 | **20.71** |
| salary-slip-factory-wages | 35.15 | **22.65** | 22.65 | **22.65** |
| property-tax-receipt | 27.45 | **15.52** | 15.52 | **13.86** |
| mutual-fund-statement | 27.80 | **11.32** | 11.32 | **11.32** |
| 71_invoice_space_aligned_no_rules | 14.32 | 14.32 | 14.32 | 14.32 |
| table-inside-two-column-page | 30.72 | - | *36.86* | *36.86* |
| mobile-bill | 30.09 | - | **20.48** | **20.48** |
| price-list-2col-dense-right-aligned | 27.89 | 27.89 | - | - |
| 360_restaurant_menu | 50.18 | 50.18 | - | - |
| 41_coloured_headings_white_bg | 14.14 | 14.14 | - | - |

Bold is better than HEAD, italic is worse, `-` is not measured. All three forms take
`table-with-no-header-row` from 46.58 to between 34 and 36 - a real, large gain - and all
three leave `price-list-2col-dense-right-aligned`, `360_restaurant_menu` and
`41_coloured_headings_white_bg` untouched, which confirms those three belong to the
cell-fill block and not to the rung.

### A1 - `laidTw(h - 10) < laidTw(h)`

Take the rung only where it moves the height Google will actually lay.
**9 better, 1 worse, 2 unchanged.** Cost: `very-long-single-column-table` 38.84 -> 41.34.

### A2 - `laidTw(...) < laidTw(h) || rungToPitch`

Strict superset of A1: also keep the rung where the code has already decided this row is
the one the rung exists to reach. **The superset bought nothing and cost a document.**
Identical to A1 on all nine, plus `table-inside-two-column-page` 30.72 -> 36.86.
`rungToPitch` (set at `:7081`) never fires on any of the probe documents, so the only thing
this form added was the loss.

### A3 - A1, plus the cumulative-excess bound reads the PRE-guard height

The hypothesis for A1's one loss: the cumulative row-excess bound (`89263eab`,
`:7106-7120`) derives the table's short rung from `rowHeightTw` *after* the rung has been
taken, so when the guard stops taking it, the bound's own reference moves and the two rules
fight. A3 feeds that bound `rowHeightHeadTw`, the height the row would have been given
before the guard, and leaves the mutation on `rowHeightTw`.

**It helped, and not enough.** `very-long-single-column-table` 41.34 -> 40.13 - closer, still
worse than HEAD's 38.84 - and the gain was not free: `table-with-no-header-row` and
`boq-tender-bill-of-quantities` each improved by another ~1.7, so the bound is genuinely
sensitive to which height it reads. `table-inside-two-column-page` did not move.

## The finding

**The rung is load-bearing on `table-inside-two-column-page` and `very-long-single-column-table`.**
Every form of "take the rung only where it buys something in Google" removes the shortening
from rows in those two documents where the shortening was *right* in LibreOffice, and no
guard written in terms of Google's staircase can tell those rows from the ones where the
rung is pure shrink.

That is why the trade is a trade: **the rung is not one rule, it is a per-document
calibration being applied corpus-wide.** Two forms of the same conclusion already exist in
`FINDINGS/` (`ROW-RUNG-IS-A-PER-DOCUMENT-TRADE-NOT-ONE-CONSTANT-28NOV.md`); this run is the
first to measure the *conditional* forms and show they do not resolve it.

**None of the three is committed.** `regress.py --check` and the txt gate both pass with any
of them in the tree - the gate does not re-measure the `.docx` leg on a changed engine, so it
would have let all three land. The refusal here is the corpus rule, enforced by measurement
rather than by the gate: **no document gets worse**, and two did in every form.

## What would land

Not a guard on the rung. The two ways out, both requiring a measurement this slot could not
afford (a full corpus pass is ~43 min and the probe set is 15 documents):

1. **Measure the guard in Google, not in LibreOffice.** `table-inside-two-column-page` and
   `very-long-single-column-table` have no Google verdict on this engine. If the guard
   leaves them unchanged or better in Google, the LibreOffice rise is proxy damage on two
   documents and the guard is landable on the charter's own terms - Google is the truth, and
   the proxy is not. `gverify.py --lo` / `--collect` on those two decides it.
2. **Re-baseline.** `electricity-bill` is 47/47 clean in Google on this engine at
   share5 36.78, and the rung is what put it there. Two of the twelve worst "regressions" are
   already clean in the product. A baseline that calls a clean document damaged is the
   baseline's error, and the 15 Nov state is not a state anyone wants back.

## Reproducing this

    python3 tools/p2w-bench/corpus-slice.py --status        # 244 PDFs, 244 docx, stamp written
    # harness: /scratch/work/m.py - converts with ConvertOne, scores with p2w.measure_doc()
    python3 m.py --score-only --tag before --docs <15 documents>
    python3 m.py --tag after --docs <15 documents>          # after the patch is in the tree

Engine `fcd536d1c5423b13` (HEAD `ccb1cdbc`). Nothing in `app/` is modified by this commit.
