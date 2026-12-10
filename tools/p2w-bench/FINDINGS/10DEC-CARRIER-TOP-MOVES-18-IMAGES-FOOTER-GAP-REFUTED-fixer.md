# The anchored-shape carrier is why the stamp rides the surplus sheet — and the footer gap is NOT why the sheet exists

**10 Dec 2026 · relay run 15:17–16:05 IST · attempt 2 on `07_stamp_over_table`, `[page-count]`**

Hard rule 0 put this run on a `[page-count]` row. `gverify.py --report` on the engine in the tree
(`6e8d25367905235e`) read **57 refused**, 244 verified, Google 10 clean of 187 scored; LibreOffice
50 of 187 on the same instrument. Nothing but a `[page-count]` row was touched.

The previous run (13:58–15:30) ended with a lead and no patch: with its ladder patch the surplus
sheet of `07_stamp_over_table` carried **0 words, 1 drawing, 18 images**. This run took that lead
and measured it with three real Drive round trips on the **HEAD** bytes, editing the `.docx`
directly so no engine build sat between the question and the answer.

## What was measured, in order

Every probe is the same document, uploaded to the verify folder, converted to a Google Doc,
exported to PDF and counted. HEAD for reference: `2 pages of 1`.

| # | change to the HEAD `.docx` | Google pages | page 1 | page 2 |
|:--|:--|--:|:--|:--|
| — | HEAD, no edit | **2** of 1 | 1192 chars, **0** images | 77 chars, 18 images |
| 1 | the shape-carrier paragraph moved from the **end** of `w:body` to the **start** | **2** of 1 | 1192 chars, **18 images** | 77 chars, **0** images |
| 2 | probe 1 **+** both footer-cell `w:before="6078"` capped to `1000` | **2** of 1 | 1192 chars, 18 images | 77 chars, footer at y=95.0 |
| 3 | probe 1 **+** both footer-cell `w:before` zeroed to `0` | **2** of 1 | 1192 chars, 18 images | 77 chars, footer row |

The 18 anchored pictures are `wp:anchor` with `positionV relativeFrom="page"` — their offset is
absolute and the paragraph never places them. What decides their **page** is which paragraph they
are anchored in, and on HEAD that paragraph is the last element of the body: when the page's flow
overruns, the carrier is the first thing carried to the next sheet and it takes all 18 drawings with
it. Moved to the top of the body they stay on page 1 and the surplus sheet is left holding only the
running footer. **That is a real defect and it is now measured, not argued.**

## Scope of the carrier arm, measured over all 57 refused

Every refused `.docx` in the corpus cache was parsed and its last body element inspected:

    refused documents                        57
    last body element is a drawing carrier   18

`07_stamp_over_table, 10_stamp_as_image, 14_stamp_chars_positioned_td, 041122-Account_Opening_Form,
Account_Opening_Form_Fillable_filled, 300_prescription_rx, 330_cad_drawing_sheet, 344_customs_declaration,
363_warranty_card, 365_recipe_card, 401_trifold_brochure, 80_gstin_pan_cin_ifsc_table,
Prakashan_Print_Fidelity_Handbook, delivery-challan, eq-matrix-05, newsletter-3col-header-footer,
newspaper-2col-fullwidth-headline, table-with-rotated-header`

Eighteen of the 57 are documents whose anchored drawings are written last and therefore ride the
surplus sheet. On the one of them measured end to end the drawings moved back to page 1 and the page
count did not, because the table under them is over the paper on its own. The other seventeen are
unmeasured, and the arm is worth one full-corpus run: the writer already has the place to write the
carrier first (`flushShapes`, `pageBody`'s `shapeInsertPt`), and the change is a position, not a
construct.

## What it refutes

The 08 Dec finding says the refusal is the footer written as a body paragraph whose `w:before`
overflows, and that removing it makes the document one page. **On this document the gap is not the
cause and removing it does not work.** The footer here is not a body paragraph at all — it is a
**table-cell paragraph** carrying `w:before="6078"` (303.9 pt), two cells of the last row. Zeroing
both of them leaves the row on page 2 (probe 3). So the row is not being pushed by its own gap; the
table above it has already filled the sheet, and the row has nowhere to go.

That closes the arm the last run would have spent the next slot on.

## What is left, with the engine's own numbers

`ConvertOne` with `-Dp2w.debugFlow=1` on HEAD prints, for this page:

    FOOTERGAP grow=1701 gave=14 auto=16167 budget=16836
    AUTOPAGE exact=16031 google=19433 extra=3402 budget=16836 auto=16167
    FLOW page=1 flowTw=16176 budgetTw=16836 overTw=-660 writtenTw=16167 f=1.0

`budget` is the 841.8 pt sheet. The writer's own sum is 16176 twips — **660 twips under** the paper,
so it emits the page and `f=1.0` means the squeeze ladder never runs. Google lays `exact + extra`
= **19433**, which is 2597 twips (129.9 pt) **over**. The 3402 twips of `googleExtraTw` are the whole
of the difference and `autoPage` is only taking 136 of them off `exact` (`16031 -> 16167`).

So the remaining `[page-count]` work on this document is **`googleExtraTw` on a page whose flow is
made of tables**, not the footer gap and not the drawing. The drawing arm is now closed by
measurement; the next run should measure whether `googleLineExcessTw` is being accumulated for lines
that live inside table cells at all — a table row is laid by the renderer from its own cell line
boxes, and every census in this class so far has summed the **flow**, which a table is not.

## State of the tree

`DocxWriter.java` untouched — this run committed no engine change, because no probe above moved the
page count and an unmeasured trade is not a commit. The three probe `.docx` files were written to
`/scratch/output/` only and are reproducible from the recipe in this file: move the last `w:p` that
holds a `w:drawing` to index 0 of `w:body`; cap or zero the `w:spacing/@w:before` of the footer
cells. Nothing was deleted, nothing was exempted, no check was touched.

## Attempt record

`attempt.py --class 07_stamp_over_table --outcome reverted` — attempt 2, 0 documents moved in Google,
because a probe that refutes an arm is a measurement and not progress.
