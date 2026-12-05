# The .txt regression gate: baseline, comparator, and proof that it catches a regression

Engine the baseline was taken on: `c34d5c8380867ef22f482bb243559687d04b8ec6`
(`TxtWriter.java` unmodified, built by `tools/p2w-bench/build-engine.sh`).
Corpus: the 244 documents `tools/p2w-bench/corpus-fetch.sh` puts in place (244 of 244 in
`benchmarks/RANKING.csv`, 0 missing).
Everything below was measured on this pod; no number is estimated.

---

## 1. What the gate is

Five quantities per document, and nothing else:

| quantity | what it is | where it comes from |
|---|---|---|
| `rows_intact` / `rows_total` | ROW INTEGRITY: the words sharing a baseline are one row; the row is intact when its words, in x order, appear contiguously inside one .txt line | `tools/p2w-bench/txt-rows.py`, used verbatim (imported, not re-implemented) |
| `t02` pairs / share / verdict | a line's x survives as its leading spaces, paired against drawn CELLS | `verify_txt.compare()` |
| `t13` source / preserved / verdict | amount columns stay right-aligned | `verify_txt.compare()` |
| `t08` partners / in_order / verdict | lines arrive in the order the page drew them | `verify_txt.compare()` |
| `pushed` / `pushed_bad` | cells the writer placed RIGHT of the column the page drew them at; `pushed_bad` = beyond t02's own tolerance | `gate_metrics.py` (new; nothing existing measures it) |

Files:

* `gate_metrics.py` — one document in, one record out. `--pdf DIR --txt DIR --out FILE`
  measures the whole corpus (65 s on 2 cores, 244 documents, 0 errors).
* `gate_compare.py` — baseline vs a second run; reports every document that got worse,
  with the row or cell that changed. Exit 1 when the gate fails.
* `regress-txt-gate.sh` — the whole thing: fetch, build, convert, measure, compare.
  Exit 0/1 is the gate.
* `baseline.json` — the record the gate compares against (452 KB).

### Why row integrity is `txt-rows.py`'s definition and not a new one

It reproduces the documented number exactly: **8,465 of 9,572 rows (88.4 %), 132 documents
fully intact** on this engine. A row metric invented here would be a second ruler, and a
gate that reported 66 % for the same engine would be measuring a different object.

---

## 2. The baseline record

244 documents measured, 0 errors.

```
rows        8,465 / 9,572 intact  = 88.4%    fully intact documents: 132
            documents with broken rows: 104   documents with no text rows: 8 (the scans)
t02         229 pass, 0 fail, 15 abstain     (matches the recorded 229/0)
t13          69 pass, 1 fail, 174 abstain    fail: price-list-2col-dense-right-aligned
t08         223 pass, 1 fail, 20 abstain     fail: legal-pleading-us-02
pushed      1,367 cells pushed right, 127 of them beyond t02's tolerance
```

The known remaining fault is visible in the record, in the document the brief names:
`360_restaurant_menu` — `t02` reads **100 % on 9 pairs**, and **47 cells are pushed right,
40 of them beyond tolerance**, e.g. the amount `320` wanted column 53 and was placed at 81
(+28). That is the same document the brief describes as "reads 100 % on 9 pairs while 60
cells are 28 columns off", and it is why `pushed` is a separate quantity: no existing check
charges it.

The eight documents with no rows are the image-only scans (`hand-note-*`, `scan-form-*`,
`scan-receipt-*`, `scan-tilted-08`): the source draws no text, so row integrity abstains
rather than scoring 100 %.

---

## 3. Proof, step 0: the gate is stable and does not fire on an unchanged engine

Three separate controls, because a gate that moves under nothing is not a gate:

1. **The same record twice.** `gate_metrics.py` run twice on the same .txt: the two JSON
   records are **byte-identical** (`md5 f405d258140dd0c293d590db755599f3` both).
2. **A clean rebuild.** `TxtWriter.java` restored to the commit, engine rebuilt, corpus
   re-converted: **244 of 244 .txt byte-identical** to the baseline's.
3. **The gate on that rebuild.** `GATE: PASS`, 0 documents flagged, record byte-identical
   to `baseline.json`, exit code 0.

---

## 4. Proof, step 1: M1 — every cell forced to column 0 (the blunt break)

The break, applied to `TxtWriter.forwardRow` and nothing else:

```java
int col = 0;      // was: want[k] - pull[k], then the page's right edge, then end + 1
```

The page's own column, the page's right edge for the cell before it, and the one-space
separator are all discarded. Engine rebuilt (36 s), corpus re-converted, measured,
compared.

```
GATE: FAIL   (244 documents compared against 244 in the baseline)
REGRESSED: 136 document(s)
```

| metric | documents flagged |
|---|---|
| rows (row integrity) | 134 |
| t02 | 135 |
| t13 | 64 |
| t08 | 11 |
| pushed | 0 (this mutant moves cells LEFT; `pushed` is exercised by M2) |

**The precision claim, measured against ground truth.** The set of documents that got
worse is exactly the set of documents whose .txt actually changed:

```
documents whose .txt differs from the baseline:  136
documents the gate flagged:                      136
flagged but .txt identical (false positives):      0
.txt changed but not flagged (misses):             0
```

So the gate flagged **exactly the affected documents and nothing else**. 108 documents are
untouched by the mutant (no table rows to place) and all 108 pass.

**It names the row.** `01_stamp_rotated_15deg_upright` went 37/38 intact -> 31/38, and the
report lists the six rows that broke:

```
p0 y291.5  Sl Description of Goods HSN Qty Rate Amount
p0 y308.5  1 Hex Bolt M10 x 40 mm, IS 1367 Cl. 8.8, HDG 7318 1,200 8.40 10,080.00
p0 y325.5  2 Hex Nut M10, IS 1367 Cl. 8, HDG 7318 1,200 3.20 3,840.00
p0 y342.5  3 Spring Washer M10, IS 3063 7318 900 2.10 1,890.00
p0 y359.5  4 Plain Washer M10, IS 2016 7318 900 1.05 945.00
p0 y376.5  5 Freight and handling — Bengaluru to Coimbatore 9965 1 640.00 640.00
```

and it names the check's own reason, e.g. `t13 verdict pass -> fail; columns preserved
3 -> 1` on the same document.

---

## 5. Proof, step 2: M2 — the giveback disabled (the subtle break)

A one-constant change in the same file, in the code the other two agents are working in:

```java
private static final int PULL_MAX = 0;   // was 2: the column giveback is disabled
```

Result:

```
GATE: FAIL
REGRESSED: 3 document(s)
  71_invoice_space_aligned_no_rules   t13 pass -> fail, columns preserved 2 -> 1
  price-list-2col-dense-right-aligned pushed 56 / 6 beyond tolerance -> 56 / 11 beyond tolerance
  table-inside-two-column-page        t13 pass -> fail, columns preserved 1 -> 0
WATCH: 5 document(s)    (pushed rose, but inside the tolerance t02 already forgives)
IMPROVED: 1 document(s) (balance-sheet-two-columns-of-figures, t02 99% -> 100%)
```

Ground truth again: 10 documents' .txt changed; 3 flagged, 5 watch, 1 improved, and
**1 (`eq-matrix-05`) changed with no metric moving at all** — see the tolerance section,
it is the boundary case and it is reported as such rather than hidden.

Both documents the mutant's own source comment names are the two that fail:
`71_invoice_space_aligned_no_rules` (the comment's example row) and
`price-list-2col-dense-right-aligned` (the comment's "deficits are 3, 4 and 10 columns").
The exact cells are in the report:

```
Pack of 10   want 39  got 43  (+4)
Pack of 25   want 96  got 104 (+8)
Box of 100   want 95  got 103 (+8)
Machine Screw DIN 933, SS 304  want 65  got 73 (+9)
Nos          want 100 got 109 (+9)
```

This is the case the gate exists for: a patch that clears one document while quietly
costing another.

---

## 6. The tolerance: what counts as "worse" and what is noise

**Counts: zero tolerance.** Every quantity is a deterministic function of (source PDF,
.txt, this code). There is no sampling, no randomness, no time or environment input, and
the writer's output is byte-reproducible — measured three ways in step 0. So a change of
one row, one pair, one column or one cell is a real change, and the gate is not fitted with
a fudge factor. This is the strongest form the tolerance can take, and it is only
available because the measurement is deterministic.

**Worse means, per metric:**

* `rows_intact` fell, or `rows_total` fell (a row disappeared), or a row that was intact is
  not intact now — the newly broken rows are listed by page, baseline and text.
* `t02`: the verdict moved toward FAIL (pass -> abstain -> fail), or the share fell, or the
  **pair population shrank**. A pair that disappears is a cell the check can no longer
  defend, even when the share it was averaged into held.
* `t13`: verdict toward FAIL, or `preserved` fell, or the source column count fell.
* `t08`: verdict toward FAIL, or `in_order` fell, or `partners` fell.
* `pushed_bad` rose — a cell placed right of its own column by more than
  `max(2, 0.08 * column)`, which is t02's own tolerance, is a bad t02 pair in the making:
  **GATE-FAILING**.
* `pushed` rose with `pushed_bad` flat — the cell moved right but by less than the
  tolerance t02 already forgives: **WATCH**, reported, not gate-failing.

**Population.** A metric computed on a different population is not comparable, so the
population is compared on its own line. Shrinking fails; growing is INFO and does not fail
by itself.

**What the gate cannot see, stated plainly.** It is exactly as sensitive as the checks it
reads. A .txt change that moves none of the five quantities is invisible:

* a cell shifted by 1 column, inside `max(2, 0.08 * column)` — `eq-matrix-05` under M2
  (`pushed` and `pushed_bad` unchanged, t02 100 % both sides, rows 16/34 both sides);
* whitespace or blank-line changes that alter no row, no column and no order.

Both are changes t02 itself declines to call a fault, so a gate that flagged them would be
reporting its own tolerance rather than the writer's. If the other agents want a stricter
bound on position, the change belongs in t02's tolerance, and the gate will inherit it.

**Unmeasured is not passed.** A document in the baseline and missing (or errored) in the
run fails the gate. A partial corpus refuses to be compared at all
(`regress-txt-gate.sh` exits 1 if fewer than 244 .txt are produced).

---

## 7. Cost, and how the other two agents use it

On a 2-core pod: JDK + corpus fetch (warm: seconds), engine build 36 s, conversion
3 x ~85 s, measurement 65 s, comparison 1 s — about **5 minutes** per run.

```
bash regress-txt-gate.sh                       # against the shipped baseline
bash regress-txt-gate.sh --baseline my.json    # against another baseline
```

Exit 0 = no document got worse. Exit 1 = at least one did, or one could not be measured;
`report.json` names the document, the metric, the baseline value, the run value, and the
rows or cells that moved.

---

## 8. Files in this delivery

| file | what it is |
|---|---|
| `baseline.json` | the 244-document baseline record (rows, t02, t13, t08, pushed, per-cell and per-row detail) |
| `gate_metrics.py` | the measurement: one record per document |
| `gate_compare.py` | the comparator: every document that got worse, with the row or cell |
| `regress-txt-gate.sh` | fetch, build, convert, measure, compare — the gate as one command |
| `proof-m1-report.json` | the gate's output on M1 (every cell to column 0): 136 flagged |
| `proof-m2-report.json` | the gate's output on M2 (giveback disabled): 3 flagged, 5 watch |
| `proof-control-report.json` | the gate's output on the clean rebuild: PASS, 0 flagged |
| `proof-summary.json` | the four sets (flagged / watch / improved / .txt-changed) for all three runs |

---

## 9. Limits, stated

* The baseline is tied to engine commit `c34d5c8` and to this corpus. Re-record it
  (`regress-txt-gate.sh --baseline-from-txt <dir>` after a deliberate, accepted change)
  rather than comparing across engine versions.
* `t13` abstains on 174 of 244 documents (no right-aligned amount column to judge) and
  `t08` on 20; on those documents those two quantities cannot move, and the gate says so by
  comparing verdicts (abstain -> fail is a regression).
* Row integrity abstains on the 8 image-only scans (0 rows), as `txt-rows.py` does.
* `pushed` reads the cells of rows that arrived as ONE .txt line; a row the writer split or
  welded has no placement to read and is charged by `rows` instead, not twice.
