# ROW 1, ATTEMPT 3: THE BOX IS NOT THE RESIDUAL — AND A FULL-CORPUS CHECK NOW FITS A RUN

22 Dec 2026, fixer slot 12:24 IST (relay). Engine at HEAD `bd92cc904b0c3beb`.

---

## Where the pipeline is, measured not remembered

    gverify.py --report      google 21 of 244 pass every check | libreoffice 70 of 244
                             refused (page count): google 0 of 244, libreoffice 0 of 244
    pending.py               177 pending, 148 closeable by a patch, 0 blocked on a measurement

**Stage A is complete.** Both refusal counts are zero, so the work is the pending list and nothing
else. Row 1 of that list is the regression on `52_one_cm_margin_wide_body`.

---

## The row, and what it actually is

    pending.py row 1   regression:52_one_cm_margin_wide_body, attempts 2 of 5
                       share5 0.00 -> 0.01; Google 40/42, failing 18_displacement, 59_shape_anchor
                       "this document was better on 15 Nov - a commit since then made it worse"

Measured at HEAD with the instrument, not read from the table:

    share5 0.01   share1 31.04   median_pt 1.44   tone_share 79.09   colour_share 44.78

31 % of the ink sits more than 0.48 pt off and almost none of it is beyond 2.4 pt. That is a
sub-line residual spread over the page, not a moved block.

The commit that moved it is `4ea28cc4c` (11 Dec), which added `cellUnpaidTw` to the page-over test
in `DocxWriter.java`. On this page the flow alone fits and flow + unpaid pinned table growth does
not, so the page enters the `autoPage` rewrite — the construct that re-expresses every paragraph's
pitch as `w:line="240" w:lineRule="auto"` with `AUTO_LINE_EM * size` removed from `w:before`.
Before that commit the page was written on the exact line model and scored 0.00.

---

## The attempt

**Hypothesis.** The auto construct is meant to leave the advance unchanged: it takes a box out of
`w:before` and the reader puts back its own single line height. The code's own comment
(`DocxWriter.java:373-382`) says the box removed must therefore BE that height, and that
`AUTO_LINE_EM * size` is only 240 twips near 10.4 pt text. So make the box 240 always:

    -   if ("advance".equals(System.getProperty("p2w.autoBox")) && autoScopeOk()) boxTw = 240;
    +   if (autoScopeOk() && !"em".equals(System.getProperty("p2w.autoBox"))) boxTw = 240;

**In isolation it looked like a clean fix.** Converted on the patched engine, scored by
`benchmarks/p2w.py`'s own `measure_doc`:

    52_one_cm_margin_wide_body   share5 0.01 -> 0.00   share1 31.04 -> 1.37
                                 median 1.44 -> 0.96    tone_share 79.09 -> 95.88
                                 colour_share 44.78 -> 78.22

Those are the document's pre-regression numbers to the digit — the exact row it carried before
`4ea28cc4c`. It looked like the residual was the box.

**It was not. The full corpus says so.**

    243 documents measured on the patched engine, compared row by row with HEAD's RANKING.csv

    worse   145
    better   34
    same     63
    (Prakashan_Print_Fidelity_Handbook has no record: soffice cannot render it on this pod)

    worst   48_form_coloured_border_coloured_values   0.00 -> 100.00
            boq-tender-bill-of-quantities             2.01 ->  72.02
            form16-part-b                             3.74 ->  70.31
            balance-sheet-and-profit-loss             2.79 ->  68.67
            310_court_judgment                        1.01 ->  65.21
            29_dot_leaders_txtpos                     0.00 ->  58.38
            19_hanging_indent_txtpos                  0.00 ->  55.41

**Why.** `w:lineRule="auto"` does not mean 12 pt. It means the reader's own single line height for
the face it substitutes — `r * size`, which is what `AUTO_LINE_EM` is an estimate of. A constant
240-twip box is therefore exact only where `r * size = 12 pt`, i.e. near 10.4 pt at r = 1.15. On a
document set at 12 pt the box removed is 12 pt while the reader puts back 13.8 pt, so every line on
every rewritten page grows 1.8 pt and the error accumulates down the page. 145 documents carry body
text above ~10.4 pt; 52_one_cm_margin_wide_body happens to sit at the size where the constant is
right, which is why it alone appeared fixed.

The comment in the source that says "at 240 the identity `before + line/20` is exact for every
size" is wrong in the same way: it holds for `lineRule="exact"`, where 240 twips IS 12 pt, and not
for `auto`, which is the branch the line sits in. **That comment is the defect that made this
attempt look sound, and it is still there.**

**Reverted.** `git checkout` on `DocxWriter.java`, engine rebuilt, corpus rebuilt and stamped for
`bd92cc904b0c3beb`, `regress.py --check` PASS. `attempt.py` records attempt 3 of 5 as `reverted`.

**What this rules out.** The residual on this document is not the size of the box. The next attempt
on this row should not touch `boxTw`; the two live candidates are the scope of the term that puts
the page into the rewrite at all (`DocxWriter.java:2699`, `cellUnpaidTw`) — which must be tried with
`370_offer_letter` and `344_customs_declaration` in the same measurement, because `4ea28cc4c` was
landed for those two and a re-refusal is a regression — and the `p2w.autoFirst` correction at
`:400-401`, which is the one term in the branch that does not cancel.

---

## What this run did land: a full-corpus check that fits a run

The reason this attempt was falsifiable at all is that the corpus got measured. It usually does not:
`p2w.py` measures sequentially at ~19 s a document, so 243 documents are ~77 minutes and the check
that every landing needs does not fit a run's command budget. Measured this run:

    p2w.py --budget 260        14 documents in 260 s
    measure-parallel.py -j 3  114 documents in 245 s
    243 documents             ~8 minutes, two passes

`tools/p2w-bench/measure-parallel.py` shards `measure_doc` across processes and writes p2w.py's own
record (`DIST/<doc>.json` + `key`), so `rank()`, `gate.py`, `regress.py` and `pending.py` read it
without knowing which process wrote it. It does not convert and it does not publish.

**Validated against the published table, because a faster instrument is not a better one.** Three
LibreOffice conversions at once sharing a profile could produce a wrong render, and a wrong render
looks exactly like a regression. So: 12 documents drawn at random from `RANKING.csv` (share5 0.00 to
64.03), their cached renders deleted, re-rendered by this tool at `-j 3`, scored.

    12 of 12 matched benchmarks/RANKING.csv to the digit.

And the 4 worst rows of the 145-row regression above were re-checked sequentially with fresh
renders and reproduced exactly (100.00, 58.38, 55.41, 52.12) — the numbers were the engine's, not
the tool's.

---

## Honest state of the corpus on this pod

* `Prakashan_Print_Fidelity_Handbook` has no measurement: `soffice` returns no render for it, twice,
  on a fresh profile, on both engines. It is pending row 2. It is a MEASURE-ERROR row, not a pass.
* The `.txt` cache is stamped `00a66406e3e610e0` while `corpus-convert.py --status` reported the
  txt engine as `7ea043d058da5fec` before the restore — the txt leg was stale in this pod and was
  not re-measured this run. The docx leg is what was measured and what the numbers above are.
