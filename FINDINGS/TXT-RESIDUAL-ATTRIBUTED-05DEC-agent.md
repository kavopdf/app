# The residual row splits: measured, attributed, and fixed

Engine measured: `HEAD f563bd6b`. Corpus: all 244 PDFs from `tools/p2w-bench/corpus-fetch.sh`,
236 of which hold text and can be scored. Row integrity is `tools/p2w-bench/txt-rows.py`'s
definition, unchanged: a row is the words sharing a baseline in the PDF, and it is intact when
its x-ordered, whitespace-collapsed text appears contiguously inside one `.txt` line.

---

## 0. Headline

| | rows intact | of | % |
|---|---|---|---|
| before (HEAD) | 8,318 | 9,528 | 87.30 % |
| after this patch | **8,365** | 9,528 | **87.79 %** |

+47 rows, **0 documents worse**, **0 words lost**, and the 12-check `.txt` suite is
**unchanged — 0 regressions**.

Two corrections to the brief's premises, both measured:

1. The landed commit's figure is 8,320; the tree at HEAD measures **8,318**. Two rows have
   drifted since `b8447c4`. The 8,320 claim is not wrong, it is just two rows stale.
2. **`page.columns = 2` is not the dominant cause of the residual.** Removing the column cut
   entirely recovers **87 of the 1,210** split rows — **7.2 %**, not the majority. Section 3
   gives the counterfactual that proves it.

---

## 1. How every row was attributed

Guessing was not good enough. Two things had to be measured exactly:

**a. Where a row's words went.** `TxtWriter` was given an opt-in provenance trace
(`-Dp2w.txttrace=true`) that records, for every output line, the page, the block index in
`page.blocks`, and — for a paragraph — the indices of the drawn lines it was assembled from.
The trace writes nothing into the `.txt` and changes no branch: **the `.txt` is byte-identical
with the trace on and off, 244 of 244 documents** (`cmp`, verified twice, once on the final
tree). So "are this row's cells in one `Para` or in several" is read from the writer, not
inferred from the text.

**b. Whether the cause is real.** For each cause, the counterfactual: turn that mechanism off,
re-convert all 244, and count which rows come back. That is what separates "this row is split
*because of* the cut" from "this row is split and also happens to be on a cut page".

The page-level context (band of each paragraph, baseline of each drawn line) comes from a model
dump (`tools/engine-verify/DumpModel.java`).

### The attribution — all 1,210 rows, one cause each

| cause | rows | % of residual | fixed by removing the column cut |
|---|---:|---:|---:|
| `cross_para_band` — cells in different `Para` objects in different bands | 270 | 22.3 % | **74** |
| `straddles_table_and_para` — part of the row claimed by a `Table`, the rest left a `Para` | 216 | 17.9 % | 12 |
| `unattributed` — no model match, or the match covers <75 % of the row | 173 | 14.3 % | 0 |
| `same_para_adjacent` — one `Para`, adjacent lines, writer refused the join | 169 | 14.0 % | 0 |
| `table_cell_split` — the row is a table row written on more than one line | 115 | 9.5 % | 0 |
| `split_partial_coverage` — all matched cells on one line, but the row is only partly matched | 113 | 9.3 % | 0 |
| `same_para_order` — one `Para`, the cells are not adjacent in its line list | 74 | 6.1 % | 0 |
| `cross_para_1col` — different `Para`s on a one-column page | 38 | 3.1 % | 0 |
| `cross_para_colpage_oneband` — different `Para`s, same band | 32 | 2.6 % | 1 |
| `intact_text_differs` — the row IS on one line; only its characters differ | 10 | 0.8 % | 0 |
| **total** | **1,210** | 100 % | **87** |

Two honest notes on this table.

- **`intact_text_differs` (10)** are not row splits at all: every word of the row is present on
  one `.txt` line and the mismatch is a character the model could not map (a ligature with no
  `ToUnicode`). The metric counts them because it compares strings.
- **`unattributed` (173)** is the measurement's own residual. In those rows the model holds no
  line at the row's baseline that matches its text, or matches less than three quarters of it.
  I did not force them into a cause I could not demonstrate.

### The three documents the brief named

| document | rows | split | causes | after the patch |
|---|---:|---:|---|---|
| `041122-Account_Opening_Form` | 549 | 163 | straddles 69, text-differs 43, cross-band 17, table-cell 14, other 20 | 393 (+7) |
| `bank-statement-horizontal-rules-only` | 39 | 19 | **cross-band 19 (all)** | **39 (+19) — clean** |
| `table-of-contents-dot-leaders` | 31 | 21 | cross-band 20, same-para 1 | 10 (+0) |

Two of the subagent's three attributions are right and one is wrong:

- `bank-statement-horizontal-rules-only` is **entirely** the cut. Removing it gives 39/39.
- `table-of-contents-dot-leaders` is **not** the cut. Its 20 "cross-band" rows stay split with
  the cut removed: the title and its page number are already two separate `Para`s before any
  band exists, because the paragraph grouper will not join across the dot leaders. The
  structural label `cross_para_band` was over-attributing; the counterfactual is what caught it.

---

## 2. The `page.columns = 2` mechanism, proven on a named document

Full dump in `band-cut-evidence.txt`. `041122-Account_Opening_Form`, page 5, `page.columns = 2`:

```
  block  band      x        y   drawn line the page drew          -> .txt line it became
      1     0    25.51    47.85   1.                               -> txt[474] '1.'
      2     1    41.46    47.85   I affirm and declare that I hav -> txt[475] 'I affirm and declare that I hav'
     10     0    25.51   119.87   2.                               -> txt[483] '2.'
     11     1    41.46   119.87   In respect of accounts opened o -> txt[484] 'In respect of accounts opened o'
```

Band 0 holds the list marker; band 1 holds the sentence. They share the baseline `y=47.85` —
they are one row of the page. The cut puts them in two different `Para` objects, and
`appendPara` only joins lines **within one `Para`**, so the `.txt` writes `1.` and its sentence
on two lines. The subagent's sentence — "there the cells are separate `Para` objects, so
`appendPara` never sees them on one line" — is exactly right.

`bank-statement-horizontal-rules-only` page 1 is the same mechanism on a table that was never
recognised as one: band 0 holds the narration cells, band 1 the amounts, both at `y=131.55`.

---

## 3. Is `page.columns = 2` correct there, or a misdetection?

**Both. It is a misdetection on 71 pages and correct on 112 — and that split is why the fix
belongs in detection, not in row assembly.**

Measured by re-dumping the model on the patched engine and comparing band counts page by page:

| | pages |
|---|---:|
| pages cut into 2+ bands at HEAD | 183 |
| re-classified to one column by this patch | **71** |
| still cut into 2+ bands | 112 |

The discriminator is what the bands *contain*. A real column is filled with prose. The false
ones are **marker columns** — they hold no letters at all:

| document | page | the band the cut made | verdict |
|---|---|---|---|
| `legal-pleading-us-01` | 1, 2 | `1`, `2`, `3`, `4`, `5` | line numbers — misdetection |
| `legal-pleading-us-02` | 1, 2 | `1`..`5` | line numbers — misdetection |
| `table-of-contents-dot-leaders` | 1 | `4`, `6`, `11`, `11`, `15` | page numbers — misdetection |
| `041122-Account_Opening_Form` | 5 | `D`, `D`, `M`, `M`, `Y` | date boxes — misdetection |
| `78_mixed_english_devanagari_line` | 1 | `विवरण`, `घोषणा` | words — genuine, left alone |
| `newsletter-3col-header-footer` | 1 | 43 / 42 chars per line | genuine, left alone |

Where it is a misdetection, the rows on those pages **are** rows and the cut is what split
them. Where it is correct — a real two-column page — a line from the left column and a line
from the right column that happen to share a baseline are **not a row**, they are two lines of
two different texts, and joining them would destroy the reading order. That is not a theory:
the first version of this work relaxed the writer's row test and joined by geometry alone. It
scored +172 rows and welded every left-hand line of `journal-2col-with-footnotes` to the
right-hand line beside it. The row-integrity metric *rewarded* that, because PyMuPDF's row is
"words sharing a baseline" and a two-column page satisfies it. That measurement is gameable,
which is why the patch below is judged on the 12-check suite as well.

---

## 4. Why detection, not row assembly

The row assembler cannot fix this correctly, and the measurement says so:

- It only ever sees one `Para`. Making it join across `Para`s requires it to know whether two
  paragraphs are two cells or two columns — which is a page-level question, already answered
  (wrongly) upstream.
- Answering it in the writer needs the band of each drawn line. `Para` did not carry it; adding
  it and testing it still lost rows net (−343), because the pages where the band is missing or
  wrong are exactly the pages in question.
- The cut is the *only* thing that creates the two-`Para` structure in the first place. Remove
  the false cut and the model builds the row as one paragraph, which the existing, landed,
  proven row assembler then joins correctly. Fixing detection reuses the 8,318 rows of work
  instead of competing with it.

`cross_para_1col` (38 rows) is the one case that genuinely needs assembly work — cells in
different paragraphs on a **one-column** page, where no cut was involved. That is a separate,
smaller defect and this patch does not touch it.

---

## 5. The patch

`txt-row-fix.patch`. Two parts.

### (a) The fix — `PdfToWord.proseGutter` + `markerBand`, ~45 lines

`starts` — the list of gutters the page is actually cut at — is built by three detectors that
each ask *"is there a vertical run of white space here"*. None of them asks **what is on either
side of it**. `proseColumns()` already holds the right test, but it runs at the top of the
method, before `starts` exists, so it never sees the cut that is made. The patch applies that
test to the cut itself:

- **`markerBand`** — a band where at least half the lines carry **no letter** is a column of
  markers, not of prose. This is the test that separates `1`/`2`/`3` and `4`/`6`/`11` from
  `विवरण`.
- **stub width** — the shorter band's longest line must be at least 10 % of the longer's.
- **prose fill** — each side must hold at least 3 lines set to its own measure (half its widest).

Scoped deliberately: **only pages with exactly one gutter are tested.** On a page with two
gutters, splitting at one of them puts two bands on the same side, which is not the question
and answers wrongly — measured on `78_mixed_english_devanagari_line`, whose three-band header
was rejected and **lost words**. Scoping it to two-band pages removes that regression.

### (b) The instrument — `TxtWriter` trace, opt-in

`-Dp2w.txttrace=true` records where each output line came from. Off by default, changes no
branch, `.txt` byte-identical on and off (244/244). It is what makes Section 1 reproducible.
**It can be dropped from the patch without changing a single output byte** — but then the
attribution cannot be re-derived.

---

## 6. Proof

### Row integrity, all 244 documents

```
rows 9528
  before: 8318 intact (87.30%)
  after : 8365 intact (87.79%)
  rows newly intact: 47 ; rows newly split: 0
documents that got WORSE: 0
documents that got BETTER: 10
```

Every document that moved, and no document moved down:

```
bank-statement-horizontal-rules-only            20/ 39 ->  39/ 39  (+19 -0)
041122-Account_Opening_Form                    386/549 -> 393/549  (+7 -0)
Account_Opening_Form_Fillable_filled           383/551 -> 390/551  (+7 -0)
legal-pleading-us-01                           100/106 -> 106/106  (+6 -0)
legal-indian-court-03                          106/108 -> 108/108  (+2 -0)
legal-pleading-us-02                            79/ 81 ->  81/ 81  (+2 -0)
04_stamp_180deg_upside_down                     22/ 25 ->  23/ 25  (+1 -0)
343_air_waybill                                 15/ 16 ->  16/ 16  (+1 -0)
bus-timetable-station-left-times-right          56/ 59 ->  57/ 59  (+1 -0)
eq-mixed-06                                     23/ 43 ->  24/ 43  (+1 -0)
```

### Words

Whole-corpus word multiset, before vs after: **0 words lost, 0 documents lost a word.**

Two words *appear*: `Date:` once each in `041122-Account_Opening_Form` and its fillable twin.
This is not a word gained — it is a word **recovered**. The source PDF draws it at
`x=421.7, y=770.3` on page 5 (verified directly from the PDF's own word list), and the HEAD
`.txt` was dropping it: the two-column reorder was losing the paragraph. Character-level
multiset confirms nothing else changed in those two files.

### The 12-check `.txt` suite (`verify_txt.py`, all 244 documents)

```
REGRESSIONS (pass -> fail): 0
```

`t01_word_accuracy`, `t02_position`, `t03_symbols`, `t04_structure`, `t06_encoding`,
`t07_symbol_counts`, `t08_line_order`, `t09_page_furniture`, `t10_page_completeness`,
`t11_page_breaks`, `t12_word_invention`, `t13_amount_columns` — none moved. The patch joins
rows; it does not move a word, a column or a page.

### The 8,318 already intact

**No document regressed on row integrity**, so all 8,318 are still intact by construction, and
the suite confirms it independently: `t01_word_accuracy` and `t04_structure` did not move on any
document.

### Reproducibility

The patch, applied clean to `HEAD` and rebuilt, reproduces the measured output **byte for byte
on 244 of 244 documents**.

---

## 7. What this does not fix

- **`straddles_table_and_para` (216 rows)** — the largest single remaining cause, and it is not
  the cut. A row's left half is claimed by a `Table` (its glyphs become cells) while its right
  half stays a `Para`. Joining them means the table and the paragraph agreeing on the row, which
  is table detection, not column detection. Untouched.
- **`same_para_adjacent` (169)** — one `Para`, adjacent lines, refused because the document-wide
  character ruler over-estimates the left cell's width so its padded end runs past the next
  cell's start. The honest fix is the real ink width per line; the first attempt at that lost
  rows net, so it is left alone rather than half-done.
- **`table_cell_split` (115)** — rows already in a `Table` written over several lines.
- **`cross_para_1col` (38)** — the one genuinely assembly-shaped defect, on one-column pages.
- **`unattributed` (173)** — not forced into a cause.

Worst documents after the patch, unchanged by it: `script-kannada-05` 4/19, `77_arabic_rtl_document`
5/22, `script-telugu-03` 5/17 — script and RTL documents, where the row definition itself
(whitespace-collapsed text) is a poor fit.

---

## 8. Reproducing

```
bash tools/p2w-bench/corpus-fetch.sh && bash tools/p2w-bench/build-engine.sh
python3 tools/p2w-bench/txt-rows.py                    # 8318 / 9528

git apply txt-row-fix.patch && bash tools/p2w-bench/build-engine.sh
python3 tools/p2w-bench/txt-rows.py                    # 8365 / 9528

# the counterfactual behind every "is it the cut" answer in Section 1
java -Dp2w.nocolcut=true -cp <cp> ConvertAll /scratch/work/p2w/corpus /scratch/work/out_nocut

# the provenance trace behind Section 1
java -Dp2w.txttrace=true -cp <cp> TraceAll /scratch/work/p2w/corpus /scratch/work/out_trace
```
