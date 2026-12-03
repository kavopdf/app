# 18_displacement / within-row baseline — the deficit raise overwrites a correct placement

**Run:** 04 Dec 2026, fixer slot 23:59. **Engine:** `e2e92d44fae74de4`.
**Outcome: lead, 0 moved.** Nothing committed to `app/`.

> **Provenance.** These numbers come from a sub-agent's own measurement and are reported here as
> its self-report. They were NOT re-run by the fixer, and `regress.py --check` was NOT run with the
> patch applied — the agent had 35 minutes and converted 2 of 211 documents. Treat the mechanism
> as strong and the corpus effect as unmeasured.

## The defect this closes

The row-pitch route is closed (`18_displacement-row-rung-REJECTED-BY-GOOGLE-2359-fixer.md`: the
Google sign is split 43 tall / 33 short / 46 already-correct). What survives it is a **constant
offset applied inside the row while the pitch is already exact**:

| document | dy | runs out | pitch (source = render) | Google `med_dy` |
|:--|--:|--:|:--|--:|
| bus-timetable-station-left-times-right | +3.20 pt | 165 of 177 | 16.4 = 16.4 | **+4.2** |
| price-list-2col-dense-right-aligned | +4.40 pt | 239 | 16.4 = 16.4 | **+5.8** |

Both are **positive in LibreOffice and positive in Google**. Sign agreement between the two
renderers is the precondition the row-pitch route never met, so this is the first check-18
sub-shape where a proxy measurement is allowed to predict the truth.

## The cause

`DocxWriter.java:6869-6924` computes `beforeTw` correctly from the page's own baseline:

    wantPt = cellBaseY - rowTopPagePt        ->  13.120 pt

Then `DocxWriter.java:7010-7013` **overwrites it**:

    int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;          // 328 - 254 - 11 = 63
    if (... && deficitTw * 4 <= rowHeightTw) cellBeforeTw = rowHeightTw - cellBoxTw;   // 317

The guard's own comment reads "a cell within a quarter of its row is the same row measured
slightly short". Here the slack is the row's real **bottom padding**, which is under 25% of the
row, so the guard fires on all 165 and all 245 cells and puts the text at the row foot:

    placed = pitch - 0.2 * box / pt

| document | box, rowH (tw) | want | placed | dy |
|:--|:--|--:|--:|--:|
| bus, 33 rows | 11, 328 | 13.120 | 16.290 | **+3.170** |
| bus, 33 rows | 12, 328 | 13.120 | 16.290 | +3.160 |
| price, 41 rows | 11, 328 | 13.120 | 16.290 | **+3.170** |
| price row 0 | 9, 240 | 9.600 | 11.910 | +2.310 |
| price row 5 | 164, 328 | 13.120 | 14.760 | +1.640 |

`cellBaseY` equals a page baseline on 165/165 and 245/245 cells, and pitch is 328 tw = 16.4 pt
exact. So the placement is right up to the moment the raise overwrites it.

## The proposal — one guard

    if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
    +        && !cellPlaced
             && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {

`w:before` moves 317 -> 254, 316 -> 253, 231 -> 185, 164 -> 131. **`w:trHeight` is byte-identical
in both documents** — the diff was checked for it, so this change cannot inherit the Google
`trHeight` amplification that killed the row-rung patch.

## Measured before/after (LibreOffice, 2 documents)

- engine `dy`: bus **+3.160 -> +0.010**; price **+3.170 -> -0.010** (max |dy| 0.02)
- `verify_google.py` on LibreOffice renders: base **41/42 FAIL** (`18_displacement`) ->
  **42/42 PASS**, on both documents. The base run reproduced the committed `gverify-lo` records
  exactly, so the instrument is the one the store was built with.

## What the next run must do before this can be kept

1. **Full-corpus `regress.py --check` with the patch applied.** This is the gate, and it is the
   only thing standing between this and a commit. The risk is that the deficit raise currently
   fires on *accepted* cells in the four documents its comment names —
   `362_price_list_dense`, `16_right_aligned_amounts`, `36_embedded_subset_font`,
   `402_calendar_month_grid` — and turning it off may move those. Nobody has looked.
2. **Check the Google leg for the two documents**, not just the corpus: bus-timetable and
   price-list are the pair whose Google `med_dy` (+4.2, +5.8) should fall to near zero. If they
   do, this is the first check-18 change that moves the renderer the user opens.
3. Reconcile one discrepancy: the run's own engine A/B recorded price-list at **+4.40** pt while
   the agent's per-cell dump reads **+3.170**. Same document, same engine, two instruments. One of
   them is wrong and the next run should not build on either until it knows which.
