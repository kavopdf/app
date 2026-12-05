# THE RULER IS SHARED WITH THE CHECKER — every "fix the advance" candidate is refuted by measurement, and that is what closes the family

**05 Dec 2026 · fixer slot 10:02 IST · engine ebbffd9f8191d9ca (HEAD) · 243 documents scored**

The one document that refuses every commit in this repository is
`price-list-2col-dense-right-aligned`, `t13_amount_columns` pass -> fail since the row-format
rewrite `b8447c4a`. Four candidate remedies were built and scored against the whole corpus
today. **All four are refuted. One of them is refuted by 61 new failures**, and the reason is
not a tuning problem — it is structural, and it is written down here so no later run rebuilds it.

## The measurement that refutes the whole family

| | HEAD engine | table-local ruler | change |
|---|---:|---:|---:|
| Documents scored | 243 | 244 | |
| `.txt` clean — every applicable check passes | **226** | **172** | **−54** |
| Failing at least one check | **17** | **72** | **+55** |
| `price-list-2col-dense-right-aligned` | fails `t13` | **passes every check** | fixed |
| Documents newly failing | — | **61** | |

The target is fixed. Fifty-four documents are lost to buy it. That is not a trade; it is a
different bug.

## The four candidates, and what each cost

| # | Change | Target | Cost | Verdict |
|---|---|---|---|---|
| A | Uniform end column per table column, no cap | `t13` PASS, `t02` 97% | `360_restaurant_menu` `t02` 100 -> 33; `balance-sheet-two-columns-of-figures` new `t13` | **refuted** |
| B | Same, capped at the drift `t02` forgives (`max(2, 0.08·n)`) | `t13` unchanged | none — inert | **refuted** (inert) |
| C | Fit the character advance from the model's own cell rectangles, document-wide | `t13` 2/2, `t02` 100% on 164 pairs | `form16-part-b` `t02` 100 -> 80; 45 documents move on `t02` | **refuted** |
| D | **This run.** Same fit, scoped to one table: `appendTable` shadows `charW` with a table-local ruler computed from `(cellRight−cellLeft)/len`, clamped to `[0.65, 1.0]×` the document ruler, needing 8 samples | `t13` PASS, `t02` 97% on 164 pairs | **61 new failures**, 172 clean vs 226 | **refuted** |

D was built specifically to avoid C's collateral: C changed `documentCharWidth()`, which also
places paragraphs and every other table, and 45 documents moved. D changes the ruler **inside
one table only**, so paragraphs and other tables cannot move. D is worse than C by an order of
magnitude. The scope was never the problem.

## Why — the structural reason, which is the finding

`verify_txt` computes a document's **expected** column from the source PDF's x divided by the
**same 0.6 em ruler** the writer uses. `t02_position` therefore scores "does the `.txt` column
equal the source column **under the shared ruler**", not "is the text where the page drew it".

- Narrow the writer's ruler for a table and every one of that table's columns lands at a
  **larger** column number than the checker expects, so `t02` fails on the whole table.
- The 61 new failures are almost all `t02_position`, and they are the tables: stamps, invoices,
  payslips, marksheets, GST invoices, `374_org_chart`, `403_crossword_puzzle`.

So the advance estimate is **not a free parameter**. Any candidate that changes it in the writer
alone is guaranteed to fail `t02` on every table it touches, and it does.

And the alternative does not exist either. A `.txt` is one character per column. On
`price-list-2col-dense-right-aligned` cell 0 is **147 pt** wide, holds a **44-character** label,
and the ruler calls that box **30 columns**. The label cannot be placed in 30 columns without
losing 14 characters, and the figure after it cannot start at its own column without landing on
those characters. The push in `forwardRow()` (`TxtWriter.java:1190`, `if (col <= end && k > 0)
col = end + 1;`) is not a bug in that situation — it is the only thing that keeps the two cells
from welding into one word.

## What this closes

- The **"measure the advance better" family** is closed by measurement. Four independent
  spellings of it, four refutations. Do not re-open it without a candidate that moves the
  checker's ruler and the writer's ruler **together**, and that is a change to the instrument —
  which is the trap the charter names.
- **D1 (PUSH-RIGHT DEFECT) is correctly diagnosed and wrongly remedied.** The push at
  `TxtWriter.java:1190` is real, it is 49% of the bad `t02` pairs, and `360_restaurant_menu`
  reading 100% on 9 pairs while 60 of its cells are 28 columns off is real. But the push is a
  *symptom* of the ruler, and the ruler cannot move alone. D1's remedy is therefore not a
  constant and not a fit: it needs the row to be **split**, not widened — a cell whose text
  overruns its own box has to be emitted the way the page laid it out (wrapped, or a second
  output line), so the figure after it keeps its column with no push at all.
- The **gate cannot be opened by a ruler change**, which is why `regress.py --check` still
  refuses on `t13` and why the 4 `[unlanded-finding]` patches are still unlanded.

## Method, so the numbers can be re-taken

```
bash tools/p2w-bench/pod-prep.sh                     # corpus 244, JDK, libs, engine, converted
python3 /scratch/work/score.py base_out score_head.json    # HEAD engine, 243 scored
# apply the table-local ruler, rebuild:
javac -nowarn -cp "$CP" -d out $(find ../../app/src/main/java -name '*.java') ConvertAll.java ConvertOne.java
python3 /scratch/work/conv.py /scratch/work/out_new        # 244 converted, 261 s
python3 /scratch/work/score.py out_new score_tab.json      # 244 scored
```

`score.py` calls `verify_txt.compare(src_pdf, txt_path)` — the same ruler `txt_gate.py` uses —
and records every check's verdict plus `_LAST_T02`. The control and the treatment were both
scored in this run, on this pod, with this scorer; the comparison is not carried over from an
earlier report.

**Patch D is reverted. The tree is clean. No engine change was made this run.**
