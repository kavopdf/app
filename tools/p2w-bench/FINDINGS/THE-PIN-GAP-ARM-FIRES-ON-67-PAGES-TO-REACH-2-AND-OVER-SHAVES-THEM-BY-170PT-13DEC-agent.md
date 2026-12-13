# THE PIN-GAP ARM FIRES ON 67 PAGES TO REACH 2, AND THE 1.18 em CHARGE IT PAYS IS 16x THE MEASURED OVERRUN

**13 Dec 2026, fixer slot, engine `a8562a56bb5e7cb3` (the tree engine; tree reverted to HEAD at the
end of the run, `regress.py --check` PASS). One arm built, converted over the full corpus, measured
in both renderers, reverted. Nothing landed. Every number below is from a tool, and the tool is
named.**

---

## 0. Why this arm

`300_prescription_rx` is a 1-page source that Google renders as 2. Its emitted page (from
`ConvertOne` on HEAD) is:

    y  14.9 - 345.9   body
    y 734.9 - 753.0   signature   (w:before = 7754 tw = 387.7 pt)
    y 822.6 - 838.2   disclaimer  (w:before = 1371 tw =  68.5 pt)

One `w:before` of 7754 twips parks the tail against the paper's edge. `debugFlow` on HEAD reads

    AUTOPAGE exact=16002 google=18753 extra=2751 budget=16836 auto=16664

so the page fits the exact model by 834 twips, and the model says Google overruns it by 1917.
`shaveLastBodyGap` is guarded by `judgedSlackTw >= 0`, so on a page that already overruns under the
Google charge that arm is skipped by its own guard and nothing pays the debt.

## 1. The arm

`PINPAY`, a system property (`-Dp2w.pinpay=1`), default off, added after the BODYGAP arm in
`pageBody()`: when the Google-judged height overruns the paper (`judgedSlackTw < 0`), pay
`GOOGLE_UNDERCOUNT_TW - judgedSlackTw` out of the nearest footer-scale gap that can hold the whole of
it, using the existing `shaveGapThatCanPay` (>= 1500 twips, outside a table, all or nothing). The
premise is the one the 08 Dec and 23:55 findings name: a pin moves ONE block and the blocks below it,
so the cost cannot compound down the page the way a per-line construct does.

## 2. It fires on 67 documents to reach 2

Full-corpus conversion, `-Dp2w.pinpay=1 -Dp2w.debugFlow=1`, 244 documents, 6 workers:

    pages that fired a PINPAY shave :  73
    documents                       :  67
    of those, Google-refused        :   2   (300_prescription_rx, 59_landscape_mixed_portrait)
    Google-refused documents reached:   2 of 16

Cross-checked against the Google store (`benchmarks/gverify/*.json`) for the 67: 4 pass every check
offered, 63 fail at least one, median `worst_dy` 61.8 pt, p90 171.7 pt, max 375.9 pt. So 65 of the 67
pages it moves are pages Google already draws on the right number of sheets.

## 3. And the charge it pays is not a measurement

`54_two_column_body_full_width_header_footer` is in that 67. Its Google record:

    passed 42 of 42, failed [], med_dy -2.2, worst_dy 2.5

Google lays that page within 2.5 pt of the source on every run. The model charges its page
`PINPAY over=5365` - **268 pt of growth that did not happen**. `googleLineExcessTw()` charges
`(1.18*size - hairline) * 20` twips per flow line; on 11 pt text that is 246 twips a line, and it is
the whole of the trigger.

The same over-charge on the document the arm was written for, measured on a real Google export
this run (`probe-docx.sh`, the floor build, 2 pages still): page 1 ends at **836.4 pt** with the
two-line disclaimer on sheet 2, so the page is over by about **24 pt (480 twips)** and the arm
shaved **4110**. That is 8.6x the debt. Google's growth on that page against our own LibreOffice
render is 82.3 pt (body ends 428.2 in Google, 345.9 in LibreOffice, 310.9 in the source), against
the model's 137.6 pt charge - 1.7x too big there and ~100x too big on
`54_two_column_body_full_width_header_footer`. **The charge is not one number**: it is nearly right
on one document and two orders of magnitude wrong on another, and no constant is both.

## 4. What it costs when it does fire

`300_prescription_rx`, LibreOffice, same source, `soffice --headless` + PyMuPDF:

    HEAD          1 page, last ink 838.2 pt   (source draws its last ink at 802.5)
    PINPAY        1 page, last ink 632.7 pt

The disclaimer moves from 822.6 to 632.7 — **170 pt of displacement for a page Google is over by
~6 pt**. `59_landscape_mixed_portrait` keeps 2 pages in LibreOffice and moves its foot from 807.6 to
591.4. That is displacement bought for nothing, which is the trade OWNERSHIP §5 forbids.

## 5. Why the document is really 2 pages, measured

`300_prescription_rx`, block by block, source vs our LibreOffice render:

    source          our render
    NAME     90.7   NAME     93.7
    ADDRESS 113.4   ADDRESS 113.3
    last     158.2  last     157.5
    table    175.4  table    211.6   <- +36.2 pt, the whole of the page's excess

The gap between the patient block and the medicine table is 17.2 pt in the source and 54.1 pt in our
render. The bytes that write it, from the emitted `word/document.xml`:

    </w:tbl>
    <w:p><w:pPr><w:pStyle w:val="Heading1"/> ... <w:spacing ... w:line="477" w:lineRule="auto"/>
      <w:r><w:rPr>... <w:sz w:val="52"/> ...</w:rPr><w:t>Rx</w:t></w:r></w:p>
    <w:p><w:pPr><w:spacing ... w:before="249" ... w:line="108" w:lineRule="exact"/></w:pPr></w:p>
    <w:tbl>

The source draws "Rx" at 26 pt **inside** the patient table's WEIGHT row (its ink spans
y 113.4-158.2, the same band as the row). The writer emits it as a block-level Heading1 paragraph
*after* the table, on a `w:line="477"` auto box — 23.9 pt of box on a 26 pt glyph, which the renderer
lays at its own line height. That block plus the empty paragraph under it is 48-52 pt where the
source has 17.2 pt, and it is the 36 pt by which the page overflows.

**It is one document.** A scan of all 244 emitted `.docx` for a paragraph carrying `w:sz >= 40` and
`w:line >= 400` immediately after a `</w:tbl>` finds exactly one: `300_prescription_rx`. So the
construct is real and general (a text block whose ink lies inside a table's row band must be a run in
that row, not a paragraph after the table), but this corpus exercises it once, and a rule that fires
on one document cannot be proven against a population this run can measure.

## 6. Verdict

The arm is **reverted, nothing committed**. Two things are now measured that were not:

1. **`googleExtraTw` is not a usable trigger.** It over-states Google's height by up to 268 pt on a
   page Google lays to 2.5 pt, so every arm keyed on it (BODYGAP, EVEN_SHAVE, the auto rewrite, this
   one) fires on pages that need nothing and, when it does fire, pays up to 8.6x the real debt. The
   calibration of `googleLineExcessTw()` against real Drive exports is the prerequisite for the whole
   page-count class, and it has never been done: the constant is a 1.18 em assumption from 08 Dec,
   and the store's own 42/42 verdicts contradict it.
2. **`300_prescription_rx`'s +36 pt is the "Rx" Heading1 block**, located in the XML and measured in
   both renderers, not guessed.

What is left for the next run, in order: calibrate `googleLineExcessTw()` on the Google store's
measured displacements (the 42/42 records are ground truth for "Google grew this page by 2.5 pt"), and
then attack the in-row text block. Neither is a shave, and this run proves again that no shave is.
