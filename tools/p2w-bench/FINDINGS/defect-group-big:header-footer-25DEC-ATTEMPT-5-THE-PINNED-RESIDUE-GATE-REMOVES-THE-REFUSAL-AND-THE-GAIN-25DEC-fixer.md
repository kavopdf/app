# 25 DEC — `defect-group-big:header-footer`, attempt 5/10: the pinned-residue gate removes the refusal AND the gain (14 documents moved, all 14 Google verdicts identical)

**Run:** fixer, 25 Dec slot 18:0x IST · **Row:** `defect-group-big:header-footer`, frozen,
attempt 5/10 · **Outcome:** reverted · **Stage:** B — Google refused **0 of 244**, LibreOffice
refused **0 of 244**; snapshot **15 of 68 frozen rows still open**.

## The question attempt 4 left

Attempt 4 (this run, earlier) measured the bare FOOTERGAP shave cap on all 31 documents it moved:
**gain** `balance-sheet-and-profit-loss` 45/47 -> 46/47 (`44_header_footer` cleared), **regression**
`360_restaurant_menu` 1 -> 2 pages (Google page-count refusal), 0 others moved. The sub-agent read
(`FOOTERGAP-cap-discriminator.md`) named one principled discriminator: the cap should only apply
where the growth the cap leaves unpaid is growth the renderer will NOT apply -
`ctx.cellGrowPinnedTw` ("the part of cellGrowTw a row's own w:trHeight cannot absorb").

## The change built (engine `1b1ccdcddb1f90a1`, 244 converted, 14 of 244 docxml moved)

Attempt 4's cap plus one line:

    if (shaveCapTw < ctx.cellGrowPinnedTw) shaveCapTw = cellGrowTw;

## Measured, `-Dp2w.debugFlow`

| document | grow | cap | pinned | gate | gave |
|:--|--:|--:|--:|:--|--:|
| `326_itr_computation` | 2848 | 288 | 2344 | dropped | 2848 |
| `360_restaurant_menu` | 2336 | 568 | 2005 | dropped | 2336 |
| `381_incident_report_timeline` | 2004 | 488 | 1388 | dropped | 2004 |
| `balance-sheet-and-profit-loss` p1 | 4000 | 1177 | 446 | **cap applies** | 1177 |
| `balance-sheet-and-profit-loss` p2 | 3520 | 137 | 377 | **dropped** | 3520 |

The gate does exactly what it was asked to: 360 keeps HEAD's full shave (the refusal is gone). But
it also drops the cap on balance-sheet's **page 2**, which is where attempt 2 measured the
`44_header_footer` gain (page 2 last ink 788.4 pt, in band).

## Measured in Google (primary) — all 14 moved documents

Release `p2w-hfcap3-25dec`, `gcheck.py --suffix hfcap3a`: **14 of 14 scored**. **0 gained, 0 lost,
0 refused.** `balance-sheet-and-profit-loss` is still 45/47, `44_header_footer` still failing.
Every one of the 14 verdicts is identical to HEAD.

A change that moves 14 documents' bytes and no document's verdict is not a fix: NOT LANDED.

## Reverted state

`git checkout HEAD -- DocxWriter.java benchmarks/gverify benchmarks/gverify-lo`, engine rebuilt,
corpus reconverted 244/244 at `1d44b3a95c7de533` (1.8 min). `gverify.py --report`: **28 pass every
check offered, 0 refused (page count)**, google 244 of 244, libreoffice 244 of 244; clean google 28,
clean libreoffice 75.

## What is left on this row (4 attempts of 10 still open)

The cap's gain is on balance-sheet **page 2** (pinned 377, cap 137) and its cost is 360 **page 1**
(pinned 2005, cap 568) - both pages are page 1-or-2 of a 1-2 page document, so neither `pageNo` nor
the pinned gate separates them. Any sixth attempt must be a different arm, not a re-tune of this
cap; the two remaining numbers worth measuring first are the ones no attempt has printed for these
documents: `pageInkBottomPt` and `pageRuledRowCount` (the file's own room test, DocxWriter.java
~:9294).
