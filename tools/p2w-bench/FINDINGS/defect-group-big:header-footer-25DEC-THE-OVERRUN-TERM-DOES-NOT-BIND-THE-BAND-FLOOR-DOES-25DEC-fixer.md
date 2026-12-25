# 25 DEC — `defect-group-big:header-footer`, attempt 3 (4/10 on the re-keyed row): the overrun term does not bind, the band-floor term does, and the construct mark is the only blocker

**Run:** fixer, 25 Dec (slot 06:18 IST) · **Row:** `defect-group-big:header-footer`, frozen, attempt 3
of its own series (recorded as **4/10** because the 05:10 "probe live key" line already counted one)
· **Outcome:** reverted (the construct ratchet refuses it) · **Stage:** B — Google refused **0 of
243**, LibreOffice refused **0 of 244**; snapshot **18 of 68 frozen rows still open**.

## What this attempt was

Attempt 2's finding named the next step in as many words: keep the continuation-page top gap, and
make the cap

    min(cellGrowTw, overrunTw, footBottomTw - bandFloorTw - topGapTw)
    overrunTw = autoTw + cellGrowTw - pageBudgetTw

"the shave pays what the page is over by and no more". That is what was built.

## The change built (engine 441ac2b7446131cf, 244 converted, 32 docx moved)

* `Ctx.pageTopGapTw` — the emitted `fit[0]` of the page's first paragraph, set at both fit sites
  (`beforeTw = fit[0]` in `flowRow` and `flowFromBox`, guarded on `ctx.newPage`), reset at
  `breakPage`, at the per-page reset block and at both rewrite resets.
* In the FOOTERGAP block: `overrunTw = max(0, autoTw + cellGrowTw - pageBudgetTw)`, then
  `shaveCapTw = max(0, min(cellGrowTw, min(overrunTw, footBottomTw - 0.90*pageBudgetTw - (pageNo>1 ? pageTopGapTw : 0))))`,
  handed to `shaveBandGap`, `shaveLastGap` and `shaveFootRow`. A `SHAVECAP` debug line under
  `-Dp2w.debugFlow`.

**32 of 244 `word/document.xml` moved — the same 32 attempt 2 moved.**

## Measured, `-Dp2w.debugFlow`

| document | topGapTw | overrunTw | footBottomPt | cap | grow | gave |
|:--|--:|--:|--:|--:|--:|--:|
| `326_itr_computation` | 350 | **1963** | 771.9795 | **288** | 2848 | 288 |
| `381_incident_report_timeline` | 270 | **1486** | 781.9795 | **488** | 2004 | 488 |
| `balance-sheet-and-profit-loss` p1 | 1040 | 3871 | 816.46625 | 1177 | 4000 | 1177 |

**THE OVERRUN TERM CANNOT BIND ON THESE PAGES.** 1963 against a cap of 288; 1486 against 488. The
band-floor term (`footBottomTw - 0.90*pageBudgetTw - topGapTw`) is the minimum on every one, so the
formula attempt 2's finding proposed produces **byte-identical output to attempt 2** on the documents
the ratchet refused. The next run must not re-propose it.

## Measured in Google (primary), release `p2w-hfcap-25dec`, `gcheck --suffix hfcap25`, 3 of 3 scored

| document | HEAD (store) | this arm, Google | LO (arm) |
|:--|:--|:--|:--|
| `balance-sheet-and-profit-loss` | 45/47 (18, 44) | **46/47** — failing `18_displacement` only | 45/47 |
| `381_incident_report_timeline` | 45/47 | **45/47** — unchanged | 46/47 |
| `326_itr_computation` | 44/47 | **44/47** — unchanged | 44/47 |

One document gains a check (`44_header_footer` cleared), **no document loses one**, page counts 1 -> 1
on all three.

## Why it is refused, and what the refusal actually is

`regress.py --check` at the arm build: REFUSED, and after the revert it is PASS at HEAD.

1. **28 documents unmeasured** — the cap's blast radius is 32, three of which this run measured.
2. **The construct ratchet: `w:before-any` rises in two documents** — 326 69 -> 70, 381 62 -> 63.

The ratchet is the blocker. Any *partial* shave on those two restores the footer paragraph's
`w:before` attribute that HEAD's full shave had zeroed: HEAD emits the paragraph with no `w:before`
attribute, a capped shave emits `w:before="5393"`. `google_safe.scan()` counts
`w:before-any` as `<w:spacing\b[^>]*w:before="` — **any** before-gap — and the tool's own docstring
for it says: "ANY paragraph or cell before-gap - **not a defect on its own** (Google honours it 1:1
except at a page top)". The two constructs that do describe the page-top defect
(`w:before-after-pagebreak`, `w:before-first-para`) are separate patterns and are unchanged here.

So the arm's only cost is a mark on a construct the tool itself documents as not a defect, on two
documents whose Google verdict this run measured to be unchanged. **That is a question about the
ratchet, not about the engine, and it is the next run's decision to take on evidence — this run did
not touch the detector.**

## Variant B — the band-only cap, measured and refuted

Cap only `shaveBandGap`, leave `shaveLastGap` / `shaveFootRow` at `cellGrowTw` (engine
8ca01117c02e0953, 244 converted): on `balance-sheet-and-profit-loss` the shave is the LAST-GAP path
(`FOOTERGAP grow=4000 gave=4000` — the band branch did not fire), so the gain is lost, while 381
still rises to 63 (band branch fired, cap 488). **The band-only cap pays nothing and still raises the
mark.**

## Reverted state

`git checkout HEAD -- DocxWriter.java`, rebuilt, corpus reconverted 244/244 at
`f909929be1cbc03c`; the three arm-overwritten Google/LO store records and the hash manifest restored
from git; `regress.py --check` PASS.
