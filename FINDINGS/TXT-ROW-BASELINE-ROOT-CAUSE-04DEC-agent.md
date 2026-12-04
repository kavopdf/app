# Why a PDF row arrives as several lines in the .txt — proven cause, patch, and what it costs

Repo: `github.com/kavopdf/app` @ `7edaee7` ("claim: classifier takes the slot").
Everything below is measured on a build of that commit, not reasoned about.

| file | what it is |
|---|---|
| `TxtWriter-row-per-baseline.patch` | **the fix** — `app/src/main/java/com/kavopdf/app/engine/TxtWriter.java` only |
| `verify_txt-row-unit.patch` | the verifier's own unit, re-based on the row (t04, t09) — see §6 |
| `31_…txt`, `601_…txt`, `76_…txt` | the three documents you sent, re-converted with the patch |
| `ROOT-CAUSE.md` | this file |

---

## 1. The root cause, in one sentence

`TxtWriter` ends **every fragment the model hands it** with a newline — a table cell's
drawn line in `appendTable`, a paragraph's drawn line in `appendPara` — so the unit of
output is the *fragment*, and never the *baseline*. The model had already grouped the
row: every cell of a table row carries the same `baseY`, and every line of a paragraph
carries its own `lineY`. The writer had that number in its hand and did not compare two
fragments' `y` to each other.

### The two lines of code

`TxtWriter.appendTable` — the table path, with its own comment saying what it does:

```java
    /**
     * One cell per line, which is what a reader searching the text expects: every line the
     * PDF drew stays a line of its own. A row glued back together with padding would put
     * words on a line that appears nowhere in the file.
     */
    private static void appendTable(StringBuilder sb, PdfToWord.Table t, float charW,
                                    int[] endSnap) {
```

```java
                    for (int i = 0; i < col; i++) sb.append(' ');
                    sb.append(c).append('\n');          // <- one cell, one line, unconditionally
```

`TxtWriter.appendPara` — the paragraph path, same shape:

```java
            for (int i = 0; i < pad; i++) sb.append(' ');
            sb.append(trimmed).append('\n');            // <- one drawn line, one line, unconditionally
```

Both loops are per-fragment. Neither ever asks whether the previous fragment sits on the
same baseline as this one. That is the whole condition: **no `y` comparison, so no row.**

### Why the model is not the culprit here

`PdfToWord.toLines` *does* cut a baseline into segments (it has to: two newspaper columns
share a baseline), and each segment becomes a `Line` with its own `x` and `y`:

```java
            float outlier = Math.max(6f, median * 0.85f);          // gap wide enough to be a field
                boolean wideGap = prev != null && gapPts > outlier;
                if (prev != null && (wideGap || overlap || crossesGutter(...))) {
                    segments.add(run);
```

Those segments are what the writer then writes one per line. So the x survives — which is
exactly the symptom you described: *each split line carries the correct leading spaces for
its column*. The grouping that is lost is lost in the writer, and it is lost twice.

---

## 2. Proof: what the writer was given, versus what it wrote

Instrumented `PdfToWord.Result` dump (page, kind, baseline `y`, `x`, text) for the three
documents you sent, compared against the .txt lines.

### 76_devanagari_table — a real table, six rows, five columns

The model already hands over the row as a row. Every cell of row 0 carries the same
baseline `253.30078`:

```
P1 BLOCK7 TABLE rows=6
  ROW0 CELL0 x=62.5  baseY=253.30078 text=क्रम
  ROW0 CELL1 x=156.6 baseY=253.30078 text=विवरण
  ROW0 CELL2 x=250.7 baseY=253.30078 text=मात्रा
  ROW0 CELL3 x=344.8 baseY=253.30078 text=दर
  ROW0 CELL4 x=438.9 baseY=253.30078 text=राशि
```

The .txt before the patch — five lines, five columns, one row gone:

```
         क्रम
                        विवरण
                                      मात्रा
                                                    दर
                                                                  राशि
```

After the patch:

```
         क्रम           विवरण         मात्रा        दर            राशि
```

### 601_fillable_admission_form — a paragraph, not a table

No table on this page. The split is the paragraph path: `BLOCK20` is **one** `Para`
carrying two `Line`s drawn on the **same** baseline `y=516.0`:

```
P1 BLOCK20 PARA top=516.0 left=48.0 lines=2 text=Signature of applicant Date
  LINE0 x=48.0  y=516.0
  LINE1 x=348.0 y=516.0
```

Before: two lines (`Signature of applicant` / 73 spaces `Date`). After: one line.
Note this proves the defect is **not** table-specific — `appendPara` splits rows too.

### 31_times_body_arial_headings — same mechanism, and a second variant

`BLOCK19` (the running head and the page number) is one `Para` with two `Line`s at the same
`y=805.89`, x=56.0 and x=517.7 — written as two lines before, one after. And the numbered
list items are the `toLines` cut: `"1."` at y=244.0 and the item text at y=245.06, i.e. 1.06 pt
apart, inside the model's own `max(0.9, 0.18*size)` = 1.8 pt clustering tolerance, cut apart
by the gap test because the gap after `"1."` is wide. Before: `1.` on a line of its own.
After: `1. To receive, consider and adopt …`.

### The measurement, over the whole corpus in the repo

155 PDFs ship in the repo (`benchmarks/`, `tools/engine-verify/`); 132 convert; 114 are
readable by PyMuPDF and carry words, and those are scored. The measure is **`tools/p2w-bench/txt-rows.py`'s
definition, re-implemented line for line** (`/scratch/work/rowmeasure.py`): a row is the
words PyMuPDF puts on one baseline bucket `round(y0/3)`, x-ordered; a row is *intact* when
its text appears contiguously inside one .txt line.

| | rows | intact | split | documents affected |
|---|---|---|---|---|
| before | 8,714 | 7,068 (81.1 %) | 1,646 | 70 / 114 |
| after | 8,714 | **8,086 (92.8 %)** | **628** | **27 / 114** |

Split rows fall by 1,018; **no document is worse** (0 of 114 lost a single intact row) and
59 improve.

Attributing the split rows to a mechanism — for each split row, take the fragments the
model handed over that carry its words, and ask whether their baselines agree to
`max(0.9, 0.18·size)` pt:

| split rows | before | after |
|---|---|---|
| all words on **one** model baseline (the writer split them) | **657** | **37** |
| words on **different** model baselines (the model split them) | 460 | 63 |
| not attributable by this method (glyphs the model does not carry, e.g. checkbox ticks) | 451 | 450 |

620 of the 657 writer-side splits are gone. Of the 37 that remain, some are rows the patch
deliberately refuses to join (a page whose column gutter lies between the fragments), and
some are rows whose fragment carries no baseline at all.

### The three documents you sent

| document | rows | intact before | intact after |
|---|---|---|---|
| 31_times_body_arial_headings | 25 | 21 | **25** |
| 76_devanagari_table | 21 | 15 | **21** |
| 601_fillable_admission_form | 20 | 17 | 18 |

601 keeps 2 split rows and they are **not** row splits: both are `3 Class X marksheet` /
`3 Class XII marksheet`, where the leading `3` is a ZapfDingbats tick drawn at x=48.9 that
the engine does not carry into the text at all — a word is missing from that row in *both*
versions, so the row can never be contiguous. That is a different defect (word loss on an
undeclared symbol face), not this one.

---

## 3. The patch

`TxtWriter-row-per-baseline.patch`. One class changes; `PdfToWord`, `DocxWriter` and the
model are untouched.

A private `Rows` assembler per page. Each drawn line is fed to it with its baseline, its
column, its text and its size:

* fragments whose baselines agree to `max(0.9, 0.18·max(size))` pt — the same tolerance
  `PdfToWord.toLines` clusters glyphs with, so the writer cannot disagree with the model
  about what one line is — become **one** output line;
* the row is laid out **in column order** (`x`), each fragment at `column(x, charW)`; when
  two would touch, exactly one space is inserted;
* **not across the page's column gutter.** A two-column page draws a body line and a
  sidebar line on one baseline and `pageOrderByColumn` deliberately writes them as two
  lines. `columnGutter(page)` (extracted verbatim from `pageOrderByColumn`, which now calls
  it) gives the gutter, and a fragment that begins on the far side of it starts a new line;
* blank lines, the doubled-draw de-duplication, the numeric right-alignment of both paths,
  the `snap`/`endSnap` column pooling and the page separators are all unchanged — they now
  run at `flush()` of a row instead of per fragment;
* **a fragment is never split**: only whole drawn lines are joined, so no word can move
  between lines, be dropped or be duplicated.

In `appendTable` a row's drawn lines are now collected and ordered by (baseline, x) before
being fed — necessary because a cell of two lines would otherwise be written before the
cell beside it. `cellPartY` / `cellPartSize` read the baseline and size the model already
records in `Table.paras`; a cell with no recorded baseline falls back to its part index,
which is its own vertical order (and is 0 for the single-line cells that are nearly all of
the corpus).

---

## 4. Proof the patch breaks nothing

**Every word is still there.** The multiset of non-space characters is **identical** on all
132 documents before and after (0 characters lost, 0 gained; 0 tokens lost, 0 gained —
`Counter(a) == Counter(b)` per file). A join cannot lose a word; this checks that it did not.

**The .docx cannot have changed, and did not.** `word/document.xml` is byte-identical
(SHA-256) on all 132 documents. `TxtWriter` still only reads the model; the new code writes
to the page's `StringBuilder` and nothing else.

**Positions.** 32,588 drawn lines are in the .txt before the patch; 32,347 of them (99.26 %)
are still found at **exactly the same column** in the patched file. The 241 that are not:

* **223 pushed right** by 1–4 columns — the left neighbour, measured with the document-wide
  0.6 em ruler, is estimated wider than the page drew it, so the two fragments would overlap;
  the writer inserts one space instead of overlapping (a .txt cannot overlap). This is the
  same ruler error `t02_position` already tolerates at 8 % of the column.
* **18 pulled left** — a page set in **three or more** columns (Prakashan_Print_Fidelity_Handbook),
  where `columnGutter` knows only the widest gutter and the writer therefore joins two
  columns that the page kept apart.

Both are properties of the .txt format, not of the row: no fragment is moved to a column the
page did not use; the column is shifted only where the page's own two columns would collide.
If exact columns matter more than the row for those cases, the alternative rule — do not join
when the columns would overlap — is a two-line change in `Rows.frag`, at the cost of leaving
those rows split.

---

## 5. The checks that move, and why

`tools/p2w-bench/verify_txt.py`, 132 documents, same instrument both times.

| check | before | after (unmodified verifier) |
|---|---|---|
| t01_word_accuracy | 17 | 17 |
| t02_position | 4 | **5** |
| t03_symbols | 4 | 4 |
| t04_structure | 15 | **33** |
| t06_encoding | 2 | 2 |
| t07_symbol_counts | 20 | 20 |
| t08_line_order | 2 | **0** |
| t09_page_furniture | 37 | **38** |
| t10_page_completeness | 3 | 3 |
| t12_word_invention | 9 | 9 |
| t13_amount_columns | 0 | 0 |
| **total failing check-instances** | **113** | **131** |

Three checks move, and every one of the three is keyed on "one drawn line = one .txt line":

* **t04_structure** — its source is `_src_line_count`, i.e. PyMuPDF's *drawn lines*, and its
  own docstring says so: *"Eight cells drawn across one baseline are eight lines here and
  eight lines in the .txt."* The .txt now writes rows, so the ratio drops. 600_reviewed_invoice:
  56 drawn lines, 22 .txt lines. This is the check measuring the old format.
* **t09_page_furniture** — a furniture element is identified by the whole text of a line.
  The running head now shares its line with the section title
  (`PRAKASHAN PRESS ·PRINT FIDELITY HANDBOOK        Contents and summary`), so the key matches
  no line. All 18 copies are present in the file.
* **t02_position** — `_ruler` pairs a source line with a .txt line whose *whole text* is
  equal. A joined row equals no drawn line, so those pairs vanish: the paired population
  over the corpus falls from 10,048 to 7,069. On `checkbox-acroform-08` the failing pairs are
  **the same two, before and after** — `(x=187.8, col 0)` and `(x=202.8, col 0)` — but 30/32
  passed before and 9/11 after. The same happens on `33_filter_chain_reversed` (identical
  single bad pair, 39/40 → 7/8). On `eq-mixed-06` the population falls 33 → 13 and one pair
  changes identity, so I do not claim that one is purely a denominator effect. Net: 3 new,
  2 fixed.

## 6. The verifier's unit (optional, in `verify_txt-row-unit.patch`)

Two of the three moves are the check's unit, not the file. The patch re-bases exactly those
two and nothing else:

* `_src_line_count` counts **baselines** (grouped with the same `max(0.9, 0.18·size)` rule)
  instead of drawn lines. Falsifiability is unchanged: a collapse — twenty rows glued onto
  one line — is 20 baselines against 1 line, drift 0.05, and still fails (it is what the two
  torture fixtures do).
* t09 looks for the furniture key **inside** a line, on the line's folded form, instead of
  requiring the whole line to equal it. One copy per line still counts once.

With those two re-based, on the same 132 documents:

| | before the writer patch | after the writer patch |
|---|---|---|
| t04_structure | 68 | **11** |
| t08_line_order | 2 | **0** |
| t02_position | 4 | 5 |
| t09_page_furniture | 37 | 37 |
| **total failing check-instances** | **166** | **108** |

So under an instrument whose unit is the row, the patch is better on every check but
t02_position, which is +1 and analysed above. I did **not** touch t02: the obvious fix
(pairing a fragment by searching for its text inside a line) made it far worse when I tried
it — 63 failures — because the search pairs the wrong copy on a document that repeats a
line. That needs a real design, not a patch, and I am not going to land an unmeasured one.

---

## 7. Residual, stated plainly

* 628 rows still arrive split. 63 of them the **model** puts on different baselines
  (`toLines` clustering: superscripts, formula parts, a table cell whose recorded baseline is
  its second line). 450 I could not attribute with this method. **This patch does not claim
  to fix those** — it fixes the writer, which was the largest single cause and the only one
  in one place.
* 0.74 % of drawn lines move column (see §4), all of them where two columns of a row would
  physically overlap in a .txt, or on pages set in three or more columns.
* The corpus here is the 114 scoreable documents shipped in the repo, not your 213. The
  proportion of rows that were writer-side splits on this corpus is 657/1,646 = 40 % of all
  split rows; I have no measurement on your 213 and will not guess one.

## 8. Reproducing it

```bash
bash tools/p2w-bench/jdk-fetch.sh --path      # no javac on a fresh pod
bash tools/p2w-bench/build-engine.sh          # compiles engine + ConvertAll/ConvertOne
cd tools/engine-verify && java -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
    ConvertAll <pdfDir> <outDir>              # writes .docx and .txt per document
python3 tools/p2w-bench/txt-rows.py           # the row measure
python3 tools/p2w-bench/verify_txt.py <in.pdf> <out.txt> --json out.json
```
