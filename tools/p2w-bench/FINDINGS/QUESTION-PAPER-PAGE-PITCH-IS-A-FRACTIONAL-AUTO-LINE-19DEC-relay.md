# `350_question_paper`: the page compacts because `w:line` is a FRACTION of a line and Google clamps it

19 Dec 2026, relay run. Row `regression:350_question_paper` (STAGE B row 1). **A LEAD, not a fix -
no engine change was landed, because the change this names cannot be measured on the full corpus in
the time this run had left, and OWNERSHIP.md 4d forbids landing it unmeasured.**

## The measurement

A fresh Drive render of the shipped bytes, 19 Dec:

    Google   39/42   failing 18_displacement, 23_line_pitch, 60_text_column_right_edge
    source   1 page, spans y 36.0 -> 835.4 (104 spans)
    render   1 page, spans y 31.1 -> 742.7 (139 spans)

The render fits the same content into 93 pt less. The drift accumulates down the page, so it is not
one displaced run, it is every gap:

    source  row marks [08] at y 128.0, 154.6, 207.2, 233.8, 302.4   (pitch 26.6 pt)
    render  row marks [08] at y 120.0, 141.6, 189.7, 211.4, 273.7   (pitch 21.6 pt)

## Where it comes from

`350_question_paper.docx` carries **no tables** - the questions are paragraphs - and **35 of its 70
paragraphs** declare `w:line` below 200 with `w:lineRule="auto"`, i.e. a fraction of a single line:
`w:line="17"` is 7 percent of a line, `w:line="168"` is 70 percent. Google will not lay a line
smaller than the glyph box, so every one of those gaps collapses to the natural box and the page
compacts by ~5 pt per question block.

## What was ruled out

* **Not a post-pass.** `ConvertOne`'s raw build and the shipped (post-passed) build carry identical
  `w:spacing` on all 70 paragraphs - `[(0,240,auto),(21,240,auto),(33,240,auto),(135,240,auto),
  (45,240,auto),(159,240,auto),(73,240,auto),(0,17,auto),(0,168,auto),(87,240,auto)]`. The value
  comes from the writer.
* **Not `page-fit`.** The document has no tables and no explicit page break, so the pass's gate
  returns it byte-identical.

## Why it was not fixed in this run

67 of 244 documents carry at least one such paragraph (`eq-mixed-06` 53, `041122` 43, the Fillable
41, `eq-fraction-03` 40, `product-catalogue-code-left-right` 40, this document 35). A change to the
emission re-renders 67 documents on both gates, and this run had ~25 minutes left - not the ~70
minutes 67 Google renders cost. Landing it would have made 67 verdicts stale, which is the exact
defect OWNERSHIP.md 4b is about.

## What the next run does

1. Confirm on ONE document that re-emitting `w:line="17" auto` as `w:line="240" auto` plus the
   balance in `w:before` restores the source pitch (one render, ~30 s).
2. If it does, land it as an engine change and measure all 67 on Google, then LibreOffice.
3. `share5` for this document was 0.11 on 15 Nov and is 58.96 now; whichever commit introduced the
   fractional emission is findable by bisecting the emitted `w:line` values, which costs no renders.

---

## Closed the same day - both repairs measured, both refuted

The three steps this file asked for were done by the 14:18 relay run. `w:line="17" auto` re-emitted as
`lineRule="exact"` takes LibreOffice from 1 sheet to 2 (pitch 24.7 -> 40.6 against the source's 26.6).
The ablation this file proposed - no per-page auto at all - restores the pitch to 26.6 exactly and the
page to within 7 pt **and turns the document into a Google page-count refusal (1 -> 2 pages, 34/42
against HEAD's 39/42 at 1 page)**. So the fractional line is load-bearing for Google's page count and
is not a defect of the emission. The bisect asked for in step 3 is answered: `e46dc8b21`, 10 Dec 2026.
See `QUESTION-PAPER-AUTO-LINE-IS-LOAD-BEARING-19DEC-relay.md` and
`350-question-paper-auto-construct-provenance.md`.
