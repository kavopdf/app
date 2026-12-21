# THE PRE-TABLE SPACER IS 6 OF THE 13 PT ON A BALANCE SHEET, AND THE RESIDUAL SPLITS IN TWO

**21 Dec 2026 · fixer · Stage B · attempt 3 on `regression:balance-sheet-two-columns-of-figures`.**
**Google refused 0 of 235, LibreOffice refused 0 of 244, pending 187.**
**Seven Google renders of one document through the real Drive loop. No engine change landed:
no form reaches 42/42, and the best form is not corpus-measured.**

## What was measured, and how

The row is `regression:balance-sheet-two-columns-of-figures` - 1 page, `share5` 0.57 -> 2.10,
Google 40/42 on the engine in the tree, failing `18_displacement` and `60_text_column_right_edge`.
Its stored verdict was checked against this tree before anything else was changed: the record's
`docxml` is `d336cb2ad37a0675...` and `word/document.xml` of the tree's build hashes to the same
value, so the verdict is true of `52aee07e3fb0f26f` by the byte proof OWNERSHIP.md 4b allows. It was
then re-rendered in Google anyway and reproduced exactly: **40/42, the same two checks**.

Every number below is a Google render, obtained by publishing the variant to a release and running
the real Drive loop (`upload -> copy to a Doc -> export the PDF -> delete`), scored by
`verify_google.py <source.pdf> <render.pdf> --docx <variant.docx>` - the same scorer `gverify.collect()`
calls, run without writing a verdict, so no arm can pollute the store.

`gdisp.py` on the source against each render says where the ink landed:

| form | change to the one spacer paragraph | gdisp mean&nbsp;\|dy\| | median | 18's `med_dy` | `n_out` (budget 5) | checks |
|:--|:--|--:|--:|--:|--:|--:|
| HEAD | `w:before="176" w:line="76" exact` | **10.64** | 11.65 | 13.4 | **91** | 40/42 |
| v2 | `w:line` 76 -> 1, `before` untouched | 5.06 | 5.70 | - | - | 40/42 |
| v3 | the gap preserved: `before` 252, `line` 1 | 8.62 | 9.50 | 9.5 | - | 40/42 |
| v4 | `before` 0, `line` 1 | 3.64 | 3.10 | -1.7 | 24 | 40/42 |
| v6 | `before` 90, `line` 1 | - | - | 2.8 | 62 | 40/42 |
| v5 | `before` 62, `line` 1 | - | - | **1.4** | **6** | 40/42 |
| v7 | `before` 34, `line` 1 | - | - | **-0.0** | 24 | 40/42 |

## Four things the curve proves

1. **`w:before` on the spacer is honoured 1:1 by Google.** v5 -> v6 -> v2 is 62 -> 90 -> 176 twips
   and `med_dy` is 1.4 -> 2.8 -> 5.7: **0.05 pt of drift per twip**, the 1:1 the writer's own comment
   at `DocxWriter.java` already claims for `w:before`.

2. **The spacer's `w:line` is NOT a line box in Google, and it is not 1 twip either.** v2 changes only
   `line` 76 -> 1 (3.8 pt) and the block moves up **5.95 pt**. So Google lays that paragraph at a line
   box it chooses, larger than the 3.8 pt the writer asked for, and setting the ask to 1 twip does not
   take it to zero - it takes it to about **9.5 pt**.

3. **v3 refutes "preserve the gap".** Keeping the total constant by moving the line share into
   `w:before` (176 + 76 -> 252) is **worse than HEAD** on `med_dy` (9.5 against 13.4 it is better, but
   worse than v2's 5.7 and worse than v4's -1.7). The gain is not a restored line box; it is the spacer
   being **shorter**. This is the same verdict the 21 Dec spacer finding reached on three other
   documents by a different route, so it is now measured twice, independently.

4. **The whole 11.65 pt is not the spacer.** `before` 176 -> 0 removes 12.6 pt of gap and buys only
   **8.55 pt** of the drift. About **3.1 pt is elsewhere**, and it is not a constant: at `med_dy` 0
   the page is out in **two groups with opposite signs** - the header block above the table at one
   offset and the table body at another - so no single spacer value can zero both. The best `n_out`
   reached is **6** against a budget of 5, at `before=62`.

## Why no engine change landed

* No form reaches 42/42. The row cannot be closed by this construct, and a form that closes 18 and
  leaves 60 (`60_text_column_right_edge` fails on **every** variant, including HEAD, and is
  horizontal - `med_dx` is -0.2 throughout) is not a fix, it is half a fix.
* The `line -> 1` form is the only one with a corpus measurement behind it, and that measurement
  (`FINDINGS/21DEC-THE-PRE-TABLE-SPACERS-LINE-IS-A-FULL-LINE-IN-GOOGLE-...-21DEC-fixer.md`) is
  **2 documents worse, 5 better**, so OWNERSHIP 4d refuses it.
* The `before -= 9.5 pt` form this document points at is **not** corpus-measured, and the slope is
  only established on one page of one document. Landing it on that basis is exactly the "a rule for
  one specific document" 4d and §5 forbid.
* So the tree carries no engine change. `regress.py --check` was not needed for a verdict it cannot
  change, and it was run anyway: **PASS**.

## What this refutes, and what the next run should do

**Refuted:** "the pre-table spacer is the whole rigid offset at the top of a table." On this document
it is 6 of the 13 pt, and the remainder is a two-block split (header above the table, body inside it)
that one paragraph cannot answer.

**Refuted:** "withhold the spacer change where an anchored drawing sits on the same page." All five
drawings on this page are `positionV relativeFrom="page"` - absolute, not paragraph-relative - and so
are all six on `newsletter-3col-header-footer` and all **79** on `314_tender_rfp_boq`, the two
documents the corpus-wide arm lost `59_shape_anchor` on. The predicate as written would have refused
the document the change helps and admitted both it costs, so it is not the narrowing.

**Next, in this order:** (a) `60_text_column_right_edge` on this document is horizontal and untouched
by anything above - it needs its own measurement before any more vertical work here; (b) the
header-block-versus-body split at `med_dy` 0 names a second construct, and it should be measured on
`22_invoice_four_columns_txtpos` and `16_right_aligned_amounts_txtpos`, where the 21 Dec appendix
already found the same three-term shape.

## Numbers this finding is written against

| | |
|---|---:|
| Google clean, on the engine in the tree | 13 of 235 |
| Google clean, across all engines | 21 of 244 |
| LibreOffice clean | 70 of 244 |
| Google refused (page count) | 0 of 235 |
| LibreOffice refused (page count) | 0 of 244 |
| Pending | 187 |
| Engine in the tree | `52aee07e3fb0f26f` |
| Row / class | `regression:balance-sheet-two-columns-of-figures` |
| Renders measured | 7 (1 reproduction + 6 variants) |

## The tool this run had to write

`gone.py` is new in this run and is committed with it. `gcheck.py` measures a release through Google
and **deletes the export**; `gmeasure.py` keeps the export and **does not score**. A run that wants to
fix a displacement check needs both at once, and until this run that meant hand-assembling the Drive
loop and re-deriving the record. `gone.py --no-collect` keeps the render without writing a verdict,
which is what makes an arm measurable without touching `benchmarks/gverify/`.
