# The foot band's own gap is what a page over by less than two lines is missing — measured on both legs, landed

**11 Dec 2026 · fixer slot (06:49 IST) · STAGE A · attempt on `page-count:301_lab_report_panel`**

Stage A, read live this run: **Google refuses 28 of 244, LibreOffice refuses 8.** Engine in the tree
`1ddd512a220023de`. Nothing else may run.

## What the refused page actually is, measured in Google's own render

`301_lab_report_panel` is one source page that Google lays as two. Measured through Drive this run
(`gverify.py --collect`, before): page 1 ends with the foot band at 810.4 / 821.1 / **842.5** pt of an
841.9 pt sheet and the last line of the document — `H = above reference interval…` — is alone on
page 2 at 5.5 pt. So the page is **11.6 pt, one line, over**. It is not a block that never fitted.

The source PDF's own geometry, read off the same file:

| | source | Google | engine's model |
|:--|--:|--:|--:|
| table row pitch (13 rows) | 15.0 pt | **20.5 pt** | 15.0 pt |
| `Dr. S. Ramesh` band | 705.8 | 810.4 | 735.4 |
| last line `H = above…` | 777.0 | page 2 | 775.9 |

The model reproduces the source (that is why this document's LibreOffice share@5 is 0.02). Google
lays every cell line at its own 1.18 em instead of the hairline, so 13 rows cost it **110 twips each**
— 1430 twips, 71.5 pt — and the whole flow below the table moves down by that, off the paper.

## The two numbers the engine gets wrong about this page

Instrumented at HEAD with `-Dp2w.debugFlow=1`:

```
FOOTERGAP grow=2492 gave=851 auto=15517 budget=16836
AUTOSCOPE box=0 cellGrow=1641 total=0
AUTOPAGE exact=15640 google=18191 extra=2551 budget=16836 auto=15517
FLOW page=1 ... writtenTw=15517 budgetTw=16836 overTw=-1084
```

1. `cellGrowTw` is **2492** for 13 rows — 192 twips a row against the 110 Google actually lays. The
   charge is 1.74x the measured truth. That over-charge is what makes every arm built on it fire on
   documents Google does not refuse.
2. The footer shave paid **851** of that 2492 and the page was then declared a fit with 1319 twips of
   slack — while Google was still 232 twips over. `shaveLastGap` reads the LAST `w:before` on the page,
   which on a three-line foot band is the last line's own hairline (0 or 39), so the gap that could
   pay — the 6195-twip pin above the signature block — was never asked.

## The arm that landed

A rewritten page whose own foot gap already paid something, and which is still over the paper by
**no more than 400 twips (20 pt, under two 12 pt lines)**, pays the remainder out of the nearest
footer-scale gap (>= `FOOTER_SHAVE_MIN_TW`, 1500) walking back from the last paragraph —
`shaveGapThatCanPay()`. Nothing else on the page changes: no line box, no cell, no text.

Measured, full corpus, engine `e513d5ae864272c7`:

| | before | after |
|:--|--:|--:|
| `301_lab_report_panel` in Google | 2 pages, `page_count_refused` | **1 page, 44/47** |
| `301_lab_report_panel` LO share@5 | 0.02 | 1.11 |
| corpus LO table | 243 scored | `rank.py`: OK, no regressions |
| `regress.py --check` | — | **PASS** |

The Google number is a Drive round trip on this run's own build, collected into
`benchmarks/gverify/301_lab_report_panel.json`, so Google refusals read **27**, not 28.

## The two scopes that were measured and are part of the arm

Both were full-corpus builds, not reasoning:

* **No ceiling on the overrun** (pay any overrun from a foot gap): 65 documents changed,
  `363_warranty_card` 7.63 → **38.24**, `academic-paper-ieee-2col-abstract` 47.63 → 52.13,
  `report-2col-table-spanning-both-columns` 42.37 → 46.00 on the LibreOffice leg. A page over by
  5750 twips is a page whose BODY does not fit; nudging a foot band by 287 pt is not a fix, it is a
  different page. The overruns this arm read across the corpus were 210, 322, 384, 664, 934, 1287,
  1363, 1736, 2140, 2281, 3539, 5181, 5750 — 400 separates the nudge from the body.
* **Ceiling but no "the foot already paid" test**: `302_radiology_report` (over 384, gave 0) cost
  LibreOffice 1.75 → 7.83 and **Google does not refuse it at all** — a regression with no renderer
  to pay for it. Requiring `gaveTw > 0` removes it; the debt ratchet then reports every movement
  justified and the gate passes.

## What this does NOT fix, and the next measurement

The over-charge in `cellGrowTw` (1.74x on this document) is untouched, and it is the reason the
table-growth arms keep firing on documents that do not need them. The honest next step is to charge
the per-row growth from the row's own declared pitch and font size rather than a fixed 1.18 em
allowance, and to measure that charge against Google's own row pitch on ten documents before any arm
uses it. The second named defect stands unchanged: a rewritten page writes its flow paragraphs in
`auto` and its cell paragraphs in `exact` (`autoCellBoxes()` is document-wide, `ctx.autoPage` is not
consulted inside `table()`), and that mixture is what blocked the table-growth rewrite on 10 Dec.

The artefact: `patches/foot-band-nudge-11DEC.patch` (this commit's engine diff).
