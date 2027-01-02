# 18_displacement, attempt 137 (2 Jan 2026): the FOOTERGAP shave is NOT a double-count, and the gate that removed it refused two documents

**Stage C. Refusals 0 / 0. Snapshot CLEAR. Google clean 48 of 244, LibreOffice 81 of 244, .txt 243 of 244.**

Attempt 133 measured the FOOTERGAP shave as 3,280.7 pt across the 44 solo-`18_displacement` documents
and proposed the next attempt: gate the shave on the page fitting without it. This is that attempt.
It is **REFUTED** and the engine is back at HEAD (`8eaed717a7692fbb`).

## 1. The hypothesis, and why it looked right

The scoped rewrite re-lays the page with `ctx.autoPage = true`, and the cells are then emitted with
`autoCellBoxes()`. So the cell line box Google lays IS the box the rewrite charged, and the
FOOTERGAP arm's `shaveLastGap(pg, cellGrowTw)` looked like a second charge of the same growth.

The arithmetic that supported it, from a live Google render of `341_shipping_manifest`
(attempt 133's own numbers):

| | value |
|---|---:|
| rewritten model `autoTw` before the shave | 11,755 tw = 587.75 pt |
| shave taken out of the footer's `w:before` | 3,450 tw = 172.5 pt |
| footer baseline, shaved (measured render) | 421.83 pt |
| footer baseline, unshaved (421.83 + 172.5) | 594.33 pt = 11,886 tw |
| `autoTw` + the baseline offset inside the last box | 11,886 tw |

That reads exactly like `autoTw` already being Google's height.

## 2. The change, built and measured

`DocxWriter.java`, the FOOTERGAP block:

    int ownOverTw = Math.max(0, autoTw - pageBudgetTw);
    boolean footGapOld = "1".equals(System.getProperty("p2w.footgap", "0"));
    if (cellGrowTw >= FOOTER_SHAVE_MIN_TW
            && (footGapOld ? autoTw + cellGrowTw > pageBudgetTw : ownOverTw > 0)) {
        if (!footGapOld) shaveBudgetTw = Math.min(shaveBudgetTw, ownOverTw);

`-Dp2w.footgap=1` restores the old form. Built (engine `fcf32b2c0f817937`), corpus converted
244/244 in 4.4 min. **33 `word/document.xml` moved.**

All 33 were measured in **Google AND LibreOffice** (`gone.py --tag p2w-att137-footgap-02jan
--suffix att137a`, 33 of 33 measured, 0 refused-or-failed), and compared against the HEAD verdict in
git (`git show HEAD:benchmarks/gverify/<stem>.json`).

| | documents |
|---|---:|
| better | **0** |
| unchanged (46/47 both renderers) | 31 |
| **worse — newly PAGE-COUNT REFUSED, 1 page -> 2** | **2** |

The two: `07_stamp_over_table` (36/47, 1 -> 2 pages) and `360_restaurant_menu` (39/47, 1 -> 2 pages).

The change is a net regression on the hard gate, so it was reverted: engine source restored,
`benchmarks/gverify/` and `benchmarks/gverify-lo/` restored to HEAD, corpus reconverted on
`8eaed717a7692fbb`.

## 3. What the two sub-agents measured on the same question

**`18_dautotwundercount-01`** (sub-agent A) rendered the tree's own `.docx` in Google twice per
document — as emitted, and with `gaveTw` added back — and named the missing term:

| doc | autoTw pre-shave | budget | Google height unshaved | under-count | pages unshaved |
|---|---:|---:|---:|---:|---:|
| 07_stamp_over_table | 16,181 | 16,836 | 16,897 | **+716 tw** | **2** |
| 360_restaurant_menu | 15,434 | 16,836 | 17,550 | **+2,116 tw** | **2** |
| 341_shipping_manifest | 11,755 | 11,904 | 12,153 | **+398 tw** | **2** |
| 320_balance_sheet_statutory | 16,008 | 16,836 | 16,341 | +333 tw | 1 |
| 390_wide_data_appendix | 11,498 | 11,904 | 11,424 | -74 tw | 1 |

`spacingTw()` charges a table by `w:trHeight` and skips every `w:before` / `w:line` inside a
`w:tbl`; Google lays each row at `max(w:trHeight, cellBefore + its own line box)` and wraps the cell
text, so the row comes out taller than the model charges. `autoTw` never contains that term — the
FOOTERGAP arm is the only place it is paid. So the shave is **not** a double-count: it is paying a
real overflow the model under-counts.

**One correction to this attempt's premise**: `341_shipping_manifest` also renders 2 pages without
the shave. Its 594.33 pt is the foot-band line only; the page's last line sits 10.55 pt lower at
604.88 pt on a 595.28 pt sheet — a 249-twip overflow the shave is masking.

**`18_dfshavedose-01`** (sub-agent B) dosed the emitted `.docx` directly (adding `gave - D` twips
back to the last depth-0 `w:before`, nothing else) and put five files through Google. The dose is
1:1 in Google's flow: 250 tw moved 341's trailing line to exactly 604.88 pt.

| stem | dose D | pages | last baseline |
|---|---:|---:|---:|
| 341_shipping_manifest | 0 | **2** | 604.88 (spilled) |
| 341_shipping_manifest | 190 | **2** | spilled |
| 341_shipping_manifest | 250 | 1 | 592.38 of 595.28 |
| 320_balance_sheet_statutory | 0 | 1 | 815.54 of 842 |
| mobile-bill | 0 | 1 | 836.76 of 842 |

So **341's minimum shave is 190 < D <= 250 tw, about 221 tw — 6.4% of the 3,450 the engine takes**,
and 320 and mobile-bill need **0**. Across the 44: 29 are shaved, 65,750 tw = 3,287.5 pt in total;
`gave` is an upper bound on all 29; 27 single-page shaved ones have docx-visible slack 151-9,058 tw,
so their lower bound is 0.

**The dose is not docx-computable.** The docx-visible sum (sum `w:before` + `w:line` + `w:trHeight`
at table depth 0 against `w:pgSz/@w:h`) is exact as a docx function — it matches the engine's own
`AUTOPAGE-FINAL` on all 41 single-page documents — and it answers "0 tw needed" on 27 of the 29
shaved documents. The render refutes it on 341 (151 tw of docx slack against about 221 tw of real
overflow) while erring the other way on 320 (1,380 tw docx against about 530 tw real) and
mobile-bill (832 against about 105). The residual is Google's own line and row layout, which no
docx sum contains.

## 4. What this closes, and what it opens

* **Do not remove the FOOTERGAP shave.** It is holding up a real overflow on documents that sit
  within 250 twips of the paper edge, and the overflow is the row growth `spacingTw` skips inside
  `w:tbl`.
* **Do not build another gate on `autoTw` alone.** `autoTw` is not Google's height on any of the
  five documents rendered: it is under on four and over on one, and the sign is not docx-visible.
* **What is left in the class, measured**: the shave is 14x the dose 341 needs, and the dose is a
  render measurement. A construct that pays the page's real overflow out of a gap without moving the
  footer would have to know that dose.
* Attempt 133's "the FOOTERGAP shave is the 44-doc block shift" is right about the magnitude and
  wrong about the cure: the shift is real (143.45 pt on 341) and the shave cannot be reduced by any
  predicate available without a Google render.

## Provenance

* `tools/p2w-bench/FINDINGS/18_dautotwundercount-01-AUTOTW-UNDERCOUNTS-BY-THE-ROW-GROWTH-341-ALSO-SPILLS-02JAN-agent.md`
* `tools/p2w-bench/FINDINGS/18_dfshavedose-01-THE-SHAVE-IS-14X-THE-DOSE-341-NEEDS-AND-THE-NUMBER-IS-NOT-DOCX-COMPUTABLE-02JAN-agent.md`
* `tools/p2w-bench/02JAN-DFSHAVE-DOSE-44.csv`
* this run: release `p2w-att137-footgap-02jan`, suffix `att137a`, 33 documents measured in Google and
  LibreOffice, verdicts compared to `git show HEAD:benchmarks/gverify/<stem>.json`.
