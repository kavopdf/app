# The cell-gap arm, landed: one Google refusal cleared and nothing worse

11 Dec 2026, fixer slot 14:02 IST. Author: this run. This is the fourth arm of the run; the three
refuted ones are in `11DEC-THE-TABLE-EXCESS-IS-NOT-COMPUTABLE-FROM-THE-DOCX-3-ARMS-fixer.md` and
`11DEC-CELL-GROWTH-IS-THE-RIGHT-CHARGE-AND-THE-AUTO-BOX-IS-THE-WRONG-LEVER-fixer.md`.

## The arm

A page whose **flow alone does not cross the budget** but whose **table's pinned growth** does pays
that growth out of **its own cell gaps**, proportionally, all or nothing, with **no line box moved**:

    !autoFlowLines() && !autoPage
    && cellGrowPinnedTw >= FOOTER_SHAVE_MIN_TW          (1500 tw, corpus-measured)
    && writtenTw + googleExtraTw      <= pageBudgetTw    (the flow alone does not cross)
    && writtenTw + googleExtraTw + cellGrowPinnedTw > pageBudgetTw

`cellGrowPinnedTw` is new and is **kept apart from `cellGrowTw` on purpose**: the footer arms that are
already landed read `cellGrowTw` and were measured against it (`07_stamp_over_table` gives back 1701
twips out of its foot row, `301_lab_report_panel` 2492), so this arm may not change what they see.
Both were re-measured after the change and still fire with exactly those numbers.

`cellGrowPinnedTw` is the part of the growth a row's own `hRule="atLeast"` height cannot absorb:

    max(trHeight, content + excess) - max(trHeight, content)

A row whose content is shorter than its `trHeight` grows by nothing when Google lays its line taller,
because the taller line still fits inside the row. Charging the excess without that pin invented
6191 twips - 310 pt - of growth on `324_loan_amortisation_schedule`, a document Google renders at its
source page count.

`shaveTableGaps()` does the paying: every `w:before` inside the page's table, cut proportionally, the
rounding residue to the last gap with room, **the cuts decided in full before one byte is written**,
and a plan that cannot pay the whole amount returns 0 with the page untouched. This is the lever the
13:30 run measured through Drive - 94 gaps halved on `80_gstin_pan_cin_ifsc_table`, 2 pages -> 1, last
ink 669.5 pt of 842 - with the cuts proportional and the amount the growth rather than a blind x0.5.

## The measurements

    .docx changed, by word/document.xml:  8 of 244, 236 byte-identical
    changed: 333, 360, 362, 406, 80, Prakashan, eq-matrix-05, payslip-label-left-amount-right

LibreOffice leg, 243 of 243 scored on the tree engine, then `rank.py` and `regress.py --check`:

    debt ratchet: 6 movement(s), every one justified in this commit - allowed
    PASS - nothing got worse in both formats, and the table matches this engine.

The six movements are all `page-count class: Google renders 2 pages for 1` - the class this arm
exists for - and **no document is unjustified**.

Google, measured through Drive on **every changed document** (`probe-docx.sh`, each uploaded,
converted and exported):

| document | before | after |
|---|---|---|
| `80_gstin_pan_cin_ifsc_table` | **refused** (2 pages) | **35/42 scored, page count 1 of 1** |
| `406_passport_mrz_page` | refused | 36/42, still 2 pages |
| `payslip-label-left-amount-right` | refused | 34/42, still 2 pages |
| `360_restaurant_menu` | refused | 35/42, still 2 pages |
| `eq-matrix-05` | refused | 29/42, still 2 pages |
| `Prakashan_Print_Fidelity_Handbook` | refused (10 -> 15) | 25/47, 15 pages |
| `333_datasheet_spec_tables` | 43/47 | 43/47, same four failures |
| `362_price_list_dense` | 40/42 | 40/42, same two failures |

**One refusal cleared; no document became refused that was not; no scored document lost a check.**
The verdict for `80_gstin_pan_cin_ifsc_table` is collected into `benchmarks/gverify/` by
`gverify.py --collect`, so it is the store's number and not this file's.

## What this does and does not prove

It proves the lever is real and that it can be scoped: the pin and the 1500-twip floor are what keep
it off the seven documents that Google already renders correctly, and every one of those was measured
afterwards rather than assumed.

It does **not** prove the model is right. The excess is still a model, and it is still wrong on
`360`, `eq-matrix-05` and `Prakashan` - the arm fires there and the page count does not move. The
measured per-document excess the third finding calls for is still the way to close those.

Google refusals on this engine: 24 of 244 by this run's own count (25 before, one cleared and
collected). The `:20 gverify` cron re-measures up to 60 documents a run and is the number the next
run should read.
