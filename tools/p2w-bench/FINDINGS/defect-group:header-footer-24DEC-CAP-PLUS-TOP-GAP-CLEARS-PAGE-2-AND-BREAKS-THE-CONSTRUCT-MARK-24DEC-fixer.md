# 24 DEC — `defect-group:header-footer`, attempt 2: the band cap plus the continuation-page top gap clears page 2; the cap zeroes the shave on pages whose body ends above the band line and raises the construct mark in 2 documents

**Run:** fixer, 24 Dec (slot 15:24) · **Row:** `defect-group:header-footer`, frozen, **attempt 2 of 6**
· **Outcome:** reverted (the gate refuses it) · **Stage:** B (google refused 0 of 242, libreoffice
refused 0 of 244; snapshot 21 frozen rows open).

## What was measured, and on what

Attempt 1 (13:51, same day) left one lead: cap the FOOTERGAP shave at the room between the foot's own
bottom and the 0.90 band line, **minus the continuation page's top gap**. This attempt built exactly
that and measured it.

**The top gap is real, and it is the page's own first-paragraph `w:before`.**

* `-Dp2w.debugFlow` on the tree build: the page's first paragraph is written with `beforeTw=1040` on
  BOTH pages of `balance-sheet-and-profit-loss` (52.0 pt).
* The emitted `word/document.xml` carries `w:before="777"` on both (the auto construct takes
  `AUTO_LINE_EM*size` = 263 tw out of it), so the gap a reader sees is **777 tw = 38.85 pt**.
* Google, measured this run on the HEAD build (`gmeasure.py --drive`, export kept as
  `/scratch/work/exp/exp24dec-bsp-head.pdf`): page 1's first line lands at **42.4** against the
  source's 43.4 — the gap is honoured; page 2's lands at **3.5** against 43.4 — the gap is dropped.
  That is the 39.9 pt shift, and it is why page 2's footer sits 17 pt higher than the model's
  `footBottomPt` (816.46625 pt on both pages).

**The change built** (engine a37e641cb66e25d1, 244 converted, **32 docx changed**):

* `Ctx.pageTopGapTw`, set to the emitted `fit[0]` of the page's first paragraph (guarded on
  `ctx.newPage`), reset at `breakPage`, at the per-page reset block and at both rewrite resets.
* FOOTERGAP: `shaveCapTw = max(0, min(cellGrowTw, footBottomTw - 0.90*pageBudgetTw - (pageNo>1 ?
  pageTopGapTw : 0)))`, and the three shave calls (`shaveBandGap`, `shaveLastGap`, `shaveFootRow`)
  take the cap.

**Measured, Google (primary), `balance-sheet-and-profit-loss`, same source PDF:**

| | HEAD | attempt 1 (cap only) | this attempt (cap + top gap) |
|---|---|---|---|
| pages source -> Google | 2 -> 2 | 2 -> 2 | **2 -> 2** |
| checks (Google) | 45 / 47 | not scored | **46 / 47** |
| failing checks | 18, 44 | 18, 44, 23 | **18 only** |
| page 1 last ink | 640.8 | 782.0 | **782.0** (frac 0.929, in band) |
| page 2 last ink | 623.5 | 740.7 (frac 0.879, OUT) | **788.4** (frac 0.936, in band) |
| `18_displacement` med_dy / worst | -11.9 / 194.3 | — | **-11.9 / 40.0** |
| FOOTERGAP gave, page 1 / page 2 | 4000 / 3520 | 1177 / 1177 | **1177 / 137** |

**`44_header_footer` is cleared on this document and nothing else got worse.** That is a real gain:
one check, 45 -> 46, and the worst displacement run fell from 194.3 pt to 40.0 pt.

## Why it is reverted — the gate refuses it, and the refusal is right

`regress.py --check` after the build: **REFUSED**, for two reasons.

1. **32 documents have no measurement of the bytes this build emits** (the gate's own words: "its
   verdict is on document.xml ..., this build emits ..."). 32 = the cap's blast radius. That is a
   measurement debt this run could not pay (a Drive render per document plus a LibreOffice leg).
2. **The construct ratchet refuses: `w:before-any` rises in two documents.**
   * `326_itr_computation` 69 -> 70
   * `381_incident_report_timeline` 62 -> 63

   Both are **one-page** documents. On them the cap cuts the shave to a tenth of what it was:
   `326_itr_computation` debugFlow reads `SHAVECAP page=1 topGapTw=350 footBottomPt=771.9795
   cap=288` and `FOOTERGAP grow=2848 cap=288 gave=288` where HEAD gave **2848**. The footer's
   `w:before` comes back as **5681** (326) and **6813** (381) where HEAD had shaved it to nothing —
   that restored `w:before` is the extra instance the mark counts.

**THE CAP'S FORMULA IS THE DEFECT, AND THIS IS THE FINDING THE NEXT RUN NEEDS.** `max(0, ...)` is
right only when the page's body ends well BELOW the band line. When the body ends just above it
(`footBottomPt` 771.98 pt against a 757.8 pt band line on 326 — 14 pt of room) the cap is 288 tw of
the 2848 tw the page asked for, so the shave the page count may depend on is given up almost
entirely. That is the trade attempt 1 already measured on the other side: with the shave removed
the document was refused at 3 pages. So the cap must not be allowed to cut the shave below what the
page needs to fit — and the number that says what it needs is already in the same block:
`overTw = autoTw + cellGrowTw - pageBudgetTw` (the growth the shave exists to pay), not the whole
`cellGrowTw`.

**Next attempt (3 of 6):** keep the top-gap term, and make the cap
`min(cellGrowTw, overrunTw, footBottomTw - bandFloorTw - topGapTw)` where
`overrunTw = autoTw + cellGrowTw - pageBudgetTw` — the shave pays what the page is over by and no
more, so a page whose body ends above the band is shaved only as far as it needs and a page whose
body ends below it is still capped out of the band. Measure `326_itr_computation` and
`381_incident_report_timeline` in Google first: the cap already moved their footer 128 pt down and
neither has a Google verdict on these bytes.

## Reverted state

`git checkout HEAD -- DocxWriter.java`, rebuilt, corpus reconverted at HEAD (engine
`f909929be1cbc03c`, 244 of 244), `regress.py --check` back to its pre-attempt verdict.

## Sub-agents (2 of 2)

* **Frozen-row readiness audit** (read-only, on the snapshot, the ledger, the limits and the group
  listings): confirmed `defect-group:header-footer` is the only open frozen row whose last reason
  ends in an explicit measured next step, and named `defect-group:margin` (a measured unlanded
  patch) and `open:401_trifold_brochure` (2 of 3 attempts, one document) as the next two.
* **Continuation-page top gap in DocxWriter** (read-only code read): located the four `topGap`
  sites, `firstGapCapTw`, the FOOTERGAP block, and confirmed no field on `Ctx` carries a page's top
  gap today (`foldTopGapIntoMargin` is single-page only, `topGapRow` does not exist in the file).
  Both facts held when built.

## Measured after the revert: the two documents the ratchet flagged do NOT get worse

The construct ratchet's rise on `326_itr_computation` and `381_incident_report_timeline` is a proxy
alarm, not a document getting worse. Built the capped engine again, converted only those two, and put
them through Google (`gmeasure.py --drive`; exports `/scratch/work/exp/exp24dec-326-cap.pdf`,
`.../exp24dec-381-cap.pdf`), scored with `verify_google.py`:

| document | HEAD (store) | capped build, Google |
|---|---|---|
| `326_itr_computation` | 44/47, failing 18, 60, 63 | **44/47, failing 18, 60, 63** — 1 page, 1 page |
| `381_incident_report_timeline` | 45/47, failing 18, 60 | **45/47, failing 18, 60** — 1 page, 1 page |

So the cap's cost on those two is a restored `w:before` the ratchet counts, and nothing else. The
blocker is therefore the mark's rule, not a broken document: a future attempt on this row has to
avoid adding a `w:before` instance where HEAD had none (on these two the cap cut the shave from
2848 tw to 288 tw and the footer's gap came back), or the row stays open on the ratchet alone.
Engine restored to HEAD, corpus untouched at `f909929be1cbc03c`.
