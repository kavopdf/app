# The table page's Google excess is not a number this engine can compute, and three arms say so

11 Dec 2026, fixer slot 14:02 IST, second half of the run. Author: this run.

The first arm of this run (the auto line box fired by `cellGrowTw`) is in
`11DEC-CELL-GROWTH-IS-THE-RIGHT-CHARGE-AND-THE-AUTO-BOX-IS-THE-WRONG-LEVER-fixer.md`. This file is
what came after it, and it is three more arms, every one of them measured on the full corpus.

## Arm B - the measured lever, in the engine: shave the page's own table gaps

The 13:30 run measured, through Drive, that halving every `w:before` inside the table of
`80_gstin_pan_cin_ifsc_table` (94 gaps, 753.9 pt) gives **2 pages -> 1**, last ink 669.5 pt of 842,
with every line construct untouched. So `shaveTableGaps()` was written: for a page whose flow alone
does not cross the budget but whose table growth does, pay that growth out of the page's own cell
gaps, proportionally, all or nothing, no rewrite.

Scoping, exactly as written:

    cellGrowTw > 0
    && writtenTw + googleExtraTw > budget            (the flow alone does NOT cross)
    && writtenTw + googleExtraTw + cellGrowTw > budget (the table's growth does)

Full corpus, engine `f05e0772a31cc16f`, LO leg 243 of 243 re-measured, then `rank.py`:

    .docx changed: 17 of 244 (the same 17 as arm A - the scope, not the lever, decides this)
    of the 17, Google refusals: 9
    regress.py --check: REFUSED, 3 documents NOT justified

    324_loan_amortisation_schedule   JOINED   0.00 -> 0.04
    325_demat_holdings_statement     DEEPENED 0.53 -> 1.82
    payslip-label-left-amount-right  DEEPENED 10.47 -> 13.93

All three are documents Google renders at their source page count today. The refusal-side damage is
much smaller than arm A's - `script-devanagari-heavy-08` 1.70 -> 3.26 where the auto box took it to
93.31 - so the lever is better than the construct. It is still not allowed: a page that Google
renders correctly may not be moved.

## Arm C - make the charge truthful, and it takes a landed fix away

Two errors in the charge were found and fixed:

1. **The cell's excess was measured against a hairline it does not have.** A flow line is written
   with `w:line = 1.38 * size` twips; a cell is written with the page's own leading. Charging
   `googleLineExcessTw(size)` to a cell over-predicts wherever the cell box already clears 1.18 em.
   `googleCellExcessTw(size, boxTw)` charges the difference against the box actually written.
2. **A row cannot grow past its own `w:trHeight` unless its content already does.** The row is
   `hRule="atLeast"`, so the growth is `max(trHeight, content+excess) - max(trHeight, content)`, not
   the excess on its own. On `324_loan_amortisation_schedule` (246 rows, `atLeast` 280-320 twips) the
   excess-only charge invented 6191 twips - 310 pt - of growth on a document Google renders at its
   source page count. With the pin it is zero and the arm no longer touches the document.

Measured per row on `80_gstin_pan_cin_ifsc_table`, `-Dp2w.debugRow`:

    ROWGROW r=0 h=320 content=320 excess=105 grow=105
    ROWGROW r=1 h=280 content=226 excess=200 grow=146
    ROWGROW r=2 h=280 content=280 excess=72  grow=72
    ROWGROW r=3 h=280 content=226 excess=200 grow=146

and the page total fell from 4000 twips to **2133**, which put it 71 twips UNDER the budget:

    CELLGAP arm=false grow=2133 paid=0 written=12726 extra=1906 budget=16836

Google answers that page with two sheets and 181 pt more ink than the model. So the truthful pin
does not make the model right either - it makes it conservative, and the document this whole class
was opened for drops out of the arm.

**And it costs a landed fix.** `07_stamp_over_table` is one page in Google today because the rewrite
gives back `cellGrowTw` (1701 twips) out of the foot row (`shaveFootRow`, commit `689aeca80`). With
the pin, `cellGrowTw` on that document is **258** - the shave cannot fire and the document goes back
to two pages. `301_lab_report_panel` reads 1260 where the foot-band nudge was built on 2492.

**Arm C was therefore not built into the tree.** It is the more truthful model and it would have
silently un-fixed two documents, which is exactly the class of change this pipeline must not land.

## What the three arms together prove

The Google excess on a table page is **not computable from the .docx**. The same construct - an
`hRule="atLeast"` row holding a cell whose `w:line` is shorter than 1.18 em - produces 181 pt of real
overflow on `80_gstin_pan_cin_ifsc_table` and none at all on `324_loan_amortisation_schedule`, and no
combination of trHeight, box, size and gap separates them. The un-pinned charge is right for the
first and 310 pt wrong for the second; the pinned charge is 71 twips short for the first and right
for the second.

Every arm that acts on this charge therefore moves documents that Google renders correctly, and the
gate refuses each one - correctly, because the gate is measuring the only thing it can measure, and
the thing that decides this class is a Google render nobody in the slot can afford per document.

**The route this leaves open, and it is the honest one:** the excess is a per-document fact, so it
must be *measured* rather than modelled - one Drive round trip per refused document, storing the
measured excess (Google's laid pitch minus the model's, per document) in a store the engine reads at
build time. That is a measurement pipeline, not an engine rule, and it is what the `:20 gverify` cron
already does for the verdict. Until that exists, the 25 Google page-count refusals stay refused and
this run says so instead of landing a trade.

Refusals stand: **25 Google, 3 LibreOffice.** Stage A is not closed. Tree at
`e513d5ae864272c7`; corpus reconverted for it; nothing of arms B or C is in the tree.
