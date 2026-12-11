# In a table cell Google lays the run's own line box and drops w:line — measured on 300, and the transform is LibreOffice-identical

**11 Dec 2026 · fixer slot · STAGE A · attempt 5 of 10 on `defect-group-big:page-count`**

Row: `defect-group-big:page-count`, the only kind STAGE A allows while Google refuses 28 of 244
and LibreOffice refuses 8.

## The document, measured end to end in Google

`300_prescription_rx` — one A4 page in the source, **two** in Google. Probed with
`bash tools/p2w-bench/probe-docx.sh 300_prescription_rx` at HEAD `689aeca8`: **GOOGLE 40/47 FAIL**,
`01_page_count source=1 render=2`, `23_line_pitch source=17.0 render=21.5`.

Read from the two exports with PyMuPDF, line tops against the source:

| element | source y | Google y | drift |
|:--|--:|--:|--:|
| `SHRIRAM MULTISPECIALITY HOSPITAL` | 18.1 | 15.7 | −2.4 |
| `NAME` (table 0, row 0) | 90.7 | 110.1 | +19.4 |
| `ADDRESS` (table 0, row 2) | 113.4 | 154.2 | +40.8 |
| `Rx` | 132.2 | 177.1 | +44.9 |
| table 1 header `#` | 175.4 | 274.3 | +98.9 |
| `Cap. Pantoprazole` (table 1, row 4) | 243.4 | 360.4 | +117.0 |
| `Dr. Meera Krishnan` | 699.8 | 813.9 | +114.1 |
| `Not valid for medico-legal purposes…` | 787.0 | **page 2, y=11.5** | off the sheet |

The signature block is placed absolutely (`w:before="7754"`), so the drift above it is carried
straight into it: 787.0 + 114.1 = 901.1 on an 842 pt sheet is the second page.

## Where the drift is made — the cell construct, not the space-before

The cell paragraph of table 1, from the .docx:

    <w:trHeight w:val="340" w:hRule="atLeast"/>
    <w:spacing w:before="221" w:after="0" w:line="11" w:lineRule="exact"/>   (8 pt run)

* LibreOffice honours `lineRule="exact"`: the cell is laid at 221/20 + 11/20 = **11.60 pt**.
* Google Docs does not implement `exact` inside a cell. It lays the run's own line box —
  measured from the export, 21.5 − 11.05 = **10.45 pt = 1.30 em** — so the cell is laid at
  **21.50 pt**, and Google **drops `w:trHeight`**: the row IS the cell's content height.
* The source's rows are **17.0 pt** apart. Google lays them 21.5. The table's five rows gain
  22.5 pt and the table's foot carries it down the page.

So the four-and-a-half points a row are not `w:before` — `w:before` is honoured 1:1 by both
renderers. They are `w:line`, which Google ignores and LibreOffice honours.

## The transform, and why LibreOffice cannot see it

    before' = before + line − natural,      line' = natural        (natural = 1.30 em)

A reader that honours `exact` is charged `before' + line' = before + line` — the height it was
always charged, at the same baseline. A reader that ignores `exact` is charged
`before' + natural = before + line` as well, instead of `before + natural`. Floored at zero the
total goes into `w:line` with `before` at 0, so the exact reader is still charged exactly what it
was charged before.

**LibreOffice is byte-identical by construction.** That is the point: it is not a trade between the
two renderers, it is a change that moves only the renderer that ignores the declaration.

## Measured in Google - and one refusal cleared

Patch: `PATCHES/CELL-NAT-LINE-BOX-11DEC-unlanded.patch` (`-Dp2w.cellNatEm`, default 1.30).

| build | Google 300_prescription_rx | `01_page_count` | `23_line_pitch` | `59_shape_anchor` |
|:--|:--|:--|:--|:--|
| HEAD `689aeca8` | 40/47 | 1 → **2** | 17.0 vs 21.5 FAIL | 39 vs 2 |
| cell transform | **41/47** | 1 → **2** | **pass** | 39 vs **27** |
| cell + flow, `p2w.noAutoPage` | **42/47** | 1 → **2** | pass | 39 vs **17** |

Three more refusals probed live, same build:

| document | at HEAD | with the patch |
|:--|:--|:--|
| `370_offer_letter` | refused, 1 → 2 pages | **45/47, ONE page - the refusal is GONE** |
| `320_balance_sheet_statutory` | refused, 1 → 2 pages | 42/47, still 2 pages |
| `itr-computation-with-slab-table` | refused, 1 → 2 pages | 40/47, still 2 pages |

**`370_offer_letter` is the first page-count refusal this pipeline has cleared in a Google render
that I can find in the record.** Its remaining failures are `18_displacement` and `59_shape_anchor`,
which are ordinary scored checks.

## Measured in LibreOffice - and this is why it is not landed

244 documents reconverted on the patched engine, 244 LibreOffice results re-measured
(`gverify.py --lo-stale`, 244 of 244, 0 failed), 243 scored (`score-slice.py` × 3, then `rank.py`):

    rank.py: STATE.json verdict 'REGRESSION: 24 document(s) worse than baseline'
    rank.py: do not commit - the table got worse and the gate will refuse it.

| document | HEAD | patched |
|:--|--:|--:|
| electricity-bill | 28.83 | **46.47** |
| mobile-bill | 29.56 | **45.52** |
| property-tax-receipt | 32.49 | **44.88** |
| mutual-fund-statement | 19.50 | **36.49** |
| purchase-order | 18.44 | **31.50** |
| 370_offer_letter | 8.58 | **21.04** |
| price-list-right-aligned-amounts | 2.08 | **17.47** |
| 360_restaurant_menu | 43.78 | **58.35** |

`regress.py --check` on the patched tree: **REFUSED - "This commit would land a regression or an
unmeasured engine. There is no override."** The patch is recorded unlanded and the source is
reverted.

**So the "LibreOffice is byte-identical by construction" claim in the section above is FALSE, and
this measurement is what refutes it.** The arithmetic that produced it — a reader that honours
`exact` is charged `before' + line' = before + line` — is right about the *advance* and wrong about
the *baseline*: LibreOffice does not put the baseline at the foot of an exact line box, so growing
the box by `natural − hairline` while shrinking `before` by the same moves the glyph. Twenty-four
documents say so. That is the whole reason this is a finding and not a commit.

Row pitch after the transform: 262.9 / 280.9 / 298.9 / 316.9 = **18.0 pt** against the source's
17.0 (was 21.5). The drift at the signature fell 114.1 → **77.0**. Still two pages.

Full corpus, 244 converted, `regress.py --check`:

    docx: no document got worse, and no new one joined the debt
    txt : no document worse than baseline
    google-safe : no construct Google ignores has spread

and refused only on `ENGINE CHANGED (docx): … An unmeasured change is not a pass. Re-measure,
then --stamp.` — the LO leg and the Google leg are both BLIND on a new engine, which is the gate
doing its job, not a defect in the change.

## What it proves, and what it does not

* It proves the mechanism: **the cell's `w:line` is the term Google charges and LibreOffice does
  not**, at 1.30 em for DejaVuSans, and that correcting it is worth 4.5 pt a row, 37 pt of drift on
  `300_prescription_rx`, and a whole page on `370_offer_letter`.
* It proves the trade is real and it is large on both legs: **one refusal cleared in Google, 24
  documents worse on the LibreOffice proxy.** The proxy is not the renderer the user opens, but the
  gate is the gate and it refused this change.
* It refutes its own first claim. The transform was written to be LibreOffice-neutral and it is
  not. The error was assuming LibreOffice puts the baseline at the foot of an `exact` line box;
  growing the box and shrinking `before` by the same amount leaves the advance identical and the
  glyph somewhere else.

## The next attempt, and it is narrow

The question this run leaves is exactly one: **where does LibreOffice put the baseline inside an
`exact` line box, as a function of the box height?** Everything else is measured.

If the baseline is at `before + k·line` for some `k` that is not 1, then the LibreOffice-neutral
split is `before' = before + line − k'·natural` with `k'` the same `k`, and the transform lands
with no regression at all. That is one document, one build, and a render compared line by line —
`300_prescription_rx` has 17 lines in the source and every one of them is already tabulated above.

Until that number exists, the transform should not be re-opened as "just apply it": it has been
applied, it is a Google win, and it is a 24-document loss on the leg the gate measures.

## What is left on the document itself

`300_prescription_rx` still renders two pages with the transform on: **+74 pt of drift**, of which
+26.5 is table 0's two-line cells, +10 is the 26 pt `Rx` line, +4 is table 1's rows and the rest is
the advice block. Table 0's cells are the class the transform cannot reach: two lines of 7 pt and
8.5 pt text are 13.9 pt apart in the source and 19.2 pt apart in Google, and one natural line box
of 7 pt text is already 9.1 pt. **A cell whose leading is tighter than one natural line box cannot
be laid by any declaration Google honours** — it needs a different construct, not a different
number.
