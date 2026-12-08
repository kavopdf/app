# THE TABLE'S TOP IS A GAP A PARAGRAPH CANNOT OPEN, AND ROW 0 IS WHERE IT IS PAID

08 Dec 2026, fixer slot 20:21. Landed at `3f6f45a6d`.

---

## 1. The mechanism

A table is placed by a **spacer paragraph** of the measured gap, at
`DocxWriter.java:6541-6573`:

```java
float extraAbs = t.rowTopPt - flowTopPt(ctx);
if (extraAbs >= 2f) {
    spacerTw = (int) Math.min(2880L, Math.round(extraAbs * TWIPS_PER_PT));
}
```

The spacer is a PARAGRAPH. A paragraph can only ever ADD space. Where the page put the
table's top **above** where the flow's own cursor has arrived, `extraAbs` is negative,
the `>= 2f` gate refuses it, `spacerTw` is 0 — and the table simply continues the flow.
Every row, and everything under it, then lands that far too low.

Measured with the engine's own values, `71_invoice_space_aligned_no_rules`:

```
rowTopPt 161.6   flowTop 163.1   extraAbs -1.50   spacerTw 0
```

That is the "table-top offset — one constant per page" that `REMAINING-DEFECTS.md` has
recorded as unfixed since D-26. The rows were right the whole time; only the top was wrong.

## 2. The change

`DocxWriter.java`, two places, both about row 0 — the only row whose position is decided
by the flow rather than by its own measured edge:

```java
int rowTopDeficitTw = 0;
if (spacerTw == 0 && !ctx.newPage && !ctx.lastWasTable
        && ctx.flowY >= 0f && !Float.isNaN(t.rowTopPt)) {
    float defPt = flowTopPt(ctx) - t.rowTopPt;
    if (defPt > 0.2f && defPt < 2f) {
        rowTopDeficitTw = Math.min(40, (int) Math.round(defPt * TWIPS_PER_PT));
    }
}
```

```java
if (r == 0 && rowTopDeficitTw > 0 && !t.recut && !Float.isNaN(rowTopPagePt)) {
    rowTopPagePt += rowTopDeficitTw / (float) TWIPS_PER_PT;
    rowHeightTw  = Math.max(1, rowHeightTw - rowTopDeficitTw);
}
```

Row 0's cells are placed from the top the flow will really give them, and row 0's
`w:trHeight` gives the same amount up so rows 1..n, which are stacked from row 0, keep the
absolute y the page drew.

### Why `!ctx.lastWasTable` is in the guard, and it is not decoration

Measured, same tree, without it:

```
salary-slip-corporate   rowTopPt 204.87  flowTop 205.55  defPt 0.68  lastWasTable true
                        2.38 -> 3.56   WORSE
```

After a table the flow cursor is not a text baseline, so the comparison is not a
measurement of anything. `71` and `price-list` both have `lastWasTable=false`; the one
document the unguarded rule damaged is the one where it is `true`.

## 3. Measurement — full corpus, LibreOffice, engine as it stands

`python3 benchmarks/p2w.py --force` with `P2W_ENGINE_SRC=/scratch/work/CS`, 244 converted,
243 scored, `RANKING.csv` against `git show HEAD:benchmarks/RANKING.csv`:

| | |
|---|---:|
| documents better | **1** |
| documents worse | **0** |
| unchanged | **242** |
| clean (share5 <= 1.0) before | 143 |
| clean after | 143 |

```
71_invoice_space_aligned_no_rules   12.53 -> 6.56
```

`python3 tools/p2w-bench/regress.py --check` → **PASS**: "no document got worse, and no
new one joined the debt", debt 63 → 63, google-safe clean.

## 4. An instrument discrepancy found on the way — NOT fixed, recorded

`measure1.py` and `p2w.py` disagree on `price-list-2col-dense-right-aligned`:

| instrument | converter | docx md5 | share5 |
|---|---|---|---:|
| `p2w.py` (the pipeline's instrument) | `ConvertOne`, one JVM per document | `e785b574…` | 6.67 |
| `measure1.py` | `ConvertAll`, directory at a time | `d9d8ddbb…` | 2.50 |

Both are built from the same `out/` classes. The difference between the two callers is
`PdfToWord.convert(in, "", null)` (`ConvertOne.java:36`) against
`PdfToWord.convert(in, "", sidecarHook(in))` (`ConvertAll.java:144`). The same discrepancy
is why `price-list` shows 2.50 in the 14-document blast radius of
`FINDINGS/eq-dA-01-08DEC-10_STAMP_AS_IMAGE-BISECT.md` and 6.67 in the corpus table.

**The table is right and `measure1.py` is the one to distrust for a scored number.** All
numbers in §3 are `p2w.py`'s. This is a bug in the bench, not in the engine, and it has
not been touched.

## 5. What this did NOT fix

`71` is at 6.56, not clean, and no document became clean this run. The remaining 6.56 is
the rung's own `-0.5 pt/row` ramp (`accfd2637`), which on this document cancels the
constant error this patch removes. Removing the rung is measured and refused — see
`regression:10_stamp_as_image` attempts 3 and 4 in `ATTEMPTS.json`:

| arm | 10_stamp_as_image | 41_coloured | 365_recipe | 71 | 03_stamp_vert | 406_passport |
|---|---:|---:|---:|---:|---:|---:|
| HEAD | 5.90 | 14.14 | 13.84 | 12.53 | 22.32 | 2.03 |
| rung condition `rowHeightTw > pitchTwHere` | **0.00** | **0.00** | 0.02 | 30.02 | 34.05 | 3.45 |
| that + this table-top patch | **0.00** | **0.00** | 0.02 | 26.43 | 34.05 | 3.45 |

Two documents go CLEAN in both arms, and both arms are refused by the gate on
`03_stamp_vertical_90deg` and `406_passport_mrz_page`. **Those two are the blockers of the
stamp family**, not `10_stamp_as_image`, and nothing in this run's measurements can remove
the rung until they are repaired.

## 6. The `.txt` leg, and why its gate fails on a tree this commit did not touch

`bash tools/p2w-bench/txt-gate/regress-txt-gate.sh` → **GATE FAILED**, two documents:

```
62_two_col_newsletter_pull_quote     28/31 intact -> 26/31 intact
magazine-2col-pullquote-spanning     29/35 intact -> 27/35 intact
```

This is **not** this change. `TxtWriter` writes from `PdfToWord.Result`, which no line of
`DocxWriter.write()` touches, and `regress.py`'s own `TXT_EXCLUDES` declares that a
`DocxWriter.java` change cannot move a `.txt` byte (scope.py agrees: "txt: out of scope").
The gate's `baseline.json` was last recorded **6 Dec** (`43c308595`); the `.txt` engine
moved after it in `eeab1df6e` (7 Dec) — *"txt: a prose right column passes the modal-edge
test at 0.5, not 0.8 - magazine-2col now passes t16"* — which names one of the two
failing documents. The baseline needs re-recording, not the engine reverting.

---

## 7. Why this repair does not reach the two documents that block the rung

Instrumented the table loop (`-Dp2w.dbgTbl`, out-of-tree, print only) on the three documents
the rung question turns on. All values are the engine's own, at HEAD plus this patch:

```
03_stamp_vertical_90deg   table 1  spacerTw=165  rowTopPt=108.40  lastWasTable=false  3 rows
03_stamp_vertical_90deg   table 2  spacerTw=204  rowTopPt=154.15  lastWasTable=true  16 rows
406_passport_mrz_page     table 1  spacerTw=677  rowTopPt=128.00  lastWasTable=false  5 rows
406_passport_mrz_page     table 2  spacerTw=122  rowTopPt=209.20  lastWasTable=false  6 rows
10_stamp_as_image         table 1  spacerTw=231  rowTopPt=191.65  lastWasTable=false  7 rows
```

Every one of them takes the **positive** spacer path, so `extraAbs > 0`, so the negative-gap
construct is inert. Measured: `03_stamp_vertical_90deg` 22.32 → **22.32**, unchanged to the
digit, with the rung still on.

So their dependence on the rung is not a table-top deficit in the sense this patch repairs.
On `03_stamp_vertical_90deg` the rung is worth ~8 pt: 16 rows × 0.5 pt at the foot of table 2,
whose own spacer is 10.2 pt and is computed for a table that follows a table. **That spacer is
the next thing to measure**, and it is the cheapest route to the two CLEAN documents arm 2
already produces.

`406_passport_mrz_page` is the smaller of the two (+1.42) and both its tables take the positive
path on a document whose first table's spacer is 33.85 pt — the largest of the five — which is
where a 1.42 pt error would hide.
