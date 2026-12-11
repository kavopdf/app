# The table gaps pay the page, and the engine charges Google zero on this class

11 Dec 2026, fixer slot 12:57 IST. Author: this run.

## What was measured first

Every verdict in `benchmarks/gverify` was stamped `a0c4ca550` (`1ddd512a`) at 04:01-04:19 UTC.
The tree is `b54be9e01` (`e513d5ae`), one engine commit later. Nothing but `301_lab_report_panel` had
been re-measured on it, so the first job was to find out whether the 27 refusals were still refusals.

They are. All 27 were uploaded, converted to a Google Doc, exported and scored by `gvbatch.py`:

    27 of 27 re-measured | 27 still page_count_refused | 0 cleared

and the whole corpus was shown to be described by the old verdicts: a `git worktree` at `a0c4ca550`,
`build-engine.sh`, `ConvertAll` over all 244 PDFs, `corpus-convert`'s own `_merge_carriers` plus the
eight OCR sidecars, then a byte comparison against the tree engine's output gives

    243 of 244 .docx byte-identical; the one that differs is 301_lab_report_panel

so the store's 216 `ok` rows still describe the bytes the tree produces. Full-corpus Google state on
the engine in the tree: **217 ok, 27 refused, 244 documents**.

## The measurement that matters: 80_gstin_pan_cin_ifsc_table

`gverify` says `page_count_refused`, source 1 page, Google 2. The engine's own model says the page
fits with room to spare:

    FLOW page=1 flowTw=12733 budgetTw=16836 overTw=-4103 writtenTw=12726

4103 twips = 205 pt of slack. No `AUTOPAGE` line is printed at all, because
`ctx.googleExtraTw` is **0** for this document - the model charges Google no excess on this class.

What the two renderers actually lay, same `.docx`:

| | first record starts | record pitch | last ink on page 1 | pages |
|---|---:|---:|---:|---:|
| LibreOffice | 134.5 pt | 13.9 pt | 637.8 pt | 1 |
| Google Docs | 183.1 pt | 21.1 pt | 817.8 pt | 2 |

Google lays every line of this table 1.5x taller than LibreOffice and the document runs 180 pt longer
than the model's 636.7 pt. That is the whole defect: not a block that does not fit, a model that
under-counts.

## The lever, measured through Drive

The `.docx` was edited by hand - every `w:before` in `word/document.xml` multiplied by 0.5 (94 gaps,
753.9 pt of space-before in total), nothing else touched - uploaded, converted, exported:

    80_gstin_pan_cin_ifsc_table   2 pages -> 1 page, last ink on page 1 at 669.5 pt of 842

The table's own space-before is the page's height, and it is payable. That is a lead, not a fix: a
hand-edited `.docx` is not a change in the tree, so nothing was committed as a landed attempt.

## What the next attempt should do

1. **Find why `googleExtraTw` is 0 here.** `googleLineExcessTw(size)` is charged at the band-row
   writer (`DocxWriter.java:4946`) and the body-paragraph writer (`:5877`). This document's records
   are table cells with `w:line="107" w:lineRule="exact"` and `w:sz=18`, and neither call site is
   reached, so the rewrite test at `:1807` (`writtenTw + googleExtraTwSeen > pageBudgetTw`) never
   fires. A page whose excess is charged zero can never be rewritten.
2. **Do not use `GOOGLE_LINE_EM * size` as the excess.** On this document the sum over its 73 sized
   paragraphs is 406 pt where the renderer is over by about 150-205 pt: the term over-predicts by
   roughly 2.7x, and an over-predicting charge rewrites pages that fit - the failure mode the 08 Dec
   and 10 Dec arms already paid for (`76_devanagari_table` 12.47 -> 58.83, `script-devanagari-heavy-08`
   1.69 -> 93.31).
3. **Pay it out of the page's own `w:before` gaps, not out of a budget.** The half-gap arm proves the
   gaps are the page's height. The existing `shaveGapThatCanPay()` already walks back for a
   footer-scale gap; what is missing is the amount, and the amount is a *fraction of the page's
   table gaps*, not a footer-scale pin.
4. **The LO leg is allowed to move here.** Every document this can fire on is `page_count_refused`
   and therefore scores nothing; `DEBT-JUSTIFIED.json` already carries the page-count class. What is
   not allowed is firing on a page that fits today - the test must stay `writtenTw + excess > budget`.

## The numbers a reader should carry away

    Google refuses 27 of 244 on the engine in the tree (measured, not stamped)
    LibreOffice refuses 8 of 244 (measured this run, 244 of 244)
    24 of the 27 are one source page laid as two; 59_landscape is 2 -> 3; the two
    Account_Opening_Form documents are 9 -> 13 and Prakashan 10 -> 15
