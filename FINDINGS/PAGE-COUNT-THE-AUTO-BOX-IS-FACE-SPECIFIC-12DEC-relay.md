# The surplus sheet on 77_arabic_rtl_document is the auto line box, and the box is a property of the face

**12 Dec 2026, relay run (slot 06:33 IST). Stage A, row `page-count:77_arabic_rtl_document`, attempt 1.**

## What the numbers are

    source PDF                      1 page,  last body block ends y=711.3
    Google render, engine 73963ce9  2 pages, last body block on p1 ends y=782.3
    Google render, -Dp2w.autoEm=1.7 1 page,  last body block ends y=742.1

The signature block (`التوقيع: ك. ر. غودا، الشريك المدير`) is at y=700.3 on the source's only
sheet. On the 1.15-em render it is on sheet 2; on the 1.7-em render it is back on sheet 1.

## What is NOT the cause, measured

* **Not the glyphs.** The same line measures 183.5 pt wide in the source (`المشتري: شركة نيوبورت
  للقهوة، المملكة المتحدة`, x 349.5-533.0) and 185.2 pt in the Google render (350.0-535.2). The
  Arabic is shaped; it is not being laid out as isolated forms. The run-level `w:rtl` attempt
  (below) is refuted by this number as well as by its own render.
* **Not the footer gap.** The surplus sheet carries no footer at all - it carries the signature
  block, and the body ends 782.3 of a 842 pt page, i.e. the body itself is over the 786 pt the
  bottom margin leaves.

## What is

The page is written in the **auto construct** (`Ctx.autoPage`), and `spacing()` charges
`boxTw = AUTO_LINE_EM * size` with `AUTO_LINE_EM = 1.15` by default. Per paragraph the Google render
sits 6.0-6.1 pt lower than the source and the gap accumulates down the page:

    المشتري   source 154.3   google 169.1   +14.8
    شروط الدفع source 217.4   google 244.4   +27.0
    بيان البضاعة source 276.2  google 309.2   +33.0
    إجمالي     source 641.5   google 760.0  +118.5

~20 paragraphs x ~6 pt = the 118 pt by which the body overruns. The auto box for
NotoNaskhArabic is larger than 1.15 em (1.7 em fits; the exact value is not yet measured - 1.7 is
the first value tried and it lands 31 pt inside the sheet, so the true box is between the two), so
at 1.15 em the writer charges MORE `w:before` than the reader will actually lay, and every paragraph
drifts down.

## The arm for the next run

`AUTO_LINE_EM` is a per-face quantity and it is being applied to every face. The general fix is to
select the auto box by the face the run is set in - a complex-script face (NotoNaskhArabic and its
family) needs a bigger box than the Liberation/Arial default - and to measure the box rather than
guess it, by converting one document at several `-Dp2w.autoEm` values and reading the last body
block's y off the Google render.

**This was NOT landed.** A per-face box changes every document written in the auto construct, so it
needs the full-corpus regression (`score-slice.py` until DONE, then the Google leg) before it can be
committed, and this run did not have the window for it. The `w:rtl` change was reverted for the same
reason and because it moved nothing: 2 pages and 88 text lines before and after.

## Attempt 1, recorded: `w:rtl` on RTL runs and RTL table cells

Change: `runXml` emits `<w:rtl/>` when the run's text contains a character from an RTL script, and
the table-cell emitter does the same for the cell string (19 marks in this document). Built (engine
compiled, 228 documents converted), measured through Google, compared with HEAD:

    HEAD                        2 pages, 88 text lines
    with w:rtl                  2 pages, 88 text lines
    source                      1 page,  39 text lines

Why it failed: the reversal is a paragraph-level property. Google lays the line's runs in order and
each run's glyphs left to right; a run-level direction flag does not reorder the line. The paragraphs
would need `w:bidi`, and a bidi paragraph re-reads `w:ind w:left` as the START edge - which is the
whole positioning model this writer uses - so that arm needs the indent mirrored in the same change.
