# The .txt leg was measured for the first time since the engine moved — and it has two real regressions

**05 Dec 2026 · fixer run 08:01 IST · engine `6d0837dafa7d83c0` · measured, not inferred**

## What was wrong before this run

`regress.py --check` at 08:05 refused every commit with:

```
ENGINE CHANGED (txt): table measured on d9851b5a9c18b3a3, the tree is 6d0837dafa7d83c0
```

`tools/p2w-bench/txt/RANKING-TXT.csv` was stamped on engine `d9851b5a9c18b3a3`. The tree is
`6d0837dafa7d83c0`. Two engine commits since then (`b98fdb5d` TxtWriter superscript weld, and the
row-per-line change before it) moved the .txt path and **the .txt table was never re-measured**. The
docx leg was fine — `measure_gate.py` printed `docx 243/244 scored, 0 blocking, READY, engine
80af8cbfd6c3df35 = tree`. So the whole pipeline was blocked on the .txt half alone.

## The measurement

```
python3 tools/p2w-bench/restamp_txt.py --run --budget 260     # 244 scored in 31 s
python3 tools/p2w-bench/restamp_txt.py --report
python3 tools/p2w-bench/restamp_txt.py --apply                # wrote RANKING-TXT.csv (244 rows)
```

**227 of 244 clean (93.0 %)** on engine `6d0837dafa7d83c0`, where the published table described an
engine that no longer exists. The baseline was kept, not overwritten (`kept RANKING-TXT-BASELINE.csv
(a baseline is a reference - delete it to re-base)`).

One document had no output at all and blocked `--apply` until it was converted: **`416_many_tiny_pages`**
(300 pages, 900 paragraphs). `ConvertOne` renders it in **~60 s** and produces both files; the corpus
slice it was in has a per-shard budget and it simply never finished there. This is one of the 8
`[txt-unmeasured]` rows and it is now measured.

## The two documents that got worse, and the mechanism of each

### 1. `eq-matrix-05` — new failing `t02_position` (source 10, txt 80)

The .txt carries **one line per drawn line, and the drawn lines include the empty spacer paragraphs**,
so a page with wide vertical gaps becomes a run of blank lines:

```
           Matrices and Determinants
<8 blank lines>
           A general 2 × 2 matrix with its entries in a square bracket is written
```

The source page draws 10 lines; the .txt has 80. `t02_position` asks whether a line's x survives as its
leading spaces, and it is asked of lines that carry no text at all.

The same document is also **the one new `w:spacing-letter` carrier**: 27 documents now carry
`<w:spacing w:val>` against a `GOOGLE-SAFE-MARK` of 26, and `eq-matrix-05` is the 27th, with exactly one
instance — the letter-spaced heading `Matrices and Determinants`, `<w:spacing w:val="8"/>` inside its
`rPr`. Google ignores character spacing, so that instance buys nothing and costs a gate refusal.

### 2. `price-list-2col-dense-right-aligned` — new failing `t13_amount_columns` (source 4, txt 1)

`t13` asks whether the rows of one amount column still end at the same character column. Measured on
this document:

| | source end columns | .txt end columns |
|:--|:--|:--|
| left PRICE column | 54 (13 rows) / 55 (27 rows) | **62 for every row** |
| right TRADE PRICE column | 104 (32 rows) / 103 (8 rows) | 118 for most rows, **120 for `3,100.95`** |

So the .txt is *better* aligned than the source on the left column, and it loses the right column by
**2 characters on the rows whose PACK cell is wider than the pad** — `Box of 50 3,100.95` against
`Nos       4,105.15`. The writer reproduces the source's cell x positions rather than right-aligning the
amount column, so a long pack string pushes the figure two characters right.

This is a real writer defect and it is small: it is a padding decision in the row formatter, not a
layout model. It is written down here rather than patched because a patch to the .txt writer cannot be
committed without a full-corpus pass, and this run's slot went to the re-measurement that made the
question askable at all.

## What this changes for the next run

* The .txt table is current in the working tree (`RANKING-TXT.csv`, `STATE-TXT.json`, engine
  `6d0837dafa7d83c0`). `restamp_txt.py --apply` and `--stamp` are the two steps; the stamp still
  refuses until the table is committed after the engine, and it is right to.
* Three things stand between the tree and a green gate, and they are now named rather than aggregated:
  the `eq-matrix-05` blank-line run, the `price-list` 2-character drift, and the one extra
  `w:spacing w:val="8"` that the heading emits.
* `416_many_tiny_pages` needs a longer per-document budget than the corpus slice gives it (60 s vs the
  slice's shard budget). Any future "converted, 0 failed" line that also says 243/244 should be read as
  one document silently missing, not as success.
