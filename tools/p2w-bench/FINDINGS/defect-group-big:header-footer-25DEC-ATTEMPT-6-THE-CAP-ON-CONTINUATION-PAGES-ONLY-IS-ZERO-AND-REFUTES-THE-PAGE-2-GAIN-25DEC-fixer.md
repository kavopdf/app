# 25 DEC — `defect-group-big:header-footer`, attempt 6/10: the FOOTERGAP shave cap on continuation pages only — 0 gained, 0 lost, and the page-2 gain claim is refuted

**Run:** fixer, 25 Dec slot 20:2x IST · **Row:** `defect-group-big:header-footer`, frozen,
attempt 6/10 (ledger now 7/10) · **Outcome: reverted** · **Stage:** B — Google refused **0 of 244**,
LibreOffice refused **0 of 244**; snapshot **14 of 68 frozen rows still open**.

## The question attempt 5 left

Attempt 5's finding closed with: *"both pages are page 1-or-2 of a 1-2 page document, so neither
`pageNo` nor the pinned gate separates them."* A sub-agent read of the same numbers (this run,
`25DEC-headB-01-HEADER-FOOTER-CAP-DISCRIMINATOR-pageNo-AND-PINNED-RATIO-25DEC-agent.md`) said the
opposite: `360_restaurant_menu` is a **one-page** document whose FOOTERGAP is page 1, so
`ctx.pageNo > 1` would keep the cap off it and leave the gain on `balance-sheet-and-profit-loss`
page 2. This attempt measured that predicate.

## The change built (engine `47ec1f76da083979`, 244 converted in 2.0 min, 10 of 244 docxml moved)

* `Ctx.pageTopGapTw` — the emitted `fit[0]` of the page's first paragraph, set at both fit sites
  (`flowRow`, `flowFromBox`) guarded on `ctx.newPage`; reset at `breakPage` and at the per-page
  reset block.
* In the FOOTERGAP block: `shaveBudgetTw = cellGrowTw`; when `ctx.pageNo > 1 && ctx.footBottomPt > 0f`,
  `shaveBudgetTw = max(0, min(cellGrowTw, min(overrunTw, footBottomTw - round(0.90*pageBudgetTw) - pageTopGapTw)))`,
  handed to `shaveBandGap` / `shaveLastGap` / `shaveFootRow`.

`-Dp2w.debugFlow` on `balance-sheet-and-profit-loss` (ConvertOne):

    SHAVECAP grow=3520 cap=137 over=3647 topGap=1040 footBottomPt=816.46625
    FOOTERGAP grow=4000 gave=4000 auto=12707 budget=16836      <- page 1, uncapped
    FOOTERGAP grow=3520 gave=137  auto=16826 budget=16836      <- page 2, capped

## Measured in Google (primary) — every moved document

Release `p2w-hfcap4-25dec`, `gcheck.py --suffix hfcap4a` (9 of the corpus-changed list) and
`--suffix hfcap4b` (balance-sheet, which the corpus-changed manifest did not list but whose
`word/document.xml` is `4ab3a491…` against the store's `08cfa4a1…`).

| document | HEAD (store) | this arm |
|:--|:--|:--|
| `balance-sheet-and-profit-loss` | 45/47, fails `18_displacement`, `44_header_footer` | **45/47, identical** |
| `360_restaurant_menu` | 1 page, 38/42 | **byte-identical to HEAD** (`a2875124…`) — page 1 uncapped, no refusal |
| the other 8 moved | — | identical (0 gained, 0 lost, 0 refused) |

**0 gained, 0 lost, 0 refused.** `gverify.py --report` after the revert: 244 verified, 28 clean
Google, 75 clean LO, 0 refused on both.

## What this refutes

Attempt 5's claim that the `44_header_footer` gain is on balance-sheet **page 2**. With page 2
capped at 137 tw (its attempt-4 value) and page 1 left at HEAD's 4000, the document is **45/47** —
the check still fails. Attempt 4's 46/47 came with the cap on **page 1** too (p1 cap 1177, gave
1177). So the gain needs the page-1 cap, and `360_restaurant_menu` is page 1, so no `pageNo` scope
can separate them.

## Reverted state

`git checkout HEAD -- DocxWriter.java benchmarks/gverify benchmarks/gverify-lo`; engine rebuilt,
corpus reconverted 244/244 at `1d44b3a95c7de533` (1.8 min).

## What is left on this row (4 attempts of 10 still open)

The cap family is now measured in three scopes (all pages: gain + refusal; pinned-residue gate:
no-op; continuation pages only: no-op). Any seventh attempt must be a different arm — the file's
own room test (`pageInkBottomPt`, `pageRuledRowCount`, ~DocxWriter.java:9294) is the only
discriminator named and not yet measured.
