# 26 DEC — `defect-group-big:header-footer`, attempt 10/10: the 0.90 band floor carried to the shave sites BELOW FOOTERGAP. CLEARS `44_header_footer` on 4 documents, REFUSES 3 by page count, loses 1 check. REVERTED.

**Run:** fixer, 26 Dec slot 04:00 IST · **Row:** `defect-group-big:header-footer` (frozen, 9/10) ·
**Outcome: reverted** · **Stage:** B — Google refused **0 of 244**, LibreOffice refused **0 of 244**;
snapshot **12 of 68 frozen rows still open**.

## The lever — why this is a different site from attempts 1–7

Attempts 1–7 all edited the **FOOTERGAP** block (`DocxWriter.java:2818-2832`): the shave that gives
back table growth to the last gap on the page. Attempt 7 landed its pinned-ratio gate, which caps
*that* site at `footCapTw` — the distance from the flow's own `footBottomPt` to 0.90 of the sheet.

**The sites below the rewrite were never capped by it.** `AUTOSCOPE-PAY` (`:3416-3432`, paying with
`shaveLastGap`) and `shaveToFit` (`:3436-3443`) take twips out of the same foot row's `w:before`
afterwards. Measured this run on `form16-part-b` with `-Dp2w.debugFlow=1`:

    page 1  FOOTERGAP gave=1177 (cap=1177, exactly the band room)  then 698 more from the two sites below
    page 2  FOOTERGAP gave=177  (cap=177)                          then 2266 more (AUTOSCOPE-PAY want=2266 paid=2266)

`w:before` of the foot row: page 1 6580 → 5403 → **4705**; page 2 6348 → 6171 → **3742**.
So the cap attempt 7 landed was then undone by the two sites under it.

## The change built

`footBandRoomTw`, declared beside `autoScopeTw` (`:2729`), set after the FOOTERGAP block from the
same quantity `footCapTw` is built from — `round(ctx.footBottomPt * 20) - round(0.90*pageBudgetTw) -
(pageNo>1 ? pageTopGapTw : 0) - gaveTw` — and spent as a ceiling on three sites:

* `shaveGapThatCanPay(pg, min(overTw, footBandRoomTw))` — the owed-gap shave (`:2936`)
* `want = min(want, footBandRoomTw)` — AUTOSCOPE-PAY (`:3448`)
* `over = min(over, footBandRoomTw)` — shaveToFit (`:3465`)

Engine **7546cb2ee2858d58**, 244 converted, **16 of 244 `word/document.xml` moved**.

## Measured — Google (primary), variant A (all three sites capped)

`gcheck.py --tag p2w-bandfloor-26dec --suffix bf26a`, 16 stems, 13 scored, **3 refused**:

| document | HEAD | A | gained | lost |
|---|---|---|---|---|
| `bank-statement-5-pages` | 43/47 | **44/47** | `44_header_footer` | — |
| `form16-part-b` | 44/47 | **45/47** | `44_header_footer` | — |
| `mutual-fund-statement` | 42/47 | **43/47** | `44_header_footer` | — |
| `table-across-page-break-repeated-header` | 44/47 | **45/47** | `44_header_footer` | — |
| `382_architecture_diagram` | 40/42 | 39/42 | — | `59_shape_anchor` |
| `041122-Account_Opening_Form` | 26/47 | **REFUSED 12 pages for 9** | — | — |
| `Account_Opening_Form_Fillable_filled` | 24/47 | **REFUSED 13 pages for 9** | — | — |
| `itr-computation-with-slab-table` | 44/47 | **REFUSED 2 pages for 1** | — | — |

The other 8 moved documents were unchanged. **4 gained, 3 new refusals, 1 lost → not a fix.**

## Narrowed: variant B (AUTOSCOPE-PAY and the owed gap capped, shaveToFit left as HEAD)

The 4 gains and the 3 refusals all come from the same site, so the cap was narrowed to the two
sites that take the foot row's own gap and `shaveToFit` was restored. Engine **2493c4306515db81**,
244 converted, 12 of the 16 moved; `gcheck.py --tag p2w-bandfloorB-26dec --suffix bf26b`:

| document | HEAD | B |
|---|---|---|
| `bank-statement-5-pages` | 43/47 | **44/47** (`44_header_footer`) |
| `table-across-page-break-repeated-header` | 44/47 | **45/47** (`44_header_footer`) |
| `041122-Account_Opening_Form` | 26/47 | **REFUSED** |
| `Account_Opening_Form_Fillable_filled` | 24/47 | **REFUSED** |

**2 gained, 0 lost, 2 refused.** `353_admit_card`, `382_architecture_diagram`,
`balance-sheet-and-profit-loss` and `itr-computation-with-slab-table` are back to HEAD bytes. The
two refusals are the two nine-page forms — the documents where the shave is load-bearing.

## What attempt 10 proves about the row (now 10/10 — the limit)

* The band floor **is** the right bound: where it is enforced the foot line lands in the band and
  `44_header_footer` clears on 4 of 4 multi-page documents that were failing it, with **no page
  count change** on those four.
* But the shave it stops is the same shave that keeps the nine-page forms on nine pages. **No
  scope found this run separates them**: the two sites are the same sites, and the discriminator
  that attempt 7 used for FOOTERGAP (the pinned ratio, `cellGrowPinnedTw * 4 < cellGrowTw`) is
  already true on both gainers and refusers.
* Two read-only sub-agent audits landed this run and are recorded in the report: the 13
  single-page `44` failures are the check's **completeness clause** (`dropped`, not `lost`) — a
  band line whose text never reaches Google's export — and the one construct named anywhere for it
  is the `wps:txbx` text hoist (blocked on the LibreOffice proxy since 07 Dec, patch committed as
  `FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch`, still applies cleanly at HEAD).
* **Do not re-spend**: the multi-page footer hoist (attempt 9), the seven FOOTERGAP shave-cap
  variants (1–7), and this band-floor cap on the post-FOOTERGAP sites (10).

## Reverted state

    git checkout HEAD -- app/src/main/java/com/kavopdf/app/engine/DocxWriter.java benchmarks/gverify
    build-engine.sh -> engine 108b18688a15b3fc; corpus-convert --force -> 244 at 108b
    regress.py --check -> PASS; gverify.py --report -> 0 refused both gates, 28 Google clean

## Artifacts

    release   p2w-bandfloor-26dec   (16 .docx, variant A)
    release   p2w-bandfloorB-26dec  (16 .docx, variant B)
    ledger    ATTEMPTS.json defect-group-big:header-footer attempt 10/10, reverted -> SKIPPED at limit
