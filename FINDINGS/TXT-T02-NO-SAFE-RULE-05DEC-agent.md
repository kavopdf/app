# t02_position on a row-per-line .txt: the disambiguation rule, and why no rule can meet the "never below the old score" bar

Measured on this pod, 5 Dec 2026. Corpus: the 244 PDFs `tools/p2w-bench/corpus-fetch.sh` puts on
disk (`corpus: 244 PDFs, 244 scored in RANKING.csv, 0 missing`).

Two engines, one variable:

| .txt | engine | built how |
|---|---|---|
| `txt_old` (one line per cell) | HEAD `f563bd6` with `TxtWriter.java` reverted to `b8447c4^` | `git worktree add repo_old HEAD; git checkout b8447c4^ -- .../TxtWriter.java; build-engine.sh` |
| `txt_new` (one line per row) | HEAD `f563bd6` | `build-engine.sh` |

Both conversions are `ConvertAll` over the same 244 symlinked PDFs. The .docx path is untouched by
TxtWriter, so the only difference between the two runs is the writer's line format.

**A note on the document named in the brief.** `33_filter_chain_reversed` is not in this corpus
(`ls /scratch/work/p2w/corpus | grep -i 'chain\|filter\|reversed'` returns nothing), and no document
in it shows the 40 -> 9 pair collapse. The collapse the brief describes is real, but it is
corpus-wide and larger than one document: see section 2.

---

## 1. How t02 pairs today, exactly

`verify_txt.py:1360` calls `_ruler(runs, lines)`; `runs` is `_src_runs(pdf)` — one `(x, y, text)` per
non-empty **span** — and `lines` is the .txt read by `_txt_lines`. `_ruler` (`:1194-1272`) does four
things:

```python
# :1211-1216  every whole .txt line, keyed by its stripped text, valued by its leading column
for ln in lines:
    _k = ln.strip()
    if not _k: continue
    by_text.setdefault(_k, []).append(_column(ln))

# :1224-1231  every >=2-space-separated SEGMENT of a .txt line, valued by its offset in that line
for ln in lines:
    if "  " not in ln: continue
    _pos = 0
    for _seg in re.split(r"(?: {2,})", ln):
        if _seg.strip():
            _at = ln.index(_seg, _pos)
            by_text.setdefault(_seg.strip(), []).append(_at)
            _pos = _at + len(_seg)

# :1242  a key survives only if EVERY occurrence of that text sits at ONE column, and it is >1 char
by_text = {k: v for k, v in by_text.items() if len(set(v)) == 1 and len(k) > 1}

# :1244-1247  pair by text identity, first occurrence first
for x, _y, t in runs:
    key = t.strip()
    if by_text.get(key):
        pairs.append((x, by_text[key].pop(0)))
```

Then `compare()` (`:1361-1413`) fits one character width from the pairs (leverage-weighted
least-squares through the origin, `mid`), and scores

```python
good = sum(1 for x, col in pairs
           if abs(col - round(x / mid)) <= max(POS_TOLERANCE, POS_DRIFT * round(x / mid)))
share = round(100.0 * good / len(pairs));  pass = share >= 90
```

with `POS_TOLERANCE = 2`, `POS_DRIFT = 0.08`, abstention when `len(pairs) < 3` or `mid` outside
`[2.0, 20.0]`.

**So a pair is: a drawn run's x, joined to a .txt column by TEXT IDENTITY alone.** There is no row
model, no order, no y. The only disambiguation in the check today is the `len(set(v)) == 1` filter:
if a text ever sits at two different columns anywhere in the document, that text is dropped
entirely. `pop(0)` then hands the same column to every run with that text.

Two consequences matter below:
* the check is **population-driven** — `mid` is fitted from the pairs themselves, so changing which
  pairs exist changes the ruler and therefore the verdict;
* the check is **granularity-blind** — a pair is worth the same whether it is a whole paragraph line
  or the second cell of a table row.

## 2. What the row merge takes away

The row writer (`TxtWriter.appendTable`, `:671-796`) joins a baseline's cells into one line, placing
cell *k* at column `start[k]`:

```java
for (int i = end; i < start[k]; i++) line.append(' ');
line.append(ctext[k]);
end = start[k] + clen[k];
```

and `placeRow` may only move a cell RIGHT (`if (nc > 0 && prCol[nc - 1] > 0 && col < prCol[nc - 1]) col = prCol[nc - 1];`).
Cells are separated by **one or more** spaces, not the two the current `_ruler` cell loop assumes.

Measured, corpus-wide, on the same 244 documents:

| .txt read by | pairs | docs whose share fell vs the old .txt | verdict changes |
|---|---|---|---|
| old split .txt (baseline) | 17,014 | — | 1 fail (eq-display-02) |
| row .txt, current `_ruler` **with** its `>=2`-space cell loop | 15,996 | 3 | 0 |
| row .txt, `_ruler` **without** that cell loop (the naive check) | 5,590 | 8 | 2 |

133 of 244 documents lose at least one pair even with the cell loop in place; 110 lose none; the
worst single loss is `very-long-single-column-table` 304 -> 100, `64_newspaper_uneven_columns_ad_boxes`
77 -> 12, `360_restaurant_menu` 51 -> 9. The mechanism is visible in that last one: the row is
`'          Paneer Tikka ......................................................... 320 Dal Makhani ...'`
— the cell `320` is glued to the leader by ONE space, so `re.split(r"(?: {2,})")` never finds it.

## 3. The disambiguation rule

**Rule (unit tiling + row identity).**

1. **The unit is the drawn text LINE, not the span.** A span boundary inside a sentence (a bold word)
   is not a column; two LINES on one baseline are two cells. Keeping the line identity is what stops
   the rule pairing a word's offset inside a sentence as though it were a column — measured: with
   spans as units, `script-bengali-02` scored 45% (19 of 20 pairs identical, all at column 9, against
   a ruler dragged to 4.51 by the comma pieces inside the line); with lines as units it scores 100%.
2. **Tile the .txt line with drawn unit texts.** At every non-space position take the LONGEST unit
   text that starts there; the line must be fully covered. A line with any character no drawn unit
   explains contributes nothing. This is the segmentation the writer used (cells are padded with
   spaces, one or many) and it is self-verifying: a wrong unit leaves the line's non-space content
   uncovered.
3. **Let the ROW say which x.** The pieces of one drawn row appear in the .txt in x order, at their
   own columns. A line whose piece texts equal exactly one row's unit texts, in order, IS that row,
   and each piece's x is read off it. Ambiguous rows (two rows with the same text sequence) are
   skipped, not guessed.
4. **Fallback**: a piece of a line with no single matching row is paired only if its text occurs at
   one x on the page.
5. **One-character pieces are not paired** (the existing `len(k) > 1` rule, kept).

Each candidate signal, measured at unit level on the row .txt, against the old .txt as baseline:

| disambiguation signal | pairs | fails | docs below old share |
|---|---|---|---|
| text is unique on its page | 17,365 | 3 | 17 |
| row match, **order ignored** (multiset of texts) | 16,524 | 10 | 40 |
| row match, **in x order** | 16,183 | 3 | 19 |
| row match in x order + unique-on-page fallback (**the rule**) | 18,658 | 3 | 21 |
| first piece of each line only | 8,920 | 1 | 7 |
| first piece of each line, row required | 7,160 | 1 | 5 |

Order is load-bearing: ignoring it (`Counter` equality) takes the failures from 3 to 10 and the
regressions from 19 to 40 — a row of `[Qty, 500]` and a row of `[500, Qty]` become the same row.

**The rule does not invent pairs, and that is measurable.** Two checks, both independent of the
ruler:

*Every pair is proven where it sits* — reconstruction guarantees the text starts exactly at the
column claimed, with nothing but spaces before it in the line.

*Every x is checked against a ruler the pairs did not choose* — fit `mid` on the **first pieces
only** (a first piece is at `column(x)` by construction and cannot be pushed), then score all
16,172 pairs of the 230 documents that have one:

```
pairs 16172   fit 15,959 (98.7%)   bad 213 (1.3%)
```

and, scored against the ruler each document **already has** under the current check, the recovered
pairs agree at >=95% on 224 of 244 documents (median 100%); the six below 90% are
`eq-inline-01` 0% (9 pairs), `360_restaurant_menu` 42%, `64_newspaper...` 48%, `script-telugu-03`
78%, and the two Account Opening Forms (87%, 89%) whose own ruler already collapses (they abstain).

**It is still falsifiable.** 227 documents that pass today x 3 mutations (flatten every indent /
random indent 0-40 / shift every indent by +-2..3), 681 mutant .txt files: the current check fails
644 of them, the rule fails 650. A rule that paired a cell to whichever column fitted the ruler would
fail none; this one is not that.

## 4. Corpus-wide result: the rule is honest, and the format is worse

| | pairs | fails | docs below their old share | docs that newly fail |
|---|---|---|---|---|
| old split .txt, current check | 17,014 | 1 (eq-display-02) | — | — |
| row .txt, current check (HEAD) | 15,996 | 0 | 3 | 0 |
| row .txt, **the rule** | 18,658 | 3 | 21 | 3 (and 1 newly passes) |

Full 244-row table: `t02_row_rule_244.csv`.

The 21 documents whose share falls, and by how much:

| document | old | rule | pairs |
|---|---|---|---|
| 360_restaurant_menu | 100 | **36** | 51 -> 69 |
| 64_newspaper_uneven_columns_ad_boxes | 100 | **88** | 77 -> 77 |
| script-telugu-03 | 100 | **89** | 5 -> 9 |
| 71_invoice_space_aligned_no_rules | 100 | 90 | 72 -> 70 |
| 33_sans_nondefault_body | 100 | 94 | 35 -> 35 |
| script-mixed-indian-07 | 100 | 95 | 19 -> 21 |
| 78_mixed_english_devanagari_line | 100 | 96 | 21 -> 25 |
| 01_stamp_rotated_15deg_upright | 100 | 97 | 72 -> 77 |
| 76_devanagari_table | 100 | 97 | 28 -> 37 |
| landscape-page-inside-portrait-document | 100 | 97 | 111 -> 111 |
| 04_stamp_180deg_upside_down | 100 | 98 | 44 -> 45 |
| 40_devanagari_shaping_font | 95 | 93 | 20 -> 30 |
| 69_two_col_legal_numbered_clauses | 100 | 98 | 50 -> 52 |
| price-list-2col-dense-right-aligned | 100 | 98 | 167 -> 253 |
| question-paper-marks-right-margin | 100 | 98 | 59 -> 64 |
| 77_arabic_rtl_document | 97 | 96 | 31 -> 25 |
| academic-paper-ieee-2col-abstract | 100 | 99 | 127 -> 126 |
| balance-sheet-two-columns-of-figures | 100 | 99 | 82 -> 90 |
| eway-bill | 99 | 98 | 97 -> 123 |
| gst-invoice-with-qr-code | 100 | 99 | 87 -> 91 |
| legal-pleading-us-02 | 95 | 94 | 63 -> 65 |

### 4.1 Why they fall: the row join moves the cell, and that is provable per pair

When a cell's text is longer in characters than its x-extent (dot leaders, wide scripts, two
newspaper columns joined on one baseline), the next cell's target column is already occupied and
`placeRow` pushes it right. Test, per pair, with `mid` fitted on the first pieces only:

`col == max(round(x / mid), end of the previous piece in the line)`

| document | pairs | fit | bad | of the bad, explained by push-right |
|---|---|---|---|---|
| 360_restaurant_menu | 69 | 29 | 40 | **40 (100%)** |
| 64_newspaper_uneven_columns_ad_boxes | 18 | 13 | 5 | **5 (100%)** |
| 71_invoice_space_aligned_no_rules | 70 | 63 | 7 | **7 (100%)** |
| 33_sans_nondefault_body | 35 | 33 | 2 | **2 (100%)** |
| price-list-2col-dense-right-aligned | 248 | 215 | 33 | **32 (97%)** |

Corpus-wide: 105 of the 213 bad pairs (49%) are explained exactly this way; 108 remain unexplained,
and 101 of those sit in 8 of the 15 documents that have any
(Account_Opening_Form_Fillable_filled 39, 041122-Account_Opening_Form 39, legal-pleading-us-02 6,
eway-bill 5, 301_lab_report_panel 5, script-tamil-01 3, 74_balance_sheet_indented_subitems 2,
01_stamp_rotated_15deg_upright 2) — mostly centred captions, rotated stamps, and the two forms whose
own ruler already collapses and abstains.

One of those is a real limitation of the rule and is worth naming: on
`01_stamp_rotated_15deg_upright` the text `GSTIN 33AAECK9921M1ZP` occurs twice, and the rule pairs the
two occurrences to each other's x (`(314.0, 13)` and `(64.0, 62)` — the old .txt holds that text at
columns 13 *and* 62, so both columns are real; the x's are crossed). Two rows that are single units
with identical text cannot be told apart by text sequence alone, and the rule does not guess: where
two rows match, it skips. It matched here because the rows differ in their other units, and the
sequence test is not enough to separate them. The document still passes (97% of 29 pairs), but the
failure mode is exactly the one the first earlier attempt hit on eq-mixed-06, and it is bounded to
repeated identical rows rather than to all short keys.

Worked example, `360_restaurant_menu`, one line of the new .txt:

```
'          Paneer Tikka ......................................................... 320 Dal Makhani ......'
```

`320` is drawn at x = 269.4; at the document's own width 5.09 that is column 53 — which is exactly
where the old split .txt put it (`'...  320'`, column 53, 100%). The leader cell starts at column 23
and is 57 characters long, so it ends at 80; `320` therefore lands at column 81. Its column no
longer says anything about its x. The old format could not have this fault: every cell started its
own line.

The remaining 1-5 point falls are population effects, not new bad pairs. `74_balance_sheet_indented_subitems`
is the clean example: the same two bad pairs `(73.4, 11)` — a cell indented inside its box, the
`_src_runs` ink-x correction — are in both formats; the old check diluted them with 48 good cell
pairs (96%), the first-piece rule has only 24 (92%).

## 5. Conclusion: no rule meets the bar, and the reason is the format

The strict criterion — *no document's t02 below what it scored on the old split format* — is not met
by any rule I could build, and I do not believe one exists. Three measured facts pin it:

1. **The rule's pairing is right** (98.7% fit against a ruler it did not choose; 224/244 documents
   agree with their own established ruler at >=95%). So the falls are not pairing error.
2. **The row format genuinely loses cell position** on rows whose cells overlap in the character
   grid: 100% of the bad pairs on the five worst documents are exactly the collision push-right, and
   49% corpus-wide. Those pairs existed and passed in the old format and cannot pass now. Any rule
   that recovers them charges the document — correctly.
3. **The current check hides exactly those pairs.** It drops any text that sits at two columns
   (`len(set(v)) == 1`) and any cell glued by a single space (the `>=2`-space split), which is why
   `360_restaurant_menu` reads 100% on 9 pairs while its other 60 cells are 28 columns from where the
   page drew them. That is a false pass, and it is the check, not the writer, that is wrong.

So the honest options are:

* **(A) Land the rule, accept the 3 failures, and fix the writer.** The defect is
  `TxtWriter.appendTable`'s `placeRow` collision guard: a cell that collides must be emitted at its
  own column anyway (accepting the overlap, as the old format did implicitly), or the row must not be
  joined when its cells overlap. Either way t02 then measures the same thing it always measured, at
  cell granularity, on the new format.
* **(B) Pair only the line's leading unit** (8,920 pairs, 1 fail, 7 docs below old). This is
  literally what `ABOUT["t02_position"]` says — "a line's x survives as its leading spaces" — it is
  immune to push-right, and it is the cheapest honest rule. Its cost is measured: it cannot see a
  row's later cells at all, so a .txt that misplaces every cell after the first reads 100%, and
  because it drops good pairs it makes pre-existing bad pairs heavier (`checkbox-acroform-08` 94 -> 89,
  `74_balance_sheet_indented_subitems` 96 -> 92).
* **(C) Keep HEAD's rule and call the 9-pair 100% a pass.** Rejected: it is the false pass this
  exercise exists to find.

My recommendation is (A) with (B) as the interim: it is the only pairing that is both provable and
complete, and the documents it newly fails are documents whose .txt is genuinely misaligned.

## 6. Reproduction

```bash
bash tools/p2w-bench/corpus-fetch.sh          # 244 PDFs
bash tools/p2w-bench/jdk-fetch.sh
bash tools/p2w-bench/build-engine.sh          # row .txt engine
# old .txt engine: HEAD's tree with TxtWriter.java from b8447c4^
python3 /scratch/work/measure.py              # t02 on both .txt formats, HEAD rule
python3 /scratch/work/experiment2.py          # the rule + variants, per document
python3 /scratch/work/rowmatch.py             # units, rows, tiling, row_tile_pairs()
```

Scratch sources kept beside the deliverables: `measure.py`, `rowmatch.py`, `experiment.py`,
`experiment2.py`, `audit.py`, and the pickles `raw.pkl`, `rules.pkl`, `rules2.pkl`, `push.pkl`.
