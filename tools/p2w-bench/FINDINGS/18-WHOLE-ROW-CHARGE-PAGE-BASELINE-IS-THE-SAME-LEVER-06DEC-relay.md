# 18_displacement: "place the cell on the page's own baseline" is the SAME lever, not a third one - measured, reverted

**06 Dec 2026 · relay fixer slot 11:33 IST · engine in tree `ebbffd9f8191d9ca` · 2 documents measured before
and after · NOT LANDED, REVERTED**

## The hypothesis this run tested

The 05 Dec patch pays the cell's shortfall **below** the baseline (a trailing empty paragraph) instead of
**above** it (`w:before`), and the corpus measurement of 06 Dec priced it: **8 documents fixed, 6 broken**
(`18-WHOLE-ROW-CHARGE-CORPUS-MEASURED-AND-REFUTED-06DEC-agent.md`). The relay finding before it suggested
the split might be recoverable if the writer placed the text where the **page** drew it rather than at
either extreme.

That looked like it was already half-written. `DocxWriter` **has** the page's own baseline -
`cellBaseY = yOf(t, r, c)` - and it **already uses it**, but only in the multi-paragraph path:

    if (cps.size() >= 2) {                                  // line ~7219
        float wantPt = cellBaseY - rowTopPagePt;
        if (wantPt >= LINE_BASE * cps.get(0).size) {
            before0 = (int) Math.max(0L, Math.round(
                    (wantPt - LINE_BASE * box0 / (float) TWIPS_PER_PT) * TWIPS_PER_PT));
        }
    }

The **one-paragraph** path - which is the path the whole-row-charge patch fires on, its guard being
`parasAt(r,c).size() < 2` - never consults `cellBaseY` at all. It pays the whole shortfall as `w:before`:

    if (vspan <= 1 && ... && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
        cellBeforeTw = rowHeightTw - cellBoxTw;             // the FOOT of the row, whatever the page drew
    }

So the arm was: give the one-paragraph path the sibling branch's own expression, unchanged. Not a new
mechanism - the same measurement, applied where it was missing. If it worked, it would keep the 8 and drop
the 6, and 25 of the 34 one-check documents fail `18_displacement` and nothing else.

## What was built and measured

    # the only change, in the deficit branch (single paragraph cells)
    int footTw = rowHeightTw - cellBoxTw;
    int placedTw = -1;
    if (!Float.isNaN(cellBaseY) && !Float.isNaN(rowTopPagePt) && cellSz > 0f) {
        float wantPt = cellBaseY - rowTopPagePt;
        if (wantPt >= LINE_BASE * cellSz) {
            placedTw = (int) Math.round(wantPt * TWIPS_PER_PT - LINE_BASE * cellBoxTw);
        }
    }
    cellBeforeTw = placedTw >= 0 ? Math.min(footTw, placedTw) : footTw;

`bash tools/p2w-bench/build-engine.sh` → `engine built - ConvertAll ready (39s)`, no errors.
`ConvertAll` on the two probe PDFs, then `p2w.measure_doc` on the produced `.docx`.

HEAD was measured **on this pod, in this run**, from the corpus `/scratch/work/p2w/out/` that `pod-prep`
had just converted on the same engine - so before and after share one instrument, not two.

| document | HEAD share5 / median / max | **this arm** | the 05 Dec tail patch | verdict |
|:--|--:|--:|--:|:--|
| `price-list-2col-dense-right-aligned` | 27.89 / 2.40 / 8.64 | **2.69 / 0.96 / 7.20** (-25.20) | 2.69 / 0.96 / 7.20 | **identical to the tail patch** |
| `marksheet-subject-left-marks-right` | 10.71 / 1.92 / 7.68 | **18.42 / 2.40 / 8.16** (+7.71) | 17.93 | **same damage, slightly worse** |

HEAD reproduces the stored table to the decimal on both documents (27.89 / 2.40 / 8.64 and 10.71 / 1.92 /
7.68), so the pod and the store agree and the deltas belong to the diff.

**The arm is the same lever.** It buys exactly what the tail patch buys, on the same document, by the same
amount, and pays the same price on the document the tail patch broke. There is no third behaviour to be
had from "use the page's baseline": the page's baseline and the tail paragraph agree on both documents,
including where they are wrong.

## Why they agree - and the instrument defect that explains two runs of the same trade

`yOf` returns **exactly 0.800 of the row's edge span** on the cells in both documents. Measured over the
1,214 cells of the 14 documents that carry `cellBaseY`, `rowTopPagePt` and `rowEdgeSpanPt`:

    ratio (cellBaseY - rowTopPagePt) / rowEdgeSpanPt
      0.8000   930 cells  (76.6 %)
      0.3125    24        0.7000  23        0.5641  22        0.5555  18
      0.5400    18        0.5864  16        0.5622  16      ... 24 distinct values

0.8 is `LINE_BASE`. So on 76.6 % of cells **the writer's own constant is indistinguishable from the page's
measurement** - the guard `wantPt >= LINE_BASE * cellSz` cannot tell "the page drew it at 0.8" from "no
measurement, default 0.8". `price-list` and `marksheet` are both at 0.800 and the change helps one by 25.20
and hurts the other by 7.71.

That is also the answer to the previous run's negative result, reached by a different route: an exhaustive
search over the engine's row facts found **no** separator between the 8 fixed and the 6 broken
(`deficitTw/rowHeightTw` 0.15-0.21 in both groups, `nCells` 2 in both, borders in both). The quantity that
would separate them is the one the engine cannot currently measure.

## Blast radius, so the next run does not re-derive it

Reduced from the engine's own `-Dp2w.rowChgDbg=1` dump over the corpus (`ROWCHG` lines, 10,069 cells,
105 documents in the four shards that completed):

    patch fires on EVERY cell of the document   19 documents
    patch fires on SOME cells                   29 documents
    patch never fires                           57 documents

48 of the 105 scanned documents are touched by a change to this branch, 19 of them in every row. A change
here is never local, which is why the corpus pass is the price of landing it and why a two-document probe
is enough to refute an arm but never to land one.

## Why it is not landed

Rule 3: no document may get worse. `marksheet-subject-left-marks-right` goes 10.71 → 18.42 on the arm that
was supposed to fix it. The engine is back on `ebbffd9f8191d9ca` (`git checkout` of `DocxWriter.java`,
verified by `git status` showing no engine file). Nothing in `app/` is committed from this run.

## What the next attempt should attack

**Not placement.** Two independent arms - pay below (05 Dec) and pay at the page's baseline (06 Dec) - now
produce the same trade on the same two documents. The variable that decides the trade is not in the row's
geometry; the 14-row table in the 05 Dec work has every structural quantity and they overlap.

Two things are worth a run and neither is placement:

1. **Make `yOf` say when it measured.** The engine cannot distinguish its own 0.8 from the page's 0.8 on
   76.6 % of cells. A census that counts only cells whose fraction is *not* 0.8 - and a placement arm
   applied only to those - is a genuinely different population from the one both patches have been firing
   on. It is cheap to measure: the dump already carries the ratio.
2. **Ask what the tail paragraph moves besides the baseline.** On `68_journal_wide_table_spanning` the
   previous agent measured the text going from dy +0.61 to -3.09 - 3.7 pt, far more than the baseline
   change the patch intends - which suggests the damage is a row-height or wrap interaction, not the
   baseline at all. If that is right, no baseline arm will ever separate the 8 from the 6.
