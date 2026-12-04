# One line per row: a patch to the .txt table writer

Repo: `kavopdf/app` at `7e12bc4` ("txt-fresh: ek command - .txt corpus current engine par, naapa
hua, stamped"). All numbers below were measured in this sandbox on that commit, on the engine
built by `bash tools/p2w-bench/jdk-fetch.sh` then `bash tools/p2w-bench/build-engine.sh`.

## Files delivered

| file | what it is |
|---|---|
| `TxtWriter-row-per-line.patch` | the patch, 3 hunks, `git apply --check` clean against a pristine `7e12bc4` |
| `txt-before/*.txt` | the three attached documents as the current engine writes them (byte-identical to the `.txt` you attached — verified with `cmp`) |
| `txt-after/*.txt` | the same three, from the patched engine |
| `before-after.diff` | unified diff of each pair |
| `verify_txt-row-model.PROPOSED.patch` | the verifier change requirement 5 asks for. **Not applied** to the repo — it is a proposal with its own measurements below |
| `REPORT.md` | this file |

## 1. What the patch does

The patch adds one row primitive and routes both of the .txt writer's emitters through it.

`emitRow(List<Cell>)` writes one line. A `Cell` is a string plus the character column the page
drew it at, plus an optional right-align end column. The rule is: sort by column, place each cell
at its column, and **only ever move a cell right** — to the column its figure has to end at
(right-align), and to one past the end of the cell before it (the gutter). Padding is computed
from the line's current length, not from zero.

Three things are borrowed from `DocxWriter.table()`, which is the only writer in this codebase
that already gets a row right:

1. **The row is the unit and a cell is placed inside it.** `DocxWriter` emits one `<w:tr>` per row
   and one `<w:tc>` per cell at the column's grid edge (`edgeTw[c]`, built from the page's own
   x's). Here the row is one line and the grid edge is leading spaces, from the same
   `cellX`/`cellXPage`/`colX` the `.docx` grid is built from.
2. **The gutter.** A `w:tc` boundary is a wall: no cell's text can reach into the next. A `.txt`
   has no wall, so the boundary has to be a character. `CELL_GUTTER = 1`: a cell that would start
   at or before the previous cell's last character is pushed to one past it. Zero would weld the
   two words into one token — `"Total" + "1,400.00"` — and a welded word is a *lost* word to
   every reader that splits on whitespace, which is exactly what `t01` counts. Where `DocxWriter`
   answers an overrunning cell by widening it over its neighbours (`w:gridSpan`), the `.txt`
   moves the neighbour right; nothing ever moves left, so no cell leaves its column.
3. **Wrap handling.** A cell the page drew in two lines is two paragraphs inside one `w:tc` — the
   `.docx` stacks them vertically. A `.txt` has no second dimension, so the stack is
   **transposed**: part 0 of every cell on the row's first line, part 1 on its second. That is
   the only arrangement that keeps the page's own baselines, and it is why the line count does
   not move by the wrap. The part index is read from each part's own `baseY` when the model
   recorded one (`Table.paras`), so a cell that begins on the row's second line begins there;
   otherwise the model's cell-major part index is used.

Two code hunks (the third hunk in the file is the `ROW_TOL` constant), because the split has
two sources and the brief names only one.

* **Hunk 2 — `appendTable`.** The defect the brief describes: `for row -> for cell ->
  append(cell + '\n')`. Rewritten to build each row's line(s) and call `emitRow`. The existing
  per-column right-align (`endCol[]`, `tableEndFor(endSnap, …)`, `cellPartX`/`cellPartRight`) is
  kept intact — it is fed into `Cell.endCol` instead of being applied inline.
* **Hunk 3 — `appendPara`.** `Para.lines` is one entry **per box**, so a paragraph whose two boxes
  share a baseline arrives as two lines and was written as two lines: a numbered item's `"1."`
  beside its text, a form's `"Signature of applicant"` beside its `"Date"`, a running footer
  beside its `"Page 1"`. Boxes that share a baseline are a row. Grouping is confined to one
  `Piece`, so the two columns of a two-column page are still two independent flows and are not
  merged.

**Scope correction, stated plainly.** The brief puts the whole fault on `appendTable`
("`for row -> for cell -> sb.append(cell).append('\n')`", "around line 658-706"). That is one of
two emitters. In the current tree `appendTable` is at line 608 and its body runs to 711; more to
the point, **two of the three attached documents contain no table at all** — `31_times_body_arial_headings`
and `601_fillable_admission_form` produce zero `PdfToWord.Table` blocks (verified with a model
dump), and their split rows come entirely from `appendPara`. A table-only patch would have shown
no improvement at all on two thirds of the requested proof. So the patch does both, and the two
are separable: dropping hunk 3 reverts the para path exactly.

## 2. Before / after on the three attached documents

Row integrity is measured the way `tools/p2w-bench/txt-rows.py` defines it — the words that share
a baseline are one row; a row is intact when its words, in x order, whitespace collapsed, appear
contiguously inside a single `.txt` line.

| document | pdf rows | intact BEFORE | intact AFTER | `.txt` lines (all) |
|---|---|---|---|---|
| `31_times_body_arial_headings` | 25 | 21 (84.0 %) | **25 (100.0 %)** | 54 → 49 |
| `601_fillable_admission_form` | 20 | 17 (85.0 %) | **18 (90.0 %)** | 51 → 50 |
| `76_devanagari_table` | 21 | 15 (71.4 %) | **21 (100.0 %)** | 72 → 50 |

The two rows `601` still splits are **not** a split the patch can close and were already broken
before it: the PDF draws a `3` at x=48.9, y=326.5 and again at y=346.5 — a checkbox glyph — and
that glyph never reaches the model at all (a full dump of all 33 blocks shows no block carrying
it). It is absent before the patch and after it; the document loses the same 2 words either way.

## 3. No word lost, duplicated or reordered

Measured as a word-multiset audit on every document (words in the `.txt` minus words in the PDF,
and the reverse):

| document | words before | words after | lost before → after | invented before → after |
|---|---|---|---|---|
| `31_times_body_arial_headings` | 277 | 277 | 0 → 0 | 0 → 0 |
| `601_fillable_admission_form` | 80 | 80 | 2 → 2 | 0 → 0 |
| `76_devanagari_table` | 166 | 166 | 0 → 0 | 0 → 0 |

Order, measured as the flattened word *sequence*:

* `31_times_body_arial_headings`: 277 of 277 words at the identical position — the sequence is
  unchanged, only the line breaks moved.
* `601_fillable_admission_form`: 80 of 80 — unchanged.
* `76_devanagari_table`: 163 of 166. The one change is a 3-word block, `१२ ३००.०० ३,६००.००`,
  which moves from *after* `कन्नड़ से हिंदी` to *before* it. That is the transposition: those
  three are on the row's first baseline and `कन्नड़ से हिंदी` is the continuation of the wrapped
  `विवरण` cell on the second. The move puts them back in the page's own baseline order; it does
  not scramble them.

`before-after.diff` is the line-level proof: every hunk is a set of cell-lines collapsing into
one row-line, with no line added or removed except those. The two documents with no table
(`31`, `601`) show a diff consisting **only** of such collapses and blank-line removals.

## 4. Generality: the 128-document sweep

I could not run the 236-document corpus the brief cites — it is not in this sandbox. I ran the
155 PDFs that ship in the repo (`benchmarks/`, `tools/engine-verify/fixtures/`), converting each
with the pristine engine and with the patched engine from the same working tree: 131 convert,
128 are scoreable (three are too damaged for PyMuPDF to open).

**Row integrity across the 128:**

| | rows intact | documents with every row whole |
|---|---|---|
| before | 7,041 / 8,674 = **81.2 %** | 59 |
| after | 7,937 / 8,674 = **91.5 %** | 66 |

Documents improved: **56**. Documents regressed: **0**.
Words lost across all 128: **1,506 before, 1,506 after**. Words invented: **6,537 before, 6,537
after**. The patch moves no word in either direction on any of the 128.

Word *sequence* across the 131 converted: 128 are identical; 3 move (97.5 % – 99.8 % of words
still in place). All three moves are the same thing — a row's cells becoming adjacent. On
`041122-Account_Opening_Form` the moved tokens are `Code`, `Identity`, `04`, `Yes`, `Yes`; they
were previously separated by the other cells' lines and are now contiguous in the row.

**A regression I found and fixed during this work.** The first version of `emitRow` de-duplicated
a cell whose text and column repeated the previous cell — the faux-bold doubled draw. That was
wrong and the sweep caught it: on `041122-Account_Opening_Form` the eight date boxes are eight
cells the page really drew at one x, so the row read `D M Y` instead of `D D M M Y Y Y Y` and
lost 43 words (t01 133 → 176 lost, on both copies of that form). `emitRow` now drops no cell at
all; a doubled draw of a whole *paragraph* is still collapsed, by the existing `LastLine` guard,
which is where it was collapsed before. The numbers above are from the corrected build.

**The one constant.** `ROW_TOL = 2.0` pt is the baseline-sharing tolerance for the para path. It
is measured, not fitted: `31_times_body_arial_headings` puts its item number at y=244.00 and its
text at y=245.06, so 1.0 pt is too tight — at 1.0 that document scores 22 of 25 rows instead of
25 of 25. Raising the floor from 1.0 to 2.0 across the 128-document sweep moves 9 rows of 8,674
and **no words at all**, so any value in that range writes the same text.

## 5. Requirement 5: does a row-per-line .txt break any of the 12 checks?

**Yes. Confirmed, with a measurement. Two checks break outright and two more move on a smaller
population.** The two agents' claim about `t13_amount_columns` and `t04_structure` is **confirmed
on `76_devanagari_table`**, which flips from PASS (10/12 applicable, 10 passed) to **FAIL**
(10/12 applicable, 8 passed):

```
76_devanagari_table.txt   10/12 applicable, 8 passed, 2 abstained  FAIL
    t04_structure          source=43   txt=21      (was 43/43)
    t13_amount_columns     source=1    txt=0       (was 1/1)
```

`31_times_body_arial_headings` and `601_fillable_admission_form` stay PASS, but their partner
counts move (`t04` 29/29 → 29/24 and 23/21 → 23/20; `t08` 29/29 → 19/19 and 20/20 → 18/18).

### Why each one moves, and whether the check or the patch is at fault

**`t04_structure` — coupled. The check needs changing.**
`_src_line_count` counts *drawn lines*, which is one per span box, and its own docstring says so:
"Eight cells drawn across one baseline are eight lines here and eight lines in the .txt." That
sentence *is* the coupling — it is an assumption about the writer, written into the source side
of the check. A row-per-line writer writes one line where the page drew five boxes, so the ratio
falls out of `MAX_LINE_DRIFT`'s band [0.667, 1.5]. On `76_devanagari_table`: 43 drawn boxes, 21
rows, 21 `.txt` lines — drift 0.49 against boxes, 1.00 against rows.

Measured both ways on the 128 documents:

| source side of t04 | before-engine pass | after-engine pass |
|---|---|---|
| drawn boxes (today) | 98 / 113 | **88 / 113** |
| rows / baselines (proposed) | 52 / 113 | **99 / 113** |

So the row rule is right for the row model and *condemns the old format* — which is the point,
and also the warning: switching the source side is a **re-baselining of the whole corpus**, not a
free fix. The ratchet has to be re-stamped when this lands, not merely edited.

**`t13_amount_columns` — coupled. The check needs changing.**
`_amount_at_end` anchors `AMOUNT_RE` on `$`. Under one-cell-per-line every amount was the last
thing on its line, so the anchor was free. Under row-per-line only the row's *last* column is
still at end of line; an amount in any other column has text to its right and the check cannot
see it. On `76_devanagari_table` the `दर` column's amounts stop being found, the k-th-occurrence
pairing then pairs the first source `३००.००` with the `राशि` column's copy and the second with
`None`, and the column reads unaligned even though every figure is exactly where the page put it.

The fix is to drop the anchor on the **.txt side only** (the source population stays exactly as
it is, so no spurious column can enter). Measured:

| t13 rule | before-engine | after-engine | verdict flips |
|---|---|---|---|
| `$`-anchored (today) | 3 / 3 | **3 / 4** | 1 (`script-gujarati-04`) |
| unanchored on the .txt side | 3 / 3 | **4 / 4** | **0** |

Strictly better, and it clears `76_devanagari_table` (10/10) and `script-gujarati-04` (t13 back
to pass; its only remaining failure is `t04`, source=49 boxes, txt=20 lines).

**`t02_position` — coupled, and I do not have a measured fix.**
`_ruler` identifies a source box by its exact text and pops the `.txt` line whose stripped text is
equal. Under row-per-line a source box is no longer a whole `.txt` line, so the pair population
collapses. On the 128 documents `t02` goes 95/99 → 88/93 with **3 flips to FAIL**
(`33_filter_chain_reversed`, `checkbox-acroform-08`, `eq-mixed-06`). I checked all three: **every
surviving pair still fits the ruler and no pair got worse** — the share falls only because the
denominator shrank while the same pre-existing outliers stayed.

* `checkbox-acroform-08`: pairs 32 → 11; the same 2 pairs are off in both runs; 30/32 = 94 % → 9/11 = 82 %.
* `33_filter_chain_reversed`: pairs 40 → 9; the same single pair sits at column 0 in both runs; 39/40 = 98 % → 8/9 = 89 %.
* `eq-mixed-06`: pairs 33 → 17; 3 off → 2 off.

So this is a check-population artefact, not a misplaced line. I tried the obvious fix — let a
source box pair with the row that *contains* its text — and it made things **worse**: 87/126 →
83/126 with 4 new flips, because a substring match takes the first occurrence anywhere in the line
and mis-locates repeated short strings. I am not shipping a t02 change and I am not claiming one
works. `t02` needs a rule that locates a box inside a row (by its own x offset within the row, not
by text), and I have not built or measured it.

**`t08_line_order` — coupled, moves in the *right* direction.**
99/101 → 101/102 with one flip F→P (`eq-integral-04`). Its partner count moves (29 → 19 on `31`)
for the same identity reason as `t02`, but no document regressed.

**`t09_page_furniture` — coupled. The check needs changing.**
1/37 → 0/37, one flip to FAIL (`Prakashan_Print_Fidelity_Handbook`, owed 26 present 26 → present
8). A running footer and its page number share a baseline, so they are now one row and one line.
`_furniture_key` folds digits and compares the *whole* line, so a merged footer no longer matches
the key of either of its parts. Measured fix: match a key when the line *contains* it rather than
equals it — 1/37 before, 1/37 after, **0 flips**. That recovers it.

**Unchanged, measured:** `t01` 96/113 → 96/113, `t03` 87/91, `t06` 111/113, `t07` 76/96, `t10`
110/113, `t11` 90/90, `t12` 96/105. **15 of 128 documents change any verdict at all.**

### The verdict

| check | verdict | needs changing |
|---|---|---|
| `t04_structure` | **breaks** (12 P→F, 2 F→P on 128) | **yes** — source side must count rows, not drawn boxes. Measured fix, but it re-baselines the corpus |
| `t13_amount_columns` | **breaks** (1 P→F on 128; `76` on the attached set) | **yes** — drop the `$` anchor on the `.txt` side. Measured fix, 0 flips |
| `t09_page_furniture` | breaks (1 P→F) | **yes** — key by containment, not equality. Measured fix, 0 flips |
| `t02_position` | moves (3 P→F), no line actually misplaced | **yes**, but I have no measured fix; my attempt regressed |
| `t08_line_order` | moves, 1 F→P | no |
| `t01`, `t03`, `t06`, `t07`, `t10`, `t11`, `t12` | unchanged | no |

`verify_txt-row-model.PROPOSED.patch` contains the `t04`, `t13` and `t09` changes (the
`t09` arm is behind `VT_FURN_CONTAIN=1`, off by default, so the file is unchanged unless asked). With it,
`76_devanagari_table` goes from FAIL to **PASS (10/10 applicable)** after the patch and the
old-format file goes to FAIL — which is the honest direction of that measurement.

## 6. What the patch does not do

* It does not make the `.docx` differ. Every part of all three `.docx` files is byte-identical
  before and after (only the zip container's timestamps differ), because the `.docx` path never
  reads the fields `TxtWriter` uses. Verified per entry, not per file.
* It does not reach the 8.5 % of rows that are still not contiguous on one line in the sweep.
  Those are rows the *model* does not hand over as one row — an equation, a scanned page, a cell
  split into separate blocks, a document too damaged to parse — not rows the writer re-splits.
  The words are all still there (multiset identical), so this is not a loss.
* It does not fix the `t11_page_breaks` finding or anything else that was already open.
* The 236-document corpus figure in the brief (9,528 rows / 55.8 %) is **not re-measured**. My
  before-number on this 128-document set is 81.2 %, which is a different population and must not
  be compared with it.
* `t02`'s fix is missing (see above). Until it lands, three documents will read as `t02` failures
  for a reason that is in the check, not in the file.

## Open questions

1. **The corpus.** The brief's 9,528 / 5,317 / 19 figures come from a 244-document corpus that is
   not in this sandbox. I measured 128 documents from the repo instead. Somebody with the corpus
   should re-run `tools/p2w-bench/txt-rows.py` against the patched engine before this is quoted
   anywhere — I can only say 81.2 % → 91.5 % on the 128 I had.
2. **Whether the verifier changes land in the same commit.** `t04`'s change fails 48
   documents that the current rule passes, on the old format, so the ratchet baseline has to be re-stamped
   at the same moment. That is a release decision, not a code decision, and I did not take it.
3. **`t02`'s new identity rule.** I need to know whether "locate a box inside a row by its x
   offset within the row" is acceptable, because it changes what `t02` pairs on for every
   document, not only for tables. I did not build it because I could not measure it to a
   defensible standard here.
4. **Whether `ROW_TOL` should be per-document.** 2.0 pt works for the 128 and for the attached
   three, and 1.0 vs 2.0 is 9 rows of 8,674. If a document with 4 pt leading exists in the full
   corpus, 2.0 would merge two of its lines. I have not seen one in what I could measure.
