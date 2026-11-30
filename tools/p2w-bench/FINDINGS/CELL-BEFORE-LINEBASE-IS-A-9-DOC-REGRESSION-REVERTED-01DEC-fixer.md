# The cell-before LINE_BASE change (f6814b7a) is a 9-document regression - measured, reverted

**01 Dec 2026, fixer slot 03:19 IST.** Engine `f4ce54f257d15f1c` -> reverted to the
`f6814b7a^` DocxWriter, tree `b030e6edde531cbf` (docx table).

## What was claimed

`f6814b7a` (29 Nov 00:07) changed one line at `DocxWriter.java:7010`:

    cellBeforeTw = rowHeightTw - cellBoxTw;
 -> cellBeforeTw = Math.max(0, Math.round(LINE_BASE * (rowHeightTw - cellBoxTw)));

and its message said "Measured: full corpus pass 213/213 on tree f4ce54f257d15f1c ...
regress.py --check PASS - no document worse". **No table was ever committed with it**, so no run
after it could read that claim, and the docx stamp could not be earned: the published
`benchmarks/RANKING.csv` was measured on `a05b20eb05fe0fc8`, the tree was `f4ce54f257d15f1c`, and
`regress.py --check` refused every commit for two days on exactly that mismatch.

## What was measured

First complete corpus pass on `f4ce54f257d15f1c` in a clean pod: **213/213 scored**, published
against the committed table (which was measured on `a05b20eb`):

    56 better | 9 worse | 148 equal   (share@5, threshold 0.05)

The 56 "better" are all sub-0.15 movements - the noise floor between pods. The 9 "worse" are all
**table documents**, i.e. exactly the population the changed branch can reach, and they are large:

    68_journal_wide_table_spanning            5.29 -> 12.09
    marksheet-subject-left-marks-right        2.15 ->  8.69
    purchase-order                           14.34 -> 16.80
    itr-computation-with-slab-table          38.49 -> 40.51
    76_devanagari_table                       6.25 ->  8.04
    salary-slip-corporate                     2.45 ->  4.04
    370_offer_letter                          7.63 ->  8.58
    600_reviewed_invoice_with_annotations    61.86 -> 62.40
    gst-invoice-3line-items                   1.12 ->  1.42

Not one table document improved. A change that moves cell text up by `0.1 x deficit` and improves
no table document has no measured support on this instrument.

## The revert, and its proof

`git checkout f6814b7a^ -- app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`, recompiled,
re-converted 214 and re-scored 213 on the reverted tree:

    regress.py --check: docx: no document got worse, and no new one joined the debt
    the 9 are back at their committed numbers; 84-document debt unchanged
    txt restamp: 214 scored, 0 newly clean, 0 newly failing, 214 unchanged
    measure_gate: READY - every document measured; stamp earned (docx + txt = b030e6edde531cbf)

So the 9 were the change, not the pod: the same pod, the same soffice, the same instrument, and the
numbers return.

## What would overturn this

A Google render of the 9 documents showing `f4ce54f257d15f1c` better than `a05b20eb05fe0fc8` on the
same checks. LibreOffice is a proxy; if Google disagrees, re-apply
`git show f6814b7a -- app/src/main/java/com/kavopdf/app/engine/DocxWriter.java` and measure the 9 in
Google first, then the corpus. Until then the local instrument says regression and the gate is right.

## Instrument defect found on the way (not fixed, recorded)

`regress.py --stamp` prints `stamped docx to engine <fp>` using `engine_fingerprint()` (every .java,
TxtWriter included) while it WRITES `engine_fingerprint("docx")`. On a tree where the two differ the
printed engine id is the wrong one - it printed `94a1bbbf417eb7d0` (the txt id) for a docx stamp of
`f4ce54f257d15f1c` on this run. The file written was correct; the line a run reads to check its own
work was not.
