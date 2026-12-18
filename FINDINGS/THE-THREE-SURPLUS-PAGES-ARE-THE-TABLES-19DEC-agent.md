# The three surplus pages on 041122 are the tables, not the line boxes

**Measured 19 Dec 2026**, slot 00:22 IST. Tree `80c0639cb`, engine `4c4ab5349244b4f2`.
Every number below came from a Google render through the documented Drive route
(`probe-docx.sh` -> publish on `probe-docx` branch -> `GOOGLEDRIVE_UPLOAD_FROM_URL` ->
`GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` pdf -> PyMuPDF page count), one Drive document
per arm, nothing deleted, nothing written to the Drive root.

---

## Why this file exists

Three runs have now attacked the same three Google page-count refusals. Each one measured
arms on the **paragraph** population: paragraph marks (`w:sz` on the empty in-cell fillers),
a real run in those fillers, and the declared `w:line` of the tail paragraphs. All three were
inert, and the 18 Dec run closed with the conclusion that what is left is *"a construct that
changes how many lines Google lays, not how tall each one is."*

That conclusion is right about the construct but it pointed the next run at the wrong
population. This run measured the **tables** instead, and the tables are the whole defect.

---

## The baseline, re-measured rather than quoted

    $ bash tools/p2w-bench/probe-docx.sh 041122-Account_Opening_Form \
        --docx /scratch/work/p2w/out/041122-Account_Opening_Form.docx
      01_page_count                source=9        render=12

The store's 12 is reproduced from the corpus `.docx` itself (`docxml eb49bacc…`), so the
control is sound and every arm below is measured against a number this run produced.

LibreOffice on the identical file, this pod's `soffice`, renders **9** pages with the source's
own word counts per page (602 / 545 / 819 / 569 / 1808 / 1635 / 993 / 579 / 350). The file is
correct for a renderer that honours `lineRule="exact"`. The defect is Google-only, as the
store says.

---

## The arms, and the number each produced

| arm | change | Google pages | verdict |
|---|---|---|---|
| A | none - HEAD, control | **12** | baseline reproduced |
| B | remove 2581 of 2653 `wp:anchor` shapes (97 %) | **12** | Google does **not** charge per anchored shape |
| C | all 88 `trHeight hRule="atLeast"` -> `"exact"` | **12** | Google **ignores** `hRule="exact"` and grows the row to its content |
| D | remove all 88 `cantSplit` | **12** | an unsplittable row is not what displaces the page |
| E | `-Dp2w.pitchinline=1` through the full post-merge path | **17** | refuted, and much worse |
| F | delete all 26 tables | **9** | **the three surplus pages are the tables** |
| G | zero `w:before` on all 485 cell paragraphs | **11** | one of the three pages is cell `before` |

Arm B is the one that clears the previous run's own next step. It hypothesised the anchored
shapes cost the page. 97 % of them removed moved the count by zero.

Arm F is the localisation. With the 26 tables gone and **nothing else touched**, Google renders
exactly the source's 9 pages. Nothing in the paragraph population, the line boxes, the carriers
or the shapes is producing a surplus sheet on its own.

Arm G is the first arm in four runs that moved this document's number at all: 12 -> 11.

---

## What the tables are

    tables 26   rows 88   cantSplit 88/88
    trHeight hRule: {'atLeast': 88}      declared: min 10.0  p50 16.0  max 231.5  sum 1961.3 pt
    paragraphs per cell: {1: 615, 2: 8, 3: 5, 4: 1, 6: 1, 8: 1, 17: 1}
    cell paragraph spacing: ('1','exact') 568, ('24','exact') 66, ('200','exact') 32, ...
    cell paragraph w:before: p50 8.2 pt, p90 11.3 pt, max 27.4 pt, sum 4461.1 pt
    cell run size: 1.0 pt on all 485

So a cell holds one 1 pt paragraph, written with a **collapsed** line box (`w:line="1"
lineRule="exact"`, 0.05 pt) and carrying the page's absolute offset in `w:before` - a median of
8.2 pt of it per cell, 4461 pt across the table. LibreOffice honours `exact`, so it lays that
paragraph at `before + 0.05` pt and the row comes out at the declared height. Google ignores
`exact`, lays its own box (~1.28 x the 1 pt run) **and charges `before` on top**, so the row is
`before + 1.28` where the writer declared `before + 0.05`.

That is the same defect `merge-baseline-paragraphs.py` was written for - the docstring states it
for body paragraphs, "Google Docs does not implement `exact`. It lays every paragraph at its own
line box" - but that tool walks **body-level `<w:p>` only**. The cell population was never
folded, and on this document the cells are where the height is.

---

## What this does NOT yet do

No refusal is cleared. The row stays OPEN.

12 -> 11 is not 9, so the remaining two pages are not the cell `before`. Arms C and F together
say what they must be: Google grows each row to its content height, and `hRule="exact"` cannot
stop it, so the fix has to make the **content** shorter rather than the declaration stricter.
The candidates that survive, in the order they should be measured:

1. **Fold the cell population.** Extend the `merge-baseline-paragraphs.py` walk into `<w:tc>`,
   so a cell with several same-baseline paragraphs becomes one. 615 of 681 cells hold a single
   paragraph, so this is small on this document - measure it before believing it.
2. **Move the cell's `before` out of the cell.** Arm G shows it is worth exactly one page. The
   open question is whether it can be moved rather than dropped, so the text keeps its place:
   the row's own height is the carrier, and `w:vAlign` may be the construct that puts the run
   back where the page drew it.
3. **The two tail segments.** Declared segment 7 is 836.5 pt of 841.9 and segment 8 is 800.1 of
   841.9 under the LO model. They are 99 % and 95 % full, so they spill on any growth at all.
   Nothing in the cell population fixes a segment that has no room; the writer's own page model
   is what decides where the break goes.

---

## The number to hold the next run to

`041122-Account_Opening_Form` renders **12** pages in Google and **9** in LibreOffice on tree
`80c0639cb`. Removing the tables gives **9**. Until a change reproduces 9 **with the tables in**,
the row is not closed and this document is not clean.

`Account_Opening_Form_Fillable_filled` carries a byte-identical census at the same 12 vs 9
(143/5/0, 125/142/665, 0/1/15 words/drawings/images on the three extra sheets) - whatever closes
one closes the other. `Prakashan_Print_Fidelity_Handbook` is 11 vs 10 and is a different
document; it was not measured this run.

---

## One more thing this run established, and it is a trap

A fresh `ConvertOne` or `ConvertAll` run on this PDF produces **582** paragraphs and
`docxml 15b405aa`; the corpus produces **403** and `docxml eb49bacc`. The difference is
`corpus-convert.py`'s two post-passes, `_merge_carriers()` and `_merge_baselines()`
(`corpus-convert.py:471-472`, `:812-813`).

**A `.docx` built by calling the engine directly is not the corpus document**, and measuring it
in Google measures a document the pipeline never ships. This run made exactly that mistake on its
first probe and read 14 pages for a document that renders 12. Every arm above was re-measured
through the post-merged file. A run that probes a raw `ConvertOne` output will report a refusal
that does not exist, or miss one that does.

---

## The size of the excess, measured off both renders

The rule spacing of the 24-row Annexure table on page 7, read from the two PDFs:

    Google  page 7: 23 rules, row gaps 18.0 18.0 18.0 18.0 18.0 18.0 19.0 18.0 ...  last rule 605.5
    LibreOffice page 7: 25 rules, row gaps 17.4 17.6 17.6 17.6 17.4 17.7 17.6 17.2 ...  last rule 794.4

Google lays every row **~0.4-0.6 pt taller** than LibreOffice, and page 7 therefore ends 190 pt
higher up - it holds two fewer rows and the rest of the table is pushed to the next sheet.

0.4 pt a row is nothing on its own. It is decisive here because declared segment 7 is 836.5 pt
of 841.9 (99.4 % full) and segment 8 is 800.1 of 841.9 (95.0 %). A 3 % row excess is ~44 pt over
the document's 88 rows, and it lands on the two segments that have 5.4 pt and 41.8 pt of room.
That is the remaining two pages: not a construct, an accumulation, on pages the writer filled to
the last point.

This is why the next fix must **make the content shorter**, not declare the row stricter. Arms C
and H already proved `hRule="exact"` is ignored; arms D and G prove `cantSplit` and cell margins
are not it. The one lever left with a measured effect is the cell population (arm G, 12 -> 11),
and the two candidate ways to take the rest are written in "What this does NOT yet do" above.

---

## The staircase, and the first arm that cleared two pages

A second agent answered "why is each row 0.4 pt taller" from the writer's own code. The engine
already knows the law - `DocxWriter:109`:

    private static int laidTw(int declaredTw) {
        return (Math.round(declaredTw / 15f) + 1) * 15;

Google lays a declared `w:trHeight` at the next 0.75 pt lattice point **plus one pixel**, so
`laidTw(d) - d > 0` for every `d` and **Google never lays a row at or below its declaration**.
On the 24-row Annexure table the rows declare 344-348 tw; every one lays at 360 tw = 18.00 pt,
which is exactly the 18.0 pt gap measured off the render.

Whole document: declared 1,961.30 pt, laid 2,024.25 pt, **+62.95 pt over 88 rows** - against
47.2 pt of room on the two segments that are 99.4 % and 95.0 % full.

### Arms measured against that

| arm | change | Google pages |
|---|---|---|
| I | every `trHeight` `v` -> `15*floor(v/15) - 8` (declare 8 tw under the lattice point) | **12 -> 10** |
| J | one bucket lower, `15*floor(v/15) - 15` | **10** (saturated) |
| K | arm I + arm G (cell `w:before` zeroed) | **10** (arm I alone) |

Arm I is the first change in four runs to clear **more than one** surplus page on this document.
Declared total 1,961.3 -> 1,902.0 pt, and Google renders 10.

Arm J says the gain saturates: pushing a further bucket buys nothing, which is what the model
predicts - once the declaration is under the lattice point the row lays there, and going lower
only risks the row being grown back to its content.

Arm K says the last page is neither the row height nor the cell `before`. With the tables gone
Google renders 9 (arm F) and with them present but the rows on the lattice it renders 10, so
**one page is still inside the table and is not either of the two levers measured so far.**

### What the next run should do

1. Land the lattice rule in the writer at `DocxWriter:9560` / `:9643-9646`, where the flat
   `rowHeightTw = max(...)` and the flat `-= ROW_RUNG_UNDER_TW` (10 tw, and only for tables of
   `ROW_RUNG_MAX_ROWS = 10` rows or fewer - which is why the 24-row Annexure never got it).
   Blast radius: 152 of 244 corpus documents carry a top-level table (308 tables, 2,425 rows);
   the other 92 cannot reach the code. The Google leg must be measured through Drive, because
   `regress.py --check` gates on a soffice render and this construct has moved the two renderers
   in opposite directions before.
2. Find the last page. It is inside the table, it is not `trHeight`, it is not cell `w:before`,
   it is not `hRule="exact"`, not `cantSplit`, not cell margins, and not the anchored shapes.
   The one cell holding 17 paragraphs is the first place to look.
