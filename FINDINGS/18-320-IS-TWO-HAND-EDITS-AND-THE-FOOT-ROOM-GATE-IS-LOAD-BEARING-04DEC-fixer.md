# `18_displacement` on `320_balance_sheet_statutory`: the document is one hand edit from clean, the foot-room gate is load-bearing, and the rule that would land it needs a render

**04 Dec 2026 · fixer · engine in tree `ffc0602ac3221d26` · six arms measured in Google this slot**

Every number below is Google Docs, through `tools/p2w-bench/probe-docx.sh` (publish to `probe-docx`,
`GOOGLEDRIVE_UPLOAD_FROM_URL`, export, `verify_google.py`). Nothing here is a LibreOffice number.

## 1. The 04 Dec claim reproduces on the engine in the tree, and one step of it was a no-op

`FINDINGS/18-PITCH-DRIFT-BOUNDED-AND-ONE-DOCUMENT-MEASURED-CLEAN-04DEC-fixer.md` measured
`320_balance_sheet_statutory` clean at 47/47 on engine `6c932780c45671c4` with arms D–F. The tree has
moved twice since. Re-measured today on the engine's own output:

| arm | what changed on the built `.docx` | passed | `n_out` | budget | med dy | worst |
|:--|:--|:--|--:|--:|--:|--:|
| control | nothing (engine as it stands) | 46/47 | **54** | 4 | +7.2 | 16.2 |
| **D** | table 1, 16 rows: `w:trHeight` 280 → 270 | 46/47 | **7** | 4 | +0.4 | 4.2 |
| **F** | D **+** table 2, 5 rows: 260 → 240 | **47/47** | **0** | 4 | — | — |

The control reproduces the finding's control to the decimal (`n_out` 54, med +7.2, worst 16.2, 73 runs,
page 1), so the construct survived both engine moves. **Both arms left `w:hRule="atLeast"` untouched** —
the finding's arm E also flipped the second table to `hRule="exact"`, and today's arms show that step was
inert. `hRule` is not the knob; the declared height is. That agrees with the three earlier refutations of
the `hRule` rename (`18-displacement-GAP-CARRIER-25NOV-relay.md` item 4 and its two repeats) and retires
the last place in the tree where the rename still looked load-bearing.

## 2. What the engine writes, and why the rung never fires here

Read out of the built `.docx` and out of the engine's own row loop (a `-Dp2w.debug.rows=1` trace, added
this slot and reverted):

```
table 1  16 rows  w:trHeight 280 atLeast   rowTwHere=280  rowLineTw=272  pitchBinds=true  footRoom=false
table 2   5 rows  w:trHeight 260 atLeast   rowTwHere=260  rowLineTw=252  pitchBinds=true  footRoom=false
source PDF row pitch (text baselines, PyMuPDF): table 1 = 14.0 pt (15 gaps), table 2 = 13.0 pt (4 gaps)
```

The declaration equals the page's own pitch, and the engine's existing `ROW_RUNG_UNDER_TW = 10` rule —
"declare a pitch-bound row one rung under" — does not fire, because `footRoom` is false on every row.
`footRoom` demands the row's lowest baseline leave `FOOT_ROOM_MIN_TW = 100` (5 pt) below it. On a 14 pt
row holding 7.5 pt type the baseline sits ~10–12 pt below the row's top edge, so the gate is false by
construction on this document.

## 3. Relaxing the gate is refuted, and the check that refuses it is the one it protects

The obvious move — drop `FOOT_ROOM_MIN_TW` from 100 to 30 (1.5 pt, still more than the 0.5 pt rung the
rule spends) — was built, compiled and measured on three documents in Google:

| document | control (Google) | at 30 tw | verdict |
|:--|:--|:--|:--|
| `320_balance_sheet_statutory` | 46/47, `n_out` 54 | 46/47, `n_out` **7** (declares 270 / 250) | better, still open |
| `341_shipping_manifest` | 46/47, `n_out` 194 | 46/47, `n_out` **194** (declares 250 on 25 rows, was 260) | **inert** |
| `303_discharge_summary` | 46/47, `n_out` 4, med +0.9, worst 3.1 | **44/47**, `n_out` **12**, med +1.2, worst 3.6 | **worse** |

`303` loses two checks, and they name the mechanism: `46_text_crossing_rule` 0 → 1 and `59_shape_anchor`
0 → 1. The row's rule moves up through its own text — exactly what the comment on `FOOT_ROOM_MIN_TW` says
the gate exists to prevent, measured for the first time on a second document and at a different threshold.

So the gate is not over-conservative. It is the only thing standing between this rung and a class of
`46_text_crossing_rule` regressions, and 30 tw is under it. **No engine change was made and nothing was
committed:** the change that fires the rung costs a document to buy half of another.

## 4. Why the last 7 runs cannot be closed by a constant

Arm D leaves 7 runs out, all in one place: the signature block at the foot of the page, at +4.17
(`Sd/- CA R. Iyer, Partner`), +3.87 (`For and on behalf of the Board`), +3.62 (`As per our report of even
date attached`) and the `Total` row at +3.12, against a tolerance of ~2.45 pt at size 7.0. Arm F closes
them by taking the second table's 5 rows from 260 to **240** — 20 tw, not the 10 tw rung.

The two tables are not the same row class and the arithmetic says so:

| table | rows | source pitch | declaration that reproduces it | excess per row |
|:--|--:|--:|--:|--:|
| 1 | 16 | 14.0 pt | 270 tw (13.5 pt) | **+0.5 pt** |
| 2 | 5 | 13.0 pt | 240 tw (12.0 pt) | **+1.0 pt** |

One constant cannot be 0.5 on one table and 1.0 on the next, and the excess is not a function of anything
the engine can read out of the PDF: it is what the renderer lays minus what we asked. **The rule that
lands this document is a measured two-pass correction — declare, render, measure the residual, declare
again — and it is an engine change with a render in the loop, not a constant.** That is the same
conclusion the 11:32 run reached from a different population, now with the two numbers that pin it.


## 4a. A fourth document, measured: the rung's neighbour is worse, again

`72_bank_statement_no_rules_right_amounts` is one of the 24 that fail only `18`. The engine already
declares the rung here — 17 of its 18 rows carry `w:trHeight 330` for a page that draws 17.0 pt (340 tw),
which is the `ROW_RUNG_UNDER_TW` rule firing. Its Google control is `n_out` 7 on a budget of 4, med −1.0.
Declaring the page's own pitch (330 → 340 on every row) is **worse**: `n_out` **23**, med −2.0, worst 4.5,
41/42. Same shape as `marksheet` (the page's own pitch was the worst arm there too), and the same lesson:
the rung is already the best single constant this document has, and the residual is below the rung.

## 5. What this leaves for the next run

* `320_balance_sheet_statutory` is **47/47 with two hand edits** and is the cheapest clean document on
  the board. Do not re-derive it; run arms D and F.
* Any one-pass rule that reaches it must separate a 0.5 pt/row excess from a 1.0 pt/row excess **without
  a render**. No number the engine holds does that. If a run proposes one, this file is the refutation.
* `FOOT_ROOM_MIN_TW` must not go below 100 tw without a Google measurement of `303_discharge_summary`
  in the same slot. It is a guard, not a tuning knob.
* `72_bank_statement_no_rules_right_amounts` already carries the rung and declaring the page's own
  17.0 pt is worse (7 -> 23). Its residual is below the rung; do not work it as a row height either.
* `341_shipping_manifest` is untouched by the rung: its rows are content-bound, so the declaration is a
  floor and changing it changes nothing (194 → 194). Its 194 out-of-tolerance runs are a different
  construct and must not be worked as a row height.

## 6. Reproduce

```
cd tools/engine-verify
java -cp "$CP" ConvertOne /scratch/work/p2w/corpus/320_balance_sheet_statutory.pdf /scratch/work/arm
python3 tools/p2w-bench/rowheight.py /scratch/work/arm/320_balance_sheet_statutory.docx \
        /scratch/work/320-F.docx t0=270 t1=240
bash tools/p2w-bench/probe-docx.sh 320_balance_sheet_statutory --docx /scratch/work/320-F.docx
```

`rowheight.py` rewrites only the named table's `w:trHeight` values inside `word/document.xml` and re-zips
every member unchanged. 18 s an arm, Drive Doc kept, nothing deleted.

## 7. One store row that does not reproduce, found on the way

`benchmarks/gverify/purchase-order.json` records 46/47 on engine `ffc0602ac3221d26`, failing only
`26_text_overlap`. Re-measured this slot on the engine's own output, the same document is **45/47** and
fails two checks: `26_text_overlap` (4 anchored overlaps) and `46_text_crossing_rule` (2 render against 1
source). Same engine, same source PDF, same corpus build the baseline cron made 20 minutes earlier.

So the store carries at least one row that a fresh Google measurement on the same engine does not
reproduce. It is one document and it is not evidence that the store is broken — but it is the reason
"one check from clean" is a count of rows and not a count of documents, and why the 33 is a starting
point rather than a promise. `26_text_overlap`'s 4 are `anchored`, not wrap or line-on-line, so they are
the anchored-box family and not a cheap arm.
