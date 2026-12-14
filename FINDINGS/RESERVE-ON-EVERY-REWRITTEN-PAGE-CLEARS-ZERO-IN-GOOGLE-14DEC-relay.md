# A 20 PT RESERVE ON EVERY REWRITTEN PAGE CLEARS ZERO GOOGLE REFUSALS, AND THE SHORTFALL IS NOT A CONSTANT

14 Dec 2026, relay slot (claimed 05:14 IST). Engine in the tree `a8562a56bb5e7cb3`, corpus
converted on it (244 of 244). STAGE A. Attempt 42 on `00_page_count`. Engine reverted.

## What was tried, and why

`DocxWriter` pays a 400-twip (20 pt) reserve on a rewritten page only when the rewrite itself still
overruns the sheet (`autoRewriteTw > pageBudgetTw`, `p2w.autoreserve`). A rewritten page that lands
*under* the sheet gets the ordinary 96-twip reserve, so nothing is shaved and the page is emitted as
the rewrite left it.

The arm: apply the 400-twip reserve to **every** page the rewrite touched, whether or not the rewrite
overruns. The argument for it is the code's own: every document the term can reach has a page whose
Google height overruns the paper, i.e. a page that already refuses.

One line:

    -            if (autoRewrote && "1".equals(System.getProperty("p2w.keepauto", "1"))
    -                    && autoRewriteTw > pageBudgetTw) {
    +            if (autoRewrote && "1".equals(System.getProperty("p2w.keepauto", "1"))) {

## Measured, both renderers, before and after

| | HEAD | arm |
|---|---:|---:|
| Google refusals, the 16 | 16 | **16** |
| LibreOffice refusals, the 4 that carry a page number | 4 | **3** |
| `word/document.xml` changed | - | **48 of 244** |

Google, all 16 rendered through Drive in this run (`gpage.py`, unique names, release
`p2w-arm14dec-0514`, suffix `armA`):

    041122 14 | 300 2 | 330 2 | 363 2 | 401 2 | 59_landscape 3 | Fillable 14 | Prakashan 19
    bus-timetable 2 | eq-matrix 2 | itr 2 | newsletter 2 | newspaper 2 | price-2col 2
    price-right 2 | script-devanagari 2

Every one is the HEAD page count. **Zero of 16 cleared.**

LibreOffice, all 244 converted and rendered with `soffice` in this run: one page-count change in the
whole corpus, `newsletter-3col-header-footer` 2 -> 1, so refusals 4 -> 3 (041122, Fillable,
newspaper and the three LO-only documents unchanged).

That trade is the one OWNERSHIP 5 forbids: 48 documents' bytes moved, 32 of them documents that do
not refuse, for zero Google pages. Reverted whole.

## The measurement worth keeping: the model's post-rewrite height against Google's

This run took the writer's own numbers for all 16 with `-Dp2w.debugBudget=1 -Dp2w.debugFlow=1`, and
set them beside the Google-rendered heights the 13 Dec `refusal-map.py` run measured. For the
thirteen single-sheet refusals the model is short of what Google lays by:

| document | model after rewrite | Google laid | short by | reserve needed |
|:--|--:|--:|--:|--:|
| 300_prescription_rx | 833.2 pt | 873.9 pt | **40.7 pt** | 814 tw |
| itr-computation-with-slab-table | 854.0 pt | 949.6 pt | 95.6 pt | 1912 tw |
| 330_cad_drawing_sheet | 587.3 pt | 728.2 pt | 140.9 pt | 2818 tw |
| script-devanagari-heavy-08 (no rewrite) | 775.4 pt | 925.6 pt | 150.2 pt | - |
| price-list-2col-dense-right-aligned | 761.5 pt | 977.9 pt | 216.4 pt | 4328 tw |
| price-list-right-aligned-amounts | 809.4 pt | 1041.0 pt | 231.6 pt | 4632 tw |
| bus-timetable-station-left-times-right | 696.8 pt | 956.4 pt | 259.6 pt | 5192 tw |
| 363_warranty_card | 823.2 pt | 1284.2 pt | 461.0 pt | 9220 tw |
| eq-matrix-05 | 416.2 pt | 1035.8 pt | 619.6 pt | 12392 tw |
| newspaper-2col-fullwidth-headline | 833.7 pt | 1661.7 pt | 828.0 pt | 16560 tw |
| 59_landscape_mixed_portrait (2 sheets) | 815.6 pt | 1697.4 pt | 881.8 pt | 17636 tw |

**The shortfall runs from 41 pt to 828 pt - a factor of twenty.** A reserve is a single number and
the shortfall is not; that is why 400 twips bought nothing on any document, and why the 2400-twip
sweep on 12 Dec cleared exactly two while moving 72 documents. The size is not the lever, and this
run's table is the arithmetic that says so.

Two mechanisms are visible in it and they are not the same defect:

* **The table pages are charged far too little.** `eq-matrix-05` is short by 620 pt on a page whose
  own model says 416 pt: `cellGrowTw` charges 3904 twips of growth where Google lays ~12 400. A
  cell's growth is charged as `cellLines * googleLineExcessTw(cellSz)`, and on a matrix the rows are
  laid by Google at a height the row model never asks for. No flow-level reserve reaches this.
* **`script-devanagari-heavy-08` never gets a rewrite at all.** written 12 791 + extra 2 717 =
  15 508 against a 16 836 budget, so the page test reads 1 328 twips of slack and leaves the page in
  the exact construct. Google lays 925.6 pt where the model charges 775.4. The Indic line box is
  1.555 em measured; the charge uses 1.18, and correcting that to the face's own ratio (14 Dec,
  earlier slot) still left it 425 twips short. **The 425 twips is the honest open number**: the
  prediction needs ~2 more charged lines on that page and nothing in the current model produces
  them.

## Falsification

This refutation is wrong if the arm's Google render is not the arm's bytes. It is: `gpage.py` uploads
`<stem>__armA` from release `p2w-arm14dec-0514`, which holds the 244 `.docx` built from the patched
tree, and resolves the export by that unique name. A second render of the same document in the same
run is not available, but 13 of the 16 reproduce the store exactly and 3 are the known unstable
forms (`041122`, `Fillable`, `Prakashan`).

The shortfall table is wrong if `refusal-map.py`'s Google heights were measured on different bytes.
They were measured 13 Dec on the tree's own build; the model numbers are from today's build of the
same tree (`a8562a56bb5e7cb3`), so the two describe the same document.

## What the next slot should do

Not another reserve, and not another constant. The two rows above are two different defects and each
has a number attached:

1. `eq-matrix-05` - measure what Google lays per table ROW on that document against what
   `cellGrowTw` charges for the row. The gap is 620 pt on one page and it is a row-height model, not
   a page reserve.
2. `script-devanagari-heavy-08` - the page test is 425 twips short of firing. Find the term that is
   missing rather than raising the Indic ratio until it fires.

## Two hypotheses this run refuted before spending a render on them

Both were candidates for "the missing term", and both are dead on a measurement of the bytes.

**(a) The Google line excess is charged on only one of the flow emitters.** It is not. On
`script-devanagari-heavy-08` the page has 33 paragraphs: 11 go through the block path that charges
`googleExtraTw` and 22 are `w:pStyle="TableText"` cells. The cells are charged, at
`cellExcessTw = cellLines * googleLineExcessTw(cellSz)` per ROW (the max across the row's cells,
which is what a row grows by), and `cellGrowTw` reads 1729 twips = 7 rows x 247 twips at 11 pt. The
charge is structurally complete; the model is short of Google for a different reason.

**(b) A cell with a single paragraph is charged nothing.** It is charged, on the `cps.size() < 2`
path, at line 9516. The `cps.size() >= 2` branch is a second, per-line form of the same term.

What is left, then, is the size of the term rather than its presence: `googleLineExcessTw(11)`
charges 247 twips (12.3 pt) a line where Google lays 11 x 1.555 = 17.1 pt on this document - 4.8 pt
a line, ~160 twips, ~30 lines. The 14 Dec per-face arm already moved that constant and was still
425 twips short of firing the page test, which is the number the next slot has to explain rather
than round up.
