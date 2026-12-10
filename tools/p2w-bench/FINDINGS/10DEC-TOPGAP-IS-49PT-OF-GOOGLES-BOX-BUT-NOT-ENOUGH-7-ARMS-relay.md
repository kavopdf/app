# The folded top margin is 49.75 pt of Google's box, and Google does charge the first gap

**10 Dec, relay/fixer, engine `7691733082f4f389`.** Row `page-count:30_mixed_font_sizes_one_baseline_txtpos`.
Everything below is measured through Google's own renderer (upload -> Google Doc -> export PDF ->
page count), one variable at a time, on the .docx bytes. Nothing here is a model.

## The document

`30_mixed_font_sizes_one_baseline_txtpos`: source 1 page, Google 2 pages, LibreOffice 1 page,
`share5 7.13`, `max_pt 4.8`, text recall 100 %. The extra page carries **11 words and 1 drawing** -
the 11 words are the page footer (`SVIT • Admission notification 2025-26 • Kengeri Campus` +
`Page 1`), which the engine writes as a **body paragraph** with `w:before="4414"` (220.7 pt).
The document is not broken anywhere else: this is the whole defect.

## What the engine says about the page

    ConvertOne -Dp2w.debugFlow=1
    AUTOPAGE exact=16071 google=21357 extra=5286 budget=16836 auto=14756
    FLOW page=1 flowTw=16131 budgetTw=16836 overTw=-705 needTw=16131 writtenTw=14756

The scoped auto-page rewrite **fires** on this page and the emitted bytes are unchanged
(`word/document.xml` byte-identical to `out/`). So the one construct that exists for this class
runs here and does nothing.

## The seven arms, and what each one proves

`pgMar/@w:top` and the first paragraph's `w:before` are the same 995 twips today, and the engine
moved it into the margin (`foldTopGapIntoMargin`). The premise for that move, in the method's own
doc comment, is *"Google Docs does not charge a w:before on the first paragraph of the body"*.

| arm | `w:top` | p0 `w:before` | footer `w:before` | LibreOffice | Google |
|---|---|---|---|---|---|
| A (today) | 995 | 0 | 4414 | 1 page, p0 y=51.0, foot y=797.7 | **2 pages** |
| C | 0 | 0 | 4414 | 1 page, p0 y=1.3, foot y=747.9 | **1 page** |
| B | 0 | 995 | 4414 | 1 page, p0 y=51.0, foot y=797.7 | **2 pages** |
| E | 0 | 995 | 4214 (−10 pt) | 1 page, foot y=787.7 | **2 pages** |
| S300 | 0 | 995 | 4114 (−15 pt) | 1 page | **1 page** |
| S500 | 0 | 995 | 3914 (−25 pt) | 1 page | **1 page** |
| S700 | 0 | 995 | 3714 (−35 pt) | 1 page | **1 page** |
| S900 | 0 | 995 | 3514 (−45 pt) | 1 page | **1 page** |

**C against B is the premise, tested.** Same file, one number different. With `w:before="0"` Google
puts `SRI VINAYAKA INSTITUTE OF TECHNOLOGY` at **y = 2.43**; with `w:before="995"` it puts the same
line at **y = 52.18**. The 49.75 pt is charged. The fold therefore bought nothing in Google and
cost the page 49.75 pt of the only box Google paginates in: with the gap in the margin the text
area is 792.15 pt of an 842 pt sheet, with the gap on the paragraph it is all 842 - which is the
box the source PDF itself used.

**B against C is the price of the gap.** B keeps every line where the source drew it and is still
2 pages, because the body now ends 49.75 pt lower and the footer's 220.7 pt gap no longer fits.
C is 1 page because the whole page sits 49.75 pt high - a fidelity loss, not a fix.

**B against S300 is the residual, and it is small.** B is over by less than 15 pt; a 15 pt shave of
the footer gap is the first arm that fits (E's 10 pt is not enough). Footer lands at 828.63 of 842.

## What this does NOT do

The engine change was built and measured on seven refused documents, not one:

    eq-matrix-05                   2 pages
    406_passport_mrz_page          2 pages
    script-devanagari-heavy-08     2 pages
    76_devanagari_table            2 pages
    80_gstin_pan_cin_ifsc_table    2 pages
    52_one_cm_margin_wide_body     2 pages
    30_mixed_font_sizes_one_baseline_txtpos  2 pages

**0 of 7 stopped refusing on the fold removal alone.** Removing the fold is necessary and not
sufficient: it recovers 49.75 pt (up to 79.5 pt on the widest folded margin in the corpus,
`eq-matrix-05` at 1649 twips) and the residual is Google's own line boxes, which are taller than
the ones the engine writes. How much taller, measured on the seven: the second sheet carries
**1 to 4 lines** on five of them, and `eq-matrix-05` carries 80 - a different defect, not a
marginal overflow.

## Two of the seven close with one more number: give the last gap back

Taking the **last body paragraph's `w:before` to 0** on top of the fold removal, measured the same
way:

| document | last gap given up | Google |
|---|---|---|
| `script-devanagari-heavy-08` | 358 twips (17.9 pt) | **2 pages -> 1 page** |
| `76_devanagari_table` | 400 twips of a 517 gap | still 2 pages |

So `script-devanagari-heavy-08` is closable today with two changes, and `30_mixed` is closable with
the same two (its footer gap is 4414 twips; 300 of them is the arm that fits). The other four are
not closable this way - their last gap is 0 already (`eq-matrix-05`, `80_gstin_pan_cin_ifsc_table`)
or is 18-27 pt where the overrun is 30 pt of three lines (`52_one_cm_margin_wide_body`).

**Why it is not in the patch.** A last-gap shave moves the last line up in LibreOffice too: on
`30_mixed` the footer goes from y=797.7 to 787.7, `max_pt` from 4.8 to ~20. That is the sanctioned
trade for a page-count document - but only while the document is *still recorded as refused*. To
land it honestly the tree's `benchmarks/gverify/*.json` must be re-measured in Google for every
document the shave touches, and 60 documents is 180 Drive calls this run could not make. Landing it
with the stale verdicts is exactly what `6fc88ecea` did and what `7fe79a039` had to revert.

## Where the residual comes from, named but not yet fixed

`DocxWriter.spacingTw()` / `flowTwOf()` sum `w:before` and `w:line` as twips. For
`w:lineRule="auto"`, `w:line` is a **multiple of single spacing, not a height**: `w:line="240"
w:lineRule="auto"` is 1.0 line, and on this document that is a 26 pt heading whose box is ~30 pt
while the sum charges 12 pt. Recomputed with `1.17 em` per auto line the same page measures
**17604 twips (880 pt)** against the 16071 (803 pt) the engine charges itself and the ~17000
(850 pt) Google actually lays. That is why `overTw` prints −705 on a page Google refuses: the page
budget is compared against a number that is not the page's height.

Any fix here changes the number the budget guard works to, which is why it is not in this commit:
it needs a full-corpus LibreOffice re-measure, and this run could not pay for it.

## The gate, for the record

`regress.py --check` on the fold-removal patch:

    lo-leg : BLIND - no LibreOffice result carries the engine in the tree
    docx   : no document got worse, and no new one joined the debt
    purchase-order, question-paper-marks-right-margin, report-2col-table-spanning-both-columns,
    salary-slip-corporate, salary-slip-factory-wages, script-bengali-02:
             w:before-first-para 1 now, the mark has 0 for this document
    REFUSED.

Two independent refusals, both correct: the LO leg is unmeasured on a new engine, and
`GOOGLE-SAFE-MARK.json` records `w:before-first-para` as a construct that must not appear. That ban
rests on the same premise arm C falsifies. Overturning it needs the construct measured at corpus
scale in Google, which is what the seven arms above start and do not finish.

The patch is the file next to this one, `10DEC-TOPGAP-NOT-A-MARGIN.patch`, committed with these
numbers and **not applied to main**. `git apply` it to reproduce every arm in the table above.

A branch was pushed and then removed: the post-commit gate undoes a commit that changes the engine
without a re-measured table, and it is right to - the branch would have pointed at `5fa5f2cbb` with
the patch in it, which reads as a landed change. The `.patch` file is the honest artefact.
