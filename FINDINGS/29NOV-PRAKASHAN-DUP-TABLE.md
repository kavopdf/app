# Prakashan_Print_Fidelity_Handbook, page 10 — why the RECORD OF ISSUE grid is emitted twice, and the narrowest predicate that drops the second reading

**Status:** mechanism established from code + a geometry probe of the real PDF. The predicate is written as a diff and its effect on page 10 is established by construction. **Not built, not converted** — this sandbox has no JDK (`java: command not found`), so the before/after block list is *inferred*, not measured by running the engine. §6 names the one measurement that would convert it to a measured claim.

Working tree: cloned read-only, **no file changed, no commit, no push, nothing deleted**.

---

## 1. What page 10 actually contains (probe, not memory)

`benchmarks/corpus-extra/Prakashan_Print_Fidelity_Handbook.pdf`, page index 9 (the tenth page), 595.28 x 841.89 pt, /Rotate 0.

Word geometry in the field band (PyMuPDF y, top-down; size ≈ 7.2 pt):

```
y=144.0  RECORD OF ISSUE
y=162.0  DOCUMENT TITLE @39.7-102.0      DATE OF ISSUE @306.1-358.2
y=171.9  Print Fidelity Handbook @39.7-136.2   27 November 2026 @306.1-380.8
y=190.1  DOCUMENT IDENTIFIER @39.7-123.0  TIME, IST @306.1-338.9
y=201.1  PFS-2026-ED1 @39.7-100.4
y=218.2  CLASSIFICATION @306.1-363.9
y=218.5  ISSUED TO @39.7-77.0
y=228.1  Confidential — specimen @306.1-406.1
y=228.4  Central Registry, Mumbai @39.7-140.9
y=246.3  REVIEW DUE @306.1-332.4
y=246.6  NUMBER OF COPIES @39.7-109.9
y=256.2  26 November 2027 @306.1-380.8
y=256.5  250 — numbered 001 to 250 @39.7-151.0
```

Two facts from the probe decide the whole question:

1. **The field grid has no drawn rules at all.** `page.get_drawings()` on this page returns vertical rules only at x = 39.89, 101.75, 194.54, 400.74, 483.22, 555.39 spanning y = 585.6 – 672.6 (bottom-up), i.e. the **REVISION RECORD** table at the foot of the page, and one horizontal rule at y = 94.9 (the section banner). **Nothing is drawn in the field band (y 140 – 280).** So the ruled pass `findTables()` finds **zero** tables for this grid.
2. **The right-hand field column starts at x = 306.1 and its text ends between 338.9 and 406.1.** There are exactly **eight** right-column lines: DATE OF ISSUE, 27 November 2026, TIME IST, 11:42, CLASSIFICATION, Confidential — specimen, REVIEW DUE, 26 November 2027. That is precisely the "8 duplicated lines" the first agent measured in the `.txt`. Block 8 is that column.

## 2. The mechanism: two whitespace builders run on the same rule-less band, and the only guard between them is an *area* test

Order of work in `PdfToWord.buildPage`-side code (`app/src/main/java/com/kavopdf/app/engine/PdfToWord.java`):

| line | what happens |
|---|---|
| 1058 | `List<Table> firstPass = buildTables(topRules, rawLines, pageWidth);` — the **whitespace band builder**, unconditional, whole page |
| 1059 | `List<Table> rowPass = rowTables(rawLines, firstPass, pageWidth);` — the **row/cell whitespace builder**, unconditional; it skips only lines `raw.inside(t)` for a `firstPass` table |
| 1310-1312 | `List<Table> tables = findTables(...); if (tables.isEmpty()) tables = buildTables(topRules, lines, pageWidth);` — on this page the ruled pass returns nothing, so `tables` becomes **one** `buildTables` table for the band → this is **block 8** (4 column starts, `rows=6`, cells that hold `label` + `value` as two paragraphs — `t.shapeParas(rows, cols)` at ~9115 is unique to this builder; `rowTables` sets `t.header = true` and one line per cell) |
| 1314-1327 | `for (Table cand : rowPass) { … if (!known) tables.add(cand); }` — **block 6** (2 columns, starts 39.69 / 306.14, right 380.84 = the right edge of "27 November 2026") and **block 7** (right 406.05 = the right edge of "Confidential — specimen") are added here |

The guard at 1316-1325 is:

```java
float ox = Math.min(t.right, cand.right) - Math.max(t.left, cand.left);
float oy = Math.min(t.bottom, cand.bottom) - Math.max(t.top, cand.top);
if (ox > 0 && oy > 0) {
    float inter = ox * oy;
    float smaller = Math.min((t.right - t.left) * (t.bottom - t.top),
                             (cand.right - cand.left) * (cand.bottom - cand.top));
    if (smaller > 0 && inter / smaller >= 0.5f) { known = true; break; }
}
```

**It asks "is half of the smaller rectangle inside the other", and that is the wrong question for a partial-width re-reading.**

Measured against the parent's block list (engine y = baseline, ≈ word top + 6.8):

- block 8: `top=158.00`, `colX=[307.0, 336.0, 425.0, 555.0]`, 6 rows — its box reaches the right margin (555) but its **ink** is only the right-hand field column at x 306.1 – 406.1.
- block 6: `top=168.82`, `colX=[39.69, 306.14, 380.84]` — x span 39.69 – 380.84.
- block 7: `top=225.01`, `colX=[39.69, 306.14, 406.05]` — x span 39.69 – 406.05.

Overlap of block 6 with block 8: `ox = 380.84 − 307 = 73.8`, `oy ≈ 46` → 3.4k pt² against a smaller-area of ≈ 15.7k pt² → **0.22**. Block 7: `ox = 406.05 − 307 = 99`, `oy ≈ 45` → 4.5k against ≈ 15.1k → **0.29**. Both far below `0.5f`, so `known` stays false and **block 8 is admitted alongside the two tables that already hold its every line.**

So the answer to the three candidate causes in the brief: it is **not** a column-gap failure inside one detector, and **not** a second pass over the same glyphs inside one detector. It is **two different whitespace detectors reading the same band** — `buildTables` (band/paragraph cells) and `rowTables` (row/cell cells) — with a **rectangular-overlap** dedupe that cannot see that the second reading owns no text of its own. A rect test is structurally unable to catch this, because block 8's *rect* is not contained in 6 or 7 (its right edge runs to 555) while its *content* is.

## 3. The narrowest predicate

State it as a method, not a class rule:

> **A table that owns no line another kept table does not already own is a second reading of the same glyphs, not a second table.**

This is about ownership of ink (geometry of glyphs vs. table rects), not about this document, this page, a row count, a column count, or a class name. It subsumes the existing 50 % area test where that test works and covers the case it misses.

Two properties matter and both come free:

- **It is asymmetric by construction**, because it is applied largest-ink-first: the table with fewer owned lines is the one that can be a subset, so the *re-telling* is dropped and the *fuller* table survives. If two tables hold exactly the same lines (a true duplicate), the first one processed is kept and the later one dropped — a tie can never empty the page.
- **It removes a table, it does not edit one.** Blocks 6 and 7 are built by `rowTables` and never touched: the predicate runs after the page's table list is final and only decides membership.

### Diff

At `PdfToWord.java:1327`, immediately after the `rowPass` merge loop and before the outer-box drop:

```diff
             if (!known) tables.add(cand);
         }
+        // A TABLE THAT OWNS NO TEXT OF ITS OWN IS A SECOND READING, NOT A SECOND TABLE.
+        //
+        // Two whitespace detectors read the same band: buildTables, which groups lines into
+        // bands and cells, and rowTables, which cuts every line at its own gaps and groups the
+        // cells by baseline. On a page with no drawn rules both run, and the guard above only
+        // asks whether half of the smaller RECTANGLE sits inside the other - which a re-reading
+        // of one column of a wider grid fails by construction, because its rect runs on past
+        // the grid's right edge while its ink does not. Measured on
+        // Prakashan_Print_Fidelity_Handbook p10: the RECORD OF ISSUE field block is drawn with
+        // no rules at all, buildTables made it a 4-column band table from x=307 to the right
+        // margin, rowTables made the same rows a correct 2-column table, the areas overlapped
+        // 0.22 and 0.29, and the page emitted the right-hand field column twice - eight lines
+        // twice in the .txt, and DATE OF ISSUE / CLASSIFICATION / Confidential / REVIEW DUE
+        // four times each in the .docx.
+        tables = dropRetellings(tables, lines);
         // A form drawn round everything can swallow a real table inside it. The bill of lading
```

and the helper, next to `recutPages` / `findTables`:

```java
    /**
     * Drops every table whose every line is already owned by a kept table.
     *
     * <p>A table is a claim on glyphs. Two claims on the same glyphs are one table, and the
     * claim to keep is the one that owns more - never the one that happens to be first in the
     * list, and never "both, because they are shaped differently". Tables are therefore walked
     * largest ink first: a table is dropped only when every one of its lines is held by a table
     * that has already been kept, which makes a tie between two identical readings keep exactly
     * one of them and makes two genuinely different tables (side by side, or stacked, or nested
     * in a form) disjoint in their ink and therefore both survive.
     *
     * <p>Only tables are compared, never a table against a paragraph: a table whose lines the
     * writer would otherwise emit as prose is not a re-telling and is not touched here.
     */
    private static List<Table> dropRetellings(List<Table> tables, List<Line> lines) {
        int n = tables.size();
        if (n < 2) return tables;
        final List<List<Line>> owns = new ArrayList<>();
        for (Table t : tables) {
            List<Line> mine = new ArrayList<>();
            for (Line ln : lines) if (ln.inside(t)) mine.add(ln);
            owns.add(mine);
        }
        Integer[] order = new Integer[n];
        for (int i = 0; i < n; i++) order[i] = i;
        java.util.Arrays.sort(order, new java.util.Comparator<Integer>() {
            @Override
            public int compare(Integer a, Integer b) {
                int c = Integer.compare(owns.get(b).size(), owns.get(a).size());
                return c != 0 ? c : Integer.compare(a, b);
            }
        });
        boolean[] kept = new boolean[n];
        List<Table> out = new ArrayList<>();
        for (Integer a : order) {
            List<Line> mine = owns.get(a);
            boolean covered = !mine.isEmpty();
            for (Line ln : mine) {
                boolean held = false;
                for (int b = 0; b < n; b++) {
                    if (b == a || !kept[b]) continue;
                    for (Line other : owns.get(b)) if (other == ln) { held = true; break; }
                    if (held) break;
                }
                if (!held) { covered = false; break; }
            }
            if (covered) continue;               // a re-telling of ink another table already holds
            kept[a] = true;
            out.add(tables.get(a));
        }
        // Keep the page's original order, so nothing downstream depends on this pass.
        List<Table> ordered = new ArrayList<>();
        for (int i = 0; i < n; i++) if (kept[i]) ordered.add(tables.get(i));
        return ordered;
    }
```

Notes on the shape of the diff: 12 added lines at the call site plus one private static method; it uses only API that already exists in this scope (`lines` is in scope at 1330, `Line.inside(Table)` is already used there); it does not touch `tableFromCells`, `rowTables`, `buildTables`, the recut, or the writer; and it is switchable, like `RECUT`, if the parent wants a flag: `static final boolean OWNED = !"false".equals(System.getProperty("p2w.owned"));`.

## 4. Risk evidence

### (b) It must not change page 10's blocks 6 and 7 — **satisfied by construction, evidence below**

Ownership of the field band, from the probe:

| block | owned lines | also held by another table? |
|---|---|---|
| 6 (x 39.69–380.84, y 168.82–~215) | 8: DOCUMENT TITLE, Print Fidelity Handbook, DOCUMENT IDENTIFIER, PFS-2026-ED1, DATE OF ISSUE, 27 November 2026, TIME IST, 11:42 | the 4 **left** lines (x 39.7) are held by no other table → **not covered → kept** |
| 7 (x 39.69–406.05, y 225.01–~270) | 8: ISSUED TO, Central Registry Mumbai, NUMBER OF COPIES, 250 — numbered 001 to 250, CLASSIFICATION, Confidential — specimen, REVIEW DUE, 26 November 2027 | the 4 **left** lines are held by no other table → **not covered → kept** |
| 8 (x 307–555, y 158–…) | 8: the right-hand column only — DATE OF ISSUE, 27 November 2026, TIME IST, 11:42, CLASSIFICATION, Confidential — specimen, REVIEW DUE, 26 November 2027 | **all 8 are inside 6 (first four) or 7 (last four)** → **covered → dropped** |

The count is the confirmation: block 8 owns exactly the eight lines the first agent measured as the duplicated `.txt` surplus. The predicate drops exactly those eight lines and nothing else, which is the same eight lines that take t12 from 88 to 0.

### (c) It must be a rule about geometry/overlap, not a special case — **satisfied**

The predicate contains no document name, page number, row count, column count, x, y or class name. It is stated as a property of ink ownership between tables on any page, and it is the same predicate on a two-table page as on a three-table page. It also does not name `buildTables` or `rowTables` — it would drop a re-telling produced by any detector, including a future one.

### (a) It must not merge or drop legitimate adjacent tables elsewhere — **argued from geometry, NOT measured. This is the gap.**

- **Side-by-side tables** own disjoint x-ranges; no line of one is inside the other (`Line.inside(Table)` requires the line's box inside the rect), so neither is covered. Both survive.
- **Stacked tables** are disjoint in y, same argument.
- **A table nested in a form** — the case the existing outer-box drop at 1330-1342 already handles (bill of lading) — is untouched, and the subset test cannot re-break it: the outer box owns its own margin lines, so it is never covered.
- **The one real hazard** is a page whose two tables share a line, e.g. a single line of text that legitimately runs across two side-by-side tables (a spanning heading inside both rects). Then the *smaller* table could be dropped if all its lines are also inside the bigger one — which can only happen when the bigger table's rect genuinely encloses all of the smaller's text, i.e. when the page really is one grid read twice. I could not find a corpus document that demonstrates this, and I did not run the corpus, per the brief. **This is the residual risk and it is why the parent must not land this on argument alone.**

## 5. Measured vs inferred effect

- **Measured (probe, this sandbox):** the field band has no drawn rules; the right-hand field column holds exactly 8 lines; block 8's rect reaches the right margin while its ink does not; the existing area guard scores 0.22 / 0.29 against the 0.5 threshold.
- **Measured (first agent, relied on):** removing block 8's 8 duplicated lines takes t12 from 88 → 0 and the document to 8/11; the `.docx` carries DATE OF ISSUE, CLASSIFICATION, Confidential, REVIEW DUE four times each.
- **Inferred (not measured):** that the predicate drops block 8 and keeps 6 and 7 on this page. The ownership table in §4(b) is computed from the PDF's own word geometry and the parent's block rectangles, not from the engine's model dump — so it is a reconstruction that agrees with the parent's measurement in every checkable respect (8 lines, right-column content, the 4x `.docx` repetition), but it is not an engine run.
- **Inferred:** no effect on any other document. Not measured.

## 6. What I did not finish

- **No build, no conversion.** `java`/`javac`/`gradle` are absent from this sandbox (`java: command not found`), and the project is a Gradle/Android layout; fetching a JDK and the dependency set was not affordable inside the 12-minute budget. So there is **no before/after block list from the engine** — the block list quoted is the parent's, and the effect is inferred (§5).
- **No corpus sample for risk (a).** The brief asks for a sample of corpus documents with two tables side by side or stacked; I did not run one, and I did not claim one. The argument in §4(a) is geometric, not empirical.
- Working tree left as cloned: nothing modified, nothing deleted, no commit, no push, no fixer claim.

**The one measurement that would prove it:** run the engine's model dump on this document with `-Dp2w.owned=false` and `-Dp2w.owned=true` and diff the page-10 table list. Proof is: before = `6 / 7 / 8` as the parent recorded; after = `6 / 7` with **identical** `top`, `colX`, `rows` and cell text for both, plus a `.txt` that loses exactly the eight right-column lines and a `t12` of 0. Then the corpus sample for (a): every document where the dump shows ≥ 2 tables on a page, re-dumped with the flag on, expecting **no table count change** anywhere except this page.
