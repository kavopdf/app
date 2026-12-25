# 25 DEC — `defect-group-big:header-footer`, attempt 7/10 (ledger 8/10): the FOOTERGAP shave cap gated on the block's own pinned-ratio predicate — LANDED, `balance-sheet-and-profit-loss` 45/47 → 46/47, 0 lost, 0 refused

**Run:** fixer, 25 Dec slot 20:2x IST · **Row:** `defect-group-big:header-footer`, frozen ·
**Outcome: KEPT (landed)** · **Stage:** B — Google refused **0 of 244**, LibreOffice refused **0 of
244**; snapshot **14 of 68 frozen rows still open**.

## What it is

Attempt 6 (this run, earlier) measured the cap scoped to continuation pages only: 0 gained, 0 lost —
and refuted attempt 5's claim that the gain is on page 2. The gain needs the **page-1** cap too
(attempt 4's 46/47 had p1 capped at 1177). What separated the gain from the refusal is not
`pageNo` but the block's own pinned-ratio predicate (`DocxWriter.java:2835`, the band-branch gate):

    cellGrowPinnedTw * 4 < cellGrowTw     (the renderer will apply the growth)

| document | grow | pinned | pinned/grow | gate |
|:--|--:|--:|--:|:--|
| `balance-sheet-and-profit-loss` p1 | 4000 | 446 | 0.112 | **cap applies** |
| `balance-sheet-and-profit-loss` p2 | 3520 | 377 | 0.107 | **cap applies** |
| `360_restaurant_menu` | 2336 | 2005 | 0.858 | uncapped (HEAD) |
| `326_itr_computation` | 2848 | 2344 | 0.823 | uncapped |
| `381_incident_report_timeline` | 2004 | 1388 | 0.693 | uncapped |

## The change (engine `108b18688a15b3fc`, 244 converted 1.8 min, 8 of 244 docxml moved)

* `Ctx.pageTopGapTw` — the emitted `fit[0]` of the page's first paragraph, set at both fit sites
  (`flowRow`, `flowFromBox`) guarded on `ctx.newPage`; reset at `breakPage` and the per-page reset.
* In the FOOTERGAP block:
  `shaveBudgetTw = max(0, min(cellGrowTw, min(overrunTw, footBottomTw - round(0.90*pageBudgetTw) - (pageNo>1 ? pageTopGapTw : 0))))`
  applied only when `ctx.footBottomPt > 0f && ctx.cellGrowPinnedTw * 4 < cellGrowTw`, handed to
  `shaveBandGap` / `shaveLastGap` / `shaveFootRow`.

`-Dp2w.debugFlow` on balance-sheet: `SHAVECAP grow=4000 cap=1177 pinned=446 topGap=1040` →
`FOOTERGAP grow=4000 gave=1177`; `SHAVECAP grow=3520 cap=137 pinned=377 topGap=1040` →
`FOOTERGAP grow=3520 gave=137`.

## Measured

**Google (primary)** — release `p2w-hfcap6-25dec`, `gcheck.py --suffix hfcap6a`, 8 of 8 scored:

| document | HEAD | this arm |
|:--|:--|:--|
| `balance-sheet-and-profit-loss` | 45/47, fails `18_displacement`, `44_header_footer` | **46/47 — `44_header_footer` cleared** |
| the other 7 moved | — | identical (0 gained, 0 lost, 0 refused) |

**LibreOffice** — the 8 moved documents re-measured by gcheck: 8 of 8 identical. The whole LO leg
re-measured on the tree engine (`gverify.py --lo-stale`, 236 → 0 stale): 0 documents changed verdict.
LO clean 75, Google clean 28, refused 0 of 244 both gates.

`regress.py --check` PASS after `regress.py --stamp`; `google_safe` PASS (no `w:before-any` rise:
326 and 381 are uncapped, their bytes unchanged).
