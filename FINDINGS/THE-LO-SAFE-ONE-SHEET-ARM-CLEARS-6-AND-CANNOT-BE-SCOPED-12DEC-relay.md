# The LO-safe one-sheet arm clears 6 Google refusals and cannot be scoped away from one document

**12 Dec 2026 · relay slot · STAGE A · attempt on `00_page_count` (28th) · engine reverted**

## What was built

The 12 Dec 04:24 run left the one-sheet auto arm unlandable for one reason: it cleared 10 Google
refusals and cost `300_prescription_rx` its LibreOffice page (1 -> 2). This run took the arm apart
and asked where that page goes.

The construct is `spacing()` in `DocxWriter.java`. The auto form writes
`w:line="240" w:lineRule="auto"` with `before' = before + line - 1.15 em`, floored at zero. The
floor is the whole problem: when a paragraph's own pitch (`before + line`) is under one box, the
auto form writes `before=0` and a full box, and a reader that honours `lineRule="auto"` lays
`max(line, its own natural box)`. A page drawn at an 11.6 pt pitch is laid at LibreOffice's ~12.2 pt
natural, and grows. Google gains nothing there - it is already at its own 1.18 em floor.

So the arm was given a guard: **a pitch under one box keeps HEAD's exact bytes, byte for byte**.
Above one box the auto form is height-neutral for LibreOffice (it lays `before + line`, the pitch
the page drew) and takes ~11.5 pt of Google's overcharge off every line.

Four variants were built and each was converted, rendered through LibreOffice, and rendered through
Google Docs (Drive upload -> Google Doc -> PDF export -> page count):

| variant | arm scope | guard | LO | Google |
|:--|:--|:--|:--|:--|
| v3 | one-sheet, flow + cells | tight pitch -> exact | 19 same, 1 better, **0 worse** | 6 cleared, 13 same, **1 worse** |
| v5 | one-sheet, flow auto, cells guarded | cells only | **300 1 -> 2** | not run |
| v6 | one-sheet, off the pages the fit rewrite touches | flow + cells | **300 1 -> 2** | not run |
| v4 | one-sheet, off the rewrite's pages, model made truthful | flow + cells | **300 1 -> 2** | not run |

## Measured, v3, all 20 Google page-count refusals, same batch, same Drive folder

Google page count, HEAD build against the arm build, both rendered in this run:

```
320_balance_sheet_statutory                 2 -> 1   CLEARED
363_warranty_card                           2 -> 1   CLEARED
390_wide_data_appendix                      2 -> 1   CLEARED
bus-timetable-station-left-times-right      2 -> 1   CLEARED
price-list-2col-dense-right-aligned         2 -> 1   CLEARED
script-devanagari-heavy-08                  2 -> 1   CLEARED
newsletter-3col-header-footer               2 -> 3   WORSE
the other 13                                unchanged
```

LibreOffice page count, same 20, `soffice --headless --convert-to pdf`, PyMuPDF page count:

```
newspaper-2col-fullwidth-headline           2 -> 1   BETTER
300_prescription_rx                         1 -> 1   same (the guard holds it)
the other 18                                unchanged
```

## Why it still does not land, and why no scope saves it

`newsletter-3col-header-footer` is one page in the source, two in HEAD, three under the guard. The
guard is what does it: HEAD's own page-fit rewrite had already written the auto form on 103 of that
page's paragraphs, 25 of them at a pitch under one box, and the guard reverts exactly those 25 to
`exact` - which charges Google `before + 1.18 em` again. The document pays 25 lines of overcharge.

Removing the guard on rewritten pages (v6) fixes newsletter and breaks `300`: the same 25-line
mechanism, running the other way, is what keeps 300 at one LibreOffice page. v5 guards cells only
and 300 still breaks, so the tight paragraphs that cost it the page are not only its cell lines.
v4 additionally made the writer's own Google model truthful (a paragraph the arm already fixes adds
no `googleExtraTw`), and that **enabled** the cell-gap shave on 300 and then the page rewrite, which
writes the construct over the whole page and costs the same LO page.

The trade is per paragraph and it is fundamental: for a pitch under one box, Google is at its floor
and cannot be helped, while LibreOffice is pulled up to its natural box. A paragraph in that state
either pays for Google (auto) or keeps its LibreOffice page (exact). No predicate over the document
separates newsletter from 300 - both are one-sheet, both have tight flow and tight cell paragraphs,
both are dense. **The arm needs a page-level LibreOffice height budget to land: apply auto to tight
paragraphs only where the page's written height plus `sum(max(0, box - pitch))` still fits the
sheet.** That is the next arm, and it is a measurement the writer already has most of the terms for
(`writtenTw`, `pageBudgetTw`, `googleLineTw`).

The engine is reverted, the tree is HEAD (`30b5fab92ee3657c`), the corpus is reconverted against it,
and `regress.py --check` prints **PASS** (both formats, no document worse, google-safe clean).

## A second defect found while measuring: the store describes bytes the tree no longer produces

Four of the twenty `.docx` in the warm corpus cache are not what the tree's engine produces now, and
the stamp says `WARM`:

```
041122-Account_Opening_Form         cache 3,989,066 bytes   fresh build 4,027,730
Account_Opening_Form_Fillable_filled cache 4,006,308        fresh build 4,045,404
401_trifold_brochure                cache 80,642             fresh build 81,506
newspaper-2col-fullwidth-headline   cache 37,363             fresh build 37,579
```

and the Google verdicts carried the same engine hash, so nothing re-measured them. Rendered through
Drive, the bytes the tree actually produces give:

```
041122-Account_Opening_Form         store 12 pages -> 14 pages on the tree's bytes
Account_Opening_Form_Fillable_filled store 12       -> 14
Prakashan_Print_Fidelity_Handbook   store 13        -> 19   (docx byte-identical to the tree's build)
```

`Prakashan` is the sharpest case: the cache `.docx` is **byte-identical** to a fresh build, the
verdict said 13, and Google renders those exact bytes at 19 today. Either the docx was rebuilt
between the measurement and now, or Google's layout for the same bytes is not stable across runs.
Both are worth a run of their own, because every page-count decision rests on that number.

This run re-scored all 20 from renders of the tree's own bytes, so the store now describes the
tree: refused stays 20, and three of them are further from their source than the table said.
