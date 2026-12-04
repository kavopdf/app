# One line per table row in `TxtWriter` — patch, proof, and what it breaks

Repo: `github.com/kavopdf/app`, cloned at `HEAD` (2026-12-04).
Files changed: `app/src/main/java/com/kavopdf/app/engine/TxtWriter.java` (the fix) and
`tools/p2w-bench/verify_txt.py` (three checks that are coupled to the split format).

Patches: `TxtWriter-row-per-line.patch`, `verify_txt-row-per-line.patch`.
Both `git apply --check` cleanly against a pristine clone.

---

## 1. The defect, confirmed in the code

`TxtWriter.appendTable` ended in:

```java
for (int ri = 0; ri < t.rows.size(); ri++)          // row
    for (int ci = 0; ci < row.size(); ci++)          // cell
        for (int pi = 0; pi < parts.length; pi++) {  // the cell's drawn lines
            int col = ...;                           // the cell's column, computed
            for (int i = 0; i < col; i++) sb.append(' ');
            sb.append(c).append('\n');               // <- one cell, one line
        }
```

The column of every cell part was already computed — `col` is `column(cellLeft(...))`,
right-adjusted for a numeric cell to `endCol[ci]`/`tableEndFor(endSnap, …)`. The
information needed to put a row on one line was therefore already in the method; only
the newline was in the wrong place.

**The second half of the defect is in `appendPara`, not `appendTable`.** A `Para` can hold
two pieces of one drawn row — a numbered item's `"1."` at x=56 and the sentence beside it
at x=78 are two lines with the *same* `lineY` — and `appendPara` wrote one `.txt` line per
`Para` line. On the three attached PDFs, 7 of the 10 split rows are this, not a table.

## 2. The patch

Two hunks, one idea: **a row is the words that share a baseline, so group by baseline and
write one line per group.**

`appendTable` — build a `RowPart` per cell part (column, text, baseline), then
`baselineLines()` clusters them (2 pt) and each cluster is written as one line:

```java
for (List<RowPart> line : baselineLines(parts)) {
    StringBuilder ln = new StringBuilder();
    int pos = 0;
    for (int i = 0; i < line.size(); i++) {
        RowPart p = line.get(i);
        int start = p.col;
        if (pos > 0 && start < pos + 1) start = pos + 1;   // never weld two cells
        for (int s = pos; s < start; s++) ln.append(' ');
        ln.append(p.text);
        pos = start + p.text.length();
    }
    sb.append(rtrim(ln.toString())).append('\n');
}
```

`appendPara` — the same rule over `para.lineY`, with one guard: a line whose `lineY` is
0/absent is its own line (otherwise a seal or a signature block, which carries no
`lineY`, would be welded into one line).

Why *baseline groups* and not simply "one line per model row": a model row can be taller
than one baseline. On `76_devanagari_table` the cell `अनुवाद शुल्क` is drawn on two
baselines and the other four cells of that row on the first one. Gluing the whole model
row onto one line would put `कन्नड़ से हिंदी` on the same line as `१२ ३००.०० ३,६००.००` —
a row the page never drew, and it would break the *first* row of that table instead of
fixing the second. One line per baseline is the general rule; a one-baseline row (nearly
every row) is exactly one line.

Columns do not move: each part is padded to the same `col` it was padded to when it had a
line to itself. The only adjustment is `start = pos + 1` when a part's column has already
been reached by the part before it — one space, to avoid welding two cells into one word.

## 3. Proof

Measured on the full 244-document corpus (`tools/p2w-bench/corpus-fetch.sh`, all 244
present and scored), converted twice with `ConvertAll` — once from `HEAD`, once from the
patched tree — and on the three attached PDFs.

### 3.1 Row integrity (the `tools/p2w-bench/txt-rows.py` definition)

A row = the words sharing a baseline, x-ordered, whitespace-collapsed; intact = that
string appears contiguously inside one `.txt` line.

| | before | after |
|---|---|---|
| rows in the corpus | 9,528 | 9,528 |
| rows intact | 5,317 (55.8 %) | **8,482 (89.0 %)** |
| rows split | 4,211 | **1,046** |
| documents with every row intact | 19 | **140** |
| documents whose row integrity got worse | — | **0** |

The "before" column reproduces the brief's own numbers exactly (9,528 / 5,317 / 55.8 % /
19 documents), which is the check that the measurement is the same measurement.

### 3.2 No word lost, none invented

Per-document token multisets, before vs after, all 244 documents:
**words lost 0, words gained 0.** Also true of the three attached PDFs.

### 3.3 Columns

Within every `.txt` line the token columns are strictly increasing, on both sides, on all
244 documents (0 violations).

Column placement is the same computation as before for every part. 22,504 parts are
placed; **861 (3.8 %) are moved right to avoid welding**, by 1 space, on 77 of the 244
documents; the other 167 documents move nothing at all. The worst is
`041122-Account_Opening_Form` (146 of 1,191 parts), where the page draws a label as
individual letter-spaced cells whose columns overlap. Those are the documents where two
cells' columns genuinely collide; the alternative is gluing two words together or
overwriting one.

### 3.4 The `.docx` is untouched

All 244 `.docx` files are content-identical before and after (sha256 over every zip entry;
the raw bytes differ only in zip metadata). `TxtWriter` is not on the `.docx` path.

### 3.5 The three attached PDFs

| document | rows | intact before | intact after |
|---|---|---|---|
| `31_times_body_arial_headings` | 25 | 21 (84.0 %) | **25 (100 %)** |
| `601_fillable_admission_form` | 20 | 17 (85.0 %) | **18 (90.0 %)** |
| `76_devanagari_table` | 21 | 15 (71.4 %) | **21 (100 %)** |
| total | 66 | 53 (80.3 %) | **64 (97.0 %)** |

`76_devanagari_table` before → after:

```
before (each cell its own line)          after (each row its own line)
         क्रम                              क्रम           विवरण         मात्रा        दर            राशि
                        विवरण              १              अनुवाद शुल्क — १२           ३००.००        ३,६००.००
                                      मात्रा                     कन्नड़ से हिंदी
                                                    दर
                                                                  राशि
```
The `कन्नड़ से हिंदी` line is the second baseline of the description cell, and it stays a
line of its own — the page drew it there.

`31_times_body_arial_headings`:

```
before                                      after
         1.                                   1. To receive, consider and adopt the audited financial statements …
            To receive, consider and adopt …
```

`601_fillable_admission_form`:

```
before                                      after
          Signature of applicant                Signature of applicant                                         Date
                                                                         Date
```

**The two rows `601` still splits cannot be fixed here, and I did not hide them.** The
row is `3 Class X marksheet`; the `3` is the ticked appearance stream of the form widgets
`enclosed_1` / `enclosed_2` (verified: `widgets()` returns a 9×9 pt rect at that spot and
PyMuPDF's word list carries the glyph at x=48.9). The engine does not emit widget
appearance streams as text, so the `.txt` has never contained that character — before or
after. That is a `t12`/`t01`-class defect (a word the page draws that the writer never
emits), not a row-writer defect, and this patch cannot fix it.

## 4. What breaks

**Two agents were right, and it is worse than two checks.** The shipped verifier is
coupled to the split format in *four* places, and the patch is not landable without
changing them. Measured on all 244 documents:

| check | shipped checks: docs failing, before → after |
|---|---|
| `t04_structure` | **4 → 129** |
| `t13_amount_columns` | **0 → 53** |
| `t09_page_furniture` | **2 → 9** |
| `t02_position` | 4 → 6 |
| `t08_line_order` | 2 → 1 |
| everything else | unchanged |
| **documents passing every applicable check** | **228 → 106** |

The causes, each verified:

* **`t04_structure`** — `_src_line_count` counts PyMuPDF *line objects*, and for a table a
  line object is one cell. The reference and the defect had the same shape, so the check
  read 43 drawn lines for the 21 rows of `76_devanagari_table` and the four-cells-per-row
  `.txt` read 43 too. With the reference corrected to *rows*, the **shipped** `.txt` fails
  t04 on **159 of 244** documents — the defect was invisible, and this is how invisible.
* **`t13_amount_columns`** — `_amount_at_end` asks for an amount at the *end of a line*.
  In a row format only the rightmost amount of a row is at the end of anything; the other
  columns' amounts vanish from the check, and 53 documents fail on amounts that are
  present and aligned.
* **`t09_page_furniture`** — `Counter(_furniture_key(ln.strip()) for ln in lines)` counts
  whole lines. A masthead drawn beside the edition, a footer beside the page number, is
  now a piece of a line and stops being counted (owed 26, present 8 on
  `Prakashan_Print_Fidelity_Handbook`, on a `.txt` that carries all 26).
* **`t02_position`** — `_ruler` pairs a source run with a `.txt` line whose *whole text*
  equals the run's text. In a row format a table cell is a piece of a line, so the table
  cells drop out of the population: on `33_filter_chain_reversed` the population falls
  from 40 pairs to 9, and 8 of 9 is 89 % against a 90 % bar. The document is failed by its
  population shrinking, not by a column moving.

### 4.1 The verifier patch I am shipping

`verify_txt-row-per-line.patch` changes three of those four:

1. **`t04_structure`**: `_src_line_count` counts the page's **rows** — the distinct
   baselines its text was drawn on, clustered at 2 pt — instead of PyMuPDF line objects.
   That is the same definition `txt-rows.py` measures row integrity with, so the two
   numbers can be read against each other. It is also the definition that makes the check
   *catch* the defect: with it, the shipped `.txt` fails t04 on 159 documents and the
   patched `.txt` on 16.
2. **`t13_amount_columns`**: `_amounts_in_line` enumerates **every** amount on a line,
   left to right, on both sides (source: drawn lines in reading order; `.txt`: lines in
   order). The k-th occurrence still pairs with the k-th. A parenthesised figure is one
   token, `(` and `)` included, because that is what the writer right-aligns on.
3. **`t09_page_furniture`**: furniture is counted **inside** lines, not only as whole
   lines. A line that *is* the head still counts one, so this is the old count plus the
   copies the row format puts on a line with company.

With those three, on all 244 documents:

| check | adapted checks: docs failing, before → after |
|---|---|
| `t04_structure` | **159 → 16** |
| `t13_amount_columns` | 3 → 8 |
| `t09_page_furniture` | 5 → 5 |
| `t02_position` | 4 → 6 |
| `t08_line_order` | 2 → 1 |
| everything else | unchanged |
| **documents passing every applicable check** | **81 → 203** |

### 4.2 What still does not pass, stated plainly

* **`t02_position`: 4 → 6.** Not fixed, and I did not ship a fix. I tried pairing each
  run with the position at which its text starts inside a line (the general form of the
  current rule), and it is not safe: on `eq-mixed-06` it took t02 from 88 % to 32 %,
  because short keys (`m`, `s`, `2`) are found at a different occurrence in the merged
  line. `t02` needs its population restored *and* a disambiguation rule for repeated
  text, validated on the corpus — a change of its own, not a side effect of this one. The
  4 new failures (`405_sheet_music_lyrics`, `checkbox-acroform-08`, `eq-mixed-06`,
  `landscape-page-inside-portrait-document`) are documents where the population collapsed
  and the remaining body lines carry a real error that used to be diluted by 30-odd
  table-cell pairs.
* **`t13_amount_columns`: 3 → 8.** The new failures
  (`28_value_overflows_cell_txtpos`, `29_dot_leaders_txtpos`, `390_wide_data_appendix`,
  `71_invoice_space_aligned_no_rules`, `price-list-2col-dense-right-aligned`,
  `table-inside-two-column-page`) are documents where two adjacent source columns collapse
  into one `.txt` column, or one amount of a column ends one character off. They were not
  visible before because those amounts were never in the population.
* **`t04_structure`: 16 remaining.** All are multi-column documents where the engine's own
  block structure and PyMuPDF's differ, plus the corrupted-PDF mutants that fail
  everything. Counting rows per *block* instead of per page fixes some of these and newly
  fails 11 documents (a three-column brochure is three PyMuPDF blocks and one row); the
  page-level count fails none of them. Neither reference can be exactly right from
  outside the engine — the row count the `.txt` owes is one per *(engine block, baseline)*,
  and only the engine knows its blocks. **0 documents newly fail t04 under the adapted
  reference.**

## 5. How it was built and measured

```
bash tools/p2w-bench/jdk-fetch.sh
bash tools/p2w-bench/build-engine.sh
java -cp out:libs/aar/classes.jar:libs/aar/assets:... ConvertAll <pdfDir> <outDir>
python3 tools/p2w-bench/txt-rows.py      # row integrity
python3 tools/p2w-bench/verify_txt.py <src.pdf> <out.txt>
```

Row integrity here was computed with `txt-rows.py`'s exact definition applied to a
directory rather than to `p2w/corpus` + `p2w/out`, because the two builds' outputs live in
separate directories. It reproduces the brief's 9,528 / 5,317 / 55.8 % on the shipped
build, which is the evidence that it is the same measure.

## 6. Files

* `TxtWriter-row-per-line.patch` — the fix (`appendTable` + `appendPara` + 5 small helpers).
* `verify_txt-row-per-line.patch` — `t04_structure`, `t13_amount_columns`, `t09_page_furniture`.
* `31_times_body_arial_headings.txt`, `601_fillable_admission_form.txt`,
  `76_devanagari_table.txt` — the three attached PDFs converted by the patched engine
  (compare against the `.txt` you sent, which the patched build reproduces byte-for-byte
  from `HEAD`).
