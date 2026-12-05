# The .txt row writer's right-push on an overrunning neighbour

Engine: `app/src/main/java/com/kavopdf/app/engine/TxtWriter.java`, `appendTable()` / `placeRow()` /
`forwardRow()`. Corpus: 244 PDFs (`tools/p2w-bench/corpus-fetch.sh`, 244 of 244 scored in
`benchmarks/RANKING.csv`, 0 missing). Every number below was produced on this pod from that
corpus; nothing is quoted from another run.

---

## 1. The defect, proven and instrumented

The writer collects a row's cells, gives each one its column, then places them with two floors
(`forwardRow`):

```
col = want[k]                                            // the column the page drew it at
if (k > 0 && prCol[k-1] > 0 && col < prCol[k-1]) col = prCol[k-1];   // floor A: the cell before's BOX
if (col <= end && k > 0) col = end + 1;                             // floor B: the cell before's TEXT
```

Floor B is the one in the brief: `end` is where the previous cell's *rendered* text stops, and the
document's single ruler (0.6 em of the median size) renders some cells wider than the columns the
page gave them. When that happens the next cell's own column is already occupied and it is pushed
right.

Instrumented build (`-Dp2w.trace.rows=<dir>`, one TSV per document, one line per placed cell:
drawn x, drawn column, column after each floor, column actually written, push, previous cell's
text end, overlap). Dumps for the two documents named in the brief are in
`row-push-evidence-360_restaurant_menu.tsv` and
`row-push-evidence-71_invoice_space_aligned_no_rules.tsv`.

`360_restaurant_menu`, row 2 — the case in the brief, reproduced exactly:

| cell | text | drawn x | drawn col | written col | push |
|---|---|---|---|---|---|
| 1 | 57 dots | 111.84 | 22 | 23 | 1 |
| 2 | `320` | **269.41** | **53** | **81** | **28** |
| 3 | `Dal Makhani` | 329.64 | 65 | 85 | 20 |
| 4 | 57 dots | 387.60 | 76 | 97 | 21 |
| 5 | `290` | 547.05 | 107 | 155 | 48 |

The 57-dot leader is drawn in 31 columns of the page's width (x 111.84 → 264) but needs 57
columns of the .txt's ruler, so it ends at column 80 and `320` lands at 81 instead of 53. The
whole line is 158 characters wide for a page about 100 columns wide. Document totals: 64 cells,
**47 of them (73 %) sit right of the column the page drew them in**, 1,119 columns of push in
total, worst 52.

`71_invoice_space_aligned_no_rules`: 56 cells, 27 pushed, 76 columns, worst 14 — e.g. row 2,
`Legrand` drawn at column 36 written at 45 (+9).

Corpus census (12,721 placed cells):

| | cells | share | push columns | worst | documents |
|---|---|---|---|---|---|
| displaced from their own column | 1,814 | 14.3 % | 5,920 | 52 | 98 |
| of those, moved by floor B (a neighbour's text runs into their column) | 513 | | | 30 | |
| moved by floor A / the amount-column pooling only | 1,301 | | | 52 | |

Row integrity of the same corpus, measured with the repository's own row rule
(`tools/p2w-bench/txt-rows.py`: the words of a baseline, x-ordered, must appear contiguously in
one .txt line): **8,465 of 9,572 rows intact, 88.44 %, 132 of 236 scored documents with every row
intact** — the 55.8 % → 88.4 % figure in the brief, reproduced.

`t02_position` over the same output: 244 documents judged, 16,259 pairs, **0 fails**.
`360_restaurant_menu` reads **9 pairs, 100 %** while 47 of its 64 cells are off their column. The
brief's "the shipped check hides those pairs" is confirmed.

---

## 2. What a .txt line should look like when two cells overlap — the three options, measured

A .txt is one character per column. `320` wants column 53; the 57-dot leader occupies columns
22-78. Both statements are true of the page; a line can carry only one of them. Three candidate
answers were built as switchable variants of the same writer and run over all 244 documents:

* **later cell overwrites** (`over`): the cell stays at its own column; its characters land on
  top of the earlier cell's.
* **earlier cell wins** (`keep`): the cell stays at its own column; where it would land on a
  drawn character, its own character is dropped.
* **push and record** (`push`): today's behaviour, plus a count of what moved.

| | rows intact | rows lost vs 8,465 | drawn characters lost | 360_restaurant_menu rows | t02 fails |
|---|---|---|---|---|---|
| push (today) | **8,465 / 9,572 = 88.44 %** | 0 | 0 | 17 / 17 | 0 |
| later cell overwrites | 8,266 = 86.36 % | **199** | **1,095** | **7 / 17** | 0 |
| earlier cell wins | 8,250 = 86.19 % | **215** | **1,021** | 7 / 17 | 0 |
| push + record (this patch) | **8,465 = 88.44 %** | **0** | **0** | 17 / 17 | 0 |

Neither overlap gains a single row: 36 documents get worse and none gets better. The mechanism is
not subtle — `360_restaurant_menu` row 2 as the page drew it is

```
Paneer Tikka ......................................................... 320 Dal Makhani ... 290      (148 chars)
```

and with the later cell overwriting it becomes

```
Paneer Tikka...............................320.........Dal Makhani...............................290   (133 chars)
```

The row's words are no longer contiguous in one line, so the row is gone: the same document falls
from 17 of 17 rows intact to 7 of 17. **The metric this fix is judged by and the metric it is
aimed at are in direct conflict for this class, and row integrity is the one that loses.** That is
why the conflict went unseen: `t02_position` reads 9 pairs / 100 % for that document under *both*
writers — it cannot see the difference either way.

**Verdict: push and record is the honest one.** A .txt's columns are a position; its characters
are the document. A position can be re-derived from the page at any time; a character that was
overwritten cannot. Every other check in this pipeline already says the same thing — they abstain
rather than charge when text is lost, because lost text is `t01`'s finding and one fault may not
be charged twice. So the writer keeps every drawn character and, instead of hiding the move,
**counts it**.

---

## 3. The patch

`txt-row-push.patch` — two files, applied to HEAD in the working tree.

1. **`appendTable` builds the row into a character grid instead of padding a StringBuilder.**
   An overlap is now representable: the later cell's characters land on the earlier cell's. Under
   the separator the writer enforces no two cells can claim a column, so this is the same string
   as before, character for character — verified: all 244 .txt files are byte-identical to the
   previous writer's, except the three in §4. The grid is there so that "what does an overlap look
   like" is one decision in one place and not an accident of padding.
2. **Floor A is gone.** The separator is one space after the last character the cell before
   actually *drew*, never after its box. A box is a rule or a declaration and a reader cannot see
   it; a box that is wide with a short word in it was pushing the next cell right for nothing.
   Measured: 48 cells move, none further left than its own column, 9 of the 1,814 displacements
   removed (one column each, in `041122-Account_Opening_Form` x4,
   `Account_Opening_Form_Fillable_filled` x4, `eq-matrix-05` x1), no row changes, no character
   lost.
3. **The move is recorded.** `appendTable` counts, as it places, every cell the separator moved
   right of its own column, the worst move in columns, and how many rows carry one. `write()`
   puts them on `PdfToWord.Report` as `txtCellsPushed`, `txtWorstPushCols`, `txtRowsPushed` plus a
   note — the same "counters, not a log, because the failure they replace was silent" idiom the
   report already uses for `zeroGap` and `imagesFailed`. On this corpus that record reads:
   **514 cells in 241 rows, worst 52 columns.**

Floor B is untouched: it is the only thing standing between the .txt and two welded words, and
§2 shows removing it costs text.

---

## 4. Proof on all 244

Conversion of the whole corpus, before and after, one JVM each.

**Rows — the bar that must not move**

| | rows intact | of | share | documents with every row intact |
|---|---|---|---|---|
| before | 8,465 | 9,572 | 88.44 % | 132 / 236 |
| after | **8,465** | 9,572 | **88.44 %** | 132 / 236 |

Rows lost: **0**. Rows gained: 0. Documents whose row count changed: **0**. Drawn characters
newly missing: **0**. Per-document table in `row-integrity-and-push-244.csv`.

**The .docx cannot have moved** — 244 of 244 documents have a byte-identical `word/document.xml`
before and after (only the .txt path was touched).

**Push — zero or minimal, for every collided cell**

| | cells displaced | push columns | worst | cells pushed past the collision |
|---|---|---|---|---|
| before | 1,814 | 5,920 | 52 | 9 (floor A only: the neighbour's box reached the column, its text did not; 1 column each, in 3 documents) |
| after | 1,804 | 5,870 | 52 | **0** |

`collisions-after.csv` lists all **514 collided cells in 241 rows** with the column the page drew
them at, the column written, the push, and `push_beyond_max(own_col, one_space_after_prev_text)`.
That last column is **0 for all 514**: the push is exactly the width of the collision and not one
column more. It is not zero, and §2 is why it cannot be — for those 514 cells the neighbour's
drawn characters occupy the column they were drawn at.

**Checks**

* `t02_position`: 244 documents, 16,259 pairs, 0 fails — unchanged.
* `.txt` files changed: **3 of 244** (`041122-Account_Opening_Form`,
  `Account_Opening_Form_Fillable_filled`, `eq-matrix-05`) — the floor-A removal.
* `360_restaurant_menu` and `71_invoice_space_aligned_no_rules` are unchanged by this patch. The
  push on them is entirely floor B, i.e. entirely drawn characters.

**The refuted alternative is shipped too**, so the numbers in §2 can be reproduced from a patch
rather than taken on trust: `txt-row-push-overlap-REFUTED.patch` is the "place the cell at its own
column" change alone. Applied to HEAD it reproduces the middle row of §2 exactly — 8,266 of 9,572
rows (86.36 %), 199 rows lost, 1,095 characters lost, and all 244 .txt files identical to the
measured `over` variant.

---

## 5. What this does not fix

The 514 collided cells are still written right of the column the page drew them at, and
`360_restaurant_menu` still has 47 of 64 cells off by up to 52 columns. That is the honest
consequence of keeping the page's characters, and the patch makes it visible rather than silent —
but a reader of the .txt still cannot recover those columns from the file. Two things would close
the gap and neither is a writer change:

* `t02_position` pairs a drawn cell with a .txt line by an unambiguous text key, so a cell whose
  column was pushed is usually not in its pair set at all — 9 pairs for a document with 64 cells.
  Charging the displacement needs the check to pair by position, not only by text.
* A consumer that wants the true columns can read `Report.txtCellsPushed` / `txtWorstPushCols`
  and know which documents cannot be read column-wise.
