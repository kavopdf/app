# t13-reflow — pull the label left, do not push the figure right

Patch: `t13-reflow.patch` (264 lines, `TxtWriter.java` only, generated with `git diff`).
Base commit: the tip of `kavopdf/app` as cloned on 05 Dec 2026 (`git clone --depth 1`).
Implements the change described in `tools/p2w-bench/FINDINGS/T13-AMOUNT-COLUMNS-05DEC-agent.md`,
which shipped a description and no code.

---

## 1. What the check actually asks

`t13_amount_columns` (`tools/p2w-bench/verify_txt.py`, the `c["t13_amount_columns"] = ...` block)
does not compare the `.txt` to the page's absolute columns — that is `t02_position`'s question.
It asks one thing:

> within one amount column of the source page, do all of the `.txt` occurrences of those
> amounts **end at the same character column**?

Zero tolerance inside the column. The source page names the population (a source column with
three or more amounts, `AMOUNT_MIN_ROWS = 3`), the `.txt` is what gets judged. So a column is
"preserved" when every figure in it ends at one character position, whatever that position is.

The three failing documents were confirmed against the live store, not the stale copy:

| store | file | t13 rows |
|:--|:--|:--|
| live | `tools/p2w-bench/txt/RANKING-TXT.csv` | exactly the three documents, all `10,9,1,2,t13_amount_columns` |
| stale | `tools/p2w-bench/RANKING-TXT.csv` | 21 rows — its own `.README` says "STALE. Do not read this file for the txt state" |

There is no `benchmarks/RANKING-TXT.csv` in this repo. The live store is the one the readers
(`pending.py`, `health.py`, `classify_txt.py`) point at.

## 2. Why the column broke

`TxtWriter.appendTable` placed each cell and wrote it in the same pass:

```java
int col = baseCol;                      // where the page drew it
if (isNumeric(c)) { ... col = nbase; ... if (target > 0) { int startCol = target - c.length();
                     if (startCol > col) col = startCol; } }   // right-align to the column
if (!Float.isNaN(prevRight)) { int pr = column(prevRight, charW) + 1; if (col < pr) col = pr; }
if (col <= end) col = end + 1;          // one space minimum, push right
```

The last guard is correct — two cells the page drew apart must not weld — but it fires on a
**row**, not a column. The document-wide ruler is 0.6 em of the median size; on a face that is
narrower, the preceding cell's `.txt` text is wider than the page drew it, so on the one row
whose label happens to be long the figure is pushed one column right of where the rest of its
column sits.

Measured on the real corpus with a temporary `-Dp2w.dbg` dump (removed before the patch), the
displacement is exactly one column on both clearable documents:

```
# table-inside-two-column-page, the "Merged cell recall" row
0 "Merged cell re…" want=57 sep=0  num=0 col=57 end=75
1 "0.10"            want=75 sep=69 num=1 col=76 end=80     <- col 76, want 75
# every other row of that column: want=75 col=75 end=79

# 71_invoice_space_aligned_no_rules, the "Havells" row
0 "Earth Leakage…" want=10 sep=0  num=0 col=10 end=50
1 "Havells"        want=36 sep=40 num=0 col=51 end=58
2 "8"              want=55 sep=42 num=1 col=59 end=60
3 "2,860.00"       want=60 sep=57 num=1 col=61 end=69     <- col 61, want 60
4 "22,880.00"      want=94 sep=67 num=1 col=94 end=103
# every other row of that column: want=60 col=60 end=68
```

One column of overrun is enough to fail the check, because the check's tolerance is zero.

`price-list-2col-dense-right-aligned` is the same fault at a much larger size: the deficit there
is 4–10 columns, because the label column is genuinely over-long for its ruler.

## 3. The change

Five things, all inside `app/src/main/java/com/kavopdf/app/engine/TxtWriter.java`.

### 3.1 `ROW_REFLOW_PASSES = 3` (line 51, new constant)

The pass is repeated until it stops moving something, capped at three — pulling a label left
lowers the end of the cell before it, which can make room for a figure earlier in the same line
that had none on the first pass.

### 3.2 The row loop collects before it places (`appendTable`, lines 739–836)

The `for (int pi …)` body no longer places and writes in one pass. It first collects the line's
non-empty cells into parallel arrays —

| array | meaning |
|:--|:--|
| `text[k]` | the cell's trimmed text |
| `want[k]` | the column the cell wants: `baseCol`, or for a figure `max(nbase, target - len)` |
| `sep[k]` | one column past the page's measured right edge of the cell before it (`0` for the first) |
| `numeric[k]` | `isNumeric(text[k])` |

— calls `placeRow(...)`, and only then emits the line by padding from the previous end to
`col[i]`. The right-align, the `prevRight` separator and the one-space guard are all still
there; they have moved into `forwardRow` unchanged.

### 3.3 `forwardRow` (line 882) — the old rule, verbatim

```java
int c = rowFloor(i, want, prevEnd);   // max(want[i], prevEnd + 1)
if (sep[i] > c) c = sep[i];
col[i] = c;  end[i] = c + text[i].length();
```

This reproduces the old three-step placement exactly (all three steps were `max`, so their order
never mattered), including the quirk that the first cell starts at column 1 because `end` starts
at 0. `rowFloor` (line 898) is the `max(want[i], prevEnd + 1)` half of it.

### 3.4 `placeRow` (line 864)

`forwardRow`, then up to three passes: for every numeric cell whose `col[k] > want[k]`, call
`pullRow`. Stop early when a pass moves nothing.

### 3.5 `pullRow` (line 917) and `fits` (line 943) — the actual fix

A cell's end is its start plus its own length, so the only way to end a cell `d` columns earlier
is to start it `d` columns earlier. The whole run in front of the figure therefore moves by the
same `d`, and the one-space separators *inside* the run survive the shift because both sides of
each move together. That leaves exactly two ways the shift can go wrong, and `fits` is those two:

* no cell in the run may be pushed left past the page's own measured right edge for the cell
  before it (`sep[i] > col[i] - d`), or below column 1;
* a **figure** may be shifted only as far as its own column (`numeric[i] && want[i] > col[i] - d`)
  — a figure's column is not padding — while a **label** may be shifted as far left as the
  separator needs. This asymmetry is what makes the fix work on
  `table-inside-two-column-page`, where the only cell that can give the column back is the first
  cell of the row, and it has to go one column left of where the page drew it.
* the left end of the run must still clear the cell before it, which does not move
  (`col[j] - d >= end[j-1] + 1`).

`pullRow` tries the shortest run first — the figure's own predecessor — and widens one cell to
the left each time. Widening relaxes the left end, so the first run that fits is the one that
moves the row least.

There is one case it refuses outright, before any of that: if `sep[k] > want[k]`, the page's own
right edge for the cell before the figure already reaches past the column the figure wants. That
is the page's number and shifting text left cannot move it, so the row is left alone.

After a successful shift the figure and everything after it are re-placed with `forwardRow`,
which can only move them **left** (toward their own `want`), never right.

## 4. The guard: why a passing document cannot get worse

Three separate properties, in increasing strength.

**4.1 Nothing happens when there is no deficit.** `pullRow` returns immediately when
`col[k] - want[k] <= 0`. A row whose figures already sit in their columns is placed by
`forwardRow` alone, which is the old code re-expressed. If every row of a table has no deficit,
the table's `.txt` is byte-identical.

**4.2 The whole deficit or nothing.** This is the guard the finding names. `fits` is evaluated on
the *pre-shift* state for a candidate run, and the shift is applied only if the run can give the
entire `d`. A row that can only give part of the deficit is left exactly as `forwardRow` placed
it — it does not drift part-way toward a column it never reaches. So a row that was already
aligned cannot be moved by a fix it does not receive.

**4.3 Nothing can move right, and nothing can weld.** `col` values only ever decrease
(`col[i] -= deficit`, and `forwardRow` re-places the tail at `max(want, sep, prevEnd+1)` with a
smaller `prevEnd`). A monotone-decreasing update on a finite state cannot oscillate, which is why
the three passes terminate. And `fits` forbids `col[i] - d < 1` and
`col[j] - d < end[j-1] + 1`, so no cell ever loses its separator.

### Measured, not asserted

The finding says the corpus-wide before/after was **not** done (`TxtWriter.java` is in
`DOCX_EXCLUDES`, so `corpus-slice.py` reported DONE without converting anything). It was done
here: the corpus was fetched with the repo's own `tools/p2w-bench/corpus-fetch.sh` (244 PDFs,
0 missing), converted with the repo's `ConvertAll` on the unpatched and the patched engine, and
scored with the repo's own `verify_txt.compare` on both.

| | baseline engine | patched engine |
|:--|--:|--:|
| documents failing at least one `.txt` check | 19 | **17** |
| documents failing `t13_amount_columns` | 3 | **1** |
| **documents newly failing any check** | — | **0** |
| documents newly passing | — | 2 |
| `.txt` files whose bytes changed | — | 10 of 244 |

The two newly passing documents are `71_invoice_space_aligned_no_rules` and
`table-inside-two-column-page`, both `10/12 applicable, 10 passed, 2 abstained, PASS`.
`price-list-2col-dense-right-aligned` is unchanged at `9 passed, FAIL t13 (source=4 txt=1)` —
its deficit is 4–10 columns and no run in its rows can give that, so the guard leaves it alone,
which is the "unchanged rather than made worse" the finding predicted.

`t02_position` is held everywhere, and this is provable rather than sampled: the per-document
diff of `failed_ids` across all 244 documents shows **no check on any document changing verdict
except `t13` on those two**. Since `t02_position` is one of the twelve checks and appears in no
document's changed set, its verdict is identical on all 244. That is the cost the 4 Dec verifier
patch paid and this one does not.

## 5. Compile

The pod has no JDK; the repo's own `tools/p2w-bench/jdk-fetch.sh` installs Adoptium JDK 17 to
`/scratch/work/.p2w-jdk/jdk` (the path the repo's tools already look for).

```
export JAVA_HOME=/scratch/work/.p2w-jdk/jdk
export PATH="$JAVA_HOME/bin:$PATH"
bash tools/p2w-bench/build-engine.sh
```

Output, from a pristine clone with the patch applied:

```
== compiling stubs, engine and ConvertAll ==
Note: ../../app/src/main/java/com/kavopdf/app/engine/PdfEngine.java uses or overrides a deprecated API.
Note: Recompile with -Xlint:deprecation for details.
Note: Some input files use unchecked or unsafe operations.
Note: Recompile with -Xlint:unchecked for details.
engine built - ConvertAll ready (36s)
```

No errors, no warnings from `TxtWriter.java`. The only output is the two pre-existing
`PdfEngine.java` notes, which are present on the unpatched tree too.

The patch was also checked against a second, pristine `git clone` of the repo:

```
$ git apply --check t13-reflow.patch   -> APPLIES CLEANLY
$ git apply t13-reflow.patch           -> APPLIED
$ javac -nowarn -cp "<libs>" -d out $(find app/src/main/java/com/kavopdf/app/engine -name '*.java')
                                       -> PATCHED CLONE COMPILES CLEAN
```

## 6. Scope

* One file changed: `app/src/main/java/com/kavopdf/app/engine/TxtWriter.java`.
  Nothing else in the tree is touched — `git status --porcelain` after the build shows only `M`
  on that path. (`build-engine.sh` writes `tools/p2w-bench/RUN-LOG.md` and `TRACE.md` as it
  runs; those were reverted with `git checkout` and are not in the patch.)
* No file is deleted, no `benchmarks/*.csv` is written, no `tools/p2w-bench/*.json` ledger is
  touched, nothing is committed or pushed.
* `TxtWriter` writes only the `.txt` (`DocxWriter` writes the `.docx` from the same
  `PdfToWord.Result`), so the `.docx` leg and every Google check are out of reach of this change.

## 7. What this does NOT claim

* **No Google measurement.** The `.txt` leg only. Nothing here says anything about `.docx` or
  about the 59 Google checks — it cannot, since `DocxWriter` is untouched.
* **`t02_position` is held in verdict, not in magnitude.** The check passes on all 244
  documents before and after. But `pullRow` does change leading-space counts on the rows it
  touches — that is the mechanism — and `t02_position`'s tolerance is
  `max(2, 0.08 * col)`, so a change of a few columns on a long line stays inside it while still
  being a real change. 10 of 244 `.txt` files differ at all, which bounds the exposure, but the
  per-line drift was not reported, only the verdict.
* **`price-list-2col-dense-right-aligned` is not fixed.** It remains the last `t13` failure in
  the store. Its deficit is 4–10 columns; clearing it needs a different idea, not a bigger pull.
* **The three-pass cap is a bound, not a measurement.** The finding says three; the corpus run
  does not report how many passes any document actually used.

---

## Files

| file | what |
|:--|:--|
| `t13-reflow.patch` | `git diff` of the change, applies to the repo tip with `git apply` |
| `t13-reflow.md` | this document |
