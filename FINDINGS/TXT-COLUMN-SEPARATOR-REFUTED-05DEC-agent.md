# The column-consistent separator: built, measured on all 244 — and it does not remove the push-right

Engine: HEAD `c34d5c83`, `app/src/main/java/com/kavopdf/app/engine/TxtWriter.java`.
Corpus: the 244 PDFs `tools/p2w-bench/corpus-fetch.sh` puts on disk (`corpus: 244 PDFs,
244 scored in RANKING.csv, 0 missing`). JDK from `jdk-fetch.sh`, engine from `build-engine.sh`.
Every number below was produced on this pod, on that corpus, with the writer in this tree.

**Verdict.** The patch is built, compiles, and is measured on all 244 documents. It does not
remove the push-right. Every measure of displacement gets worse, not better: **700 label cells
end up right of the column the page drew, against 481 in HEAD; cells displaced by more than ten
columns rise 123 → 162; no document's displaced-cell count falls and 13 rise; the worst
displacement is unchanged at 52 columns.** At the gate it costs three documents and fixes none.
The reason is structural and is proved in §5: a cell is pushed right *if and only if* its overrun
is wider than the room to the next column, so "the columns this reaches" (widest overrun fits)
contain **zero** pushed cells to begin with. What the patch does do is make a pushed column
*uniform* — `360_restaurant_menu`'s price column goes from 53/75/79… to 80/81 — and that costs
the rows that used to fit.

---

## 1. What the `endCol` pre-pass already computed, and what it needed

`appendTable` (`TxtWriter.java:901`) has one pre-pass today (`:927-950`). It exists for the
**numeric** cells only, and it computes one thing:

* for every cell part that `isNumeric`, `e = max(column(left) + len, column(right))`, pooled into
  `endCol[ci] = max over rows`. Every figure in column `ci` is then right-aligned to `endCol[ci]`.

It never looks at a **label** cell, and it never looks at the *gap after* a cell. The row loop
then places cells left to right (`:1004-1012`) with three floors:

```java
if (col < prCol[nc-1]) col = prCol[nc-1];   // page's drawn right edge + 1   (prCol = column(right)+1)
...
if (col <= end && k > 0) col = end + 1;     // separator guard: never weld two cells
```

`end` is the previous cell's **character** end, not its x-extent. That is the whole defect: when
a cell's text is longer in characters than the box it was drawn in, `end` is right of
`column(right)`, the guard fires, and the next cell is written past its own column. `placeRow`'s
pull (`PULL_MAX = 2`, `:1044`) can take at most two columns back out of the labels in front of a
*figure*, and nothing at all back for a label.

To know, per column, the widest overrun in characters the pre-pass needs, for **every** cell
part, both numbers it already has in reach:

* `start` = `column(cellPartX(...))` — the drawn left edge of that line (or the pooled
  right-aligned start for a figure), and
* `rc` = `column(cellPartRight(...))` — the drawn right edge of that line,

and then `over = start + len - rc`, pooled per `ci`. `endCol` uses `column(right)` and
`column(left)` in the same loop already, so this is the same measurement asked of the cells it
was skipping.

## 2. The patch

`column-consistent-separator.patch` (90 lines, `TxtWriter.java` only):

1. a second pre-pass after `endCol` computes `gapCol[ci] = max over rows/parts of
   (start + len - column(right))` — the widest character overrun in that table column, 0 when
   the text fits;
2. the per-row floor becomes `prCol[nc] = rc + 1 + gapCol[ci]`, i.e. **the same gap for every row
   of that column**: one space, plus the widest overrun in the column.

Nothing else changes: the guard still refuses to weld two cells, the numeric right-alignment is
untouched, `placeRow`'s pull is untouched, and the number of lines cannot move (only padding).

The patch delivered is byte-for-byte the writer that produced every number below: rebuilt from
the clean patch and re-converted, **0 of 244 `.txt` differ** from the measured run.

Three more arms were built and measured, to price the obvious variations rather than argue
about them:

| arm | what it changes |
|---|---|
| **v1 (delivered)** | gap = 1 + the column's widest overrun, relative to each row's own right edge |
| v2 | v1 with `placeRow`'s pull switched off (`PULL_MAX = 0`), to see whether the pull was hiding the effect |
| v3 | v1 with the gap **capped** at the next cell's own page column — the "don't make it worse" version |
| v4 | the stronger reading: the separator is one **absolute column** per boundary (max over the column of `start+len+1`), so every row of a column starts at the same column, not merely at the same gap |

## 3. How it is measured

The gate's own verifier is not enough here: `t02_position` pairs by text identity, drops any text
that sits at two columns, and splits cells on two spaces, so it cannot see most of a row's cells
(the in-tree finding `FINDINGS/TXT-T02-NO-SAFE-RULE-05DEC-agent.md` measures that: `360_restaurant_menu`
reads 100 % on 9 pairs while its other 60 cells are 28 columns from where the page drew them).

So the placement is measured **inside the writer**. `cell-dump-instrument.patch` adds a
measurement-only dump (`-Dkavo.celldump`): one TSV record per placed cell carrying the table, the
row, the table column, `base` = `column(cellLeft)`, `want` = the column asked for, `start` = the
column given, `len`, `prCol`, and the numeric flag. The instrumented build was proved neutral:
its `.txt` is **byte-identical to the uninstrumented build on all 244 documents** (checked for
HEAD and for the patch).

On top of that, every arm was scored with the unmodified gate (`verify_txt.py`, all 12 checks)
and with `FINDINGS/TXT-t14_row_integrity.py` (row integrity), on the same source PDFs.

Corpus shape: 136 of 244 documents carry tables; **2,491 row lines**, **12,721 placed cells**,
6,081 of them labels.

## 4. Results

| | HEAD | **v1 (delivered)** | v2 (no pull) | v3 (capped) | v4 (absolute col) |
|---|---|---|---|---|---|
| documents whose `.txt` changed | — | **28** | 28 | 28 | 44 |
| label cells right of the drawn column | 481 (7.9 %) | **700 (11.5 %)** | 700 | 691 | 995 (16.4 %) |
| … of those, beyond t02's tolerance | 95 (1.6 %) | **144 (2.4 %)** | 144 | 139 | 491 |
| documents with ≥1 such cell | 33 | **36** | 36 | 36 | 44 |
| worst displacement (columns) | 52 | **52** | 52 | 51 | 358 |
| cells moved right by the patch | — | **555** (max 21) | 565 | 527 | 1,133 (max 358) |
| cells moved left by the patch | — | **25** | 0 | 30 | 47 |
| cells displaced by >10 columns (any cell) | 123 | **162** | — | 157 | 621 |
| cells off the page width | 41 | **47** | 47 | 46 | 103 |
| cells welded to the previous cell | 0 | **0** | 0 | 0 | 0 |
| multi-row columns arriving at >1 column | 210 / 1,384 | **208** | 204 | 205 | 189 |
| `t02_position` failing documents | 0 | **1** | 1 | 1 | 4 |
| `t13_amount_columns` failing documents | 1 | **3** | 3 | 2 | 2 |
| documents failing ≥1 gate check | 17 | **20** | 20 | 19 | 22 |
| `t14` split rows | 202 | **202** | 202 | 202 | 202 |
| `t04_structure` / `t08_line_order` fails | 0 / 1 | **0 / 1** | 0 / 1 | 0 / 1 | 0 / 1 |

`t01, t03, t06, t07, t09, t10, t11, t12` are identical in all five arms (13, 1, 2, 12, 2, 0, 0, 6
failing documents respectively).

**Documents that change verdict (v1), all in the wrong direction:**

| document | before | after |
|---|---|---|
| `64_newspaper_uneven_columns_ad_boxes` | `t02` 100 % on 12 pairs | **`t02` 74 % on 42 pairs → FAIL** |
| `71_invoice_space_aligned_no_rules` | `t13` 2 of 2 columns preserved | **`t13` 3 of 4 → FAIL** |
| `table-inside-two-column-page` | `t13` 1 of 1 preserved | **`t13` 0 of 1 → FAIL** |

No document improves. The 10 documents whose `t02` share moves at all move by −1 to −26 points
except `balance-sheet-two-columns-of-figures`, +1 (99 → 100).

## 5. Why it cannot work: the push is exactly the "no room" case

Two facts about the writer, both measured from the dumps rather than assumed:

* a cell is pushed right when `start + len > want(next)`, and `want(next)` is the next cell's
  drawn column, while the cell's own overrun is `start + len - column(right)`. The **room** between
  the two columns is `want(next) - column(right) - 1`. So

  > **pushed ⟺ overrun > room.** The two are the same statement.

* measured over the 10,230 adjacent cell pairs in tables: **6,314** have the left cell overrunning
  its drawn box. Of those, **5,801 fit** in the room to the next column, and **0 of them push the
  next cell in HEAD**. The remaining **513 do not fit**, and **513 of them push**.

So the population the brief asks about — "a column whose widest overrun is itself wider than the
gap to the next column" is the exception to fix — is in fact the *entire* population. Every pushed
cell in this corpus is a cell whose overrun does not fit. In the columns where the widest overrun
does fit there is nothing to repair, because nothing is displaced there.

A gap that is uniform per column must be at least the column's **widest** overrun, so for the rows
whose own overrun is smaller it is strictly wider than they need: that is why the patch moves 555
cells right (max 21 columns) and **42 pairs that fitted in HEAD are pushed by the patch itself**.
Uniformity is bought with displacement, which is the currency `t02` is scored in.

The brief's own document shows it exactly. `360_restaurant_menu`, table 1, rows 1-2 (dump, columns):

| cell | drawn col (`base`) | HEAD `start` | v1 `start` |
|---|---|---|---|
| `Paneer Tikka` | 10 | 10 | 9 |
| leader (57 ch) | 22 | 23 | 23 |
| **`320`** | **53** | **81** | **81** |
| `Dal Makhani` | 65 | 85 | 85 |
| leader (57 ch) | 76 | 97 | 97 |
| `290` | 107 | 155 | 155 |
| `Chicken Malai Kebab` | 10 | 10 | 10 |
| leader (44 ch) | 29 | 30 | 30 |
| **`380`** | **53** | **75** | **80** |
| `Butter Chicken` | 65 | 79 | 84 |
| leader (54 ch) | 78 | 94 | 99 |
| `420` | 107 | 149 | 154 |

The widest leader in that column is 57 characters, so `gapCol` = 27 and the floor after it is
column 80. Row 1 was already at 81; row 2 is dragged from 75 to 80. The column is now 80/81
instead of 53/75 — *nearly* one column, and further from the page in both rows. Twenty cells of
that document are off the page width before and after.

## 6. What this cannot fix (stated plainly)

* **A column whose widest overrun is wider than the room to the next column.** Nothing in the row
  format can put the next cell back on its page column there: the characters physically occupy
  those columns. The patch only makes the push uniform, which is the property `t13` asks about and
  the property a reader uses, but it is not the page's column, so `t02` still charges it — and now
  charges every row of the column instead of the rows that happened to overflow.
* **Nothing here can help a column that already fits**, because no cell in it is displaced.
* It also cannot touch the second half of the defect the finding names: cells whose text is
  separated by a single space (`... 320`) are invisible to `t02`'s `>=2`-space cell split, so a
  document can read 100 % while its cells are 28 columns off. The patch makes some of those pairs
  appear (`360_restaurant_menu` 9 → 19 pairs) without making them right.
* The v4 arm (one absolute column per boundary) is the version that actually delivers the
  consistency the brief asks for — multi-row columns arriving at >1 column fall 210 → 189 — and it
  is the worst trade of the four: 995 displaced labels, worst displacement 358 columns, 103 cells
  off the page, 4 `t02` failures.

## 7. Row integrity: unchanged, and that part is clean

* `.txt` line counts: **identical in all 244 documents**.
* `.txt` word sequences: **identical in all 244 documents** (same tokens, same order — only the
  spaces between them moved).
* `t14_row_integrity`: **202 split rows in every arm** (HEAD, v1, v2, v3, v4). No row is broken,
  none is mended.
* `t04_structure` 0 fails, `t08_line_order` 1 fail — unchanged.
* **Zero welds** in every arm: no cell ever starts at or before the character end of the cell
  before it, so the patch creates no new collision of the kind the guard exists to prevent. It
  does push 5 cells past the next column's drawn left edge (292 → 297 by that count) and 6 cells
  past the page width (41 → 47, in 2 documents).

## 8. Recommendation

Do not land this. The angle is measurable, it is now measured, and it loses: −0 documents, +3
documents failing the gate, +219 displaced cells. The measurements agree with the in-tree finding
that refuted the same idea on one document
(`TxtWriter.java:1055-1059`, "pushing the whole column right … clears t13 and costs t02 on the
dense price list").

What the numbers say would work instead is the other option in
`FINDINGS/TXT-T02-NO-SAFE-RULE-05DEC-agent.md` §5(A): **do not join a row whose cells overlap in
the character grid** — emit it the way the pre-`b8447c4` format did (a cell per line), or emit the
overlapping cell at its own column and accept the single-space separation. That is a change to the
row-joining decision, not to the separator, and it is the only thing that can put a cell back where
its x says it is. HEAD's existing pull (`PULL_MAX = 2`) is already the cheap half of that and it is
why only 481 of 6,081 label cells are displaced rather than 700.

## 9. Reproduction

```bash
bash tools/p2w-bench/jdk-fetch.sh
bash tools/p2w-bench/corpus-fetch.sh          # 244 PDFs, 0 missing
bash tools/p2w-bench/build-engine.sh
cd tools/engine-verify
java -cp "out:libs/aar/classes.jar:libs/aar/assets:libs/bcprov.jar:libs/bcpkix.jar:libs/bcutil.jar" \
     ConvertAll /scratch/work/p2w/corpus /scratch/work/base_txt      # HEAD .txt
git apply column-consistent-separator.patch && bash tools/p2w-bench/build-engine.sh
java ... ConvertAll /scratch/work/p2w/corpus /scratch/work/v1_txt    # patched .txt
python3 verify_txt.py <pdf> <txt> --json out.json                    # the gate, per document
python3 FINDINGS/TXT-t14_row_integrity.py <pdf> <txt>                # row integrity
```

`cell-dump-instrument.patch` adds the per-cell dump used for the placement numbers (it changes no
output; proved byte-identical on all 244).

Files beside this report:
* `column-consistent-separator.patch` — the implementation measured here (v1).
* `arm-comparison.csv` — the five arms x 18 metrics above.
* `displaced_per_doc.csv` — per document: cells, cells moved, label cells right of their drawn
  column before/after, cells beyond `t02`'s tolerance before/after, cells off the page.
* `cell-dump-instrument.patch` — the measurement instrument.
