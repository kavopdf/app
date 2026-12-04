# Why the .txt checks cannot see a split table row, and the check that can

Investigated against `kavopdf/app` @ HEAD, `tools/p2w-bench/verify_txt.py` (1,886 lines),
`app/src/main/java/com/kavopdf/app/engine/TxtWriter.java`,
`.../PdfToWord.java` (`toLines`, lines 3799–3960), and the three documents supplied
(`31_times_body_arial_headings`, `601_fillable_admission_form`, `76_devanagari_table`).

Every number below is from a run in this session. The corpus-scale figures in your brief
(8,320 rows / 4,623 intact / 3,697 split / 194 documents) are yours; I did not have the
corpus, so I have not reproduced them and nothing here should be read as confirming or
contradicting them.

---

## The finding, in one paragraph

The checks do not miss split rows because they are lenient. They miss them because
`verify_txt.py` defines a **"drawn line" as one PyMuPDF line object**, and for a table
PyMuPDF emits **one line object per cell**. `TxtWriter.appendTable` writes **one `.txt`
line per cell** (`TxtWriter.java:706`, `sb.append(c).append('\n')` inside the cell loop).
The verifier's reference and the defect's output are therefore *the same object*, and
`t04_structure` scores the defect at drift 1.00 by construction. Worse, three checks
(`t02`, `t08`, `t13`) build their population by matching a source *drawn line* to a `.txt`
line **by exact text**, so a `.txt` line that correctly holds a whole row matches nothing
and drops out of all three. The verifier does not merely fail to punish the split; on the
one document where I could build both versions it **punishes the fix and passes the
defect**.

---

## 1. What each check actually measures, and what it can see

The file defines **12** check ids, not 11 — `CHECKS` at `verify_txt.py:217` lists
`t01, t02, t03, t04, t06, t07, t08, t09, t10, t11, t12, t13`. `t05_completeness` is
absent, retired as subsumed by `t01`. I have measured all 12.

| id | what it *actually* measures | unit of the question | sees a split row? |
|---|---|---|---|
| `t01_word_accuracy` | multiset of whitespace tokens; charges only **lost** words, and sets lost:=0 whenever the non-space character multiset is not deficient | document | **No** — a split moves no character |
| `t02_position` | fraction of `(x, column)` pairs where `column ≈ round(x / mid)`; population = `.txt` lines whose **stripped text exactly equals a drawn line's text** | a line | **No, and it is rewarded** — see below |
| `t03_symbols` | set of non-ASCII characters in source minus set in `.txt` | document | **No** — a set is order-blind and line-blind |
| `t04_structure` | `len(txt_lines) / drawn_line_count`, pass band `[0.67, 1.50]` | document ratio | **No, and it is inverted** — see §4 |
| `t06_encoding` | strict UTF-8 decode + U+FFFD count + BOM | bytes | **No** |
| `t07_symbol_counts` | per-character counts of non-ASCII, both directions | document | **No** |
| `t08_line_order` | inversions among `(text, column)` pairs, scoped within a column | a line | **No** — same text-match population as `t02` |
| `t09_page_furniture` | one copy of each running head per page, digits folded to `#` | page | **No** |
| `t10_page_completeness` | every page contributes ≥1 line | page | **No** |
| `t11_page_breaks` | `U+000C` count = pages−1 | file | **No** |
| `t12_word_invention` | characters in `.txt` absent from source | document | **No** |
| `t13_amount_columns` | for each right-aligned amount column, do the amounts end at **the end of their line** at one column | a line | **No, and it is inverted** — see below |

Not one of the twelve has a row in its population. The reason is not that they each
"ask about a line" in the abstract; it is mechanical and can be pointed at:

**`_src_line_count` (line 982) says so in its own docstring:**

> *"A drawn line, not a baseline. Eight cells drawn across one baseline are eight lines
> here and eight lines in the .txt, so counting baselines instead would read a faithful
> transcription as eight times too many lines."*

That sentence is the whole defect. It is correct that eight cells on one baseline are
eight PyMuPDF line objects. It is **wrong** that eight lines in the `.txt` is a faithful
transcription — that is precisely the fault. The assumption is stated as the reason for
rejecting the correct model, so no later reader is prompted to re-examine it.

Measured, drawn lines vs baseline rows:

| document | drawn lines (what `t04` counts) | baseline rows (what a reader sees) | ratio |
|---|---|---|---|
| `31_times_body_arial_headings` | 29 | 24 | 0.83 |
| `601_fillable_admission_form` | 23 | 19 | 0.83 |
| `76_devanagari_table` | 43 | **21** | **0.49** |

`76`'s `.txt` has **43** lines. `t04` reports `source=43 txt=43`, drift **1.00**, PASS.
The page has 21 rows.

### The constructed proof: split a row, every check still passes

`76_devanagari_table.txt` (as shipped) puts every table cell on its own line. Its own
table renders as:

```
        १
                        अनुवाद शुल्क —
                        कन्नड़ से हिंदी
                                      १२
                                                    ३००.००
                                                                  ३,६००.००
```

I built a **row-faithful** `.txt` for the same PDF — one line per baseline row, each cell
padded to its column with the document's own ruler (`0.6 × weighted-median font size`,
the rule `TxtWriter.documentCharWidth` uses), same pitch, same page separators — so the
*only* difference between the two files is where the row was broken. Then a third file
that splits **exactly one** row of the correct one.

```
       १           अनुवाद शुल्क — १२     ३००.००     ३,६००.००
                   कन्नड़ से हिंदी
      २
                    प्रमाणीकरण शुल्क
                         १२
                                ५०.००
                                      ६००.००        <- this row, and only this row, split
       ३           मुद्रण एवं पृष्ठांकन १२ २५.००    ३००.००
```

All 12 checks, on all three files:

| check | JOINED (correct) | 1 ROW SPLIT | ALL SPLIT (as shipped) |
|---|---|---|---|
| `t01_word_accuracy` | 100 / 100.0 ok | 100 / 100.0 ok | 100 / 100.0 ok |
| `t02_position` | 15 / 100 ok | 18 / 94 ok | 29 / 97 ok |
| `t03_symbols` | 56 / 56 ok | 56 / 56 ok | 56 / 56 ok |
| `t04_structure` | 43 / 21 **FAIL** | 43 / 25 **FAIL** | 43 / 46 **ok** |
| `t06_encoding` | 969 / 0 ok | 969 / 0 ok | 969 / 0 ok |
| `t07_symbol_counts` | 731 / 731 ok | 731 / 731 ok | 731 / 731 ok |
| `t08_line_order` | 15 / 15 ok | 17 / 17 ok | 31 / 31 ok |
| `t09_page_furniture` | 0 / 0 ok (n/a) | 0 / 0 ok | 0 / 0 ok |
| `t10_page_completeness` | 1 / 1 ok | 1 / 1 ok | 1 / 1 ok |
| `t11_page_breaks` | 0 / 0 ok (n/a) | 0 / 0 ok | 0 / 0 ok |
| `t12_word_invention` | 919 / 0 ok | 919 / 0 ok | 919 / 0 ok |
| `t13_amount_columns` | 1 / 0 **FAIL** | 1 / 0 **FAIL** | 1 / 1 **ok** |
| **verdict** | **FAIL** (2 checks) | **FAIL** (2 checks) | **PASS** (12/12) |

Ten of the twelve give the identical verdict on the correct file and the defective one.
The two that differ both differ **in the wrong direction**: `t04` and `t13` fail the
correct document and pass the split one.

**`t02` is not merely blind — it is rewarded by the split, twice over.**
Its population is `_ruler()`'s pairs, built by matching a `.txt` line's *stripped text*
against a drawn line's *stripped text*. A drawn line is one cell, so a `.txt` line that
holds a whole row matches nothing and never enters the population. Measured on `76`:
joined → **15 pairs**, all split → **29 pairs**. Splitting a row *doubles* `t02`'s
evidence, because each fragment now matches a source run exactly, and each fragment
carries its own correct indent (the writer indents it by its own cell x, which is the x
the page drew). So `x / mid ≈ round(x / mid)` holds for every fragment — `col 7` for
`x=62.5` at `mid=8.61` — and the share stays at 97%, well inside the 90% threshold.
`t08` behaves identically: 15 partners joined, 31 split, 100% ordered either way.

**`t13` requires the split.** It collects amounts from `_src_pages(...)["lines"]` — one
per cell — and calls `_amount_at_end()` on each. Then it looks each token up in the `.txt`
with `_amount_at_end(ln)` again. In a split row each amount is at the end of its own line,
so it is found. In a joined row the amount sits mid-line, `_amount_at_end` returns `None`,
`ok=False`, and the column is scored as not preserved. That is the measured `1/1 ok` vs
`1/0 FAIL` above.

**`t01` cannot see it at all** — and that is by design, not by omission. The check already
zeroes `lost` when `not (src_c - txt_c)`: if the non-space character multiset is not
deficient, no text can have been lost. A split preserves every character, so `t01` is
structurally incapable of firing on one.

**`t12`** asks about characters absent from the source. A split invents none.

So the "211 of 213 clean" result is not a tolerance problem. On any document whose
`t04` drift lands in `[0.67, 1.50]`, the whole suite is satisfiable by a writer that emits
one line per cell — and on a dense table it is *only* satisfiable that way.

---

## 2. The check that catches it

`t14_row_integrity` — delivered as `t14_row_integrity.py`, drop-in for `verify_txt.py`
(`row_integrity(src_pdf, txt_path)` returns the same `(source, txt, passed, applicable)`).

### Definition of a row

Built from the source PDF only. Never from the `.txt`.

- **cell** — a maximal run of words on one baseline joined by gaps ≤ the page's gutter
  threshold, `max(6 pt, 0.85 × median inter-word gap)`. This is the *same* outlier rule
  `PdfToWord.toLines` uses to cut a baseline into segments, so "cell" here means exactly
  what "segment" means to the writer. Deriving it from the page rather than from the
  writer keeps the check independent of the code it is judging.
- **band** — words sharing a baseline, `|Δy| ≤ max(0.6 pt, 0.30 × word height)`.
- **candidate row** — a band with ≥ 2 cells.
- **judged row** — a candidate row on which the page *evidences a grid*, by either arm:
  - **ruled arm** — a drawn vertical rule crosses the band between two of its cells;
  - **grid arm** — ≥ 2 of the band's cell boundaries are *columnar*: the same x, within
    2.5 pt, is a cell boundary on ≥ 3 bands of the page;
  - and, for either arm, the band is **not a column of full-measure text**: the median
    cell width ÷ its column slot must be < 0.80.

Everything else is outside the population and the check says nothing about it. That is
the whole answer to your "cells legitimately do not share a baseline" question, and it
turns on a distinction the current checks never draw:

> **A gutter is not a grid.** Two columns of body text have **one** recurring boundary —
> the column break — and the `≥ 2 columnar boundaries` rule excludes them without any
> heuristic. Three or more columns of body text *do* produce ≥ 2 recurring boundaries, so
> the fill guard catches those: body text fills **0.87–0.93** of its column slot, a
> borderless table fills **0.11–0.73**, a ruled table **0.05–0.70**. Measured; the margin
> is wide and the guard can only ever *remove* a band from the population, so it can only
> cause an abstention, never a charge.

### Pass/fail rule

For each judged row, look for **one** `.txt` line containing every cell of the row, in
order, as substrings (whitespace-normalised, searched left-to-right with a moving
cursor — so padding and slight spacing differences are tolerated but order is not).

- one such line exists → **intact**
- all cells present but no single line holds them all → **split**
- a cell absent from the `.txt` entirely → **unjudged**

`score = intact / judged`; **PASS iff `split == 0`**. Zero tolerance, on the same argument
`t13` already makes about a column of amounts: a row is on one line or it is not, and a
tolerance would license a writer to split "just a few". The `unjudged` arm is the same
non-double-charging rule `t08` states — *"a pair the .txt does not contain at all is not
this check's finding"* — so a dropped cell stays `t01`'s fault.

### Measured behaviour on the three documents

| document | variant | judged | intact | split | verdict |
|---|---|---|---|---|---|
| `76_devanagari_table` | as shipped | 6 | 0 | **6** | **FAIL** |
| `76_devanagari_table` | row-faithful (correct) | 6 | 6 | 0 | PASS |
| `76_devanagari_table` | one row split | 6 | 5 | **1** | **FAIL** |
| `31_times_body_arial_headings` | as shipped | 0 | — | — | PASS (not in population) |
| `601_fillable_admission_form` | as shipped | 0 | — | — | PASS (not in population) |

The census on `76` shows the discrimination working inside one document: 21 bands, 9 with
>1 cell, **6 judged** (all six are the ruled table rows, each carrying a drawn vertical
rule at a cell boundary), and the other 3 — the Devanagari body paragraphs whose wide word
spacing made the fragmenter cut them, and which the writer correctly kept on one line —
excluded because their cell boundaries do not recur, so they are not a grid. The fill
guard is silent on `76` (`full_measure=0`) and fires only where it is needed: on
`syn_3col` it removes **16** bands that the grid arm would otherwise have judged.

---

## 3. False-positive evidence

Six fixtures, each a document the check must not charge. Two are your real documents, one
is the real document with the row fixed, three are synthetic probes for layout shapes the
three-document sample does not contain (labelled synthetic; they are not corpus evidence).

| fixture | what it is | judged | split | verdict |
|---|---|---|---|---|
| `76` row-faithful | real ruled table, correct `.txt` (cells padded to columns) | 6 | 0 | **PASS** |
| `syn_ruled` row-faithful | ruled 5-column table, 6 rows, correct `.txt` | 6 | 0 | **PASS** |
| `syn_borderless` row-faithful | borderless 5-column table, 8 rows, correct `.txt` | 8 | 0 | **PASS** |
| `31_times` as shipped | body text + 4 hanging-indent list numbers + a running foot | 0 | 0 | **PASS** |
| `601_admission_form` as shipped | form: 23 label lines, 3 two-field rows, header/footer pair | 0 | 0 | **PASS** |
| `syn_2col` | 2 columns of body text, 20 rows, baselines exactly aligned | 0 | 0 | **PASS** |
| `syn_3col` | 3 columns of body text, 20 rows, baselines exactly aligned | 0 | 0 | **PASS** |

The four hard cases in that table are the ones that matter:

- **Two columns of body text, baselines perfectly aligned** (`syn_2col`, and `31_times`'s
  real list numbers). One recurring boundary → not a grid → not judged. This is the case
  that would sink a naive "words on the same baseline = a row" check.
- **Three columns of body text** (`syn_3col`). Two recurring boundaries → *would* be
  judged as 16 rows, i.e. 16 false positives, **without** the fill guard. With it: 0.
  This is the one real weakness I found in my own design and it is closed by measurement,
  not by assertion.
- **A cell that legitimately wraps inside its row** (`76` row 1, "अनुवाद शुल्क —" /
  "कन्नड़ से हिंदी"). The wrapped continuation is its own band, so it is not a cell of the
  row; the row's own line still holds all five cells and is scored intact.
- **A row with empty cells** (`76` row 5, "कुल योग" with 2 of 5 columns populated). Empty
  cells are dropped from the row's cell list, not treated as missing text.

And the control that shows the suite is not vacuous: I deleted 8 words from the
row-faithful `76` file. `t01_word_accuracy` fell to **95.2** and FAILED. `t14` reported
`judged=5, intact=5, split=0, unjudged=1` and **PASSED** — it abstained on the row whose
cell had vanished rather than charging a split, leaving that fault with `t01` where it
belongs.

Sensitivity is one row: the single-row mutant above scores `split=1` and fails.

---

## 4. `t04_structure`: can it be made to work? No. Replace it.

Three independent reasons, all measured.

**(a) Its reference is the defect.** `_src_line_count` counts PyMuPDF line objects, which
for a table is one per cell. `appendTable` emits one `.txt` line per cell. The ratio is
1.00 by construction on any table document — measured `43/43` on `76`. This is not a
tolerance that could be tightened; it is the same object on both sides.

**(b) Its sign is inverted.** The pass band is `[1/1.5, 1.5] = [0.67, 1.50]`. A correct
`.txt` has roughly as many lines as the page has *rows*:

| variant of `76` | `.txt` lines | `t04` drift | band `[0.67, 1.50]` |
|---|---|---|---|
| row-faithful (correct) | 21 | 0.49 | **FAIL** |
| one row split | 25 | 0.58 | **FAIL** |
| as shipped (all split) | 46 | 1.07 | **PASS** |

Splitting can only *raise* the line count toward the drawn-line count. So on a table
document, `t04` can only fire when the `.txt` is *closer to correct*, and can only pass
when it is *fully split*. The band's lower bound is what punishes the fix: a correctly
written 5-column table has `rows/drawn ≈ 0.2` and fails by a wide margin. (The 0.83
figures for `31` and `601` are inside the band only because those documents have no dense
table — `t04` is untested there, not correct.)

**(c) A ratio cannot see a row even if you fix the reference.** Replacing `_src_line_count`
with a baseline-row count gives `76` `rows=21`:

| variant | `.txt` lines | row-based drift | band `[0.67, 1.50]` |
|---|---|---|---|
| row-faithful | 21 | 1.00 | PASS ✓ |
| one row split | 25 | **1.19** | **PASS ✗** |
| all split | 46 | 2.19 | FAIL ✓ |

So a repaired `t04` would catch a wholesale collapse and miss a single split row entirely
— which is the shape of the actual fault (3,697 split rows spread over 194 documents is
an average of 19 rows per affected document, not a total collapse). And no ratio can be
given zero tolerance without becoming a different check. `t04`'s own note says it
"changes verdict on 0 of 844 mutants"; (b) explains why: on any document with a table, its
verdict is *anti*-correlated with row integrity, so it is not silent, it is actively
misleading.

**Recommendation:** retire `t04_structure` the way `t05_completeness` was retired — state
the measurement, remove the id, and add `t14_row_integrity` in its place as the structure
check. Keeping `t04` alongside `t14` would mean shipping one check that fails the correct
document and one that passes it, on the same file.

---

## What I could not test, and what that costs

- **Scale.** Three documents, not 213. My false-positive battery is 7 fixtures, three of
  them synthetic. The `COLUMNAR_MIN_BANDS` threshold matters at scale: I swept it over
  {2, 3} and got identical verdicts on all 7 fixtures (2 is also clean here, because the
  ≥2-boundaries and fill rules do the work), so I kept 3 as the conservative default —
  but that sweep is not a substitute for running it over the corpus.
- **Recall limits, stated rather than hidden.** A borderless table with fewer than 3 rows
  produces no columnar boundary and is not judged. A table whose cells all fill ≥ 80% of
  their column is treated as body text and is not judged. A table drawn entirely with
  horizontal rules and no verticals, whose boundaries also fail the grid test, is not
  judged. All three are abstentions, never charges — but they are coverage I have not
  measured.
- **Symbol-remapped documents.** `t14` reads cell text through `get_text("words")`, not
  through `glyph_truth`'s Annex-D substitution. On a document where the declaration hides
  a symbol, the cell text may not match the `.txt`, and the row becomes `unjudged` — an
  abstention, not a false charge, but it is a real coverage hole that `_src_pages`'
  substitution loop would close.
- **The writer fix.** I did not attempt it and am not proposing one. What I can say is
  that `appendTable` already computes a column for every cell (`int col = baseCol`, then
  padding), so a row *could* be emitted on one line; and that doing so would currently
  fail `t04` and `t13` on every dense table in the corpus. **The check has to land before
  or with the writer, or the fix will look like a regression.** That ordering is the one
  operational point I would not want lost.

---

## Open questions

1. **What definition of "row" did your 8,320 / 4,623 / 3,697 measurement use?** Mine is
   the one in §2. If yours is "words sharing a baseline", it will include body text and
   two-column layouts and overstate the population; if it is "rows the table pass found",
   it is a subset of mine. The two counts are not directly comparable until that is
   settled, and it decides whether `t14` reproduces 3,697 on the corpus.
2. **Do you want `t14` judged on the whole page or only inside regions the table pass
   already identified?** The version delivered is page-wide and geometry-only, so it is
   independent of `PdfToWord.Table` — which is what makes it usable as a check of the
   writer at all. Scoping it to the table pass would tighten precision and make it
   blind to tables the pass misses.
3. **Is zero tolerance right at corpus scale?** I have argued yes, on `t13`'s precedent,
   but 194 affected documents at 19 split rows each is exactly the regime where a single
   borderline row decides a document's verdict. If you want a share rather than a
   zero-tolerance rule, the number to pick should come from the corpus distribution, which
   I do not have.
