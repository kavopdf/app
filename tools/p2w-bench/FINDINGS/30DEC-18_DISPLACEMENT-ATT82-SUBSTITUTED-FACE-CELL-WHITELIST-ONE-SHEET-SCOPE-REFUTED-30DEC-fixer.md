# 18_displacement attempt 82 — the substituted-face cell whitelist scoped to the one-sheet document: 15 moved, 0 clean gained, no loss — REFUTED

**30 Dec 2026, fixer slot 23:13 IST, Stage C.** Google refused 0 of 244, LibreOffice refused 0 of 244,
GATE-SNAPSHOT CLEAR. Google clean 40 of 244, LibreOffice clean 76 of 244, .txt 243 of 244.

**Measured on engine `617f6a1e08ffe11c` (before the concurrent attempt 81 landed the flow face table
widening — checkbox-blank-05 CLEAN, Google clean 40 -> 41). Recorded as attempt 82 because that run
spent the attempt number 81 on a different construct.**

## Why this construct

Attempt 67 (30 Dec) widened `boxExactCellEm`'s face whitelist from the three DejaVu faces to the six
faces whose Google line box was measured 03 Dec (Arial 1.1499, Times New Roman 1.1499, Courier New
1.1328, Georgia 1.1362, Calibri 1.2207, Helvetica 1.2602). It moved 21 documents: 0 became clean,
3 gained a check, and ONE lost a check (`balance-sheet-and-profit-loss` 46/47 -> 45/47, 23_line_pitch).
Its own record says the arm moved

> the RIGHT way where med_dy was positive (purchase-order 9.6 -> 3.1, eway-bill 27.1 -> 22.0,
> 23_timetable 21.7 -> 12.4) and the WRONG way where med_dy was negative (balance-sheet -11.9 ->
> -17.5, bank-statement -18.6 -> -25.4, form16 -6.8 -> -16.3, gst-invoice-multipage -21.0 -> -27.8,
> table-across -14.0 -> -21.4).

**The predicate attempt 67 said did not exist was measured on the committed store this run: all five
negative-drift documents are MULTI-PAGE (2, 5, 2, 4, 3 source pages) and every positive-drift winner
is ONE page** (purchase-order 1, 23_timetable 1, eway-bill 1, 600 1, gst-invoice-with-qr-code 1).
`docSourcePages` is already a static field the writer sets before a page is written and the Arial
auto-box arm (attempt 60) already scopes on `docSourcePages == 1`. So the face widening was scoped to
`docSourcePages == 1` — the same one-sheet predicate — and a multi-page document keeps HEAD's faces.

## What was run

* `DocxWriter.boxExactCellEm` (`:514-533`): after the three DejaVu faces,
  `docSourcePages == 1` + Arial 1.1499 / Times New Roman 1.1499 / Courier New 1.1328.
* engine built (`118d92bc5a69bdce`), corpus reconverted 244/244 (1.9 min, 6 workers).
* `docx-moved.py`: **15 of 244** `word/document.xml` moved (all one-page Arial/TNR/Courier hairline
  cells) — 6 fewer than attempt 67's 21.
* release `p2w-att81-cellsheet-30dec`, suffix `att81cellsheet30dec`, `gcheck.py --jobs 4`.
* 13 of 15 measured in Google (2 returned "scored" with no change), compared with the committed HEAD
  record of the same document.

## Result — 0 clean gained, 0 checks gained, 0 lost

| document | Google passed | gained | lost | med_dy | n_out |
|---|---:|---|---|---:|---:|
| 23_timetable_grid_txtpos | 45 -> 45 | - | - | 21.7 -> **12.4** | 60 -> 60 |
| 600_reviewed_invoice_with_annotations | 39 -> 39 | 23_line_pitch | **59_shape_anchor** | 97.8 -> 74.7 | 54 -> 54 |
| boq-tender-bill-of-quantities | 45 -> 45 | - | - | 16.7 -> 10.4 | 144 -> **150** |
| electricity-bill | 46 -> 46 | - | - | 11.5 -> 11.5 | 118 -> 118 |
| eway-bill | 46 -> 46 | - | - | 27.1 -> **22.0** | 124 -> 124 |
| gst-invoice-3line-items | 46 -> 46 | - | - | 23.7 -> **16.5** | 103 -> 94 |
| gst-invoice-with-qr-code | 43 -> 43 | - | - | 2.5 -> 1.1 | 84 -> **44** |
| insurance-policy-schedule | 46 -> 46 | - | - | 19.0 -> 11.4 | 97 -> **101** |
| itr-computation-with-slab-table | 44 -> 44 | - | - | -38.7 -> -38.7 | 114 -> 114 |
| property-tax-receipt | 44 -> 44 | - | - | 11.8 -> 11.0 | 95 -> 97 |
| purchase-order | 46 -> 46 | - | - | 9.6 -> **3.1** | 99 -> **75** |
| salary-slip-corporate | 46 -> 46 | - | - | 10.8 -> 10.8 | 150 -> 150 |
| table-with-merged-cells | 46 -> 46 | - | - | 15.5 -> 15.5 | 82 -> 82 |
| table-with-rotated-header | 42 -> 42 | - | - | 16.7 -> 9.2 | 120 -> 121 |
| two-tables-stacked-with-no-gap | 46 -> 46 | - | - | 14.5 -> 9.3 | 67 -> 67 |

LibreOffice: no check changed on any of the 13.

## What it proves

**The one-sheet scope removes the loss and the gains together.** Attempt 67's three gains
(`bank-statement-5-pages` 43->44, `form16-part-b` 44->45, `table-across-page-break` 44->45, all
59_shape_anchor) were all MULTI-PAGE documents, so the predicate excludes them; the one single-page
document that gained 59_shape_anchor (600) still lost 23_line_pitch, net 0. Net: 0 clean, 0 checks.

**The sign of the drift is not separable by the one-sheet predicate either.** It removes the
negative-drift population (all multi-page) and with it every positive-drift gain that mattered. The
arm reduces displacement on 10 of 13 measured documents (purchase-order n_out 99 -> 75, gst-invoice
with-qr-code 84 -> 44) and still clears nothing: the residual is elsewhere (the 30 Dec census: 82 %
of out-runs are in table cells, 51 % Arial / 25 % Times New Roman).

**Reverted**: engine restored to `617f6a1e08ffe11c`, corpus reconverted 244/244, docx-moved 0/244,
both stores restored from git. Google clean 40 of 244, LibreOffice 76 of 244, refused 0/0.

## Also this run

`gverify.py --lo-stale`: the LibreOffice store carried 6 rows on an older engine (238 of 244 current);
re-measured 6 of 6, 0 verdict changes. The LO half is now 244 of 244 on the engine in the tree.

Recorded as attempt 82 in `ATTEMPTS.json` (`18_displacement`), `reverted`, `moved 0`, `google 0`.
