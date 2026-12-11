# Cell growth is the right charge; the auto line box is the wrong lever for it

11 Dec 2026, fixer slot 14:02 IST. Author: this run.

## The question this arm answered

The 12:57 finding (`11DEC-THE-TABLE-GAPS-PAY-A-PAGE-AND-THE-MODEL-CHARGES-ZERO-fixer.md`) left four
instructions, and the first was: find out why `googleExtraTw` is 0 on `80_gstin_pan_cin_ifsc_table`
so that the rewrite at `DocxWriter.java:1807` can never fire on a page whose content is a table.

It is not 0. Measured, `-Dp2w.debugFlow`, engine at HEAD `e513d5ae864272c7`:

    FLOW page=1 flowTw=12733 budgetTw=16836 overTw=-4103 writtenTw=12726
         cellGrowTw=4000 googleExtraTw=1906

The trigger read `googleExtraTw` only (1906), and 12726 + 1906 = 14632 < 16836, so the page was left
exact and refused. The charge that belongs to a table page is `cellGrowTw`, which `table()` adds at
`DocxWriter.java:8911` and never feeds to the trigger. 4000 twips = 200 pt, against a measured
overrun of 181 pt (Google's last ink 817.8 pt of 842, the model's 636.7) - the right number, to
within 20 pt, where the flow term alone never crosses the budget.

## The arm

Trigger becomes:

    if (!autoFlowLines() && !ctx.autoPage && googleExtraTwSeen + cellGrowSeen > 0
            && writtenTw + googleExtraTwSeen + cellGrowSeen > pageBudgetTw)

Nothing else changed. On `80_gstin` the rewrite then fires and the scoped auto line box is applied:

    FOOTERGAP grow=4000 gave=0 auto=13159 budget=16836
    AUTOPAGE exact=12726 google=18632 extra=1906 budget=16836 auto=13159

## What it measured

Whole corpus converted on `afe8457f078769f8`, 244 of 244, then the LibreOffice leg scored 243 of 243
(`benchmarks/p2w.py --budget`, two passes, 6.5 min), then published with `rank.py`.

    .docx changed, by word/document.xml:   17 of 244, 227 byte-identical
    of the 17, Google refusals:            9  (344, 360, 370, 406, 52, 80, Prakashan,
                                               eq-matrix-05, script-devanagari-heavy-08)

`regress.py --check` REFUSED, on four documents the change had no business touching - all of them
pages Google already renders at the source page count:

    324_loan_amortisation_schedule    0.00 -> 5.53   JOINED the debt
    325_demat_holdings_statement      0.53 -> 0.55
    362_price_list_dense              0.82 -> 0.97
    76_devanagari_table              12.47 -> 58.83

and on the refusal side it took `script-devanagari-heavy-08` 1.70 -> 93.31 and `360_restaurant_menu`
43.78 -> 52.24 - both justified page-count debt, both still a wrecking of a document's LibreOffice
match for a page that scores nothing in Google.

**The auto line box rewrites every line box on the page.** A page that already fits pays for a defect
it does not have. That is the failure mode the 08 Dec and 10 Dec arms paid for, and this arm paid for
it again. Reverted; the tree is back at HEAD and the corpus reconverted for it.

## What is left, and it is the arm the 13:30 run already measured

The charge is settled: on a table page the Google excess is `cellGrowTw`. The lever is not the auto
construct. The lever measured through Drive at 13:30 - a hand-edited `.docx` with every `w:before`
in `word/document.xml` multiplied by 0.5, 94 gaps, 753.9 pt of space-before, nothing else touched -
gives:

    80_gstin_pan_cin_ifsc_table   2 pages -> 1 page, last ink 669.5 pt of 842

Every line construct untouched, so the LibreOffice pitch cannot move; only the gaps shrink, and the
gaps inside a table are exactly where the page's height accumulates.

`shaveGapThatCanPay()` cannot reach those gaps today: it skips any gap with `tableDepthAt() > 0`
(`DocxWriter.java:1029`), on the 11 Dec measurement that a mid-page move costs the LibreOffice match
without changing a page count. That measurement was taken on pages whose overrun was **not** the
table's own growth. The next arm is the narrow version: a page whose overrun is `cellGrowTw` and
whose flow alone does not cross the budget pays that growth out of its own table gaps,
proportionally and in full or not at all - no rewrite, no line construct, no change to any page that
fits today.

Refusals stand at 25 Google / 3 LibreOffice. Stage A is not closed.
