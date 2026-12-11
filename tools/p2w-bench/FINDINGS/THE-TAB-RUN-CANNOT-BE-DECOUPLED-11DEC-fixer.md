# The tab separator run cannot be decoupled: its advance and its line box are one number

**11 Dec, fixer.** Nineteen of the twenty-eight Google page-count refusals carry the same
construct: a `w:r` holding `<w:t xml:space="preserve"> </w:t><w:tab/>` with **no `w:rPr`**. It
takes the document default - this writer's `docDefaults` are Calibri at `sz=22`, 11 pt - and a
line box is sized by its tallest run, so Google lays that line at 1.18 x 11 pt whatever type is
on it. The page then runs long and the last line or the page foot lands on a second sheet.

This note records why that defect **cannot be fixed** without costing other documents, so that no
later run spends a slot re-deriving it. It is the third route tried; all three end at the same
place.

## What is at stake

Counted on the engine in the tree (`689aeca8027c0078`), from `benchmarks/gverify/`:

    Google page-count refusals            28
    of those, carrying a bare tab run     19
    of those, no tab run at all            9

`041122-Account_Opening_Form` alone carries 173 of them and `Account_Opening_Form_Fillable_filled`
179, so the count of documents understates the size of the class.

## The three routes, and where each one ends

**1. Size the run to the row (10 Dec).** `sz` = the row's own size. The line box becomes the
row's own height. Measured on 244 of 244 through Google: page-count refusals 57 -> 47, ten
documents 2 pages -> 1, none newly refused. **Cost:** four documents lose a check that reads an
x - `28_value_overflows_cell_txtpos` (43_within_10pt_x, 60_text_column_right_edge),
`305_vaccination_certificate` (60_text_column_right_edge), `373_leave_application_form`
(59_shape_anchor), `71_invoice_space_aligned_no_rules` (26_text_overlap). `regress.py --check`
refuses that, and it is right to.

**2. Size only the tab, leave the space at the default (10 Dec).** Refuted by measurement: all
four documents are restored and **all ten page-count fixes are lost**. The space run is still an
11 pt run in the line, so the line box is still 1.18 x 11.

**3. Size the run and give the advance back as character spacing (11 Dec, this run).** The
hypothesis: the height comes from `sz` and the x comes from the space's advance, so declare the
row's size and restore the lost advance with `w:spacing` on the same run -
`0.2266 x (11 - size) x 20` twips, Calibri's space being 464/2048 em. Scoped to rows under 11 pt,
so a row that never had the defect is written byte for byte as before.

    built, 15 documents converted
    byte diff: exactly 27 run-rPr insertions, nothing else
               (deleting them reproduces HEAD byte-for-byte in all four x-sensitive documents)
    LibreOffice, before -> after, 8 documents:
        28_value_overflows_cell_txtpos        39/42 -> 39/42
        373_leave_application_form            47/47 -> 47/47
        71_invoice_space_aligned_no_rules     41/42 -> 41/42
        300_prescription_rx                   45/47 -> 45/47
        301_lab_report_panel                  46/47 -> 46/47
        370_offer_letter                      47/47 -> 47/47
        320_balance_sheet_statutory           46/47 -> 46/47
        305_vaccination_certificate           45/47 -> 44/47   (18_displacement)

**It was refuted before the Google round trip, by this repo's own rule.** The pre-commit gate's
Google-safe detector flagged the construct: `w:spacing` in `w:rPr` is the `w:spacing-letter` entry
in `google_safe.py`'s `IGNORED` list, measured in
`FINDINGS/GOOGLE-IGNORES-CHARACTER-WIDTH-2424.md` as ignored by Google Docs along with `w:w`.
Seven documents gained the carrier and the gate refused the commit with
`REFUSED. This commit would land a regression or an unmeasured engine.` So the compensation is a
no-op in the renderer that decides, and the four x regressions of route 1 come back unchanged.

## Why there is no fourth route

The space's advance and the line box's height are the **same number**: they are both the run's
declared size.

* Keep the advance -> keep an 11 pt run in the line -> the box is 1.18 x 11. Nothing can lower it:
  `lineRule="exact"` is not implemented by Google (measured 08 Dec, it lays its own full height and
  charges `w:before` on top), `w:spacing` and `w:w` are ignored, `w:position` is ignored, and
  `w:vanish` removes the advance as well as the box.
* Drop the box -> drop the advance -> the tab's landing moves left by up to 1.25 pt, and on a page
  whose pre-tab text already reaches the stop that flips the tab onto the previous stop. That is
  route 1's four documents.
* Put the space in the preceding run instead: the advance is then the row's size, which is route 1
  again, byte for byte.
* Two or more spaces at the row's size: the deficit is 0.29 to 0.83 of one space over the corpus's
  sizes, so rounding is wrong by more than the whole deficit at the small end.

And the page cannot be given the height back either: a tabbed row's floor in Google is
`1.18 x 11 = 12.98 pt`, while the page's own pitch for a 9 pt row is about 10.35 pt, so every
tabbed row is at least 2.6 pt too tall no matter what the writer emits. The auto-rewrite construct
(`lineRule="auto"`, which fixes the other 170 refusals) cannot pay it: in auto the pitch is
`before + line + 0.03 x size`, correct to a quarter point, and the floor at `before = 0` stops it
going lower. Twelve tabbed rows on `301_lab_report_panel` is about 31 pt of slack that page does
not have.

## What this does not close

Nine refusals carry **no** tab run and are a different class, and the model-versus-Google gap on
them is the lead:

    300_prescription_rx         341_shipping_manifest    360_restaurant_menu
    363_warranty_card           370_offer_letter         390_wide_data_appendix
    401_trifold_brochure        80_gstin_pan_cin_ifsc_table  script-devanagari-heavy-08

Several of them (`344_customs_declaration`, `360_restaurant_menu`, `370_offer_letter`,
`401_trifold_brochure`, `406_passport_mrz_page`, `52_one_cm_margin_wide_body`,
`80_gstin_pan_cin_ifsc_table`, `script-devanagari-heavy-08`, `eq-matrix-05`) carry **zero**
`w:lineRule="auto"` paragraphs, i.e. the engine's own Google-height model says the page fits while
Google answers with two sheets. A model that under-counts is fixable by making it truthful; a
construct that cannot be honoured is not. That is where the next attempt belongs.

---

## Addendum, 11 Dec 07:35 - the foot gap is not the general term either

The `300_prescription_rx` shape is a body paragraph at the page foot carrying a huge `w:before`
(7754 tw = 387.7 pt) that Google charges on top of a full line box; zeroing it was measured on
11 Dec 01:53 to give one page. `363_warranty_card` looked like the same shape - its last flow line,
`Customer care: 1800-123-4471 (toll free)`, carries `w:before="7505"` (375.25 pt), the largest gap in
the file, on a 841.9 pt sheet with a 45.2 pt top margin.

**Measured through Drive, two arms in one branch, engine `689aeca8027c0078`:**

    control (the document as the engine writes it)      2 pages
    the same bytes with w:before 7505 -> 0              2 pages

So the gap is not the term for this document and the prescription shape does not generalise. What is
left on `363_warranty_card` is its cell line boxes: the eighteen `w:lineRule="auto"` paragraphs in
that file are the ones the writer emits inside cells, and the 06:38 cell `w:line` arm cleared
`370_offer_letter` in Google at the cost of 24 LibreOffice documents. The next attempt on this class
has to narrow that arm - scope it to a cell whose line box is what pushes the page over - rather than
re-derive the foot gap.

## Addendum 2, 11 Dec 07:48 - the cell line box is not the term for 363 either

The 06:38 arm's mechanism (the cell's `w:line` is what Google charges and LibreOffice does not) was
the next lead on `363_warranty_card`, whose eighteen `w:lineRule="auto"` paragraphs are the ones the
writer emits for cells. Measured through Drive, engine `689aeca8027c0078`, one arm against the same
control as above:

    control                                            2 pages
    the same bytes with all 18 auto line boxes set
      to the hairline (w:line="13" lineRule="exact")   2 pages

So neither the foot gap (addendum 1) nor the cell line box is what pushes this page over. What is
left on it is the two tables' own row heights, which is a different measurement again - and the
reason to say so here rather than guess: `370_offer_letter` responded to the cell line box and
`363_warranty_card` does not, so the class is not one defect and the next attempt must say which
document it is for and prove it on that document first.

## Addendum 3, 11 Dec 07:56 - what the overflow on 363 actually is, and why element probes could not find it

Three arms, all measured through Drive on `689aeca8027c0078`, all left `363_warranty_card` at two
pages: the foot gap released (addendum 1), the eighteen auto line boxes set to the hairline
(addendum 2), and now the two `hRule="exact"` row heights (1574 and 8076 tw, 78.7 and 403.8 pt)
released to `atLeast 0`.

The reason no element moves it is visible in the render, and it needed no round trip to see once the
exports were in hand:

    source  : 1 page,  30 text lines
    Google  : 2 pages, 30 text lines on page 1 and 3 on page 2

The content is the same thirty-three lines - nothing rewraps. Three of them simply spill, i.e. the
page is about three lines too tall, uniformly, not one element too tall. That is the signature of a
per-line excess, not of a gap, a row height or a box: every line on this page costs Google a little
more than the engine charged for it.

And that is the real defect on this document, which is worth stating plainly because it is a MODEL
defect and not a construct one: `363_warranty_card` carries **both** constructs - eighteen
`w:lineRule="auto"` paragraphs and sixteen `exact` ones - so the page-level rewrite that fixes the
other 170 refusals never fired for it (a rewrite sets `autoPage` for the whole page). The sixteen
`exact` paragraphs still cost Google `before + 1.18 x size` against the `before + hairline` the engine
charged, and the model's `googleExtraTw` did not add up to a page overrun, so nothing was rewritten
and nothing was shaved.

That is a falsifiable next step rather than another probe: count, per page, the flow lines written
`exact` on a page that also carries `auto` paragraphs, charge `1.18 x size - hairline` for each, and
see whether `writtenTw + googleExtraTw` crosses `pageBudgetTw`. If it does, the existing rewrite
handles it and no new construct is needed.

## Addendum 4, 11 Dec 08:05 - the class overflows by about ONE line, and that is the useful fact

Three refused documents exported from Google and compared with their source PDFs, page by page and
line by line, on `689aeca8027c0078`. No engine change, no probe arm - just the two renders:

    document                  source          Google
    401_trifold_brochure      1 p, 24 lines   2 p, 21 + 1 lines   (page 2 is one BLANK paragraph)
    370_offer_letter          1 p, 37 lines   2 p, 37 + 1 lines   (page 2 is "Director - Human Resources")
    360_restaurant_menu       1 p, 69 lines   2 p, 70 + 3 lines

Each page is over by roughly **one line**, not by a structural error: no page loses content, nothing
rewraps into a different shape, and the spilled page carries one to three lines. That is the same
signature addendum 3 found on `363_warranty_card` by a different route, and it says the class is not
"an element is too tall" - it is "every line costs Google slightly more than the engine charged, and
the page had less than one line of slack".

It also says the fix does not have to be big. A page over by one line is exactly the case
`shaveLastGap` / `shaveFootRow` exist for; what is missing is that the engine's model never decides
the page is over. Two falsifiable next steps, both cheap, neither needing a new construct:

1. For a page that mixes `w:lineRule="auto"` and `exact` flow paragraphs, charge
   `1.18 x size - hairline` for the exact ones as well and see whether `writtenTw + googleExtraTw`
   crosses `pageBudgetTw` and the existing rewrite fires (addendum 3).
2. If it still does not cross, the residue is small enough that shaving the last paragraph's `before`
   by the Google line excess is the whole fix - and on `401_trifold_brochure` the last flow element is
   a BLANK paragraph, which carries no advance at all, so shaving it cannot move any x. That is the
   decoupling the tab run could not have.

Measure the page count on these four documents before and after any such change:
`401_trifold_brochure`, `370_offer_letter`, `360_restaurant_menu`, `363_warranty_card`.
