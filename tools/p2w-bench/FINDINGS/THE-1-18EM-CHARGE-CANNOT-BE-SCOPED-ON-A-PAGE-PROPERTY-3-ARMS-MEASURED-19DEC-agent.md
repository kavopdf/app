# THE 1.18 em CHARGE CANNOT BE SCOPED ON A PAGE PROPERTY: THREE ARMS MEASURED, ALL TRADES

**19 Dec 2026, fixer slot, engine `76ea28c21e01ef34` (HEAD, unchanged - nothing landed). Row
`regression:eq-fraction-03`, pending.py row 1, 3 of its 5 attempts spent. Every arm below was built
with `tools/p2w-bench/build-engine.sh`, converted over the whole corpus with
`corpus-convert.py --force -j 1` (1.5 min), rendered with `soffice` and scored with
`benchmarks/p2w.py::measure_doc` against a byte copy of the HEAD `.docx` set. Nothing was committed
to the engine; the tree is HEAD and `0 of 244` `.docx` differ from it.**

---

## 0. The row, and why it is worth three attempts

`pending.py` row 1 says `share5 31.73 -> 57.10 (+25.37)`. The 15 Nov baseline understates it: the
document was **improved to 2.75** on 08 Dec (`9f1027b9c`) and lost **54.35** points in one commit,
`e3d0ac784` ("re-land the auto line box, scoped to the page"). The regression is one commit wide and
it is named:

    parent fe6d8f0bc   share5 2.75
    e3d0ac784          share5 57.10
    HEAD               share5 57.10   (reproduces benchmarks/RANKING.csv to the digit)

The commit charges `googleLineExcessTw(size) = (1.18*size - hairlinePt(size)) * 20` twips on every
flow line. On this page that is **13,277 twips of charge against 12,551 twips of written content** -
the model says Google lays more than twice the page's height. The page's own render disagrees: the
same build with the charge removed returns 2.75 and the sheet is one page in Google today (it is not
a refused document). So on this page the charge is a modelling error, and the rewrite it triggers
re-lays every line box of a page that already fits.

## 1. Attempt 1 - ask the FLOOR in the rewrite trigger, keep the face charge for the table shave

`googleExtraTw` stays as it is for every arm that buys a gap shave; a second accumulator
`googleFloorTw` (`0.069*size - hairline`, Google's documented floor) decides only the flow rewrite,
on the argument of `THE-1-18EM-LINE-CHARGE-IS-NOT-ONE-NUMBER-37-BETTER-8-WORSE-13DEC-agent.md` §4 -
the 8 documents that lose ink when the charge goes are the ones the charge is *for*.

    132 of 244 .docx changed. 30 of them scored on both legs before spending more:

    BETTER 12_stamp_across_page_break            62.76 ->  0.06   (-62.70)
    BETTER 312_affidavit_stamp_paper             64.13 ->  3.75   (-60.38)
    BETTER 28_value_overflows_cell_txtpos        37.57 ->  1.00   (-36.57)
    BETTER 27_two_column_left_short_txtpos       12.55 ->  1.62   (-10.93)
    BETTER 30_mixed_font_sizes_one_baseline      7.13  ->  0.00   (-7.13)
    BETTER 23_timetable_grid_txtpos              10.51 ->  5.58   (-4.93)
    WORSE  305_vaccination_certificate            0.75 -> 21.42   (+20.67)
    WORSE  303_discharge_summary                  0.00 -> 16.99   (+16.99)
    WORSE  325_demat_holdings_statement           0.55 ->  9.20   (+8.65)
    WORSE  302_radiology_report                   0.00 ->  2.89   (+2.89)
    WORSE  21_form_labels_x60_values_x300_txtpos   1.49 ->  3.86   (+2.37)
    WORSE  05_round_company_seal_curved_text      0.78 ->  1.69   (+0.91)

    13 better, 6 worse, 11 unchanged. §4d: six regressions, so it does not land.

**Why it failed, in one line:** the pages that need the rewrite are not table pages. Probed with
`-Dp2w.debugBudget=1`, the six that got worse carry pinned cell growth of **690, 540, 320, 888, 0,
0** twips - all below `FOOTER_SHAVE_MIN_TW` (1500) - so the shave-based scope the 13 Dec finding
proposed cannot separate them from `eq-fraction-03` (732). The discriminator is not table growth.

## 2. Attempt 2 - the charge may not exceed the page's own written height

A general invariant instead of a class: a line-box estimate larger than the whole page it is
estimating has stopped being an estimate. Probed over all 244 documents (606 pages, `ConvertAll
-Dp2w.debugBudget=1`): **exactly four pages charge more than they write**

    eq-fraction-03                            written 12551  extra 13277
    eq-mixed-06                               written 10433  extra 14717
    newsletter-3col-header-footer             written 16847  extra 19944
    product-catalogue-code-left-price-right   written 16046  extra 19957

Gate applied to the rewrite trigger only. 3 of 244 `.docx` changed.

    product-catalogue-code-left-price-right   70.44 -> 0.47    median 6.72 -> 0.96
    eq-fraction-03                            57.10 -> 49.42   median 13.44 -> 15.84   max 64.8 -> 87.8
    eq-mixed-06                               70.67 -> 66.01   median  7.20 -> 11.04   max 47.0 -> 62.4

**Why it failed:** `eq-fraction-03` and `eq-mixed-06` get worse on two checks each (median and max)
while share@5 falls - worse is worse. And `eq-fraction-03` does not reach 2.75, because the other
page-end arms (autoSlack, the RTL arm, the residue) still read the full charge.

## 3. Attempt 3 - the same gate, reaching every page-end arm

`googleExtraTwSeen` is replaced by the floor value on those pages, so every arm reads one number.
4 of 244 `.docx` changed.

    product-catalogue-code-left-price-right   70.44 ->  0.47
    eq-fraction-03                            57.10 -> 49.42   median 13.44 -> 15.84   max 64.8 -> 87.8
    eq-mixed-06                               70.67 -> 66.01   median  7.20 -> 11.04
    newsletter-3col-header-footer              6.31 -> 90.37   median  2.88 -> 33.60   max 75.4 -> 160.3

**Why it failed, and what it refutes:** `newsletter-3col-header-footer` loses 84 points. Its charge
is **correct** - the rewrite it triggers is what keeps a three-column page with a header and a footer
on one sheet - so the invariant "charge > written means the charge is wrong" is false, and the four
pages are not one population. `eq-fraction-03` still does not reach 2.75, which says part of the
charge is read **mid-page** (`ctx.googleExtraTw` directly, not through `googleExtraTwSeen`), so no
page-end gate can reproduce the gxfloor result on it.

## 4. What this leaves

* **The 13 Dec conclusion stands and is now stronger:** the 1.18 em charge is right on some documents
  and wrong on others and **no property of the page alone separates them** - not table growth
  (attempt 1: the six losses have pinned 0-888), not the charge/written ratio (attempt 3:
  `newsletter-3col-header-footer` is 1.18 and needs it, `eq-fraction-03` is 1.06 and does not).
* **The one discriminator that is measured and does separate them is Google's own vertical growth on
  the page** - `benchmarks/gverify/*.json` `displacement.med_dy` / `worst_dy`, present for all 244.
  That is a measurement, not a page property, so the engine cannot read it: the next attempt has to
  either (a) carry it in as a per-document input at conversion time, or (b) find an engine-computable
  quantity that correlates with it. (b) is untested; (a) breaks the rule that a fix must be general.
* **`product-catalogue-code-left-price-right` 70.44 -> 0.47 is a clean 70-point win** produced by all
  three arms, and it is not blocked by any other document. A future attempt may scope to a page whose
  charge exceeds written **and** whose content is a price/quantity table - but that is a class rule
  with one witness, so it is not landable until a second document confirms it.
* **The row stays open with 3 of 5 attempts spent.** It is not closed: 2.75 is reachable (attempt 1
  and the 13 Dec table both show it) and nothing measured here reaches it without a regression.

## 5. The tree

Engine reverted to HEAD, corpus reconverted on `76ea28c21e01ef34`, **0 of 244 `.docx` differ** from
the committed set, `regress.py --check` **PASS**, `regress-txt-gate.sh` **GATE PASSED**. Nothing was
landed, because nothing measured here could be landed under §4d.
