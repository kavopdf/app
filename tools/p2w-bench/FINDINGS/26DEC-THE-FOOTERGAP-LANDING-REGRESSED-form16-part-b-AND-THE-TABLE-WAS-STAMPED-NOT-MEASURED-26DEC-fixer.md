# 26 DEC — the 25 Dec FOOTERGAP landing regressed `form16-part-b` on the ink metric and no gate saw it, because the p2w table was STAMPED, not measured. Re-measured, narrowed, landed.

**Run:** fixer, 26 Dec 05:00 IST slot · **Stage:** B (google refused 0 of 244, libreoffice refused 0 of 244;
snapshot 11 of 68 frozen rows still open — none closed by this run) · **Outcome: landed**.

## The defect

`74430aba9` (25 Dec 15:33, `defect-group-big:header-footer` attempt 7) changed
`DocxWriter.java` (the FOOTERGAP shave cap). It landed on a Google measurement of 8 documents
and "table stamped". **The p2w table was never re-measured**: `benchmarks/STATE.json` was the
25 Dec 11:54 table (engine `7e51a9136+29942e2546`) and `regress.py --check` passed because the
gate accepted a stamped table.

Measured this run, `gate.py` on the tree engine, **243 of 243 scored**:

    form16-part-b                    share@5  3.74 -> 33.86   (page 2 max_pt 4.32 -> 11.04)
    two-tables-stacked-with-no-gap   share@5  2.80 ->  0.77
    every other document identical

`rank.py` verdict: **REGRESSION: 1 document(s) worse than baseline**. The gate then refused.

## The mechanism

`-Dp2w.debugFlow` on the tree engine, `form16-part-b`:

    SHAVECAP grow=2560 cap=1177 over=2775 pinned=228 topGap=1000 footBottomPt=816.46625
    FOOTERGAP grow=2560 gave=1177 auto=15874 budget=16836        <- page 1, fits
    SHAVECAP grow=2400 cap=177  over=2847 pinned=228 topGap=1000 footBottomPt=816.46625
    FOOTERGAP grow=2400 gave=177  auto=17106 budget=16836        <- page 2, OVER budget

The cap on page 2 is 177 tw of a 2400-tw charge and leaves `autoTw` **17106 against a 16836
budget**. The shave exists to bring the page back inside the budget; a cap that stops short of
that leaves the page the writer itself says does not fit — and that is the page the renderer
then displaces. Pre-landing gave=2560/2400, `auto` 14491/14883, share@5 3.74.

## The narrowing (one file, `DocxWriter.java`)

    if (autoTw - shaveBudgetTw > pageBudgetTw) {
        shaveBudgetTw = Math.min(cellGrowTw, Math.max(shaveBudgetTw, overrunTw));
    }

The cap may not leave the page model over its own budget; when it does, the budget is the
overrun, bounded by the growth being paid.

Engine `42ec78fe9ea2afef`, corpus converted 244/244 (1.7 min). `word/document.xml` moved on
**2 of 244**: `form16-part-b` and `mutual-fund-statement`.

## Measured

| | HEAD | this arm |
|---|---|---|
| `form16-part-b` share@5 (p2w, LO render) | 33.86 | **3.74** (the committed value) |
| `mutual-fund-statement` share@5 | 19.50 | 19.50 (the committed value) |
| `balance-sheet-and-profit-loss` docx | — | **byte-identical to HEAD** — its `44_header_footer` gain is kept |

**Google (primary)**, release `p2w-shapecap-26dec`, `gcheck.py`:

    form16-part-b          44/47  fail 18_displacement, 44_header_footer, 59_shape_anchor   (unchanged)
    mutual-fund-statement  42/47  fail 18_displacement, 25_invisible_text, 44_header_footer,
                                        59_shape_anchor, 66_table_cell_width               (unchanged)

0 lost, 0 refused.

**LibreOffice**: the whole leg re-measured on the engine (`gverify.py --lo-stale`, 242 -> 0 stale).
`form16-part-b` 45/47, `mutual-fund-statement` 43/47.

`regress.py --check` **PASS**; refused google **0 of 244**, libreoffice **0 of 244**;
Google clean **28**, LO clean **75**.

## What it proves about the pipeline

A landing certified only by the gverify checks can deepen the p2w debt silently: `regress.py
--check` passed for two days on a table that predated the engine change. After an engine change
the p2w table must be re-measured, not stamped — the 9 slices of `score-slice.py --budget 150`
this run took are what a stamp costs.

Ledger: `ATTEMPTS.json` `regression-repair:form16-part-b` (kept). It could not be recorded on the
row that owns the lever — `skip.py --attempt defect-group:header-footer` is refused "PENDING
FIRST: not one of the 11 rows the gate is waiting on", because that row was skipped at 9/10.
