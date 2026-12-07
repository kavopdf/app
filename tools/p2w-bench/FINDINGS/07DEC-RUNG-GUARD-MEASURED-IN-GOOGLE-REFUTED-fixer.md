# THE RUNG GUARD MEASURED IN GOOGLE AT LAST: IT LOSES ONE DOCUMENT, SO IT DOES NOT LAND

**07 Dec 2026 · fixer slot 13:57 IST · agent `Onyx-Node`**

## What this closes

`FINDINGS/07DEC-RUNG-THREE-FORMS-MEASURED-NONE-LANDABLE-fixer.md` ended with the one thing
its slot could not afford:

> 1. **Measure the guard in Google, not in LibreOffice.** `table-inside-two-column-page` and
>    `very-long-single-column-table` have no Google verdict on this engine. If the guard leaves
>    them unchanged or better in Google, the LibreOffice rise is proxy damage on two documents
>    and the guard is landable on the charter's own terms.

This run made that measurement. **The answer is no: one of the two is worse in Google.**

## The patch, and what it does in LibreOffice

`FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch` (form A1) — take
`ROW_RUNG_UNDER_TW` only where it moves the staircase height Google actually lays.
`git apply --check` passed. Built clean (`build-engine.sh`, 44 s, engine `2b07472a2b9381a7`).

`share@5px`, one document per JVM through `ConvertOne`, scored with `benchmarks/p2w.py`'s own
`measure_doc()`. HEAD reproduced the published table to the digit on all eight, so the
instrument is the one the table is measured with.

| document | HEAD | A1 | A4 (ladder, below) |
|---|---:|---:|---:|
| very-long-single-column-table | 38.84 | *41.34* | *41.34* |
| table-inside-two-column-page | 30.72 | *36.86* | *36.86* |
| table-with-no-header-row | 46.58 | **35.87** | **35.87** |
| balance-sheet-and-profit-loss | 36.69 | **25.74** | **25.74** |
| table-across-page-break-repeated-header | 33.52 | **20.84** | **20.84** |
| mutual-fund-statement | 27.80 | **11.32** | **11.32** |
| form16-part-b | 26.45 | **11.99** | **11.99** |
| 41_coloured_headings_white_bg | 14.14 | 14.14 | 14.14 |

Bold = better than HEAD, italic = worse. Six better, two worse — the earlier run's 9/1/2
reproduced exactly on the eight that overlap.

## The Google verdict — the measurement the previous run could not afford

Both documents uploaded through the KavoPDF-Verify folder, converted to a Google Doc,
exported to PDF, collected with `gverify.py --collect`. Engine `2b07472a2b9381a7` for the
after-side, `fcd536d1c5423b13` for the before-side.

| | HEAD (Google) | A1 (Google) |
|---|---|---|
| **table-inside-two-column-page** | 46/47, fails 18_displacement | **46/47, fails 18_displacement** |
| runs out of runs scored | 46 / 64 | 46 / 64 |
| worst displacement | 69.23 pt | 72.23 pt |
| **very-long-single-column-table** | 43/47, fails 04, 18, 27, 44 | **43/47, fails 04, 18, 27, 44** |
| page 1 runs out | **0 / 181** | **68 / 181** |
| page 2 runs out | 180 / 180 | 169 / 180 |
| page 3 runs out | 150 / 150 | 146 / 150 |
| all pages | 330 / 330 | 383 / 511 |
| worst displacement | 650.51 pt | 650.51 pt |

**No check flips on either document. But `very-long-single-column-table` gets worse.**
Page 1 of that document was clean in Google at HEAD — 0 of 181 runs outside tolerance — and
the guard puts 68 of them out, at a worst of 2.72 pt over a 10-run budget. The other two pages
recover 11 and 4 runs, which does not pay for it: **+53 runs out, net.**

A document that keeps its four failing checks and gains 53 out-runs has got worse. The rung
is load-bearing on that document in the renderer the user opens, not only in the proxy, and
the earlier finding's hypothesis — that the LibreOffice rise there was proxy damage — is
**refuted**.

## The fourth form, and why it did not help either

A4 was an attempt to buy the six gains without the one loss: the guard is a per-row decision,
and a **ladder** of identical rows is not a per-row decision — the rung's error compounds down
the column, so overriding it there is what broke page 1. A4 keeps the rung wherever the
table's pitch-rung count is large:

    private static final int ROW_RUNG_LADDER_ROWS = 40;
    boolean ladder = pitchRungRows >= ROW_RUNG_LADDER_ROWS;
    if (pitchBinds && footRoom && (rungMovesLaid || ladder) && rowHeightTw > ROW_RUNG_UNDER_TW) ...

**It measured identical to A1 on all eight documents.** The reason is a fact about the
counter, not about the idea: `pitchRungRows` counts only the rows where the *pitch-rung
exception* fires, and on every table measured it is **zero**:

    RUNGDBG keepRows=25 pitchRungRows=0 ruled=true cols=4
    RUNGDBG keepRows=22 pitchRungRows=0 ruled=true cols=4
    RUNGDBG keepRows=26 pitchRungRows=0 ruled=true cols=8    <- table-with-no-header-row
    RUNGDBG keepRows=35 pitchRungRows=0 ruled=true cols=5    <- very-long, table 1
    RUNGDBG keepRows=35 pitchRungRows=0 ruled=true cols=5    <- very-long, table 2
    RUNGDBG keepRows=29 pitchRungRows=0 ruled=true cols=5    <- very-long, table 3

These rows take the rung through the ordinary `footRoom` path, so the existing counter cannot
express "ladder". The only quantity that separates the two documents is `keepRows` itself
(35/35/29 against 26), and a threshold on it would be a tuned constant, not a rule. **A4 is
reverted and not offered as a patch.**

## What is committed

The two `benchmarks/gverify/*.json` records the after-side wrote are **reverted to HEAD**: they
describe engine `2b07472a2b9381a7`, and a store holding a record for an engine that is not in
the tree is exactly the staleness `benchmarks/DOCS-RANKING-GOOGLE.md` is already being
penalised for. The numbers live in this file instead.

`app/` is unmodified by this commit.

## What a next run should do with this

The guard is closed as a fix. What is left is the thing the measurement exposed:

**`very-long-single-column-table` is three stacked tables of 35/35/29 ruled rows at one pitch,
and 96 rows is 96 chances for a per-row error to accumulate.** Its Google failure is a ramp
(650 pt worst, every run out on pages 2 and 3), not a constant offset. A per-row calibration
— rung or guard — cannot fix a ramp; a rule that makes the laid pitch equal the page's pitch
across the whole ladder can. That is a different construct from anything in
`07DEC-RUNG-THREE-FORMS`, and it is the next attempt on this row, not another form of this one.

## Reproducing

    python3 /scratch/work/probe.py --tag head --docs <the eight above>    # HEAD
    git apply tools/p2w-bench/FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch
    bash tools/p2w-bench/build-engine.sh
    python3 /scratch/work/probe.py --tag a1 --docs <the eight above>      # after
    # Google: upload -> copy as Google Doc -> export PDF -> gverify.py --collect
