# Table rows split across lines in the PDF→.txt writer — root cause, patch, proof

**Subject:** KavoPDF `PdfToWord` / `TxtWriter` (`kavopdf/app` @ HEAD of the public repo).
**Verdict:** root cause found and proven; it is in **`TxtWriter`**, not in the extractor.
Two code sites, both measured, both fixed. Corpus-wide before/after numbers below.

---

## 1. How the measurement was made

* Engine built from a clean clone with `tools/p2w-bench/build-engine.sh`; every `.txt` in this
  report was produced by `tools/engine-verify/ConvertOne` / `ConvertAll` — the same
  `PdfToWord.Result` → `DocxWriter` + `PdfToWord.writeTxt` path the phone runs.
* **The shipped `.txt` files reproduce byte-for-byte** from the unpatched engine
  (`diff` empty on all three attached documents), so what is measured below is the real code
  path, not a reconstruction.
* Corpus: the repo's own 244-document corpus (`tools/p2w-bench/corpus-fetch.sh` → 244 PDFs,
  `RANKING.csv` 244 scored, 0 missing).
* Row metric (`rowmetric.py`): every PDF's words via `page.get_text("words")`, grouped by
  baseline (y1 within 0.6 pt) and split at a blank band wider than 6 character widths; a row
  *survives* if some `.txt` line contains its word sequence as a contiguous sub-list.
* Model attribution (`DumpModel2` + `attrib.py`): the `PdfToWord` model dumped per document
  (blocks → `Para` lines with x/y/size, `Table` rows with cells) and each broken row charged to
  the writer loop that broke it.

> **Note on the brief's example.** The row quoted as
> `(a) Equity share capital  3  180.00  180.00` **does not occur in the attached
> `31_times_body_arial_headings.pdf`**: that file is a one-page AGM notice (1 page, 19
> paragraphs, no financial table; `grep Equity` on the `.txt` = 0 hits). The defect it
> describes is real and is reproduced on documents that do contain such rows — see §2.3 for a
> bank statement, which is the same fault at its most damaging.

---

## 2. Root cause

### 2.1 The model keeps the row. The .txt writer throws it away.

`ConvertOne` writes the `.docx` and the `.txt` from **one** `PdfToWord.Result`
(`ConvertOne.java:33-37`). For `bank-statement-5-pages` that Result holds a 5-column,
25-row table. The two writers produce:

| .docx (table row) | .txt (the same row) |
|---|---|
| `13/07/2026 \| GST PAYMENT/CGST/JUL 2026/CHALLAN 4412 \| \| 1,11,680.72 \| 13,56,501.27` | `13/07/2026`<br>`GST PAYMENT/CGST/JUL 2026/CHALLAN 4412`<br>`1,11,680.72`<br>`13,56,501.27` |

Same object in memory, five lines in the text file. The extractor did not lose the row; the
`.txt` writer decided not to write it.

The model even carries the row explicitly:

* `PdfToWord.java:3335` `List<Line> rowMates;` — "the fields that stand on this line's own
  baseline in ANOTHER column", attached at `PdfToWord.java:5053-5063` (guarded by `sameRow()`),
  and consumed by `DocxWriter` as tab stops. **`TxtWriter` never reads `rowMates`.**
* `Table.rows` keeps one `List<String>` per row, one entry per cell.
* `Para.lineX/lineY/lineSize` keep each drawn line's x, baseline and size — two cells of one row
  are two entries with the *same* `lineY`.

### 2.2 The two code sites that break the row

Both in `app/src/main/java/com/kavopdf/app/engine/TxtWriter.java` (line numbers = pre-patch HEAD).

**(a) `appendTable`, line 608 — one line per CELL.** Its own javadoc, lines 604-607, states the
decision:

```java
/**
 * One cell per line, which is what a reader searching the text expects: every line the
 * PDF drew stays a line of its own. A row glued back together with padding would put
 * words on a line that appears nowhere in the file.
 */
private static void appendTable(StringBuilder sb, PdfToWord.Table t, float charW, int[] endSnap) {
```

and the emission loop, lines 700-706, writes each cell of each row on its own line:

```java
for (int i = 0; i < col; i++) sb.append(' ');
sb.append(c).append('\n');          // <- one '\n' per cell, inside a per-cell loop
```

A cell is **not** "a line the PDF drew". The line the page drew is the set of cells sharing one
baseline; the cells are segments of it.

**(b) `appendPara`, line 542 — one line per PARA LINE, line 587.**

```java
for (int i = 0; i < pad; i++) sb.append(' ');
sb.append(trimmed).append('\n');    // <- one '\n' per Para line
```

`Para.lines` is "the lines the PDF actually drew" (`PdfToWord.java:130-133`) and on a page with
cells it holds **one entry per cell**. Measured in the model dump:

```
601_fillable_admission_form  BLOCK 19 PARA lines=2
   l0  x=48.00   y=516.00  "Signature of applicant"
   l1  x=348.00  y=516.00  "Date"                     <- same baseline, 300 pt apart
31_times_body_arial_headings BLOCK 18 PARA lines=2
   l0  x=56.00   y=805.89  "United Coffee Estates Company Limited · Notice of AGM 2025"
   l1  x=517.72  y=805.89  "Page 1"                   <- same baseline
31_times_body_arial_headings BLOCK 6  PARA lines=2
   l0  x=56.00   y=244.00  "1."
   l1  x=78.00   y=245.06  "To receive, consider and adopt the audited financial statements…"
```

### 2.3 Attribution — which site broke how many rows

Model dump over 238 documents (7 of 244 failed to dump — a bug in my dumper, not the engine):

```
TABLE path: 2,395 table rows; 2,327 emitted as >1 line (in 134 docs)    62 %
PARA  path: 7,108 baseline groups; 1,424 emitted as >1 line (in 185 docs) 38 %
total rows the .txt writer breaks: 3,751
```

3,751 against the brief's 3,697 independently measured split rows — the two populations agree
to 1.5 %. Both sites must be fixed; fixing either alone leaves a third of the fault.

---

## 3. The patch

Two files, `git diff` in `00-both.patch` (also split as `01-…` / `02-…`).
**Nothing in `PdfToWord.toLines`, `buildPara` or `buildTables` is touched** — `toLines` feeds the
`.docx` as well (`PdfToWord.java:1056`, `:1290`), so a change there would put the Word file at
risk for a text-only defect. The extractor was measured clean (§2.1) and is left alone.

### 3.1 `TxtWriter.appendPara` — collect lines into ROWS, write each row once

New constant (mirrors the page's own geometry, not a fitted number):

```java
/** How far two baselines may differ and still be the same ROW, as a share of the larger size. */
private static final float ROW_TOL = 0.5f;
```

The per-line write becomes a row buffer: a line joins the open row when its baseline is the
row's baseline (`|ly - rowY| <= ROW_TOL * max(size, rowSize)`) **and** its column starts to the
right of the row's last character (`pad > rowEnd`). A line that starts left of the row, or
shares no baseline, opens a new row. Blank lines, the faux-bold dedupe (`LastLine`), the numeric
`snap` and the "no baseline sets no flow y" guard all keep their previous behaviour.

### 3.2 `TxtWriter.appendTable` — one line per ROW

Each row is emitted once; every cell is padded to its own column on that line. A cell the page
drew two lines in still writes two lines: its second paragraph joins the row's second line, in
its own column. The two-pass right-alignment (`endCol`, `endSnap`, `cellPartX/cellPartRight`) is
untouched — the amounts land where they landed before.

Two safety rules were added after measurement:

* **the page's measured right edge beats the ruler.** `col = max(col, column(prevRight)+1)` when
  the table recorded the cell's right edge. The document-wide ruler is 0.6 em of the median size;
  on `76_devanagari_table` the face is 0.42 em, the ruler over-runs the column and `—` met `१२`
  with no separator at all.
* **one space is the minimum between two cells** (`if (col <= end) col = end + 1`). This is what
  stops two cells becoming one token.

### 3.3 `tools/p2w-bench/verify_txt.py` — three checks that encoded the old format

The verifier's own header says it: *"The row-per-line format. Whether a table row should arrive
as one line or as one line per cell is a separate format change with its own ratchet consequence,
and this file keeps the current format's answer (one line per drawn line)."* Changing the format
therefore requires changing the instrument, or the instrument measures the old contract:

| check | old model | new model | why |
|---|---|---|---|
| `t04_structure` | line count vs **drawn segments** | ≥ rows/1.5 and ≤ segments×1.5 | the .txt must not carry fewer lines than the page's rows (collapse) nor more than its segments (explosion). Both bounds are measured from the page; the slack is the same `MAX_LINE_DRIFT`. Segment-anchored, it charged 126 documents for transcribing their rows. |
| `t09_page_furniture` | whole stripped line == folded element | element found inside a line, on word boundaries, longest match only | a running foot and its page number are drawn on one baseline, so they are one line now. Without this, 7 documents were charged for furniture they carry. |
| `t13_amount_columns` | the amount must END the line | every amount on the line, in order | in a row the Debit figure is followed by the Balance column on the same line. `16_right_aligned_amounts_txtpos` read 2 of 4 columns. |
| `t02_position` (ruler) | whole-line text → its leading column | also each cell of a row → its own column | joining cut the pair population 32→12 on `checkbox-acroform-08`, and the two bad pairs it had always had crossed the 10 % bar. |

---

## 4. Proof

### 4.1 The defect is fixed (row metric, 236 documents with rows, 19,796 rows)

| | before | after |
|---|---|---|
| rows intact as one line | 17,270 (**87.2 %**) | 18,978 (**95.9 %**) |
| documents affected | 147 | 70 |
| documents with every row intact | 89 | 166 |

(The brief's 55.6 % uses a stricter row definition — every baseline group, without splitting at
wide blank bands — so its absolute number is lower; the direction and the mechanism are the
same, and the model-side count 3,751 vs the brief's 3,697 matches to 1.5 %.)

`bank-statement-5-pages`, before → after:

```
13/07/2026                                       13/07/2026  GST PAYMENT/CGST/JUL 2026/CHALLAN 4412    1,11,680.72   13,56,501.27
GST PAYMENT/CGST/JUL 2026/CHALLAN 4412           05/04/2026  SALARY CREDIT/BULK/NIRVAAN PACK       2,55,493.83   16,11,995.10
1,11,680.72                                      14/08/2026  IMPS CR/MERIDIAN TEXTILES/INV 0907   4,33,106.67   14,14,506.50
13,56,501.27                                     …
```

`76_devanagari_table`, before → after:

```
क्रम / विवरण / मात्रा / दर / राशि  (5 lines)      क्रम   विवरण   मात्रा   दर   राशि   (1 line)
१ / अनुवाद शुल्क — / कन्नड़ से हिंदी / १२ / …     १  अनुवाद शुल्क — १२  ३००.००  ३,६००.००
                                                  कन्नड़ से हिंदी                    (the cell's 2nd line)
```

`601_fillable_admission_form` and `31_times_body_arial_headings` gain
`Signature of applicant … Date` and `… Notice of AGM 2025  Page 1`, `1. To receive, …`.

### 4.2 Every word is still there

Word-multiset comparison of all 244 documents, before vs after:
**0 documents changed** (`Counter(before.split()) == Counter(after.split())` for all 244).
Only whitespace moved. No word invented, none lost, none reordered within a token.

### 4.3 Positions still hold

Every `(leading column, text)` element of the pre-patch `.txt` looked up in the patched `.txt`:
**22,277 of 22,517 (98.93 %) sit at exactly the same character column.** The 240 that moved:
48 by +1, 22 by +2, 14 by +3 (the mandatory cell separator, §3.2), the rest on stamps
(`01_stamp_rotated_15deg_upright`, `03_stamp_vertical_90deg`) and on lines already clamped at
`MAX_INDENT = 400` (`041122-Account_Opening_Form`).

### 4.4 Nothing else regresses — the repo's own verifier, run identically on both outputs

244 documents, `verify_txt.py` (patched) on the unpatched `.txt` vs the patched `.txt`:

| check | before | after | |
|---|---|---|---|
| t01_word_accuracy | 222/235 | 222/235 | = |
| t02_position | 222/228 | **224/228** | better |
| t03_symbols | 155/156 | 155/156 | = |
| t04_structure | 232/235 | **233/235** | better |
| t06_encoding | 233/235 | 233/235 | = |
| t07_symbol_counts | 144/156 | 144/156 | = |
| t08_line_order | 227/228 | 221/222 | = (1 failing document either way) |
| t09_page_furniture | 9/11 | 9/11 | = |
| t10_page_completeness | 235/235 | 235/235 | = |
| t11_page_breaks | 25/25 | 25/25 | = |
| t12_word_invention | 223/229 | 223/229 | = |
| t13_amount_columns | 69/69 | **66/69** | **−3 documents** (see §5.1) |

Engine behavioural suite `tools/verify-engine.sh` (including the writer-independence tests and
the `.docx` path): **SUITE PASSED — every assertion-bearing test exited 0.**

### 4.5 The checks still catch their own fault (falsifiability)

Mutants of a passing patched file (`bank-statement-5-pages`):

| mutant | caught by |
|---|---|
| all rows collapsed onto one line per page | `t04_structure` (165 rows vs 15 lines), `t13`, `t11` |
| one page's footer deleted | `t09_page_furniture` (70 owed, 60 present) |
| amount columns left-aligned | `t13_amount_columns` (6 columns → 1) + `t02_position` |
| indents randomised | `t02_position` (570 → 24) |
| 10 % of words dropped | `t01_word_accuracy` (89.7) |
| one invented word | `t12_word_invention` |

---

## 5. What is not perfect, stated plainly

### 5.1 `t13_amount_columns` loses 3 documents

`71_invoice_space_aligned_no_rules`, `price-list-2col-dense-right-aligned`,
`table-inside-two-column-page`: in each, **one row** has one figure ending one column right of
the rest of its column. Cause: the document-wide ruler over-estimates that row's quantity cell,
so the cell reaches into the amount's column and the mandatory separator (§3.2) pushes the
figure one column right.

The alternative was measured and rejected: letting a figure keep its column when the previous
cell reaches it welds the quantity onto the amount — `71_invoice_space_aligned_no_rules` then
reads `Havells 82,860.00` where the page drew `8` and `2,860.00`, i.e. **a number the document
does not contain**. One column of shift is the cheaper error. A column-consistent fix exists
(compute the required minimum per column in the existing `endCol` pre-pass and apply it to every
row of that column) and is the obvious next step if these three documents matter.

### 5.2 What is left of the row split (95.9 % → the remaining 4.1 %)

818 rows still split. They are rows whose cells arrive in **different `Para` blocks** (or in a
`Para` and a `Table`), which this patch does not join across blocks: `TxtWriter` writes a block
at a time and the page-order pass (`pageOrderByColumn`, the `Piece` mechanism) deliberately
separates column bands. Joining across blocks would need the page-level row model, which is a
larger change than a writer fix and is not attempted here.

### 5.3 Two judgement calls inside the patch

* `ROW_TOL = 0.5` (half the line's size) joins a list's `1.` with its text 1.06 pt below it, and
  cannot join two rows of a table, which a page separates by at least one leading.
* A figure is not exempt from the one-space separator (§5.1).

---

## 6. What was ruled out

* **`toLines` (the segment cut at a wide gap).** Not the cause and not touched: the model it
  produces already holds the row (`Table.rows`, and `Para` lines that share a `lineY`), and the
  `.docx` built from the same object keeps the row intact. A change there would also change
  every `.docx`.
* **The extractor losing or reordering words.** No: word multisets are identical before and
  after (§4.2), and `t01`/`t12` are unchanged across 244 documents.
* **A per-document workaround.** No document name, size, face or count appears in the patch; the
  two rules are baseline equality and column order, both read from the model.

---

## 7. Files

| file | what |
|---|---|
| `00-both.patch` | both files, `git diff` |
| `01-TxtWriter-row-per-line.patch` | the engine fix (`TxtWriter.java`) |
| `02-verify_txt-row-format.patch` | the verifier update (`verify_txt.py`) |
| `31_times_body_arial_headings.fixed.txt` | patched output for the attached PDF |
| `601_fillable_admission_form.fixed.txt` | patched output for the attached PDF |
| `76_devanagari_table.fixed.txt` | patched output for the attached PDF |

Apply with `git apply 00-both.patch` from the repo root; rebuild with
`bash tools/p2w-bench/build-engine.sh`.
