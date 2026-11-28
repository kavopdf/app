# 18d Term B, continued: the table's top edge is one PITCH above the first baseline, not LINE_BASE of one — arithmetic proved on the emitted XML, patch saved, full measure not reached in this slot

**28 Nov 2026 · relay slot 19:15 · engine at HEAD (a05b20eb05fe0fc8) · one document
(`bus-timetable-station-left-times-right`) · nothing kept, patch saved · engine reverted, tree clean**

## What the previous run left

The 18:55 run measured Term B in Google on `bus-timetable` with four renders and concluded: the emitted
table places every row's content at the row's **foot**, the row top it measures against is invented
(`PdfToWord.java:9502`, `0.8 * lastPitch`), and **the fix belongs where the baseline is computed — replace
the `0.8 * lastPitch` guess with the face's ascent — not in a constant.** It measured +4.2 pt too low, of
which Term B is worth 2.8 pt.

## What this run added: the guess is not an ascent at all, it is a pitch

`0.8 * lastPitch` is not "the face's ascent" in any units. `lastPitch` is the **row pitch**
(`rowEdge[n] - rowEdge[n-1]`), not the font size. Read against the writer it is paired with, the two
models contradict each other, and that contradiction is the whole of Term B.

**The writer's model**, from `DocxWriter.java:7010-7013`:

    deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
    if (vivid conditions) cellBeforeTw = rowHeightTw - cellBoxTw;   // w:before = rowHeight - box

so a single-line cell's baseline is emitted at `rowTop + rowHeightTw` — the row's **foot**.

**The reader's model**, from `PdfToWord.java:9502`:

    t.rowTopPt = rowEdge[0] - 0.8f * lastPitch;

which assumes the first baseline sits `0.8 * pitch` below the table top.

**These agree only when `0.8 * pitch == rowHeightTw`.** For a single-line row-table `rowHeightTw` is
`max(rowTwHere, rowLineTw)` and the pitch binds, so `rowHeightTw == pitch`, and the two models differ by
exactly `0.2 * pitch`.

## Measured on the emitted XML, both settings, one build

Probe: `p2w.rowtop` system property selects the factor (`0.8` = old, `1.0` = one pitch), so both readings
come from one compile. Document `bus-timetable-station-left-times-right`, converted with `ConvertOne`.

| quantity | value | source |
|:--|--:|:--|
| first row `w:trHeight` | 328 tw (16.40 pt) | emitted `document.xml` |
| cell `w:before` + `w:line` | 317 + 11 = **328 tw** | emitted `document.xml` — the baseline IS at the foot |
| `lastPitch` implied by the code | 328 tw | 0.8 × 328 = 262.4 tw = 13.12 pt |
| table top, `rowtop=0.8` | `rowEdge[0] − 13.12 pt` | 3.28 pt too HIGH |
| table top, `rowtop=1.0` | `rowEdge[0] − 16.40 pt` | first baseline lands exactly on `rowEdge[0]` |
| spacer paragraph before the table, `0.8` | `w:before="88" w:line="39"` = 127 tw | emitted |
| spacer paragraph before the table, `1.0` | `w:before="42" w:line="19"` = 61 tw | emitted |
| **difference** | **66 tw = 3.30 pt**, table moved up | 0.2 × 328 = 65.6 tw |

The diff between the two `.docx` is **9 lines and one paragraph** — the spacer above the table. Nothing
inside the table moved, which is what the model predicts: the change shifts the table's origin, not its
internal spacing.

**The sign and size both match the previous run's Google number.** That run measured the text +4.2 pt too
low. This change lifts the table 3.3 pt, so it should leave ~0.9 pt of Term B, consistent with its own
finding that "the last 1.1 pt cannot be trimmed by any constant". The two measurements were made by
different means — theirs on live Google renders, this one on the emitted XML — and they agree.

## Why it is not kept

`regress.py --check` on the re-measured corpus says, in these words:

    docx: no document got worse, and no new one joined the debt
    txt : no document worse than baseline
    google-safe : no construct Google ignores has spread
    REFUSED. This commit would land a regression or an unmeasured engine.

It refuses **only** because the engine moved and `benchmarks/RANKING.csv` is still the table measured on
`a05b20eb05fe0fc8`; `--stamp` will not write a claim that no measurement supports (its own docstring: "a
stamp says a table was measured on this engine, and it was not"). The full 214-document re-measure — the
gverify leg — did not fit in what was left of the slot after the pod was built cold and the corpus was
converted twice. So the change is a **lead**, saved as
`18-displacement-ROWTOP-IS-ONE-PITCH-28NOV-relay.patch`, and the engine is reverted so the tree stays the
engine the table was measured on.

## The next run should

1. Apply the patch (it is 19 lines, one expression plus a comment).
2. Run the full corpus measure on that engine and `regress.py --stamp`, then `--check`. The diff leg
   already says no document got worse; the stamp is the only thing missing.
3. **Watch the two documents the previous run named as the counter-example**, `402_calendar_month_grid`
   (multi-line cells, 1230 tw rows) and any ruled table: `buildRowTable` is the unruled row-table path,
   so a ruled table is untouched by this patch — confirm that on the emitted XML before believing it.
4. Re-render `bus-timetable` in Google. The prediction is +4.2 → ~+0.9 pt. If Google moves by 3.3 pt the
   patch is right; if it moves by 0.0 the table's origin is not what Google reads, and Term B is not the
   table top at all.

## Files

- `FINDINGS/18-displacement-ROWTOP-IS-ONE-PITCH-28NOV-relay.patch` — the change, reverted from the tree.
- Probe outputs kept at `/scratch/work/probe/{before,after}/` (pod-local, not committed).
