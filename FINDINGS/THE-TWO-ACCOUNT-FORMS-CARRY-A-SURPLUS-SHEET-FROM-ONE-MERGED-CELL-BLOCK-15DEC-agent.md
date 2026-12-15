# The two Account Opening Forms carry one surplus sheet because a merged cell block is given 59 pt of a 532 pt cell

**15 Dec 2026 · read-only diagnosis · `git clone https://github.com/kavopdf/app` at `a5f6386ea`, engine
rebuilt from source in this pod · nothing committed, nothing pushed, nothing deleted, no check
weakened; the one engine edit is uncommitted in my own clone (`/scratch/work/CS`) and is REFUSED on
its own acceptance test below.**

---

## Summary

Both documents are one source page short in LibreOffice (**10 vs 9**, measured here) and several short
in Google (12 and 14 per the brief's store). The surplus sheet is **not** a `w:trHeight` defect and not
a whitespace deficit: it is the **Annexure-1 form table on source page 7**, whose declared height is
**832.45 pt on an 842.05 pt sheet** — it fits by 9.6 pt — but which LibreOffice lays at **1084.2 pt**.
Two of its 24 rows grow when the reader lays them, and both grow for the same reason: the engine merged
a whole block of the page's lines into **one paragraph inside one cell**, and then wrote that paragraph's
`w:ind w:left` from the **first line's** x. The cell is 10636 tw (531.8 pt) wide; the paragraph is given
**59.2 pt** of it in row 1 (`w:ind w:left="9452"`) and **301.3 pt** in row 22 (`w:ind w:left="4610"`),
while the block of text it carries was drawn **526.0 pt** wide on the page. The engine charges that
paragraph as **one** `w:line="200" w:lineRule="exact"` box (10 pt); the reader wraps it into **27** and
**29** lines and charges 10 pt for each, so row 1 lands at **280.2 pt against a declared 84.1** and row
22 at **325.3 pt against 231.5**. `w:trHeight … w:hRule="atLeast"` is what lets the row take the
difference, and `w:cantSplit` then moves the whole 325 pt row to the next sheet, which is the surplus
page. The general rule is therefore: **the room a cell paragraph is given must be at least the width of
the widest line it contains, and a row must be charged at the wrapped line count, not at one line box
per paragraph** — the engine already writes the wrap counter (`cellWrapLines`, `DocxWriter.java:6094`)
and never calls it, and the inset guard it already has (`:9537`) tests the *first line's* extent only,
which is 58 pt for `Annexure-1` and passes. A candidate patch that widens that test to the merged
block's own width was built and measured: it takes the table from **1084.2 pt to 855.6 pt** and the
deficit from **242 pt to 13.6 pt**, and the document stays at **10 pages** — so the arm is **refused**
as measured, and the remaining 13.6 pt is named (the 1 pt duplicate text layer wrapped inside a
456-twip cell) rather than hidden.

---

## 0. What was run, and where every number below comes from

```
git clone https://github.com/kavopdf/app /scratch/work/CS        -> a5f6386ea
bash tools/p2w-bench/build-engine.sh                            -> "engine built - ConvertAll ready (7s)"
java -cp out:libs/... ConvertOne <pdf> <dir>                    -> the .docx + the BUDGET/AUTOPAGE/FLOW log
soffice --headless --convert-to pdf --outdir <dir>/pdf <docx>   -> the render
python3 (PyMuPDF 1.28.6)                                        -> page counts, per-page ink, row rules,
                                                                   line positions, span sizes
```

Sources: `benchmarks/realworld/041122-Account_Opening_Form.pdf` and
`benchmarks/realworld/Account_Opening_Form_Fillable_filled.pdf`, both in the clone. Both are **9 source
pages** (PyMuPDF).

**The Google leg is not measured by me.** This pod has no file-staging tool (`gverify.py` / `gpage.py`
stage through `upload(path=…, tool_slug=…)`, which is a platform tool and is not in this run's tool
list), and every Drive write path here takes an `s3key`. So the Google numbers below are **quoted, with
their provenance**, never taken. Where I quote them I say so.

**One correction to the brief, stated because the two documents' Google counts are the premise of the
task.** `benchmarks/gverify/041122-Account_Opening_Form.json` holds `pages=12, engine=cfc62ded2403cb34`
and `Account_Opening_Form_Fillable_filled.json` holds `pages=14, pages_previous=12,
engine=574f5e4b1eddaf85`. The repository's own **direct export measurement** on
`877bcc93804498a0` — `FINDINGS/15DEC-GOOGLES-OWN-INK-MEASURED-ALL-13-REFUSALS-15DEC-relay.md`, taken
twice under two suffixes with a per-document docx hash — answers **14 and 14**, and that finding names
the store's 12 as the known-bad `refresh-google.py` / `fs[0]` artefact. The refusal count is unaffected
(both are refused either way); the *size* of the surplus is, and it is 5 and 5 on that measurement, not
3 and 5. I have used the brief's numbers where the brief asks for them and flagged the disagreement.

---

## 1. The two documents, reproduced

`soffice` on the docx the tree's engine writes:

| document | source | LibreOffice (my render) | verdict |
|---|---:|---:|---|
| 041122-Account_Opening_Form | 9 | **10** | refused, +1 |
| Account_Opening_Form_Fillable_filled | 9 | **10** | refused, +1 |

Per-sheet text ink from the same render (PyMuPDF, lowest text block bottom):

```
041122 / Fillable, LO sheets 1..10, text-ink pt:
  260.3  338.5  839.1  641.7  120.7  102.5  747.1  325.6  800.4  839.1
```

Sheet 8 is the surplus. Its text is `Verification I, ______ do hereby declare …` followed by `7` — i.e.
**rows 22 and 23 of the 24-row Annexure-1 table, the tail of source page 7**. Nothing on source page 8
is on sheet 8: sheet 9 opens with `Instruction:` which is source page 8's first line. The two
documents' renders are identical sheet for sheet, because the Fillable variant is the same body with a
few more rows in section 1.

### 1a. Which rows of that table grow, measured from LibreOffice's own row rules

The table is fully ruled, so its row boundaries are the horizontal strokes in the render. Sheet 7:

```
rule y:  0.2  23.4  303.6  321.1  338.6 ... 530.5  571.5  588.8  606.0  636.3  677.3  718.3  759.1
pitch:    23.2 280.2   17.5   17.5  17.6  ...  41.0   17.3   17.2   30.3   41.0   41.0   40.8
declared (w:trHeight/20, twips from word/document.xml):
          23.1  84.1   17.2   17.3  17.4  ...  41.0   17.3   17.2   29.1   41.0   41.0   40.8
```

Rows 2–21 lay at their declared height to within 0.4 pt. **Two rows do not:**

| row | declared `w:trHeight` | laid by LibreOffice | surplus |
|---|---:|---:|---:|
| row 1 (the `Annexure-1 / FORM NO.60` header band) | 84.1 pt (1682 tw) | **280.2 pt** | **+196.1 pt** |
| row 22 (`Verification I, …`) | 231.5 pt (4630 tw) | **325.3 pt** | **+93.8 pt** |

Table as the engine declares it: **16649 tw = 832.45 pt** (sum of the 24 `w:trHeight`, and the engine's
own page model agrees: `FLOW page=7 flowTw=16842 budgetTw=16841`). Table as LibreOffice lays it:
23.2 + 280.2 + 455.5 (rows 2–21) + 325.3 = **1084.2 pt**. On an 842.05 pt sheet the difference is the
whole surplus sheet, and it is 3.8× the 9.6 pt the declared table had to spare — which is why no
whitespace shave reaches it.

---

## 2. The construct, quoted

Both growing rows are the same shape: **one `w:tc` of 10636 tw holding one `w:p` whose `w:ind w:left`
leaves a sliver of the cell, carrying a block of text the page drew 526.0 pt wide.**

### Row 1 — `word/document.xml` of `041122-Account_Opening_Form.docx`

```xml
<w:tr><w:trPr><w:trHeight w:val="1682" w:hRule="atLeast"/><w:cantSplit/></w:trPr>
  <w:tc><w:tcPr><w:tcW w:w="363" w:type="dxa"/></w:tcPr>
    <w:p><w:pPr><w:pStyle w:val="TableText"/><w:snapToGrid w:val="0"/>
      <w:spacing w:before="0" w:after="0" w:line="1" w:lineRule="exact"/></w:pPr></w:p></w:tc>
  <w:tc><w:tcPr><w:tcW w:w="10636" w:type="dxa"/></w:tcPr>
    <w:p><w:pPr><w:pStyle w:val="TableText"/><w:snapToGrid w:val="0"/>
      <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
                 w:before="0" w:after="0" w:line="200" w:lineRule="exact"/>
      <w:ind w:left="9452"/></w:pPr>
      <w:r><w:rPr><w:rFonts w:ascii="Effra" w:hAnsi="Effra" w:cs="Effra"/><w:b/>
        <w:color w:val="2A2076"/></w:rPr>
        <w:t xml:space="preserve">Annexure-1 Income-tax Rules, 1962 FORM NO.60 [See second proviso
        to rule 114B] Form for declaration to be filed by an individual or a person (not being a
        company or firm) who does not have a permanent account number and who enters into any
        transaction specified in rule 114B</w:t></w:r></w:p></w:tc>
  …
```

### Row 22 — the same file

```xml
<w:tr><w:trPr><w:trHeight w:val="4630" w:hRule="atLeast"/><w:cantSplit/></w:trPr>
  <w:tc><w:tcPr><w:tcW w:w="10636" w:type="dxa"/></w:tcPr>
    <w:p><w:pPr><w:pStyle w:val="TableText"/><w:snapToGrid w:val="0"/>
      <w:spacing w:beforeAutospacing="0" w:afterAutospacing="0"
                 w:before="0" w:after="0" w:line="200" w:lineRule="exact"/>
      <w:ind w:left="4610"/></w:pPr>
      <w:r><w:rPr><w:rFonts w:ascii="Effra" …/></w:rPr>
        <w:t xml:space="preserve">Verification I, _______________________________________
        do hereby declare that what is stated above is true to the best of my knowledge and
        belief. … unless PAN is applied for and column 21 is duly filled.</w:t></w:r></w:p></w:tc>
```

### The arithmetic the two fragments decide

| | row 1 | row 22 |
|---|---:|---:|
| cell width `w:tcW` | 10636 tw = 531.8 pt | 10636 tw = 531.8 pt |
| `w:ind w:left` | 9452 tw = **472.6 pt** | 4610 tw = **230.5 pt** |
| room left for the paragraph | **59.2 pt** | **301.3 pt** |
| width the page drew the block | **526.0 pt** (source p7, x 42.5→568.8) | **526.0 pt** (same) |
| lines the engine charges | **1** (`w:line="200"` = 10 pt) | **1** (10 pt) |
| lines LibreOffice lays | **27** (280.2 pt) | **29** (325.3 pt) |

The source page drew those two blocks as **6** and **17** lines at 10 pt across 526.0 pt (source page 7,
measured with PyMuPDF: lines at x0=42.5, x1=568.8, pitch 12–16 pt). The docx merged each block into one
paragraph, then indented it to where the block's *first* line started — `Annexure-1` at x≈472,
`Verification` at x≈271 — and the reader re-wrapped the merged text into the sliver that was left.
526.0/59.2 = 8.9× and 526.0/301.3 = 1.75×; the measured wrap is 27/6 = 4.5× and 29/17 = 1.7×.

### `DocxWriter.java` — where each piece is emitted

Line numbers are read out of this clone (`a5f6386ea`), not copied from a finding.

| what | file:line | code |
|---|---|---|
| the row declaration | `DocxWriter.java:9479-9481` | `inner.append("<w:tr>"); if (rowTwHere > 0) { inner.append("<w:trPr><w:trHeight w:val=\"").append(rowHeightTw).append("\" w:hRule=\"atLeast\"/><w:cantSplit/></w:trPr>"); }` |
| the per-paragraph inset (the 9452 / 4610) | `DocxWriter.java:9950-9952` | `int pInset = Float.isNaN(cp.indentPt) ? insetTw : (int) Math.max(0L, Math.round(cp.indentPt * TWIPS_PER_PT));` |
| the inset written onto the paragraph | `DocxWriter.java:9959` / `:10274` | `if (insetTw > 0) inner.append("<w:ind w:left=\"").append(insetTw).append("\"/>");` |
| the **only** check on that inset | `DocxWriter.java:9537-9542` | `int needTw = Float.isNaN(textR) ? 0 : (int) Math.ceil(textR) + 20; boolean textOverflows = !Float.isNaN(textR) && textR > 0f && insetTw + needTw > spanTw; if (textOverflows) insetTw = Math.max(0, spanTw - needTw);` |
| the cell content charge (one box per paragraph, **no wrap term**) | `DocxWriter.java:10240-10266` | `cellParasTw(…)` — `total += paraBeforeTw(cps, q, rowLineTw); total += paraBoxTw(cps, q, rowLineTw);` |
| the wrap counter that would charge it, **written and never called** | `DocxWriter.java:6094` | `private static int cellWrapLines(PdfToWord.Box b, Ctx ctx, int indTw, int rightTw)` — its own javadoc: *"A cell is a fixed rectangle. The page's line was drawn at the page's width, so when the column pass puts it in a narrower cell the renderer breaks it up and charges one line box per piece - and the model charges one for the whole paragraph."* `grep -n cellWrapLines DocxWriter.java` returns the definition only: no call site. |
| where the inset guard would have to be asked | `DocxWriter.java:9537` | `needTw` is built from `cellRTw(t, r, c)`, which is `right - left` of the cell's **recorded text extent** — the first line's box. `Annexure-1` is 58 pt wide, so `9452 + 1180 < 10636` and the guard passes. |

The cell's own paragraph is written by `cellParaXml` (`:10268`), which takes `insetTw` as its
`w:ind w:left` and the paragraph's `w:line` box from `paraBoxTw` — one box, whatever the paragraph
wraps to.

---

## 3. The engine's judged height against the two renders

### Against LibreOffice (measured, this pod)

| page | engine `FLOW` `writtenTw` (judged) | judged pt | LO laid pt (rule geometry) | gap |
|---|---:|---:|---:|---:|
| 7 | 16730 | **836.5** | **1084.2** | **+247.7** |
| 8 | 16644 | 832.2 | 832.2 (the table's tail, 325.6 pt of text) | 0 |

The engine believes page 7 fits with 5.5 pt to spare (`flowTw=16842 budgetTw=16841 overTw=+1` — it
records the page as exactly full, not over). LibreOffice spends 247.7 pt more than the model on the same
page, and the whole of that is the two rows above.

### Against Google (quoted, not measured here)

The engine's own Google estimate, from the same run's `AUTOPAGE`/`BUDGET` lines (twips, budget 16841):

| page | judged Google pt | vs 842.05 pt sheet |
|---|---:|---:|
| 1 | 1133.4 | +291 |
| 2 | 1032.5 | +190 |
| 3 | 349.8 | −492 |
| 4 | 1057.6 | +216 |
| 5 | 1196.0 | +354 |
| 6 | 1136.0 | +294 |
| 7 | **846.1** | **+4.1** |
| 8 | **844.2** | **+2.1** |
| 9 | 623.6 | −218 |

So on the engine's own model of Google, **seven of the nine sections are over the paper before the
renderer is consulted**, and the per-page auto rewrite (`SHAVE … writtenTw=16436` on pages 1, 2, 4;
`18510`/`18240` on 5 and 6) is what holds them. The two pages the rewrite cannot pull back are **7
(+81 tw) and 8 (+42 tw)** — the Annexure-1 table's page and the page after it. That is where Google's
extra sheets come from on this document, on this model.

The repository's direct Google-export measurement of this document
(`FINDINGS/15DEC-GOOGLES-OWN-INK-…`, 14 sheets) reports ink bottoms
`817.3 817.9 826.9 583.5 839.8 819.5 826.2 745.4 789.0 800.7 800.5 122.0 794.5 839.8`. Sheet 4
(583.5) and sheet 12 (122.0) are the short ones, i.e. the sheets a section spilled *onto*; that is the
same shape my model predicts for sections 7 and 8 (a table row that cannot split moving whole, then
the rest of the section following it). **I have not verified that mapping** — see §7.

---

## 4. Is it a table row charged too tall, a `w:spacing` the reader lays larger, a picture band, a
`w:trHeight`, or a construct Google ignores? — the measurements that decide it

Five surgical edits on **copies** of the emitted `.docx` (never the engine), each rendered with the same
`soffice`. Nothing else changed in any of them.

| # | edit | LO pages | verdict |
|---|---|---:|---|
| 0 | none (baseline) | **10** | — |
| A | drop `w:ind w:left="4610"` on row 22's paragraph only | 10 | not sufficient alone: the block stops re-wrapping (29 lines → 19, ending at y=723 instead of 839) and the row drops from 325.3 to 251.5 pt, but row 1's 9452-twip indent is still there |
| B | **`w:hRule="atLeast"` → `"exact"` on all 88 rows** | **9** | **REFUSED — it closes the page by clipping.** The row is held at 231.5 pt, its rule falls at y=791.3, and the block needs 29 lines from y=559.9 to y=849.9: **23 of the 29 lines are drawn and 6 (59 pt) are cut off at the rule**, the survivors fragmenting into single characters (`d`, `h`, `h b`, `hi h`, `l`) at y=789.9 |
| C | remove every `<w:cantSplit/>` | 10 | refuted — the split rule is not the carrier |
| D | drop **every** `w:ind w:left ≥ 4000` (38 of them) | 10 | table 1084.2 → **855.6 pt**; sheet 8 now carries one line, `7` |
| E | D + `<w:tblCellMar>` top/bottom/left/right = 0 on all 26 tables | 10 | cell margins are not the carrier |
| F | remove `w:trHeight` on row 22 | 10 | **row 22 still lays at 251.5 pt with no `w:trHeight` at all** |
| G | widen the 456-twip sliver column to 4560 tw and the 10636-twip column to 6532 (the grid still sums to 11455) | 10 | moves the surplus, does not close it: the table now ends at y=585.1 but the *wide* cell is 326.6 pt, so the verification block re-wraps worse and still moves to sheet 8 |

What each of those rules out, and what is left:

* **Not a `w:trHeight` defect (F).** With the row's `w:trHeight` deleted the row still lays at 251.5 pt
  — the height is set by the *content*, and `w:hRule="atLeast"` is only what permits the row to take
  it. Editing the number, or the rule, cannot make the row shorter without clipping (B).
* **Not `w:cantSplit` (C)**, and **not cell margins (E)**.
* **Not a whitespace deficit.** The page has 5.5 pt of judged room and the table needs 242 pt more than
  it declares. There is no gap on that sheet of that size: this is the brief's "the deficit is far
  larger than any gap the page holds", reproduced.
* **Not a picture band.** There is no `w:footer*.xml` in either package and `w:pgMar` is all zero; the
  2,653 `wp:anchor` drawings are `behindDoc="1"` / `wrapNone` / `relativeFrom="page"`, and inlining
  them was measured at 36 sheets in `FINDINGS/THE-THREE-BIG-FORMS-…-14DEC-agent.md` §3(c).
* **It is a paragraph the reader lays larger than the writer charged (A, D).** The `w:spacing` element
  that lies is not `w:before` or `w:line` — it is the *absence* of a wrap term: the paragraph is
  charged one `w:line` box and laid 27/29 of them, and the `w:ind` is what forces the wrap.
* **For Google, the same page plus the `lineRule="exact"` construct.** Google does not implement
  `w:lineRule="exact"` (`FINDINGS/00_pA-01-PAGECOUNT-8-FOUR-MECHANISMS-01DEC.md` §3), so every one of
  the 777 `w:line="1" w:lineRule="exact"` boxes on this document is laid as a real line there, and the
  engine's `googleExtraTw` is its estimate of that. The engine's own model already puts pages 7 and 8
  over the paper (§3). **This half is quoted, not measured by me.**

---

## 5. The general rule, and the candidate patch

### 5a. The rule

> **A paragraph inside a table cell must be given at least the width of the widest line it contains,
> and a row must be charged at the number of lines the reader will lay, not at one line box per
> paragraph.**
>
> Two clauses, both general, no document named:
> 1. **Inset.** For every cell paragraph, `w:ind w:left ≤ w:tcW − widest line of the block`. The page
>    already recorded every line it drew in that cell (`PdfToWord.Table.parasAt`), and the page's own
>    leftmost x for the block is the indent that lets the block be laid as the page drew it.
> 2. **Charge.** The row's content height is `Σ over paragraphs of (w:before + ceil(textWidth /
>    (w:tcW − inset)) × lineBox)` — which is what `cellWrapLines` (`:6094`) already computes and no
>    caller uses.

### 5b. The patch I built, and what it measured

Uncommitted, in my clone only, at `app/src/main/java/com/kavopdf/app/engine/DocxWriter.java`. It
widens the *existing* guard at `:9537` — the one whose own javadoc is the story of this defect, written
for the single-line case (`343_air_waybill`, `gst-invoice-with-qr-code`) — so that it asks about the
merged block instead of its first line, and applies the same clamp to the per-paragraph inset at
`:9950`, which bypassed the guard entirely:

```diff
-                int needTw = Float.isNaN(textR) ? 0 : (int) Math.ceil(textR) + 20;
-                boolean textOverflows = !Float.isNaN(textR) && textR > 0f
-                        && insetTw + needTw > spanTw;
+                // THE ROOM THE BLOCK NEEDS, NOT THE ROOM ITS FIRST LINE NEEDS. When the reader
+                // merged several of the page's lines into ONE paragraph in this cell, that
+                // paragraph is what the renderer wraps: it fills (cell - inset) and breaks, and
+                // every extra line it takes grows the row past its w:trHeight.
+                float widestPt = 0f;
+                for (PdfToWord.Table.CellPara cp : t.parasAt(r, c)) {
+                    int nc = 0;
+                    String s = cp.text == null ? "" : cp.text;
+                    for (int q = 0; q < s.length(); q++) if (s.charAt(q) > ' ') nc++;
+                    if (nc > 0) {
+                        float em = cp.size > 0f && !Float.isNaN(cp.size) ? cp.size : 10f;
+                        widestPt = Math.max(widestPt, nc * 0.5f * em);   // the cellWrapLines bound
+                    }
+                }
+                if (cell != null && !cell.isEmpty()) {                    // the string-cell bound
+                    int nc = 0;
+                    for (int q = 0; q < cell.length(); q++) if (cell.charAt(q) > ' ') nc++;
+                    if (nc > 0) {
+                        float em = r < t.sizes.size() && c < t.sizes.get(r).size()
+                                && t.sizes.get(r).get(c) != null && t.sizes.get(r).get(c) > 0f
+                                ? t.sizes.get(r).get(c) : 10f;
+                        widestPt = Math.max(widestPt, nc * 0.5f * em);
+                    }
+                }
+                int needTw = widestPt > 0f
+                        ? (int) Math.ceil(widestPt * TWIPS_PER_PT) + 20
+                        : (Float.isNaN(textR) ? 0 : (int) Math.ceil(textR) + 20);
+                boolean textOverflows = needTw > 0 && insetTw + needTw > spanTw;
                 if (textOverflows) insetTw = Math.max(0, spanTw - needTw);
```

and, at the per-paragraph inset (`:9950`), the same test so the two cannot disagree — the lesson
`gst-invoice-with-qr-code` already paid for at `:9530`:

```diff
                         int pInset = Float.isNaN(cp.indentPt) ? insetTw
                                 : (int) Math.max(0L, Math.round(cp.indentPt * TWIPS_PER_PT));
+                        if (needTw > 0 && pInset + needTw > spanTw) {
+                            pInset = Math.max(0, spanTw - needTw);
+                        }
```

**Measured, on a rebuild of the tree's own engine with only this change:**

| | before | after |
|---|---:|---:|
| row 1's inset | 9452 tw | **109 tw** |
| row 22's inset | 4610 tw | **569 tw** |
| table as LibreOffice lays it | 1084.2 pt | **855.6 pt** |
| deficit against the 842.05 pt sheet | **242.1 pt** | **13.6 pt** |
| LO sheet 8 carries | rows 22–23, 325.6 pt of text | one line: `7` |
| **LO page count** | **10** | **10** |

**The acceptance test is the page count, and the arm fails it.** 10 → 10 on both documents
(`soffice`, PyMuPDF). The surplus is not closed; 94.4 % of it is removed and the last 13.6 pt is not.

**Blast radius, which is the second reason to refuse it as written:** on this one document the change
rewrites **348 of 1037 `w:ind w:left` values**, most of them by a few twips (145→148, 139→170, 31→116),
because the `0.5 em` bound over-estimates in narrow cells. That is the shape of arm 43 in
`FINDINGS/16DEC-PAGE-COUNT-ARMS-TRIED-AND-UNTRIED-…` (cleared one refusal, cost `25_signature`
2.05→22.62 on the pixel leg). A landing version needs the bound taken from the page's own line widths
(`parasAt` `right − x`, which fired on 0 cells here because the merge keeps only the first line's box)
rather than from a character average — i.e. the real repair is upstream, in the merge that produces one
`CellPara` per block.

### 5c. The residual 13.6 pt, named

After the patch the table is 855.6 pt against an 842.05 pt sheet, and the whole of the remainder is
**row 22's second cell**: `w:tcW=456` tw (22.8 pt) holding the 17-paragraph **1 pt duplicate text
layer** (`w:sz w:val="2"`, `w:line="24" w:lineRule="exact"`, `w:before` gaps summing 4016 tw = 200.8 pt).
At 22.8 pt of width each 1 pt paragraph wraps into ~3 lines, so the cell lays ~51 lines where 17 are
charged: 251.5 pt laid against 231.5 pt declared. Measured directly (edit F: the row is 251.5 pt with
no `w:trHeight`). The fix is the same rule applied to the *cell*: a cell must not be narrower than the
one line per source line it carries, or its wrapped height must be charged — and a 1 pt duplicate layer
that already exists at full size in the neighbouring cell is a candidate for not being charged as row
content at all. I did not build that arm.

### 5d. The measurement I would accept or refuse the next arm on

1. `soffice` page count **9 on both documents** (the primary test — the arm above gives 10 and is
   refused on this alone);
2. row 1 and row 22 laid at **≤ their declared `w:trHeight`**, read off the render's own horizontal
   rules (not off the model);
3. `word/document.xml` diffed against the parent commit for the **whole 244**, with the count of
   changed bodies reported — a change that rewrites 348 indents on one document needs a corpus number,
   not a document number;
4. `regress.py --check` on the full corpus, and the Google leg re-measured through `gpage.py` on a
   fresh build (the parent commit must be rebuilt for the comparison: the pod's prebuilt `out/` is not
   a HEAD build).

---

## 6. What would refute this diagnosis

* **If LibreOffice's surplus sheet were not the table tail.** It is sheet 8 and its text is
  `Verification I, …` + `7`, and sheet 9 opens with source page 8's first line. If a render on a clean
  build of the parent commit put anything else on sheet 8, the row attribution is wrong.
* **If the two rows did not grow.** Measured from the render's own rules: 84.1→280.2 and 231.5→325.3.
  A render in which rows 1 and 22 lay at their declared heights refutes the mechanism outright, and
  the surplus would have to come from somewhere else on the sheet.
* **If the indent were not the cause.** Edit D (drop every indent ≥ 4000) moves the table from 1084.2
  to 855.6 pt. If the same edit left the table at 1084 pt, the indent is a bystander and the wrap is
  being forced by the cell width alone.
* **If a paragraph charged one line could not wrap.** The strongest single refutation: a render of this
  table in which a paragraph carrying 526 pt of text in 59.2 pt of room lays on **one** line.
* **For the Google half, which I did not measure:** the diagnosis predicts that Google's surplus sheets
  are the second sheets of sections **7 and 8** (the table's page and the one after), that Google's
  sheet carrying the verification block shows the same re-wrapped sliver, and that its page 4
  (583.5 pt of ink on the 14-sheet export) is the tail of a section that spilled rather than a section
  that overflowed at its own end. If Google's export shows the surplus on sections **1, 3 or 9** —
  which the `δ`-window model in `FINDINGS/THE-THREE-BIG-FORMS-…-14DEC-agent.md` §3(e) predicts for the
  12/12/13 counts — then the Google surplus is the `lineRule="exact"` box count and **not** this table,
  and the two renderers' refusals have two different causes on these documents. That is the single
  measurement I would take first, and it needs a Drive round trip this pod could not make.
* **If the 12 and 14 in the store were right** and the 14/14 of `15DEC-GOOGLES-OWN-INK-…` were the
  artefact, the surplus is 3 and 5 and the mapping above changes; the refusal is the same either way.

---

## 7. What is complete, and what is missing

**Complete, measured here:** the LibreOffice leg on both documents (page counts, per-sheet ink, row
geometry, line positions, span sizes); the XML constructs and their `file:line`; seven surgical edits
that separate the candidates; the candidate patch built and measured, and refused on its own acceptance
test; the residual, located and quantified.

**Missing:** a Google render. This pod has no file-staging tool, so `gpage.py`/`gverify.py` cannot run
here and every Google number above is quoted with its provenance. The brief's 12/14 and the
repository's own 14/14 disagree; that is recorded, not resolved.

**Not done, and deliberately:** nothing was committed, pushed, deleted, or exempted; no check was
loosened; the engine edit sits uncommitted in my clone and is reported as refused.
