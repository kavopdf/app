# Is the `64_table_span_across` / `65_table_span_down` failure on `75_merged_header_cell_three_columns` a false positive of the page reader?

Read-only analysis of `kavopdf/app` (shallow clone at `/scratch/work/CS`), 2026-12-26.
Nothing in the repository was modified, committed or pushed; no corpus conversion was run.
The source PDF was obtained: `gh release download corpus-v1 --repo kavopdf/app -p p2w-batch-1.zip`
(+ the other four `corpus-v1` assets, `benchmarks/corpus-extra`, `benchmarks/realworld`) gives the
full **244-document** corpus, and `tools/engine-verify/--help/*.docx` holds the committed `.docx`
for all 244. `tablechecks.checks_for()` run over those 244 pairs reproduces the stored
`benchmarks/gverify/*.json` `failed` lists **exactly — 0 mismatches**, so every measurement below
is of the same check and the same inputs the stored verdicts were taken on.

---

## 0. The committed findings, quoted

**`tools/p2w-bench/FINDINGS/content-present-partly-displaced-spancheck-191535-ef30.md` (19 Nov 2026)**
— title: *"65_table_span_down on `75_merged_header_cell_three_columns` — the check reads a rule the
page never drew"*:

> "Answer in one line: **65 asserts that the `.docx`'s vMerge rectangles equal the rectangles
> implied by the page's rules, column by column. On this document the page's rules imply two
> merges the page's own caption says do not exist, because the source never draws the
> header/body rule except under the Depot cell. Our placement is right; the expectation is
> wrong.**" (lines 9-13)

> "**Verdict: (c), with (a) as its mechanism — not (b).** The check is not misreading the ink:
> it reads it exactly. The page genuinely does not draw the merge/separator boundary the
> check is looking for, and the document's caption says the boundary the check infers is not
> there." (line 146)

> "**The check side is where the mis-specification is** … Applying the same test to the page
> side of `tablechecks` — or to the `_page_rects` used by 64/65 — makes 65 pass on
> `75_merged_header_cell_three_columns` **and** leaves `table-with-merged-cells` passing …
> That is the change to propose; it is not made here." (lines 209-228)

**`tools/p2w-bench/FINDINGS/26DEC-table-next-arm-agent.md` (26 Dec 2026)**:

> "The `64`/`65` failure on that document is a false positive of the check's page reader,
> proven on 19 Nov and re-measured by me today; the fix, if it is wanted, is on the **check**
> side (`tools/p2w-bench/tablechecks.py`), not in the engine" (lines 7-10)

> "Applying the same band test to the page side of `tablechecks.measure`
> (`tablechecks.py:180-190`) would make 65 pass and leave `table-with-merged-cells` passing
> (measured in the 19 Nov finding, §5)." (lines 160-162)

Both findings propose the same fix: apply the engine's `cellMerge` band test
(`PdfToWord.java:8691-8693`, `cellMerge[i] = cellBands.get(i).size() < cellCover[i]`) to the page
side of `tablechecks.py`. **That proposal does not work — measured below (§2.3).** It is the right
diagnosis of the mechanism and the wrong discriminator.

---

## 1. YES / NO

### 65_table_span_down — **YES, a false positive.**

`tablechecks.py:67-71` turns each lattice rectangle that `tablegrid.doc_tables` produced into an
expected cell, and `tablechecks.py:189-190` demands the `.docx`'s vMerge intervals equal it, column
by column:

```
 67 def _page_rects(t):
 68     return [{"r0": c["r0"], "c0": c["c0"], "r1": c["r1"], "c1": c["c1"],
 69              "spanC": c["c1"] - c["c0"] + 1, "spanR": c["r1"] - c["r0"] + 1,
 70              "wPt": t["xs"][c["c1"] + 1] - t["xs"][c["c0"]]}
 71             for c in t["cells"]]
...
189             rec["ok_down"] = (_col_rows(pr, rec["p_cols"])
190                               == _col_rows(dr, rec["d_cols"]))
```

`tablegrid._table_from` (tablegrid.py:226-232) welds two adjacent slots into one cell whenever the
page draws **no** rule between them:

```
226             if c + 1 < nc and not vwall[r][c + 1]:
227                 union(k, k + 1)
228             if r + 1 < nr and not hwall[r + 1][c]:
229                 union(k, k + nc)
```

and then emits the **bounding box** of each welded component (tablegrid.py:236-244):

```
236     cells = [{"r0": b[0], "c0": b[1], "r1": b[2], "c1": b[3]}
237              for b in boxes.values()]
```

So "the page did not draw a rule" and "the page merged a cell" are the same thing to the reader.
On this document the page omits three rules (measured from `tablegrid._segments`, page 1, 28
segments, `xs=[56,196,262,328,394,456,518]`, `ys=[126,143,160,177,194,211,228,245,262]`,
6 columns × 8 rows):

```
hwall y=143 : [0, 1, 1, 1, 0, 0]      (absent in col 0 and cols 4-5)
hwall y=160 : [1, 0, 0, 0, 0, 0]      (present ONLY in col 0 — under "Depot")
vwall row 0 : [1, 1, 0, 0, 1, 0, 1]   (x=456 absent in row 0 only)
vwall rows 1-7 : all 1
```

The lattice therefore produces, and `_page_rects` reports as expected cells:

```
  cell r0-c0..r1-c0   'Depot'                        (cover 2)
  cell r0-c1..r0-c3   'SCHEDULED'                    (cover 1x3)
  cell r0-c4..r2-c5   'Fleet held Breakdowns 184 42' (cover 3x2)   <-- invented
  cell r1-c1..r2-c1   'Services 1,842'               (cover 2)     <-- invented
  cell r1-c2..r2-c2   'Km operated 6,42,180'         (cover 2)     <-- invented
  cell r1-c3..r2-c3   'Revenue (Rs. lakh) 1,284.42'  (cover 2)     <-- invented
```

The source states its own geometry, in its caption (extracted from the PDF with PyMuPDF):

> "The header cell marked SCHEDULED spans three columns; the depot column and the last two columns
> are merged vertically across the two header rows. Neither merge has a rule of its own to find."

The committed `.docx` (read with `docxtables.read_tables`) is

```
row 0: Depot vm=restart | SCHEDULED gridSpan=3 | "Fleet held Breakdowns" gridSpan=2 vm=restart
row 1: Depot vm=continue | Services | Km operated | Revenue (Rs. lakh) | gridSpan=2 vm=continue
row 2: Yeshwanthpur | 1,842 | 6,42,180 | 1,284.42 | 184 | 42
```

which is the caption's geometry. 65 charges it for not being the lattice's geometry: cols 1,2,3
`(1,2)` vs the `.docx`'s `(1,1),(2,2)`; cols 4,5 `(0,2)` vs `(0,1),(2,2)`. **The expectation is
wrong; the `.docx`'s vMerge placement is right. That is a false positive.**

### 64_table_span_across — **NO. The verdict is correct; only its stated cause is a false positive.**

`64` compares, per row, the sorted `(c0,c1)` intervals (`tablechecks.py:135-144`, `187-188`). It
fails on this document at exactly one row:

```
row 2  page [(0,0),(1,1),(2,2),(3,3),(4,5)]   docx [(0,0),(1,1),(2,2),(3,3),(4,4),(5,5)]
```

That charge is false: the page **does** draw the column separator at `x=456` across rows 1-7
(`vwall row 2 = [1,1,1,1,1,1,1]`), so `(4,5)` in row 2 is an artefact of the bounding box
`(0,4)-(2,5)` — tablegrid welded `(2,4)` to `(0,4)` and `(2,5)` to `(0,5)` through the missing
`y=143`/`y=160` rules and then took one box round the whole component.

But the `.docx` is genuinely wrong in the same place, and the ink says so: its row-0/row-1 cell is
a single `gridSpan=2` cell over columns 4-5, while the page draws the rule at `x=456` across
**row 1** (y 143-160) — inside that cell. The document's own caption agrees ("the last two columns
are merged vertically", i.e. two cells, one per column). A page reader that reads the ink correctly
still fails 64 on this document, at rows 0-1 instead of row 2 (§2.2, measured). The 19 Nov finding
says the same thing in its own words: *"The one thing in the `.docx` that is genuinely wrong is not
a vMerge question: Fleet held and Breakdowns are a single `gridSpan=2` cell, not two cells each
merged down."* It adds that the defect is "invisible on this page's ink" — **that is not right**:
it is invisible only because the bounding box hides the row-1 wall.

Consequence for 66: `66_table_cell_width` **passes today only because of the same artefact** — the
page rect `(0,4)-(2,5)` is 124 pt wide and matches the `.docx`'s fused 2480-twip cell. It is a
vacuous pass over a real defect.

**Summary: 65 = false positive, and it clears. 64 = a correct verdict resting on a false charge; it
does not clear, and should not.**

---

## 2. The exact minimal change to `tools/p2w-bench/tablechecks.py`

### 2.1 What has to change, and why the finding's proposal is not enough

The page side needs two things it currently throws away:

1. **the glyph bands** — a rectangle whose own text occupies more row bands than the top block is
   not one merged cell (this is what clears cols 1-3 of 65);
2. **the walls** — `tablegrid._table_from` computes `vwall`/`hwall` to build the cells and then
   discards them (tablegrid.py:206-209); without them the bounding box `(0,4)-(2,5)` reads as one
   cell although the page draws `x=456` inside it (this is what clears cols 4-5 of 65 and moves
   64's charge to where the defect actually is).

### 2.2 The patch (verified)

File `tools/p2w-bench/tablechecks.py`. Replace `_page_rects` (lines 67-71) and the two lines that
build `ptabs` in `measure()` (lines 158-163), and add four small helpers above `_page_rects`.

```diff
@@ -64,11 +64,108 @@
     return len(A & B) / float(min(len(A), len(B)))
 
 
+def _page_walls(t):
+    """vwall[r][j] / hwall[i][c]: does the page draw a rule across that slot boundary?
+
+    tablegrid._table_from computes exactly these to build the cells and then discards
+    them.  Without them a lattice rectangle whose bounding box swallows an interior rule
+    reads as ONE cell.
+    """
+    vw, hw = t.get("_vw"), t.get("_hw")
+    return vw, hw
+
+
+def _cut(pieces, vw, hw):
+    """Split a lattice rectangle on any rule the page draws inside it."""
+    out, stack = [], list(pieces)
+    while stack:
+        r0, c0, r1, c1 = stack.pop()
+        hit = None
+        for r in range(r0, r1 + 1):
+            for j in range(c0 + 1, c1 + 1):
+                if vw[r][j]:
+                    hit = ("v", j); break
+            if hit: break
+        if hit is None:
+            for i in range(r0 + 1, r1 + 1):
+                for cc in range(c0, c1 + 1):
+                    if hw[i][cc]:
+                        hit = ("h", i); break
+                if hit: break
+        if hit is None:
+            out.append((r0, c0, r1, c1)); continue
+        if hit[0] == "v":
+            j = hit[1]
+            stack.append((r0, c0, r1, j - 1)); stack.append((r0, j, r1, c1))
+        else:
+            i = hit[1]
+            stack.append((r0, c0, i - 1, c1)); stack.append((i, c0, r1, c1))
+    return out
+
+
+def _walls(t, page):
+    """vwall[r][j] / hwall[i][c]: does the page draw a rule across that slot boundary?"""
+    xs, ys = t["xs"], t["ys"]
+    x0, x1, y0, y1 = xs[0] - 2, xs[-1] + 2, ys[0] - 2, ys[-1] + 2
+    sub = [s for s in TG._segments(page)
+           if (s["o"] == "h" and y0 <= s["perp"] <= y1
+               and s["a"] >= x0 and s["b"] <= x1)
+           or (s["o"] == "v" and x0 <= s["perp"] <= x1
+               and s["a"] >= y0 and s["b"] <= y1)]
+
+    def at(o, coord):
+        return [(s["a"], s["b"]) for s in sub
+                if s["o"] == o and abs(s["perp"] - coord) <= TG.TOL]
+    nr, nc = t["nrow"], t["ncol"]
+    vw = [[TG._covers(at("v", xs[j]), ys[r], ys[r + 1]) for j in range(nc + 1)]
+          for r in range(nr)]
+    hw = [[TG._covers(at("h", ys[i]), xs[c], xs[c + 1]) for c in range(nc)]
+          for i in range(nr + 1)]
+    return vw, hw
+
+
+def _page_bands(t, cell):
+    """The row and column bands this cell's own glyphs occupy."""
+    xs, ys = t["xs"], t["ys"]
+    x0, x1 = xs[cell["c0"]], xs[cell["c1"] + 1]
+    y0, y1 = ys[cell["r0"]], ys[cell["r1"] + 1]
+    rb, cb = set(), set()
+    for bb, _ in t.get("_spans") or []:
+        cx, cy = (bb[0] + bb[2]) / 2.0, (bb[1] + bb[3]) / 2.0
+        if x0 - 1 <= cx <= x1 + 1 and y0 - 1 <= cy <= y1 + 1:
+            for i in range(cell["r0"], cell["r1"] + 1):
+                if ys[i] - 1 <= cy <= ys[i + 1] + 1:
+                    rb.add(i); break
+            for j in range(cell["c0"], cell["c1"] + 1):
+                if xs[j] - 1 <= cx <= xs[j + 1] + 1:
+                    cb.add(j); break
+    return rb, cb
+
+
 def _page_rects(t):
-    return [{"r0": c["r0"], "c0": c["c0"], "r1": c["r1"], "c1": c["c1"],
-             "spanC": c["c1"] - c["c0"] + 1, "spanR": c["r1"] - c["r0"] + 1,
-             "wPt": t["xs"][c["c1"] + 1] - t["xs"][c["c0"]]}
-            for c in t["cells"]]
+    xs = t["xs"]
+    vw, hw = _page_walls(t)
+    out = []
+    for c in t["cells"]:
+        pieces = _cut([(c["r0"], c["c0"], c["r1"], c["c1"])], vw, hw) if vw else \
+            [(c["r0"], c["c0"], c["r1"], c["c1"])]
+        for (r0, c0, r1, c1) in pieces:
+            rb, cb = _page_bands(t, {"r0": r0, "c0": c0, "r1": r1, "c1": c1})
+            cover_r, cover_c = r1 - r0 + 1, c1 - c0 + 1
+            # the engine's own discrimination (PdfToWord.java:8691-8693): a merge is a
+            # cell whose glyphs occupy FEWER bands than the slots it covers.
+            if len(rb) <= 1:
+                rows = [[r0, r1]]
+            else:
+                bs = sorted(rb)
+                rows = [[r0, bs[0]]] + [[b, b] for b in bs[1:]]
+            cols = [[c0, c1]]
+            for a, b in rows:
+                for p, q in cols:
+                    out.append({"r0": a, "c0": p, "r1": b, "c1": q,
+                                "spanC": q - p + 1, "spanR": b - a + 1,
+                                "wPt": xs[q + 1] - xs[p]})
+    return out
 
 
 def _docx_rects(t):
@@ -158,7 +255,14 @@
     import pymupdf as fitz
     doc = fitz.open(src_path)
     try:
-        ptabs = TG.doc_tables(doc)
+        ptabs = []
+        for i, p in enumerate(doc):
+            sp = TG.page_spans(p)
+            for t in TG.page_tables(p):
+                TG.fill_text(t, sp)
+                t["_spans"] = sp
+                t["_vw"], t["_hw"] = _walls(t, p)
+                ptabs.append((i, t))
     finally:
         doc.close()
```

The `try:` body is the same three calls `TG.doc_tables` makes (tablegrid.py:327-333) plus the two
attributes the page side now needs. `_page_rects` degrades to today's behaviour if those
attributes are absent (`t.get("_spans") or []`, `if vw else`), so any other caller of
`_page_rects` keeps working unchanged.

**Measured on the target document with this patch:**

```
62_table_columns      (1, 0, True)
63_table_rows         (1, 0, True)
64_table_span_across  (1, 1, False)   rows 0 and 1: page (4,4),(5,5) vs docx (4,5)   <- true
65_table_span_down    (1, 0, True)    all six columns equal                        <- cleared
66_table_cell_width   (1, 1, False)   page (0,5) has no docx cell (width_worst 999) <- true
```

The page rects become exactly the caption's geometry: `Depot (0,0)-(1,0)`, `SCHEDULED
(0,1)-(0,3)`, `(0,4)-(1,4)`, `(0,5)-(1,5)`, `(2,4)`, `(2,5)`, `(1,1)`, `(2,1)`, …

### 2.3 A strictly smaller variant, and the finding's variant

* **Row-band test only (no walls).** Drop `_page_walls`, `_cut` and `_walls` and the two lines in
  `measure()` that set `_vw`/`_hw`. Measured: **65 passes** (cols 1-5 all equal), 64 **still fails
  at row 2** — i.e. the false charge in 64 survives, it just moves from `(0,2)` to `(0,1)` on the
  row axis. 66 still flips to fail. Only 75 changes; no other document moves. This is the smallest
  change that clears the 65 false positive, but it does not fix 64's misattribution.
* **The finding's variant — the engine's `cellMerge` test applied symmetrically on both axes**
  (`len(bands) >= covered` ⇒ split into one cell per band, on rows *and* columns). Measured:
  **65 still fails** on cols 4-5 (the fused box `(0,4)-(2,5)` carries two bands over three rows,
  2 < 3, so the engine's test still calls it a merge) and **66 gets worse** — and it creates two
  new false 64 failures on `041122-Account_Opening_Form` and
  `Account_Opening_Form_Fillable_filled`, where the page genuinely merges two columns (no `vwall`
  at j=2 in rows 28-29 of the 33-row table) and the cell's text simply spans both columns. **Do not
  apply the band test to the column axis.**

---

## 3. Which documents fail 62-66, and what the change does to them

From `benchmarks/gverify/*.json` `failed` lists (reproduced exactly by re-running
`tablechecks.checks_for` over the 244 corpus PDFs + the committed `.docx`): **15 documents**, and
the per-check counts are 62: 5, 63: 6, 64: 1, 65: 3, 66: 8.

| document | failing 62-66 |
|---|---|
| `03_stamp_vertical_90deg` | 62, 63 |
| `041122-Account_Opening_Form` | 62, 65, 66 |
| `314_tender_rfp_boq` | 63 |
| `323_credit_card_statement` | 66 |
| `326_itr_computation` | 63 |
| `333_datasheet_spec_tables` | 66 |
| `383_api_docs_page` | 66 |
| `390_wide_data_appendix` | 66 |
| `600_reviewed_invoice_with_annotations` | 62 |
| **`75_merged_header_cell_three_columns`** | **64, 65** |
| `Account_Opening_Form_Fillable_filled` | 62, 63, 65, 66 |
| `gst-invoice-with-qr-code` | 66 |
| `itr-computation-with-slab-table` | 63 |
| `mutual-fund-statement` | 66 |
| `one-page-rotated-180-degrees` | 62, 63 |

**Effect of the §2.2 patch, measured over all 244 documents** (verdict tuple `(asked, bad, ok)`
compared before/after):

* **243 documents: no change at all.**
* `75_merged_header_cell_three_columns`:
  * `65_table_span_down` `(1,1,False)` → `(1,0,True)` — the false positive cleared.
  * `64_table_span_across` stays `(1,1,False)` — now charged at rows 0-1 (the real `gridSpan=2`
    cell straddling the page's `x=456` rule in row 1) instead of row 2.
  * `66_table_cell_width` `(1,0,True)` → `(1,1,False)` — a **new failure on the same document**,
    and a true one: the fused header cell is 124 pt where the page's cell at `(0,4)` is 62 pt.

So the change does **not** alter any verdict on the other 14 documents, and it does not clear 64 —
it cannot, because the `.docx` really does merge two columns the page draws apart. It clears 65 and
exposes the one genuine defect in the `.docx` under 64 and 66. Note the patch cannot change any
document's clean count: all 15 also fail `18_displacement` (26 Dec finding §6).

---

## 4. What is NOT a false positive and must not be touched

1. **The `gridSpan=2` "Fleet held / Breakdowns" header cell.** One cell across two columns that the
   page separates with a rule at `x=456` in rows 1-7. `64` and `66` charge it correctly once the
   page is read properly. Do not "fix" 64 by relaxing the comparison (e.g. accepting a docx cell
   that merely refines the page's rectangles, or comparing only drawn boundaries one-directionally):
   that would silence a real defect. `26DEC-table-next-arm-agent.md` arm A measured that splitting
   the cell in the engine is not a lever either (64/65 still fail, 66 is lost) — the defect is
   real but is not what these two checks are failing on today.
2. **`_docx_rects` (tablechecks.py:74-132).** The `.docx` reader is right: `w:gridSpan` expanded at
   99-101, `w:vMerge` continuation welded to the slot above at 102-105. Nothing in it is wrong here.
3. **`62_table_columns` / `63_table_rows`** (lines 184-185) and the abstention rule (lines 186,
   202): the page and `.docx` counts agree on this document (6×8 both sides) and the design that a
   table abstains rather than passing when there is no page grid must stay.
4. **`66_table_cell_width`** and `WIDTH_TOL_PT = 2.0`. Its pass on this document is vacuous, not
   correct; the patch makes it fail, which is the right answer.
5. **`tablegrid._table_from`'s weld rule itself** (missing rule ⇒ one cell). It is right for a
   genuinely merged cell and must not be inverted; the fix belongs on the reader's *output*, where
   a bounding box is asserted to be a cell.
6. **`_row_cols` / `_col_rows`** (135-150) and the per-table scoring at 234-238 — one table, one
   vote, no change needed.

---

## 5. Not determinable from the repository

* Whether the engine *should* emit two cells (one per column) for the last two header columns. The
  source's caption says so and the ink at row 1 says so, but the ink is silent at row 0
  (`vwall row 0` at `x=456` is absent), so the `.docx`'s fused cell is a defensible reading of
  row 0 alone. The check cannot decide it; only the document's intent can.
* Whether the measurer's owner wants this change landed at all. Both committed findings call it
  "the measurer's, not the engine's" and neither made it.

---

## Reproduction (read-only)

```
git clone --depth 1 https://github.com/kavopdf/app /scratch/work/CS
gh release download corpus-v1 --repo kavopdf/app -p p2w-batch-1.zip -D /scratch/work/corpus
# (+ p2w-all-groups, pdf-to-word-test-corpus-v3, p2w-round2-additions, corpus-add-31;
#  plus benchmarks/corpus-extra/*.pdf and benchmarks/realworld/*.pdf → 244 PDFs)

python3 - <<'PY'
import sys; sys.path.insert(0, '/scratch/work/CS/tools/p2w-bench')
import tablechecks as TC
print(TC.checks_for('/scratch/work/corpus/all/75_merged_header_cell_three_columns.pdf',
                    '/scratch/work/CS/tools/engine-verify/--help/75_merged_header_cell_three_columns.docx'))
PY
# -> {'62': (1,0,True), '63': (1,0,True), '64': (1,1,False), '65': (1,1,False), '66': (1,0,True)}
```

The patched module used for every measurement above is `/scratch/work/tc_fixD.py` (the §2.2 patch)
and `/scratch/work/tc_fixE.py` (the §2.3 smaller variant); the repo clone was never edited.
