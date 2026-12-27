# 28 DEC — the FLOOR GUARD variant of the widget scope: same Google result (both form docs 42/42) with LO share@5 0.00 / 0.32, no debt to justify

Measured by the fixer run that claimed the slot at 20:47 UTC and was superseded by the concurrent
run at 21:33 UTC (that run's attempt 5 landed the ASCENT box, which leaves
`601_fillable_admission_form` at share@5 0.61 and justifies it in DEBT-JUSTIFIED.json).

**This arm is a lead for paying that 0.61 down.** It is not recorded in ATTEMPTS.json: the row
`defect-group-big:field` is at 6/10 in the ledger and the two attempts it carries (5 = ASCENT box
kept, 6 = widget scope widened, reverted) are the other run's. The measurement below is complete and
reproducible; it was taken on the tree at engine `a4814b5246bc0114` (HEAD before attempt 5).

## The change (2 files, 2 documents)

* `PdfToWord.Report.widgets` - counts `PDAnnotationWidget` in `readAnnotationAppearances`.
* `DocxWriter.docWidgets` - set in `write()` beside `docSourcePages`.
* `autoWidgetScope()` = `LINE_MODE == 0 && docWidgets > 0 && docSourcePages == 1`;
  `autoFlowLines()` = `(LINE_MODE != 0 && autoScopeOk()) || autoWidgetScope()`.
* `DocxWriter.spacing()` - `boxTw` hoisted above the branch, and the entry condition becomes
  `if (!auto || (autoWidgetScope() && (long) beforeTw + lineTw < boxTw))` -> the exact branch.

**The guard had to be scoped.** Written `if (!auto || beforeTw + lineTw < boxTw)` it moved **79 of
244** word/document.xml, not 2: `auto` is ALSO true when `ctx.autoPage` is set
(`DocxWriter.java:2767`, a page the writer re-lays because its height overran), so the unscoped
guard reached every document with such a page. Gated on `autoWidgetScope()` it moves **exactly 2 of
244**: `601_fillable_admission_form` 3d345e0f -> 62385b2d, `checkbox-acroform-08` b73ace93 -> 8fde38c6
- the same two bytes attempt 4 emitted.

## The measurement

Built engine `aecc8707c6c80619`; corpus 244/244 converted; `score-slice` 243/243; txt restamp 244
scored (0 newly clean, 0 newly failing, 244 unchanged); LO leg 244/244 re-measured.

| document | Google HEAD | Google arm | LO share@5 HEAD | LO share@5 arm |
|---|---:|---:|---:|---:|
| 601_fillable_admission_form | 38/42 | **42/42** | 0.00 | **0.00** |
| checkbox-acroform-08 | 39/42 | **42/42** | 0.32 | **0.32** |

Google clean 28 -> 30 of 244; LO clean 75; refused 0/0. `regress.py --check` PASS; txt gate PASS.
Google release `p2w-fieldguard-27dec`, suffix `fieldguard27`, 2 of 2 scored, 0 refused.

## What it shows

Attempt 4's own finding could not say whether its share@5 rise was the construct or the floored
paragraph. It was the floored paragraph: the floor clause writes `w:line = the drawn pitch` with
`w:before = 0`, a box smaller than the reader's own line. Left exact, the other paragraphs are
ink-identical and the Google check gains are untouched.

So the widget scope has a variant with **no share@5 cost at all** — the ASCENT box (attempt 5)
pays 0.61 on 601 for the same Google result, and this variant pays 0.00. If the next field attempt
wants a debt paydown, the guard is the number to measure against the landed ASCENT construct.

## Where the code is

Branch `attempt5-floor-guard-28dec` in the repo (commit `5a108802d`), unpushed at the time of
writing because the concurrent run had already landed a different attempt 5 for the same row.
