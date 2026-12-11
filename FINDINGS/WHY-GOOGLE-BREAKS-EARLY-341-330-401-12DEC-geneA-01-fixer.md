# Three refusals that are not height overruns: what starts Google's second page

**12 Dec 2026, fixer run. XML and exported-render analysis of the three single-sheet refusals that the
auto line box did not clear and that break with most of the sheet unused.**

Context: `FINDINGS/AUTO-LINE-BOX-CLEARS-10-OF-23-AND-REGRESSES-3-12DEC-ExplA-01-fixer.md` measured all 23 Google
page-count refusals. These three are not in the ten that cleared, and their exports show Google
breaking early rather than running long — which is why no `lineRule` change moved them.

    doc                       source                        Google page 1            Google page 2
    341_shipping_manifest     1 page, ink 4.1 .. 576.7 pt    ink 2.5 .. 467.8 pt      32 words, 18.6 pt
    330_cad_drawing_sheet     1 page, ink 23.2 .. 582.6 pt   ink 24.0 .. 586.1 pt     17 words, x 546-710
    401_trifold_brochure      1 page, ink 51.6 .. 543.6 pt   ink 61.7 .. 300.8 pt     EMPTY

None of the three contains a `w:br w:type="page"` or a `pageBreakBefore` (counted: 0 and 0 in all three).

| document | mechanism | confidence |
|---|---|---|
| `341_shipping_manifest` | 25 manifest rows render at **16.28 pt instead of the declared 13.0 pt** — Google ignores the 0.45 pt `w:line="9" w:lineRule="exact"` cell line height and adds ≈8.03 pt a row — pushing the table bottom to 467.5 pt. The next paragraph's `w:before="3767"` (**188.35 pt**) then exceeds the **127.8 pt** left on the sheet, so it and its neighbour become page 2 with the gap discarded (its first line lands at y −1.2). | high |
| `330_cad_drawing_sheet` | The right-hand block is a `cantSplit` table at `w:tblInd="10840"` (542 pt) — not a frame and not a text box. The spacer chain plus the same row inflation puts its first row at y 551.5, so only 2 of its 8 rows fit and the remaining 6 (17 words) spill past the 8.8 pt left below the last rule at 586.5 pt. | high |
| `401_trifold_brochure` | Page 2 is not text: it is the single **empty trailing paragraph** (`w:line="1" exact`, `w:before="0"`) whose 21 `behindDoc` / `wrapNone` / `page`-relative anchors include a full-sheet box (`cy="7560000"` EMU = 595.3 pt). The break sits between the table (ends y 301.8, ~293 pt free) and that paragraph. | high that the paragraph is page 2; medium on the trigger |

## What this changes

**Two of the three share one cause, and it is the same defect the `auto` construct was built for, seen
from the other side.** `341` and `330` are both "the row is taller in Google than the engine declared":
a cell line box written as `w:line="9" w:lineRule="exact"` is not honoured by Google, so every row in a
dense table grows by ~8 pt, and the page runs out of sheet in the middle of a table that cannot split.
That is a **table-row height** defect, not a flow-line defect, which is exactly why `autoflow` (flow
only, cells exact) did not clear either of them and why `auto` (flow *and* cells) did not either — the
cell box is written by the row path, and `spacing()`'s auto branch shrinks `w:line` to the pitch when
the before floors at zero, which for a 0.45 pt hairline is still ~0.45 pt.

**`401` is a different thing and it is the cheapest of the three to confirm.** An empty trailing
paragraph carrying 21 page-relative anchors, one of them a full-sheet background box, is what Google
lays as page 2. The confirming experiment is one export: add a single text character to that trailing
paragraph, or move its anchors onto the last paragraph that carries text, and re-measure. If the page
count goes to 1, the rule is general — **an anchor-only trailing paragraph must not exist**, because
Google gives it a page of its own — and it is a writer-side change with no construct risk at all.

## What to measure next, in this order

1. `401`: the one-character / anchor-move experiment above. One upload, one page count. If it clears,
   look for every corpus document whose last body paragraph carries drawings and no text.
2. `341` and `330`: measure what Google charges a `w:line="9" w:lineRule="exact"` cell line box, the
   way `GOOGLE_LINE_EM` was measured for flow lines (a one-row probe, seven heights). The engine's
   own model says 0.45 pt; the row evidence above says Google charges ≈8 pt more than the engine
   believes. Until that number is measured directly, the row-height arm is a hypothesis with two
   documents of support, not a construct.
3. Do **not** re-run the `lineRule` arms on these three. They were measured: 2 pages before and 2
   pages after, under `auto`, `autoflow` and `autoEm=1.28` alike.

## Attribution

The XML/render analysis in the table is a sub-agent's read of the three `.docx` and the three exported
Google PDFs from this run; the page-count and ink measurements above it are this run's own, from
`gmeasure.py`. The sub-agent disclosed two residuals it could not close: Google's per-paragraph
line-height rounding in `330` cannot be reproduced exactly from the XML (measured flow reaches 586.5 pt
where the nominal `w:before`/`w:line` sums reach ≈448 pt), and for `401` the table's true bottom is
unobservable because all six `w:tblBorders` are `w:val="none"` — which is why the `401` trigger is
medium confidence and the experiment in step 1 is named rather than the fix asserted.

## Addendum, same run: the trailing-paragraph arm for `401` is refuted, twice

The section above names an anchor-only trailing paragraph as `401`'s page 2 and says the confirming
experiment is one export. It was run, twice, and the answer is no:

| arm | what changed | Google page count | Google page 1 ink | Google page 2 |
|:--|:--|--:|:--|:--|
| base | nothing | 2 | 61.7 .. 300.8 pt | EMPTY |
| **+ a space in the trailing paragraph** | the paragraph now carries text | **2** | 74.0 .. 350.4 pt | **EMPTY** |
| **trailing paragraph deleted outright** | the paragraph is gone | **2** | 74.0 .. 350.4 pt | **EMPTY** |

The last two arms produce **byte-identical geometry**. Deleting the trailing paragraph and giving it a
character change nothing at all, which means that paragraph is not what Google lays on page 2 — and an
empty page 2 survives both.

**What that leaves is the table.** The flow table ends at y 301.8 with ~293 pt of sheet still free, the
break sits at the table's edge, and page 2 renders nothing because all six `w:tblBorders` are
`w:val="none"` — an empty-looking sheet can still be a sheet of table rows. Read together with `341`
and `330`, whose mechanisms are already row inflation (a `w:line="9" w:lineRule="exact"` cell box that
Google does not honour, ≈8 pt a row), **all three of these refusals are one class: the table row is
taller in Google than the engine declared, and the overflow lands on the next sheet.** For `401` the
overflowing rows carry no text and no borders, which is why its page 2 looks empty.

That makes the next measurement one, not three: **what does Google charge a cell line box written
`w:line="9" w:lineRule="exact"`?** A one-row probe at seven heights, the way `GOOGLE_LINE_EM` was
measured for flow lines. Until that number exists, the row-height arm is a hypothesis with three
documents of support and no construct.

Two arms are now closed and must not be re-run on this class: the flow `lineRule` construct (measured
on all 23, above) and the trailing-anchor-paragraph account for `401` (measured twice, above).
