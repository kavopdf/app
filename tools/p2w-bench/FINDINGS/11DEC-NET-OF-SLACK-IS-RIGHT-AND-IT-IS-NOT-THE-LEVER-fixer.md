# The row's own slack does not separate a page Google breaks from one it does not — measured on both legs

**11 Dec 2026 · fixer slot (10:52 IST) · STAGE A · attempt on `page-count:360_restaurant_menu`**

Stage A, read live this run: **Google refuses 28 of 244, LibreOffice refuses 8.** Nothing else may run.
Engine in the tree `1ddd512a220023de`, corpus warm and content-verified against it (re-converted
`370_offer_letter` and compared every zip part — identical).

## Why this arm

`FINDINGS/PAGE-COUNT-TABLE-GROWTH-IS-REAL-AND-THE-REWRITE-CANNOT-PAY-IT-11DEC-fixer.md` left one
named blocker: the page-count rewrite is right for `370_offer_letter` (2 Google pages → 1, measured
through Drive) but it fires on documents Google does not refuse, and it cost
`76_devanagari_table` 12.47 → 58.83 and `script-devanagari-heavy-08` 1.69 → 93.31 on the LibreOffice
leg. That arm charged `ctx.cellGrowTw` as the **raw** cell excess — every cell line's 1.18 em minus
the hairline — to the page.

The arm in this run charged the excess **net of the row's own slack**, which is the correct
statement of the same fact: `w:trHeight` is `atLeast`, so a row taller than its content keeps its
declared height and the growth never reaches the page. Per row,

    growth = max(0, cellExcess − max(0, trHeight − cellContent))

Computed from the .docx the engine writes today, over the fourteen documents the raw arm touched:

| document | raw charge (tw) | net of slack (tw) | LO share5 at HEAD |
|:--|--:|--:|--:|
| `script-devanagari-heavy-08` | 1729 | **0** | 1.69 |
| `324_loan_amortisation_schedule` | 35424 | 15744 | 0.00 |
| `325_demat_holdings_statement` | 1872 | 840 | 0.53 |
| `333_datasheet_spec_tables` | 4792 | 2987 | 0.07 |
| `370_offer_letter` | 1701 | 757 | 8.58 |
| `76_devanagari_table` | 1729 | 1337 | 12.47 |
| `360_restaurant_menu` | 2336 | 1960 | 43.78 |
| `320_balance_sheet_statutory` | 4179 | 2486 | — |
| `300_prescription_rx` | 1681 | 1073 | 4.76 |
| `itr-computation-with-slab-table` | 7901 | 2966 | 80.81 |
| `eq-matrix-05` | 3760 | 3760 | 23.67 |
| `406_passport_mrz_page` | 1743 | 1503 | 2.03 |
| `payslip-label-left-amount-right` | 3718 | 3165 | 4.44 |
| `362_price_list_dense` | 3639 | 3639 | 0.82 |

The correction does what it was written to do on the two documents that are **not** refusals:
`script-devanagari-heavy-08` is charged **0** and `324_loan_amortisation_schedule` does not fire.
Both keep their LibreOffice number exactly (1.69 → 1.69, 0.00 → 0.00).

## Arm A — net charge + the page-count trigger

The trigger added to the overrun test, using the net charge:

    cellGrowOverruns = extra > 0 && written + extra <= budget
                       && cellGrow > 0 && written + extra + cellGrow > budget

Built, full corpus converted, and measured on the LibreOffice leg with `probe-lo.py` (new this run,
see below) against a HEAD baseline captured from the same instrument:

| document | HEAD | arm A | Δ | Google refuses it? |
|:--|--:|--:|--:|:--|
| `370_offer_letter` | 8.58 | **6.14** | **−2.44** | yes |
| `script-devanagari-heavy-08` | 1.69 | 1.69 | 0.00 | yes |
| `324_loan_amortisation_schedule` | 0.00 | 0.00 | 0.00 | no |
| `333_datasheet_spec_tables` | 0.07 | 0.08 | +0.01 | no |
| `325_demat_holdings_statement` | 0.53 | 0.55 | +0.02 | no |
| `362_price_list_dense` | 0.82 | 0.97 | +0.15 | no |
| `360_restaurant_menu` | 43.78 | **52.24** | **+8.46** | yes |
| `76_devanagari_table` | 12.47 | **58.83** | **+46.36** | **no** |

`76_devanagari_table` is the refusal of the arm and it is the same +46.36 the raw arm produced:
the net charge leaves it 1337 tw, the trigger fires, and the rewrite costs it the document. The
number it is judged on:

    written=12447  extra=3458  cellGrow=1337  budget=16836   -> 17242, over by 406 tw

against `370_offer_letter`, which Google **does** break:

    written=11929  extra=4585  cellGrow=756   budget=16836   -> 17270, over by 434 tw

Two documents, the same model overrun to within 28 twips, opposite truths in Google. **The model
cannot separate them at this threshold, and no threshold can: the separating fact is not in the
model.** Arm A is refuted by `76_devanagari_table` +46.36 and `360_restaurant_menu` +8.46.

## Arm B — the net charge alone, no new trigger

The correction is right in principle, so it was measured on its own, with the trigger switched off.
It still changes the bytes of **37 of 244** documents, because `ctx.cellGrowTw` also feeds
`autoScopeTw` — the reserve that keeps a page the writer already rewrites from overrunning again.
Measured on the LibreOffice leg for all 37 (the full scope of the change — a document whose bytes
did not move cannot move):

    worse by more than the 6.8 noise floor: 10 documents
      purchase-order                        18.44 -> 51.42   +32.98
      boq-tender-bill-of-quantities          2.01 -> 31.51   +29.50
      form16-part-b                          3.74 -> 29.32   +25.58
      balance-sheet-and-profit-loss          2.79 -> 22.60   +19.81
      gst-invoice-3line-items               13.19 -> 26.74   +13.55
      invoice-line-items-qty-rate-amount    11.52 -> 24.33   +12.81
      salary-slip-factory-wages             34.21 -> 43.46    +9.25
      insurance-policy-schedule              3.65 ->  9.71    +6.06
      electricity-bill                      28.83 -> 34.63    +5.80
      mutual-fund-statement                 19.50 -> 24.23    +4.73
    better: 4 documents
      gst-invoice-multipage-item-table      28.55 ->  7.34   -21.21
      two-tables-stacked-with-no-gap         2.80 ->  0.77    -2.03
      351_omr_answer_sheet                   0.98 ->  0.00    -0.98
      326_itr_computation                    4.61 ->  4.03    -0.58

Arm B is refuted too, and the reason is worth more than the arm: **`cellGrowTw` is load-bearing as a
reserve, not only as a height.** Reducing it where the row has slack removes reserve from pages the
writer is already rewriting, and ten documents overflow that did not.

## What is proven

* The net-of-slack correction is **arithmetically right and it is not the lever**. It spares exactly
  the two documents it was written to spare (`script-devanagari-heavy-08` → 0, `324` → no fire) and
  it cannot be landed, because the same number is a reserve elsewhere.
* The class does not split on the writer's model overrun. `76_devanagari_table` (Google: one page)
  and `370_offer_letter` (Google: two pages) read 406 and 434 twips over the same budget. Any
  threshold that catches 370 catches 76. **The next arm must find a term that is present in one and
  absent in the other — not a different constant on the same sum.**
* `370_offer_letter` reads **6.14** on the LibreOffice leg under arm A against 8.58 at HEAD. It is
  the first arm in the record that improves a page-count refusal on *both* legs, and it is the
  direction the next attempt should keep.

## What is left, and the one candidate

The discriminating fact has to come from the page, not the model. The two documents differ in
**where their content ends**: `76_devanagari_table`'s body ends at 830 of 842 pt with only its
running footer on the surplus sheet (`PAGE-COUNT-THE-SURPLUS-SHEET-IS-NOT-THE-FOOTER-GAP-10DEC-relay.md`),
while `370_offer_letter` carries real body text across. A rewrite that is scoped to **the page whose
surplus sheet carries no body text** would reach 76 and not 370 — the wrong way round. The scoping
that matches the measurement is the opposite: rewrite only where the surplus sheet carries body
text, and treat the footer-only surplus as the separate, inert class that finding already proved it
is.

That is not measured, and it is not this run's claim.

## The tool this run landed

`tools/p2w-bench/probe-lo.py` — score a **named set** of documents on the LibreOffice leg with
`p2w.py`'s own `measure_doc()`, without the full corpus. A full score is ~43 minutes of 290-second
calls; this answers a ten-document question in about two minutes and uses the identical instrument,
so a probe number and a `RANKING.csv` number cannot disagree. Validated on the spot: it reproduces
`370_offer_letter` 8.58, `76_devanagari_table` 12.47, `script-devanagari-heavy-08` 1.69 and
`360_restaurant_menu` 43.78 exactly — the four numbers the previous run recorded.

    python3 tools/p2w-bench/probe-lo.py --all-refused
    python3 tools/p2w-bench/probe-lo.py --out /tmp/probe --refused-delta before.json A B C

This is what made both arms measurable inside one run. Without it, each arm costs the full 43-minute
score and the answer arrives after the run has ended — which is why the last three arms were measured
on two documents and refuted on the corpus by someone else's run.

## State at the end of this run

* Engine **reverted to HEAD `1ddd512a220023de`**. Corpus re-converted on HEAD and verified:
  **0 of 244** differ from the snapshot taken before the first build.
* Google 28 refused, LibreOffice 8 refused — **neither count moved**. No document became clean.
* Both arms recorded here with their numbers; neither is committed as an engine change.
* `regress.py --check` on the reverted tree is the state that was already on main.
