# `defect-group-big:table`, after attempt 8 — the next arm is NOT a checker arm: no check-side false positive can be cleared without loss; the one untried lever is the engine's row set

Read-only analysis of `kavopdf/app` at HEAD (27 Dec 2026), clone `/scratch/work/CS`. Nothing in the
repository was modified, committed or pushed. No Drive call. The corpus WAS available in this
sandbox: `gh release download corpus-v1` (5 assets, 242 PDFs) + `benchmarks/corpus-extra`,
`benchmarks/realworld` = the 244 PDFs, paired with the 244 committed
`tools/engine-verify/--help/*.docx`. Every number below is measured, not remembered.

## 0. Control — the checker reproduces the store exactly

`tablechecks.checks_for(pdf, docx)` over all 244 pairs, before any edit: **0 mismatches** against
the stored `benchmarks/gverify/*.json` failed lists, counts **62: 5 · 63: 6 · 64: 1 · 65: 2 ·
66: 8**. That matches the counts in the brief. Attempts 1-8: 5 engine arms (row pitch, `pBdr`,
spacer v1, belowBucket, spacer v2), 2 page-reader arms (attempts 6-7), attempt 8 KEPT
(`_page_bands` / `_page_rects_down`, 65 only).

## 1. Every remaining failing (document, check) pair, classified

| doc | check | what the reader sees | verdict |
|---|---|---|---|
| 314_tender_rfp_boq | 63 | page 6 cols × **11 rows**, one continuous grid; docx 8-row table + a **separate 2-col 3-row table** (`Sub-total/GST/Grand total`, `docxtables` ncol 2) | TRUE — the docx really does re-cut the grid into a 2-column block |
| 326_itr_computation | 63 | page 4 cols × **10 rows**, all 11 h-rules span x 28→438 and all 5 v-rules y 253→393; docx table 7 rows, the last 3 rows are `w:p` paragraphs after `</w:tbl>` | TRUE — 3 ruled rows left the table |
| itr-computation-with-slab-table | 63 | page 2 cols × **11 rows**; docx 2 × 9 — the docx omits two rows the page rules enclose (page rows 6 and 9/10, empty) | TRUE (by 63's own question) |
| 03_stamp_vertical_90deg | 62 | page draws only **2 vertical rules** (x 56, 550) → 1 column, plus a welded stamp box (x 509.2/561.3); docx 6 cols | TRUE — the docx invents 6 columns the page never rules |
| 03_stamp_vertical_90deg | 63 | page 16 real rows + 2 junk y (381.7 cover 0.00, 500.2 cover 0.10); docx 16 | FALSE POSITIVE, but see §2 — no threshold clears it without loss |
| one-page-rotated-180-degrees | 62, 63 | page 2 draws 5 cols × 11 rows; the docx emits a **2×2 garbage table** (`'Sl. Check point Reference11 Production p'`) and the page's words as loose text | TRUE — the 180° page's table is lost |
| 600_reviewed_invoice_with_annotations | 62 | page 6 cols; a 15 pt × 15 pt annotation box at x 523.5-538.5, y 132.5-147.5 (vertical cover **0.14**) adds 2 phantom columns → 8; docx 6 | FALSE POSITIVE — but see §2 |
| 041122-Account_Opening_Form | 62, 65, 66 | 62 asked 23 bad 14, 65 9/1, 66 9/3 | TRUE (form grid; 26/47 doc) |
| Account_Opening_Form_Fillable_filled | 62, 63, 65, 66 | 62 24/14, 63 24/1, 65 9/1, 66 9/3 | TRUE (24/47 doc) |
| 323 · 333 · 383 · 390 · gst-invoice · mutual-fund | 66 | width_worst 2.65 / 19.25 / 114.4+150.55 / 17.55 pt — e.g. 333 r0c1 page 105.0 pt vs docx 124.25 pt; gst 44.6 vs 42.0 | TRUE — the docx grid is genuinely a different width |
| 75_merged_header_cell_three_columns | 64 | real `gridSpan=2` cell over a rule the page draws at x=456 (attempt 7/8 finding) | TRUE (unchanged) |

**So the only remaining provable false positives are two: 600's 62 and 03_stamp's 63 — and both
sit in documents whose next check is a true failure.** 600's 65 is true: the docx's row 1 is an
all-empty row where the page merges rows 1-2 into one cell (`_page_bands` reading).

## 2. The two check-side arms I built and measured — both REFUSED by the gate

Both are the same idea: `tablegrid._table_from` takes **every** rule coordinate in a connected
component as a grid boundary (`tablegrid.py:175-176, 198`) and `thin()` only drops boundaries
closer than `MIN_COL = 6 pt` (`180-186`). A rule that does not run the table still becomes a row
or a column. The code's own notion of "a boundary that runs the table" is the 0.50 gate at
`tablegrid.py:262-266` (`vmed`/`hmed`), applied to the *median* only. I applied the same 0.50 per
boundary. File: `tools/p2w-bench/tablegrid.py`, insert at line 198, before
`    nr, nc = len(hlines) - 1, len(vlines) - 1`.

**Arm A — column boundary (0.50).** Insert:

```python
    _H = hlines[-1] - hlines[0]
    if _H > 0:
        def _vcov(x):
            sp = spans_at("v", x)
            c = sum(max(0.0, min(b, hlines[-1]) - max(a, hlines[0])) for a, b in sp)
            return min(1.0, c / _H)
        vlines = [vlines[0]] + [x for x in vlines[1:-1] if _vcov(x) >= 0.50] + [vlines[-1]]
```

Measured over 244: **5 documents change** — `600` 62 `(1,1,False)->(1,0,True)` **and 65
`None->(1,1,False)`**; `330_cad_drawing_sheet` 62 and 63 newly fail; `two-tables-stacked-with-no-gap`
62 newly fails (and 64/65/66 abstain); the two Account forms lose a 63 pass. 66 failures 8->8,
62 5->6, 63 6->8, 65 2->3. **REFUSED**: 600 trades a false 62 for a true 65 (a document loses a
check it passed — OWNERSHIP 4d), and two documents get worse for nothing.

**Arm B — row boundary (0.50).** Same block on `hlines` with `_hcov`. Measured: **5 documents
change** — `75_merged_header_cell_three_columns` **63 newly fails** (its y=160 rule covers 0.30 of
the width: it is drawn only under "Depot", the merge the band reader was introduced for), 600 63
newly fails (y=147.5, cover 0.03 — and that boundary is what makes the page's rows 1 and 2 two
rows), `332_bom_on_drawing` 62+63 newly fail, `041122` 63 bad 0->1, Fillable 63 1->2. **REFUSED**.

**Two thresholds I also measured, to close the space:**
- row filter at **0.15**: 1 document changes — `600` 63 newly fails; `03_stamp` 63 still fails
  (page 17 rows vs docx 16). No gain anywhere.
- **zero-coverage only** (drop a boundary whose rules cover 0.0 of the table, both axes): **0
  verdicts change in 244** — inert.

There is no threshold that clears either false positive without a loss: clearing 600's 62 needs
the 0.14 columns dropped, which exposes 600's true 65; clearing 03_stamp's 63 needs its 0.10 row
dropped, and the same filter drops 600's 0.03 row (600 loses 63) and 75_merged's 0.30 row.

## 3. Why no other check-side lever remains

- 62/63 read **only** `p_cols`/`d_cols`, `p_rows`/`d_rows` (`tablechecks.py:244-248`); the page
  side is `tablegrid`'s lattice. The only way to move them is the lattice, which is §2.
- 64/65/66 were already corrected where the lattice was wrong (attempts 7 and 8). Applying the
  band reader to 64/66 is attempt 7 — measured then to make 66 newly fail on 75_merged.
- 66's 8 failures are all real column-width differences (table in §1), not reader artefacts;
  `WIDTH_TOL_PT = 2.0` cannot be widened without proof it is a false positive — gst-invoice's
  2.65 pt is a real 44.6 vs 42.0 pt column.
- 314's 63 cannot be cleared by joining the unmatched docx table: that table is **2 columns**,
  the page's block is 6 — a join would have to answer 62 and 64 against a 6-vs-2 difference,
  i.e. hide a real re-cut rather than remove a false charge. Not measured beyond the ncol
  measurement; it is not a false positive of the checker.
- Clearing any of these closes nothing: none of the 15 documents is one table check from clean
  (314 fails 18_displacement + 42_justification_edges; 326 fails 18_displacement).

## 4. The untried ENGINE lever that does exist (for the three 63s)

None of attempts 1-8 touched it: 1-5 were row pitch / `pBdr` / spacer / `belowBucket`, 6-8 were
`tablechecks.py`. The lever family is **"the emitted table's row set stops short of the rows the
page's rules enclose"**, and the three 63 failures are three instances of it, all measured:

- **326_itr_computation** — the page's rules give 4 cols × 10 rows, unbroken (all 11 h-rules
  x 28→438; all 5 v-rules y 253→393). The docx table's grid is `[3132,1497,2891,580]` tw =
  156.6 / 74.9 / 144.6 / 29 pt, which matches **no** page rule (the rules give 140 / 60 / 110 /
  100 pt) — so this table is the **cell-derived** one (`tableFromCells`), not the rule-derived
  one (`buildTables`, `PdfToWord.java:9950`, whose grouping of 11 same-extent h-rules would give
  10 rows). Its row set stops at row 7 and the last 3 ruled rows are written as tab paragraphs.
- **314_tender_rfp_boq** — page 6 cols × 11 rows unbroken; the engine closes the table after
  row 7 and re-emits the last 3 rows as a 2-column table.
- **itr-computation-with-slab-table** — page 2 × 11; the docx is 2 × 9: two rows the page rules
  enclose are dropped (both empty on the page).

A defensible general rule is one sentence — *a ruled grid's rows are the rows the page's rules
enclose* — but it is an engine change: it needs an engine build, a 244-document conversion and a
Google re-measure, and it is NOT a false positive (the docx really is wrong). Two attempts remain
on this row; this is the only untried lever with measured evidence behind it.

## 5. What I could not do

The engine was not built and no render was produced in this sandbox, so §4 is measured on the
source PDF and the committed `.docx` only; the Google/LibreOffice legs of any engine arm are
unmeasured. Whether the engine owner wants the row-set change is not determinable from the
repository.
