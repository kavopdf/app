# THE REWRITE STOPS AT ZERO SLACK, AND ZERO IS NOT THE BOUNDARY

**14 Dec 2026, fixer slot, engine `a8562a56bb5e7cb3` -> `5ac247dca2dbd267`. One arm built, one
broader arm built first and REFUSED on measurement, one document cleared in both renderers.
Google page-count refusals 16 -> 15, LibreOffice refusals 7 -> 6.**

---

## 0. Where the class stood, read from the tools

```
pagecount.py          : Google refused 16, LibreOffice refused 7, both 4, Google-only 12
gverify.py --report   : 244 verified | 13 pass every check offered | 16 refused (page count)
pending.py            : PENDING (238)
```

Both above zero, so STAGE A was the only work and `[page-count]` the only row kind in scope.

## 1. THE DEFECT, MEASURED ON ALL SIXTEEN REFUSALS

`-Dp2w.debugBudget=1 -Dp2w.debugFlow=1`, every one of the 16 converted on the tree engine. The
per-page rewrite FIRES on seven of them, and on each one it lands the page **UNDER** the sheet and
then stops:

| document | rewrite writes | budget | slack left | Google |
|---|---:|---:|---:|---:|
| 300_prescription_rx | 16664 | 16836 | 172 | 2 pages for 1 |
| 330_cad_drawing_sheet | 11746 | 11904 | 158 | 2 for 1 |
| 363_warranty_card | 16465 | 16836 | 371 | 2 for 1 |
| 59_landscape_mixed_portrait (p1/p2) | 16313 / 11310 | 16836 / 11904 | 523 / 594 | 3 for 2 |
| newspaper-2col-fullwidth-headline | 16674 | 16836 | 162 | 2 for 1 |
| newsletter-3col-header-footer | 16633 | 16836 | 203 | 2 for 1 |
| price-list-right-aligned-amounts | 16187 | 16836 | 649 | 2 for 1 |

The rewrite exists to make the writer's sum honest about a page Google lays taller than the exact
model does. It succeeds at that and then stops at **zero** slack. Zero is not the boundary -
`GOOGLE_UNDERCOUNT_TW` (1531) is, the constant the neighbouring arm already uses, taken on
`76_devanagari_table` where 931 twips of judged slack still became a second sheet. The rewrite has
just re-laid every line box on that page, so it knows its own height exactly; the only thing left is
that its target is the boundary and not zero.

## 2. THE BROAD ARM, MEASURED AND REFUSED

First version: every page the rewrite wrote, shaved from its slack to `GOOGLE_UNDERCOUNT_TW` out of
one body gap (`shaveGapThatCanPay`, the measured 1500-twip footer floor and walk-back included).

Full corpus, `word/document.xml` hashed against a clean HEAD build (`/scratch/work/out-HEAD`, copied
before the edit): **29 of 244 changed.** Seven of them pushed through Drive with `gpage.py`
(tag `arm-autoslack-14dec-fixer`, suffix `asl1`):

```
newsletter-3col-header-footer   2 -> 1   CLEARED
300_prescription_rx             2 -> 2
330_cad_drawing_sheet           2 -> 2
59_landscape_mixed_portrait     2 -> 2
price-list-right-aligned-amounts 2 -> 2
363_warranty_card               2 -> 2   (shave never fired: no gap could pay)
newspaper-2col-fullwidth-headline 2 -> 2 (same)
```

One cleared of seven. On the six it did not clear, the only effect was ink moved for no page:
`300_prescription_rx` share@5 **0.35 -> 4.76**, `59_landscape_mixed_portrait` **0.01 -> 14.67**,
both still refused. That is the same shape as the abandon-judged arm of 13 Dec - a change whose
cost is paid and whose benefit never arrives. **Refused on its own measurement.**

## 3. THE SCOPE THAT SURVIVED, AND WHY IT IS THAT ONE

The one document the broad arm cleared is the one whose **exact** page carried a Google excess
larger than the whole sheet:

```
newsletter-3col   googleExtraTwSeen 19944  vs pageBudgetTw 16836   -> 1.18x the sheet
300_presc         googleExtraTwSeen  2751  vs pageBudgetTw 16836   -> 0.16x
59_landscape      googleExtraTwSeen  3302  vs pageBudgetTw 16836   -> 0.20x
newspaper         googleExtraTwSeen 12863  vs pageBudgetTw 16836   -> 0.76x
```

A page the exact model is catastrophically wrong about is a page on which the rewrite does the most
work and on which the remaining slack is worth paying. Every other page is left **byte-identical to
HEAD** - not "similar", the same bytes.

```
if (autoRewrote && googleExtraTwSeen > pageBudgetTw && !"0".equals(...p2w.autoSlack...)) {
    int autoSlackTw = pageBudgetTw - writtenTw;
    int wantTw = GOOGLE_UNDERCOUNT_TW - autoSlackTw;
    if (autoSlackTw >= 0 && wantTw > 0) { int gaveTw = shaveGapThatCanPay(pg, wantTw); ... }
}
```

## 4. MEASURED, THE ARM THAT LANDED

| | |
|---|---|
| `word/document.xml` changed vs a clean HEAD build | **1 of 244** (`newsletter-3col-header-footer`) |
| `.txt` changed vs the same build | **0 of 244** |
| Google pages (gpage.py, suffix `asn2`) | **2 -> 1** |
| LibreOffice pages (`p2w.measure_doc`, same pod) | **2 -> 1** |
| share@5, LibreOffice leg | **90.37 -> 6.31** |
| invent5, LibreOffice leg | **49.91 -> 4.83** |
| text_recall | **97.36 -> 100.0** |
| `regress.py --check --only docx` | **PASS** |
| `benchmarks/gate.py` re-measured on this engine | **OK: no regressions against baseline** |
| gverify Google result | 40/42, fails `18_displacement`, `26_text_overlap` |
| gverify LibreOffice result | 39/42, fails `18_displacement`, `26_text_overlap`, `59_shape_anchor` |

`-Dp2w.autoSlack=0` restores HEAD's bytes exactly. The block is additive and has no effect outside
its own guard.

## 5. THE TXT GATE FAILS AND IT FAILED BEFORE THIS COMMIT

`regress-txt-gate.sh` reports 3 documents (`601_fillable_admission_form` 18->17,
`Account_Opening_Form_Fillable_filled` 532->527, `checkbox-acroform-08` 10->8). Every `.txt` this
run produced is **byte-identical to the HEAD build's - 0 of 244 differ** - and `RANKING-TXT.csv` is
unmodified from HEAD, so the gate reads exactly the inputs it read on HEAD and returns the same
verdict. It is not this change's. It is still open.

## 6. WHAT THE NEXT RUN SHOULD DO

* The six pages the rewrite lands at 158-649 twips of slack are **not** reachable by this lever.
  `300`, `330`, `363`, `59`, `newspaper`, `price-list-right` each land at 15305-16700 twips after a
  full shave and Google still spills - `newsletter` cleared at 15305 and `300` did not at the same
  height. **`GOOGLE_UNDERCOUNT_TW` is not one constant across documents**; that is the next thing
  to measure, not a threshold to widen.
* `eq-matrix-05` cannot be paid by a gap at all: the whole document's largest `w:before` is 1469
  twips and the arm needs 1606. The body-gap lead the 13 Dec finding named is **dead on that
  document** - it is not the next attempt, it is a measured zero.
* `363_warranty_card` and `newspaper-2col-fullwidth-headline` never fired: `shaveGapThatCanPay`
  found no gap that could hold the whole debt. A partial payment is refused by design, and the
  design is right.
* `grestamp.py --stamp` now takes `--store`, so the LibreOffice half of the verdict store can be
  carried onto a new engine instead of reading `libreoffice 0 of 244` for ever.
