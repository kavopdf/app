# 326_itr_computation: the ruled pass loses the 4x10 slab lattice at the word-cut guard in tableFromCells

27 Dec 2026 — agent finding. Nothing tracked was modified. Engine compiled from the clone into
`tools/engine-verify/out`; probes and the instrumented engine copy live under `/scratch/work/probe`
and `/scratch/work/instr` (outside the repo). Corpus = the 244 PDFs from `corpus-fetch.sh`.

## Answer in one line

The slab lattice IS found — a complete 4-column x 10-row, 40-cell grid, `colX=[28, 168, 228, 338, 440]`,
y 253..393 — and is then thrown away by one line:
**`PdfToWord.java:9087`**, the "word-cut" guard in `tableFromCells`, which does `return null` for the
whole table because three of the slab's label rows are drawn as ONE centred text run that straddles the
column rules at x=168 and x=228 (`cellL='T'`, `cellR='ax before cess'`).

## 1. Where it is lost (measured)

Page 1 of 326 draws 486 horizontal and 534 vertical rules (`RuleCollector`). The slab lattice is

* 20 horizontal rules — 10 distinct y's, topY 253, 267, ... 393, x 28..438, each drawn twice, all
  stroke `w=0.40 rgb=000000 a=1.00`. None is filtered by the length filter (`h[2]-h[1] >= 12f`, 9959):
  410 pt survives.
* 50 vertical rules — x = 28, 168, 228, 338, 438, one 14 pt segment per row band (253..267 ... 379..393),
  all `w=0.40`. None filtered by the 6 pt filter (9962).

The ruled pass on this page is **`findTables`** (`PdfToWord.java:9838`), called at **1438**;
`buildTables` at **1440** only runs `if (tables.isEmpty())`. findTables returns one table (the 9x3
schedule), so `buildTables` never runs for the slab at all. Traced inside findTables:

| step | measured on 326 page 1 |
|---|---|
| edges after `EDGE_MIN=3` filter, then `mergeEdges` | 36 edges (24 H, 12 V) |
| `edgesToIntersections` | 79 intersection points |
| `intersectionsToCells` | 49 cells |
| `cellsToTables` | 2 groups: n=27 (schedule) and **n=40 (slab, 10 rows x 4 cols)** |
| `tableFromCells(n=40)` | `ncol=4 nrow=10 filled=39 thresh=10` → passes the filled guard at **9075** |
| the word-cut guard at **9087** | `cellL='T' cellR='ax before cess'` → `return null` |

The rejected table's own rows, printed by an instrumented copy:

```
[Slab, Rate, Taxable amount, Tax]           [Up to 3,00,000, Nil, 3,00,000, 0]
[3,00,001 to 6,00,000, 5%, 3,00,000, 15,000] ... [Above 15,00,000, 30%, 1,07,000, 32,100]
[T, ax before cess, , 1,82,100]
[Health an, d education ce, ss @ 4%, 7,284]
[T, otal tax payabl, e, 1,89,384]        colX=[28, 168, 228, 338, 440]
```

So the geometry is right and only the *text* trips the guard: "Tax before cess", "Health and education
cess @ 4%" and "Total tax payable" are each one glyph run centred across the 28..338 span, crossing the
drawn rules at 168 and 228. Measured gap between the left cell's text right edge and the next cell's
text left edge at the 5 offending pairs: **0.0 pt** (`cellR=171.29 = cellX=171.29`, etc.).

### Second, latent loss point (also measured)

`buildTables` (`9950`) returns **0 tables** for this page, so even if `findTables` returned nothing and
1440 ran, the slab still would not appear. After the length filters it has 58 horizontal rules; the two
page-frame rules (topY 0 and 36, x 0..595.28) are the seed of group 0 and every other rule joins it
because `overlap >= shorter * 0.6f` (**9973**) — 430 vs 410 pt of extent gives overlap 410. Result:
**one group of 58 rules, left 0, right 595.3, top 0, bottom 781.9**. The vertical inclusion rule at
**10010** then needs `overlap >= 0.5 * (bottom-top) = 391 pt` and none of the 112 verticals is taller
than 140 pt, so `xs = {0, 595.3}` → cols=1 → `if (rows < 1 || cols < 2 ...) continue` → no table.

(Red herring, checked and rejected: merging the *unfiltered* rule list chains the x=438 and x=458
verticals with the 2.67 pt stamp ticks into one 465-edge snap cluster at avg x=466.85. The pipeline
filters `len < EDGE_MIN` before `mergeEdges`, so that never happens in the product path.)

## 2. The minimal change

`PdfToWord.java:9087` — gate the guard on **adjacency** and **join** the fragments instead of dropping
the table:

```java
// line 9087 today
if (Character.isLetter(last) && Character.isLowerCase(first)) return null;
// minimal change: only a word the page's own rule physically cuts (gap ~ 0), and join it
if (Character.isLetter(last) && Character.isLowerCase(first)
        && t.cellX.get(r).get(c + 1) - t.cellR.get(r).get(c) <= 0.5f) {
    row.set(c, cellL + cellR);        // keep the whole run in the cell it started in
    row.set(c + 1, "");
    t.cellR.get(r).set(c, t.cellR.get(r).get(c + 1));
    continue;                          // re-test the joined text against the next cell
}
```

The loop has to re-test the joined cell against the next non-empty cell (row 8 needs two joins:
`Health an` + `d education ce` + `ss @ 4%`). The 0.5 pt threshold is the discriminator that was
measured: the gap is **0.0 pt** at every 326 pair and **52.7 – 220.0 pt** at every other document where
the guard fires (383 `id`|`string` 73.2; 314 `...ordinary soil`|`cum` 56.3–107.8; mutual-fund `Email`|
`…@example.in` 65.8; Prakashan `Greek`|`α β γ …`). Joining without the gate is wrong — it would emit
`idstring` in 383_api_docs_page.

Measured with the change (instrumented engine, `ConvertOne` + `tablechecks.measure`):

| | docx table 2 | 62 cols | 63 rows | 64 across | 65 down | 66 width |
|---|---|---|---|---|---|---|
| baseline | 4 cols x **7 rows** | 2/0 ok | **2/1 FAIL** | 1/0 | 1/0 | 1/0 |
| with the change | 4 cols x **10 rows** | 2/0 ok | 2/0 ok | 2/0 ok | 2/0 ok | 2/0 ok |

and the last three rows of the .docx read `Tax before cess | | | 1,82,100`,
`Health and education cess @ 4% | | | 7,284`, `Total tax payable | | | 1,89,384`.

## 3. Blast radius

The same guard currently discards a ruled lattice in **11 documents / 15 pages** (probe over all 244
corpus PDFs, 606 pages; `tableFromCells` reaching the word-cut `return null`):

| document | page | grid dropped | gap at the offending pair |
|---|---|---|---|
| 326_itr_computation | 1 | 4 x 10 | 0.0 |
| 314_tender_rfp_boq | 1 | 6 x 11 | 56.3 – 107.8 |
| 316_contract_with_schedules | 1 | 3 x 5 | 189.8, 220.0 |
| 333_datasheet_spec_tables | 1 | 6 x 10 | 71.1 |
| 383_api_docs_page | 1 | 4 x 4 and 3 x 5 | 52.7 – 73.2 |
| 390_wide_data_appendix | 1 | 21 x 19 | — |
| 391_survey_questionnaire_grid | 1 | 6 x 9 | 0.0 |
| 041122-Account_Opening_Form | 2 | 7 x 1 | 0.0 |
| Account_Opening_Form_Fillable_filled | 2 | 7 x 1 | 0.0 |
| Prakashan_Print_Fidelity_Handbook | 3, 6, 7, 7 | 3x10, 4x7, 5x7, 2x5 | — |
| mutual-fund-statement | 2 | 4 x 5 | 65.8 |

Two consequences:

* The adjacency-gated change touches **3 documents / 3 pages** only (326, 391, 041122) — the three
  with gap 0.0. The other 8 keep their current (dropping) behaviour.
* Those 8 are **false positives of the guard**: the two cells hold separate text runs 52–220 pt apart
  (`...ordinary soil` | `cum`), and the table is dropped anyway. `314_tender_rfp_boq` page 1 is one of
  them, so **2 of the 3 true `63_table_rows` failures (326 and 314) come from this one line**; the third,
  `itr-computation-with-slab-table`, does not (its slab is lost elsewhere — findTables yields 6x7, 3x20
  and 2x11 groups with no word-cut drop).

Not measured: the full `regress.py --check` / 43-check corpus run with the change in place, and the
row-pass interaction on 391 / 041122. The blast radius above is from the page-rule probe and the
per-document `tablechecks.measure` on 326 only.

## Reproduce

```
cd /scratch/work/CS/tools/engine-verify
export PATH=/scratch/work/.p2w-jdk/jdk/bin:$PATH
CP="out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar"
java -Dp2w.assets=libs/aar/assets -cp "/scratch/work/probe/out:$CP" \
     com.kavopdf.app.engine.ProbeFind /scratch/work/p2w/corpus/326_itr_computation.pdf 0
```
(`ProbeFind` prints the groups and the resulting tables; the `[INSTR]` lines come from the
instrumented copy at `/scratch/work/instr/out` placed first on the classpath.)
