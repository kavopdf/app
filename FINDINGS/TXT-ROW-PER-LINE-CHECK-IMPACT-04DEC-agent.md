# What the 12 .txt checks do when table rows stop being split

Measured, not reasoned. Repo `kavopdf/app` @ main, verifier `tools/p2w-bench/verify_txt.py`
(1,886 lines, `CHECKS` at line 217), writer `TxtWriter.java` `appendTable` ~658-706.

## 0. What was built and how

A row-per-line `.txt` was built for each of the three supplied documents, and for one synthetic
three-page document (the supplied three are all one page, so `t09_page_furniture` and
`t11_page_breaks` cannot fire on them at all — see §3.5).

The construction is the one the rejected patch `PATCH-t13-table-row-per-line.patch` specifies
(`PATCHES-READY.md` §2): one drawn baseline = one `.txt` line; each cell keeps the column it has
today; a cell that does not fit behind the text already on the line gets **one space** rather than
overwriting; trailing spaces are trimmed. Multi-line cells contribute one line per wrapped part, so
a wrapped row becomes a block of lines sharing columns.

Method: every `.txt` line is assigned to the PDF drawn line it transcribes (text + column match at
the calibrated ruler), lines sharing a baseline are grouped, and each group is overlaid into one
line. Verified content-neutral: the non-space character multiset of every joined file equals the
split file's exactly (`chars_eq=True`, all three documents), so nothing below is a content change
wearing a format's clothes.

| document | drawn lines (PyMuPDF) | real rows (baselines) | lines: split → joined |
|:--|--:|--:|--:|
| 31_times_body_arial_headings | 29 | 24 | 29 → 24 |
| 601_fillable_admission_form | 23 | 21 | 21 → 19 |
| 76_devanagari_table | 43 | **21** | 43 → **21** |
| SYNTH multi31 (3 pages) | 87 | 72 | 87 → 72 |

76_devanagari_table confirms the parent's figure exactly: 43 drawn lines, 21 real rows.

Full numbers for all 12 checks × 4 documents × 2 formats are in `measurements.csv`.

## 1. Check by check

Legend: `src/txt/pass` as the check returns it.

### t01_word_accuracy — UNAFFECTED, leave alone
100.0 on all four documents in both formats. The check is a word multiset with a character-deficit
escape hatch, and joining cells changes only whitespace. Proven, not assumed: the non-space
character multiset is identical between the two files on every document.

### t02_position — DEGRADES (still passes), MUST BE FIXED
`_ruler()` (line 1158) pairs a run's `x` with a `.txt` line's leading-space column **by exact text
equality**. A joined row's text equals no single drawn line, so every cell of every split row drops
out of the pair set.

| doc | pairs split | pairs joined | judged population lost | verdict |
|:--|--:|--:|--:|:--|
| 31 | 29 | 19 | 34 % | pass → pass |
| 601 | 21 | 17 | 19 % | pass → pass |
| 76 | 32 | **15** | **53 %** | pass → pass |
| multi31 | 87 | 57 | 34 % | pass → pass |

No verdict flips on these four, but on a table-only document the pair count can fall below the
`len(pairs) >= 3` gate and the check **abstains** (`applicable=False`) instead of judging. That is
the coverage loss the patch buys: the position check stops looking at exactly the documents whose
position the patch rewrites.

### t03_symbols — UNAFFECTED, leave alone
Identical on all four (1/1, 0/0, 56/56, 1/1). Glyph-set membership; whitespace-blind.

### t04_structure — **VERDICT FLIP (pass → FAIL) on 76_devanagari_table. MUST BE FIXED FIRST**
`_src_line_count()` (line 982) counts **one PyMuPDF line per cell**, and the docstring says so: "A
drawn line, not a baseline. Eight cells drawn across one baseline are eight lines here." The check
compares `len(lines) / src_lines` against `MAX_LINE_DRIFT = 1.5`, i.e. it needs drift in
`[0.667, 1.5]`.

- 76, split: 43 lines vs 43 → drift 1.00 → **PASS** (this is the false pass: 43 lines for 21 rows).
- 76, joined: 21 lines vs 43 → drift **0.488** → **FAIL**.

Corpus arithmetic on the parent's own numbers (9,528 rows, 5,317 whole, 4,211 split): a document
fails t04 as soon as its split rows average more than **2.13** cells, because
`9528 / (5317 + 4211·c) < 0.667` ⟺ `c > 2.13`. A four-cell row gives drift 0.430; a nine-column
invoice gives 0.36. The rejected patch's measured **101 of 213 documents worse, 0 better** is this
check and nothing else.

### t06_encoding — UNAFFECTED, leave alone
Identical (1,617 / 539 / 969 / 4,851 glyphs read, 0 defects). Byte-level.

### t07_symbol_counts — UNAFFECTED, leave alone
Identical on all four (2/2, 0/0, 731/731, 6/6).

### t08_line_order — DEGRADES, and **GIVES A FALSE PASS**. MUST BE FIXED
Same text-equality pairing as t02 (lines 1453-1520), plus a uniqueness gate
`txt_occ[text] != 1 → skip`. Joined rows are not partners, so only the non-table lines are ordered.

| doc | partners split | partners joined | lost |
|:--|--:|--:|--:|
| 31 | 29 | 19 | 34 % |
| 601 | 20 | 17 | 15 % |
| 76 | 34 | **15** | **56 %** |

**Falsification test (76, rows 1-5 of the table reversed in the .txt):**

- current `t08_line_order` → `(15, 15, True)` → **PASSES a file whose table rows are in the wrong
  order.**
- fixed `t08_line_order` → `(31, 22, False)` → **FAILS it.**

That is the worst outcome in the brief: a check that certifies a broken file.

### t09_page_furniture — **VERDICT FLIP (pass → FAIL). MUST BE FIXED**
Not exercisable on the three supplied documents (all 1 page; `FURNITURE_MIN_PAGES = 3`, so owed = 0
and the check is not applicable). Measured on the synthetic 3-page document, which owes 15 (three
top-band heads × 3 pages, plus the footer head and `Page #` × 3):

- split: 15 owed / **15 present** → PASS
- joined: 15 owed / **9 present** → **FAIL**

Two independent mechanisms, both real:
1. the footer row joins `United Coffee Estates Company Limited · Notice of AGM 2025` with
   `Page 1`, so `_furniture_key(whole_line)` is a key the source never drew → 0 copies of two
   elements;
2. the head text itself contains a **double space** around `·`, so even splitting the joined line
   on 2+ spaces destroys it — segmentation alone recovers only 12 of 15 (measured), which is why
   the fix below is substring matching, not segmentation.

### t10_page_completeness — UNAFFECTED, leave alone
1/1, 1/1, 1/1, 3/3 in both formats. It counts **words** per page and its docstring already says a
writer that glues a page's rows onto one line still contributed every word.

### t11_page_breaks — UNAFFECTED, leave alone
0 marks both ways on all four (multi31 owes 2 and carries 0 in both — a pre-existing, unrelated
finding: `TxtWriter.java:86` strips U+000C). Orthogonal to the row shape.

### t12_word_invention — UNAFFECTED, leave alone
Identical on all four (1,646 / 560 / 919 / 4,940 chars, 0 invented). It counts non-space characters;
a row that is joined cannot invent one.

### t13_amount_columns — **VERDICT FLIP (pass → FAIL) on 76. MUST BE FIXED**
`_amount_at_end()` (line 1225) uses `AMOUNT_RE`, which is anchored `\.\d{2}$`. A joined row by
definition has no amount at end of line unless the amount is the row's **last** cell.

76's राशि column is the last cell, and it still fails. Exact mechanism, instrumented:

- `१२०.००` occurs **twice** in the source: दर column (source end-col 57) and राशि column (71).
- split file: `txt_ends = {'१२०.००': [58, 72]}` — both occurrences end a line, k-th↔k-th pairing
  works, column 71 ends 72/72/72 → preserved 1/1 → PASS.
- joined file: `txt_ends = {'१२०.००': [72]}` — the दर occurrence is now mid-line and invisible, so
  the **first** source occurrence consumes the only .txt end (58) and the **second** gets `None`
  → `ok = False` → preserved **0/1** → **FAIL**.

`PATCHES-READY.md` counts 30 of the 64 failing .txt documents under t13, 24 failing on nothing
else. The patch therefore cannot land until t13 can see an amount that is not at end of line.

## 2. Checks that must be fixed before the writer patch can land

All five fixes are **additive**: on the current (split) corpus they change no verdict, and on the
three supplied documents they change no number at all except t13's re-measure (below). Prototypes
of all five are in `row_per_line_harness.py` and were run against both formats.

**A. t13 — unanchored amount scan (line 1225 / 1750).** Replace `_amount_at_end` on the **.txt
side** with `AMOUNT_RE` minus the `$` anchor, plus a right boundary `(?![\d.,])`, collected with
`finditer` into the same `txt_ends` dict. Source side unchanged. Measured: 76 joined goes
`(1, 0, False)` → `(1, 1, True)`; split unchanged `(1, 1, True)`. This is the only fix that moves
a number on the split corpus (mid-line amounts become visible), so it needs a re-stamp.

**B. t04 — row-aware reference (line 982 / 1358).** Count **baselines** as well as cells, and pass
when the line count fits *either* reference within `[1/1.5, 1.5]`:

```python
src_cells = _src_line_count(src_pdf)
src_rows  = _src_baseline_count(src_pdf)          # new: cluster drawn lines by (page, baseline) ±1.2pt
drift_cell = len(lines) / src_cells
drift_row  = len(lines) / src_rows
ok = (1/MAX_LINE_DRIFT <= drift_cell <= MAX_LINE_DRIFT
      or 1/MAX_LINE_DRIFT <= drift_row <= MAX_LINE_DRIFT)
```

Measured: 76 split `(43,43,True)` unchanged, 76 joined `(43,21,False)` → `(43,21,True)` (drift_row
21/21 = 1.0). A file that glues 20 rows onto one line still fails both references, so the check
keeps the falsifiability that `t04`'s docstring claims for it. **This is a no-op on today's corpus
and can land alone, before anything else.**

**C. t02 + t08 — cell-level (text, column) candidates (lines 1284-1338, 1453-1520).** Keep the
whole line as a candidate *and* add each 2+-space-separated segment, each with its own column.
`_ruler()` and the t08 partner loop then read `cands` instead of whole lines. Additive by
construction: on a cell-per-line file the whole line is still a candidate, so no pair can be lost.
Measured: split pair counts **unchanged on all four documents** (29/21/32/87); joined recovers
19→20, 17→21, 15→26, 57→60 (t02) and 19→20, 17→20, 15→31 (t08). Note the fix does **not** fully
restore the population — a wrapped row still yields a continuation line that matches nothing —
which is the honest ceiling, not a defect in the fix.

**D. t09 — substring furniture matching (line 1557).** For each element key, count 1 for a `.txt`
line if `_furniture_key(line)` *contains* the key (digits already folded to `#`), capped at one per
line per key. Measured on the synthetic 3-page document: joined `(15, 9, False)` → `(15, 15, True)`;
split unchanged `(15, 15, True)`. Segmentation (splitting on 2+ spaces) was measured first and
**fails** — 12 of 15 — because the head itself contains a double space. This fix needs a
corpus-wide screen for over-counting (a head key appearing inside a body line would inflate
`present`), which is why it goes last of the four.

## 3. Unaffected — leave alone

`t01`, `t03`, `t06`, `t07`, `t10`, `t11`, `t12`. Seven of twelve. All are multiset, byte or
word-share questions and are blind to where a line ends. Do not touch them to "help" the patch:
each one's numbers are identical across both formats on all four documents.

## 4. False passes — worse than a false fail

| check | false pass on a row-per-line file | evidence |
|:--|:--|:--|
| **t08_line_order** | **Yes, proven.** Rows in the wrong order still pass. | 76 with rows reversed: `(15,15,True)` PASS today; fixed `(31,22,False)`. |
| **t02_position** | **Yes, conditionally.** On a table-only document the pair count falls under 3 and the check abstains rather than fails; a joined file with every cell at column 0 is then judged by nothing. | 76 joined: 32→15 pairs. Flat-column probe: t02 still fails it `(15,0,False)`, so t02 only goes quiet when the document has almost no non-table lines. |
| **t04_structure** | **Yes, today, in the current format.** 76 split passes 43 vs 43 while the file carries 43 lines for 21 rows. After the patch the same check flips to a false **fail**. | §1 t04. |

Everything else fails closed on a joined file: t09 goes 15→9 (false fail, not pass), t13 goes 1→0
(false fail), and t01/t03/t06/t07/t10/t11/t12 cannot move at all.

## 5. Landing order

The gate in `SETTLED.md` is absolute: no document may get worse, and the rejected patch's own
measurement was 0 better / 101 worse. Nothing below changes that arithmetic — it changes which
checks can see the change.

**Step 0 — measure the target, in a branch, with the checks as they stand.** Build the writer
patch, produce `.txt` for all 244 documents, score with today's verifier. Prediction from the four
fixtures: t04 and t13 regressions on every document whose split rows average more than 2.13 cells,
t09 regressions on every multi-page document with a footer, t02/t08 population collapse without a
verdict change, and **zero** movement in t01/t03/t06/t07/t10/t11/t12. If any of those seven moves,
the join is not content-neutral and the patch is wrong — stop.

**Step 1 — t04 row-aware, alone.** A no-op on today's corpus (measured: every split file still
passes on the cell reference). It can land first with no re-stamp, and it is what turns 76 from a
false pass into an honest pass on both formats.

**Step 2 — t13 unanchored scan, with a re-stamp.** It moves numbers on the split corpus too, so it
lands with the re-stamped baseline in the same commit (this is the `TXT-FULL-PARITY.patch`
pattern: verifier + table together, or one half is a lie). After it, an amount is judged wherever
it sits, and the writer has a check it can actually pass.

**Step 3 — t02 + t08 candidate segmentation.** Additive and measured monotone on the split corpus
(identical pair counts on all four documents). Land it before the writer patch, not after: after
the patch, the same commit would have to explain a partner-count drop that this fix removes.

**Step 4 — t09 substring matching, with a corpus screen** for over-counting. Last of the check
fixes because it is the only one whose split-format numbers can move upward.

**Step 5 — the writer patch.** With steps 1-4 in, the expected diff is: t13 improves on the
invoice-shaped documents (its stated 30-of-64 population), t04/t02/t08/t09 hold, and the other
seven do not move. That is a patch that can be scored, rather than one that looks like a regression
in a check that was measuring the wrong object.

**Step 6 — re-stamp and ratchet** after the writer lands, and re-run the three-command check in
`PENDING-COMMITS.md`.

Why this order and not the reverse: `PATCH-t13-REJECTED.md`'s instruction "do not fix t04 to make
the patch pass" is right about motive and wrong about sequence. t04's reference is measurably wrong
— it counts 43 lines for a 21-row table and calls that a pass — and the fix is justified by that
measurement alone, on evidence that does not mention the writer patch at all. What the rejected
note correctly forbids is fixing t04 *because* the patch failed; steps 1-4 must each be justified
and measured on the current corpus first.

## 6. Notes and limits

- All three supplied documents are single-page, so t09 and t11 could not be exercised on them. The
  t09 numbers come from a synthetic 3-page document built by repeating 31's page three times and
  repeating its `.txt` the same way. It is a fixture, not corpus evidence.
- `t13`'s joined-file result depends on whether the writer right-aligns each numeric cell to its
  column (`endCol` / `tableEndFor`, `TxtWriter.java` ~640-706). Where a cell's text overruns its
  column, the row overlay must push the next cell right, and the amount column then shifts by a
  different amount per row. My construction pushes right with one space, exactly as the patch spec
  says. A real writer that instead truncates or overlaps would score differently — this is the one
  place where the simulation could be kinder or harsher than the built engine.
- 601's fixed `t08` reports `(20, 19, False)` on the joined file where the current check reports
  `(17, 17, True)`. The inversion is in **my** joined file, not in the writer: the engine emits the
  form-field value `General` before the body, so welding it into its `Category` row moves that row
  to the top of the file. A real writer that assigns a form value to its own row would not do this.
  It is still worth reading as a warning — welding a value that the writer emitted out of reading
  order is a way for the patch to create an inversion — and it is the second demonstration that
  the fixed `t08` is falsifiable where the current one is not.
- `verify_txt.py` line 1463 repeats line 1453 verbatim (`txt_seq = [...]`). Dead duplicate; it
  changes nothing but it will confuse whoever edits t08.
- Corpus-wide counts (how many of the 244 documents flip under each fix) are **not** in this
  report. They need a run over the corpus with the patched verifier; the three supplied documents
  are not a sample of it.

## 7. Files

- `measurements.csv` — 48 rows: 12 checks × 4 documents, split vs joined vs fixed.
- `31_times_body_arial_headings.rows.txt`, `601_fillable_admission_form.rows.txt`,
  `76_devanagari_table.rows.txt` — the row-per-line files measured above.
- `row_per_line_harness.py` — the builder and the five fixed-check prototypes.
