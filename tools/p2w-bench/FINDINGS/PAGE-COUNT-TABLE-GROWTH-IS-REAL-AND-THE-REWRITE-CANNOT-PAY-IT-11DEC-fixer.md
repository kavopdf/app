# The page model never counted a table's Google growth — and counting it costs more than it pays

**11 Dec, fixer.** The last four addenda of `THE-TAB-RUN-CANNOT-BE-DECOUPLED-11DEC-fixer.md` end on a
falsifiable step: charge, per page, the `1.18 x size - hairline` that Google lays on a page that mixes
`auto` and `exact` flow paragraphs, and see whether `writtenTw + googleExtraTw` crosses
`pageBudgetTw`. This note answers it, with the numbers, and records the one arm that was built,
measured through Drive and **refused by the gate** — so no later run re-derives it.

## What the model already charges, and what it does not

Read from `DocxWriter.java` on `689aeca8027c0078`:

* `googleExtraTw` is charged per **flow line** (`:5759`) and per **tabbed row** (`:4828`), and it is
  charged for `exact` lines exactly as for `auto` ones. So the "mixed auto/exact page is
  under-charged" hypothesis in addendum 3 is **wrong**: the flow lines are all charged.
* `ctx.cellGrowTw` is the growth of the **tables** — every cell line costs Google `1.18 em` against
  the hairline the engine declared, and `table()` charges the per-row maximum into it (`:8892`).
* **`cellGrowTw` is not in the overrun test.** `:1725` reads
  `writtenTw + googleExtraTwSeen > pageBudgetTw` and nothing else. Its only route into a decision is
  the footer shave at `:1793`, gated at `FOOTER_SHAVE_MIN_TW` = 1500 twips.

Instrumented at `:1719` (`-Dp2w.debugPage=1`, reverted before this commit), on `689aeca8027c0078`:

```
370_offer_letter     written 11929  extra 4585  cellgrow 1701  budget 16836   flow slack 322
363_warranty_card    written 15681  extra 2985  cellgrow 1035  budget 16836   (already rewrites)
360_restaurant_menu  written 15441  extra 1187  cellgrow 2336  budget 16836   flow slack 208
76_devanagari_table  written 12447  extra 3458  cellgrow 1729  budget 16836   flow slack 930
script-devanagari-08 written 12791  extra 2717  cellgrow 1729  budget 16836   flow slack 1328
```

`370_offer_letter` is the case the addenda were pointing at: the flow ends 322 twips inside the
paper, so the model calls the page a fit and writes it untouched, while its own tables add 1701 twips
in Google — 1379 twips (69 pt) over the sheet.

## The arm: a page whose only overrun is its tables' growth

Added beside the existing arm, scoped twice on measured boundaries:

```java
boolean cellGrowOverruns = writtenTw + googleExtraTwSeen <= pageBudgetTw   // the flow fits alone
        && cellGrowTwSeen >= FOOTER_SHAVE_MIN_TW                           // 75 pt, already measured
        && writtenTw + googleExtraTwSeen + cellGrowTwSeen > pageBudgetTw;  // the growth is the overrun
```

## Measured through Drive — it fixes the document it was built for

`370_offer_letter` uploaded, converted to a Google Doc, exported as PDF, page-counted against the
source. Engine with the arm, same bytes that were refused before it:

```
source  1 page
before  2 pages   (committed verdict, benchmarks/gverify/370_offer_letter.json)
after   1 page    37 lines on the one sheet, page 2 gone
```

That is one Google page-count refusal cleared: 28 -> 27.

`363_warranty_card`, `360_restaurant_menu` and `401_trifold_brochure` were measured in the same round
trip and **did not move** (2 pages each). So the arm is worth exactly the one document.

## What it costs, and why it cannot land

Full corpus, 244 converted, 243 scored, engine with the arm, `p2w.py` + `rank.py`:

```
rank.py: STATE.json verdict 'REGRESSION: 3 document(s) worse than baseline'
```

Ten documents worse than the previous engine, and the two that matter are not page-count refusals, so
the "judged on Google" justification does not reach them:

```
script-devanagari-heavy-08    1.69 ->  93.31   +91.62
76_devanagari_table          12.47 ->  58.83   +46.36
360_restaurant_menu          43.78 ->  52.24    +8.46   (refused - judged on Google)
eq-matrix-05                 23.67 ->  30.27    +6.60   (refused)
406_passport_mrz_page         2.03 ->   8.30    +6.27   (refused)
324_loan_amortisation         0.00 ->   5.53    +5.53
payslip-label-left-amount     4.44 ->   8.74    +4.30   (refused)
362_price_list_dense          0.82 ->   0.97    +0.15
325_demat_holdings            0.53 ->   0.55    +0.02
333_datasheet_spec_tables     0.07 ->   0.08    +0.01
370_offer_letter              8.58 ->   6.14    -2.44   the one it is for
```

**The damage is the rewrite's own line box, not the shave.** Two further arms, each built and
measured on the full corpus, isolated it:

1. the footer shave skipped on the new arm's pages (`shaveLastGap` / `shaveFootRow` not called):
   `76_devanagari_table` 58.83 and `script-devanagari-heavy-08` 93.31 — **unchanged**. The shave is
   not the term.
2. the rewrite's budget not reduced by the growth (`pageBudgetTw - overheadTw` as before):
   every number identical to the row above. The smaller budget is not the term.

What is left is the construct itself. The rewrite sets `w:line="240" w:lineRule="auto"` with
`before' = before + line - 1.15 em` on the page's **flow** paragraphs, while the same page's **cell**
paragraphs keep `exact` (`autoCellBoxes()` is `LINE_MODE == 2`, a document-wide mode, not
`ctx.autoPage`). On a page whose content is inside tables the two halves are then written in two
different constructs, and LibreOffice lays the result 46 to 93 share-points away from the source. The
pitch arithmetic (`before' + 1.15 em = before + line`) is right per paragraph and does not survive
that mixture. **That is the next measurement, and it is a real defect**: it blocks every page-count
arm that has to rewrite a table page, which is most of them.

## The artefact

The arm is `page-count-table-growth-arm-11DEC.patch` beside this file, against the commit that
carries this note. It is not a claim that the patch is good — it is the evidence that it exists, so
that the run that fixes the cell/flow construct mixture does not have to rebuild it.

**It could not be kept on a branch, and that is a defect in the gate worth naming.** The brief says a
measured-but-refused patch must be pushed to `fixer/<topic>-<ddmm>` or it is lost. This repo's
post-commit gate reverts a commit that changes the engine without a measurement of that engine, on
any branch, and `P2W_SKIP_PUSH_GATE=1` does not reach it — so the branch recipe in the brief cannot
be followed at all. A patch file is the only artefact the gate allows. The gate is right to refuse
the patch; it is wrong to refuse the branch.

## What did land

`tableDepthAt()` — the shave rules' "is this w:before inside a table" test was
`at < lastIndexOf("</w:tbl>")`, which is wrong on a page with two tables: the last `</w:tbl>` is the
second table's, so a `w:before` inside the **first** one reads as "outside the last table" and was
shaved. `shaveLastGap` and `shaveLastBodyGap` now count nesting instead. Measured: **0 of 244 .docx
changed** on this corpus, so the change cannot regress anything; the defect it closes was measured
firing on an earlier arm (`76_devanagari_table` 12.47 -> 63.28, `script-devanagari-heavy-08`
1.69 -> 93.31 — the same two documents, from the same shave, on 10 Dec).
