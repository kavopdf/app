# The rewrite is judged over by a term it is never asked to pay - and paying it costs 23 documents

**13 Dec 2026 · fixer run 03:51 IST · STAGE A · engine in the tree `30b5fab92ee3657c`**

`gverify.py --report` on the tree: **244 verified | 13 pass every check offered | 211 fail at
least one | 20 refused (page count)**. `pagecount.py`: **Google refused 20, LibreOffice refused 7,
refused by both 4, Google-only 16.** Both counts are above zero, so STAGE A is the only work.

This run took one [page-count] arm, measured it on both legs and the full corpus, and it is
**refuted**. The patch is kept at `PATCHES/13DEC-CELLBUDGET-CHARGE-REFUTED-ON-THE-LO-LEG.patch`.

## The inconsistency in the engine, read off the code

`DocxWriter.fitPage` decides a page is over the sheet **by the unpaid cell growth**:

    writtenTw + googleExtraTwSeen + cellUnpaidTw > pageBudgetTw      ->  rewrite the page

and then hands the rewrite a target that does not contain that term:

    ctx.budgetTw = Math.max(1, pageBudgetTw - overheadTw);           (was)

So the page is judged over by a number the rewrite is never asked to pay. Measured on the tree
with `-Dp2w.debugBudget=1` on all 23 refused documents; the clearest arithmetic is

    320_balance_sheet_statutory  written=15640 extra=1271 pinned=1814 cellGrow=3507 budget=16836
    AUTOPAGE exact=15640 google=16911 budget=16836 auto=15809
    15809 + 1814 = 17623  ->  787 twips (39 pt) over an 842 pt sheet, and Google answers 2 pages
    for a 1-page source.

Nine of the twenty carry `pinned` >= 900 twips (`bus-timetable` 4224, `price-list-2col-dense`
5561, `itr-computation` 1657, `390` 1311, `363` 927, `341`, `320` 1814, `330` 654, `041122`).

## The arm, and what it measured

`rewriteChargeTw = cellUnpaidTw` charged to the rewrite's target at both write sites
(`ctx.budgetTw` for the measuring pass and for every ladder candidate) and to the ladder's break
test. Full corpus converted three times on this engine (1.4 min each, 244/244):

| scope of the charge | documents whose `word/document.xml` moved | of those, NOT Google-refused |
|:--|--:|--:|
| every rewritten page | 38 | 25 |
| ... and only where the flow itself overflows | 36 | 23 |

LibreOffice page counts, all 23 refused documents, before -> after:

    newsletter-3col-header-footer     2 -> 1    FIXED (LO refusals 7 -> 6)
    every other document              1 -> 1,   no LO page count moved

So the arm does what it was written to do on the page count. It is the **LibreOffice pixel leg**
that refuses it:

    debt: JUSTIFIED  300_prescription_rx          0.35 -> 4.76   DEEPENED
    debt: JUSTIFIED  390_wide_data_appendix       3.23 -> 4.84   DEEPENED
    debt: JUSTIFIED  59_landscape_mixed_portrait  0.01 -> 14.67  DEEPENED
    google-safe : w:before-any rose by one instance on
                  02_stamp_rotated_15deg_upleft, 22_invoice_four_columns_txtpos,
                  333_datasheet_spec_tables, 72_bank_statement_no_rules_right_amounts,
                  salary-slip-corporate
    REFUSED. This commit would land a regression or an unmeasured engine.

## Why it cannot be narrowed away

The 23 documents that are not refused are not refused **because the model is optimistic on them and
the squeeze pays for that optimism**. They are pages the engine already believes overflow
(`writtenTw > pageBudgetTw`) and already squeezes, and the renderer renders them at the source count
anyway. Any charge added to the model squeezes them further, and every further squeeze moves ink.

The engine cannot tell a page Google refuses from one it does not: `googleExtraTwSeen` is a
per-page model number, not a verdict. So there is no scope on the model side that separates the 13
from the 23. This is the same wall the 10 Dec run hit from the other direction, and it is why the
class's keep rate is 9 percent.

## What this refutes, and what it does not

* Refuted: charging the rewrite's budget makes the page fit in Google. It makes the model fit; the
  renderer was never the model's problem on these pages.
* Refuted for this arm: the previous run's note that "handing fitPage a smaller budget moves 220 of
  the 1701 twips asked for" is confirmed at corpus scale - the charge moves the page count on one
  document out of twenty-three.
* Not refuted: `cellGap`/`FOOTERGAP`/`OWEDGAP` already in the tree, which pay the growth out of the
  page's own gaps rather than out of the model.

## The gate is not blind, and an earlier draft of this finding said it was

The first draft of this file claimed that `regress.py --check` refuses on `google-leg : BLIND - no
Google result carries the engine in the tree`, and that no engine change can therefore land without
244 Drive renders first. **That is wrong and it was checked.** `regress.py` prints the BLIND lines as
warnings; `fail` is set only by the docx, txt, debt-ratchet and `google_safe` legs (read at
`regress.py:1700-1728`). The reverted tree prints both BLIND lines and then

    google-safe : no construct Google ignores has spread
    PASS - nothing got worse in both formats, and the table matches this engine.

So the arm above was refused for what it did - three documents' share@5 deepened and five gained a
`w:before` - and not for a missing Google measurement. An engine change CAN land on the LibreOffice
leg alone. What it cannot do is be *claimed* as a Google improvement without the Google leg, and this
arm claimed nothing in Google: its one page-count win was LibreOffice.
