# 25 DEC — `defect-group-big:header-footer`, attempt 4/10: the FOOTERGAP shave cap, measured on ALL 31 moved documents, clears one check and turns `360_restaurant_menu` into a Google page-count refusal

**Run:** fixer, 25 Dec slot 18:0x IST · **Row:** `defect-group-big:header-footer`, frozen,
attempt 4/10 (ledger now 5/10 — the 05:10 "probe live key" line counts one) · **Outcome:**
reverted · **Stage:** B — Google refused **0 of 244**, LibreOffice refused **0 of 244**; snapshot
**15 of 68 frozen rows still open**.

## What this attempt was

Attempt 3 (06:18 IST) built the FOOTERGAP shave cap and measured **3 of the 32** documents its
build moved. Its finding named the ratchet as the next decision. This run rebuilt the same cap and
took the Google leg on **all 31 documents the arm moved** — the measurement attempt 3 did not take.

## The change built (engine `b1959e5a5a0a1afd`, 244 converted, 31 of 244 docxml moved)

* `Ctx.pageTopGapTw` — the emitted `fit[0]` of the page's first paragraph, set at both fit sites
  (`flowRow`, `flowFromBox`) guarded on `ctx.newPage`; reset at `breakPage`, at the per-page reset
  block and at both rewrite resets.
* In the FOOTERGAP block:
  `overrunTw = max(0, autoTw + cellGrowTw - pageBudgetTw)`;
  `shaveCapTw = max(0, min(cellGrowTw, min(overrunTw, footBottomTw - round(0.90*pageBudgetTw) - (pageNo>1 ? pageTopGapTw : 0))))`;
  handed to `shaveBandGap`, `shaveLastGap`, `shaveFootRow`. `FOOTERGAP` debug line now prints
  `cap=`, `topGap=`, `footBottomPt=`.

`-Dp2w.debugFlow` on the four documents that matter (rebuilt from the same tree):

| document | grow | gave | cap | topGap | footBottomPt |
|:--|--:|--:|--:|--:|--:|
| `326_itr_computation` | 2848 | 288 | 288 | 350 | 771.9795 |
| `360_restaurant_menu` | 2336 | **568** | 568 | 1190 | 785.9795 |
| `381_incident_report_timeline` | 2004 | 488 | 488 | 270 | 781.9795 |
| `balance-sheet-and-profit-loss` p1 | 4000 | 1177 | 1177 | 1040 | 816.46625 |

## Measured in Google (primary) — ALL 31 moved documents

Release `p2w-hfcap2-25dec`, `gcheck.py --suffix hfcap2a --jobs 4`: **30 of 31 scored, 1 not
measured**; the rest of the corpus is unchanged bytes, so its verdict cannot move.

| document | HEAD (store) | this arm |
|:--|:--|:--|
| `balance-sheet-and-profit-loss` | 45/47 (fails `18_displacement`, `44_header_footer`) | **46/47** — `44_header_footer` cleared |
| `360_restaurant_menu` | 38/42, **1 page** | **REFUSED — 2 pages, want 1** (extra page: 21 words, 1 drawing) |
| the other 29 | — | unchanged (0 gained, 0 lost a check) |

**Google refused 0 -> 1.** That is a document made worse, and Google is primary. NOT LANDED.

The refusal's mechanism is the cap itself: `360_restaurant_menu` is a one-page document whose foot
sits 785.98 pt down a 841.89 pt sheet; HEAD shaved its full `grow=2336` and Google laid 1 page; the
cap cuts the shave to 568 tw and the foot line falls to a second sheet.

**This is the fact attempt 3 could not see**: it measured 3 of its 32 moved documents and named only
the `w:before-any` ratchet rise on 326/381 as the blocker. The refusal is the real blocker, and it is
bigger than the ratchet question: the cap clears one check on one document and refuses another.

## The ratchet rise is unchanged

`w:before-any` still rises 69 -> 70 on `326_itr_computation` and 62 -> 63 on
`381_incident_report_timeline` (google_safe.py:409-411 refuses it; `--mark --reason` exists but the
mark's own docstring says it may only fall, and this is a genuine rise, not a wrong measurement).
No `--mark` was taken: the arm is refused on the page count before the ratchet matters.

## Reverted state

`git checkout HEAD -- app/src/main/java/com/kavopdf/app/engine/DocxWriter.java benchmarks/gverify benchmarks/gverify-lo`,
engine rebuilt, corpus reconverted 244/244 at `1d44b3a95c7de533` (1.8 min).
`gverify.py --report`: **28 pass every check offered, 0 refused (page count), google 0 of 244,
libreoffice 0 of 244; clean google 28, clean libreoffice 75**. `regress.py --check` PASS.

## What is left on this row

The cap is dead in its current form: it cannot separate `balance-sheet-and-profit-loss`
(footBottom 97.0 % of the sheet, cap 29 % of grow, gain) from `360_restaurant_menu`
(93.4 %, 24 %, refusal), `381` (92.9 %, 24 %, unchanged) and `326` (91.7 %, 10 %, unchanged). A
fifth attempt must not re-propose the same formula; it needs a discriminator measured on more than
one document, or a different arm.
