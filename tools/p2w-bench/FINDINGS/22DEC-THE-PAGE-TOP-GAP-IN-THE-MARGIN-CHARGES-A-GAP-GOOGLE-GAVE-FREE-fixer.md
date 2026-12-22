# The page-top gap in the section margin: the fold alone charges a gap Google has been giving away free

**22 Dec 2026 · fixer slot 16:05 IST · engine `bd92cc904b0c3beb` at HEAD, arm built `276d7dd0be6cbf7f` and `6d9b07fe98045256` · MEASURED, REVERTED**

## What was built

`DocxWriter.foldTopGapPerSection(String xml)`, called where `foldTopGapIntoMargin` used to be called and
which subsumes it. For every document whose body holds exactly one `<w:sectPr>`:

* each page-break carrier paragraph becomes a **section break** (`<w:sectPr>` with the document's own
  `w:pgSz`/`w:cols` and `<w:type w:val="nextPage"/>`), carrying **that page's own top gap** as
  `w:pgMar w:top`;
* that page's first paragraph `w:before` is set to **0**, so the gap is charged once, in the margin;
* the last page's gap goes in the body-level `w:sectPr`.

The gap is the number the engine already emitted as `w:before` on the first paragraph after the break, so
`before + margin` is the same total in twips that LibreOffice already laid. Refused, and said so in the
code: a body with more than one `<w:sectPr>` (page-size changes - re-writing those with the
document-level `w:pgSz` would turn a landscape page portrait), and a page whose first block is a table
(its gap is a spacer split between `w:before` and `w:line`, not one movable number).

This is the construct `FINDINGS/18_displacement-page-top-gap-sectmargin-PROVEN-075600-f1x.md` proved on
`bank-statement-5-pages` (37 → 40/42) on 22 Nov and left unlanded, generalised from one page to every
page. That finding's closing section says exactly what it would need: "Steps 1-2 alone double the gap in
LibreOffice … step 3 is what keeps the page count." Step 3 was not built here, and the measurement below
is what step 3 is for.

## The blast radius, measured

Whole corpus converted on the arm; `word/document.xml` compared against HEAD's corpus by sha256, not the
zip bytes.

| | |
|---|---:|
| documents whose `document.xml` changes | **23 of 244** |
| byte-identical | **221** |
| **single-page documents that change** | **0** |
| single-page documents clean in Google | 21 |

**All 21 clean documents are single-page, and a single-page document is byte-identical under this arm** -
`18_centred_heading_left_body_txtpos` was checked by hash, and the corpus-wide count of changed
single-page documents is 0. So the change cannot cost a clean document. That is the whole falsification
set, and it is empty.

## The measurement, in Google, on all 23

`gcheck.py` over a release carrying the arm's 23 `.docx`.

### Six documents gained a check

| document | before | after |
|---|---|---|
| `57_centred_title_page_left_body_pages` | 40/42 | **42/42 - CLEAN** |
| `bank-statement-5-pages` | 43/47 | 45/47 |
| `gst-invoice-multipage-item-table` | 43/47 | 45/47 |
| `table-across-page-break-repeated-header` | 44/47 | 45/47 |
| `58_header_rule_footer_rule` | 40/42 | 41/42 |
| `legal-pleading-us-02` | 39/42 | 40/42 |

### Eight documents lost their page count

| document | source pages | before | after |
|---|---:|---|---|
| `041122-Account_Opening_Form` | 9 | 9 | **12** |
| `Account_Opening_Form_Fillable_filled` | 9 | 9 | **12** |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 10 | **13** |
| `one-page-rotated-180-degrees` | 2 | 2 | **3** |
| `412_page_labels_roman` | 5 | 5 | **1** |
| `416_many_tiny_pages` | 300 | 300 | **32** |
| `602_bookmarked_annual_report` | 3 | 3 | **1** |
| `417_rotate180_and_mirrored` | 2 | 2 | **1** |

Google refused 0 of 244 before and **8 of 244** after. The arm cannot land. Engine reverted, corpus
reconverted on `bd92cc90`, all 23 verdicts restored from HEAD, `regress.py --check` PASS.

## Why it failed - and this is the half the 22 Nov finding did not have

**Google drops `w:before` at the top of a page, so today every multi-page document gets that page's whole
top gap FREE.** The engine writes the gap as `w:before`; Google does not charge it; the content therefore
sits `gap` points higher and the page has `gap` points more room than the PDF's page had. That extra room
is what makes these documents fit at all.

Charging the gap in the margin takes the free room back. The pages are already full, so they overflow:
`041122` asks 686 tw (34.3 pt) of margin on one page and gains three pages; `Prakashan` asks 674 tw and
gains three. The four that COLLAPSED are the other half of the same coin and were caused by a second
defect, found by this measurement and now fixed in its own right: widening the fold also un-gated
`footPart`, because both sat behind the same `result.pages.size() != 1` early return. `footPart` moves the
foot paragraph into a section footer and re-writes the section list, which is only equivalent to what the
page drew when there is one page. That gate is now stated separately at `DocxWriter.java:3508`.

So the fold is correct and insufficient. **Step 3 is not optional and is the whole of the next attempt:**
subtract the same twips from `ctx.budgetTw` and from the height `pageFits(page, ph)` is asked about, so
`fitPage` fits the content into the page the engine will actually get - one `gap` smaller than the one it
has been modelling.

## What the next attempt should build, in order

1. Keep `foldTopGapPerSection` exactly as it is (it is the emission; it is right).
2. Record the per-page gap the fold will use **during** the page write, in `ctx`, so the budget can see
   it: `ctx.pageTopGapTw` set in the `ctx.newPage` branches of `flowFromBox` (`:7127`) and `flowRow`
   (`:6143`) and in the `spacerTw` path at page top, where it is currently 0 because the spacer branch
   requires `!ctx.newPage`.
3. Subtract it from `ctx.budgetTw` and from the `ph` that `pageFits` is asked about, for that page only.
4. Convert, confirm the changed set is still 23, then Google-measure the 23. **Kills it:** any document
   still refused. **Confirms it:** the six gains hold, the eight refusals are gone, and
   `57_centred_title_page_left_body_pages` stays 42/42.

## The row this was taken on

`open:form16-part-b`, row 1 of the pending list, attempt 3 of 3. **It did not move: 45/47 before, 45/47
after, the same two checks (`18_displacement`, `44_header_footer`).** Its `diagnose.py` attribution says
`w:before-after-pagebreak` causes its `18_displacement`, and it does carry one; but its recorded
displacement is `med_dy -6.8` on pages 0 and 1, not the uniform ~-55 pt page shift this construct
addresses. The 22 Nov finding already drew that distinction: the residual after the page-top gap is
row/line pitch. `18_displacement` is 216 documents wide and this construct reaches the multi-page
page-shift subset of it, not the dense single-page table body that most of the class is.

## The instrument this run leaves

A whole-corpus arm can be built, converted and Google-measured inside one slot: `corpus-convert.py
--force -j 6` is **1.7 min** for 244 documents (measured twice this run, plus 4.1 min once when LibreOffice
was also driving), `gh release create` with 23 assets is one call, and `gcheck.py --stems-from` measures
23 documents in ~3 min at `--jobs 4`. `regress.py --check` is seconds. A 23-document Google measurement
is therefore not a reason to skip a measurement - the 07 Dec spacer run's "92 documents is not a sample"
is answered by measuring all 92.
