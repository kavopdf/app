# 18_displacement — the drift is per-row pitch, and one document is measured clean by bounding it

**Run:** fixer, 04 Dec 2026, slot 04:59. **Class:** `18_displacement` (taken after 60 was decided and parked —
see `FINDINGS/60-FACE-RENAME-IS-A-REGRESSION-AND-53-READS-THE-NAME-04DEC-fixer.md`).
**Engine:** `6c932780c45671c4`. Every number below is Google Docs, through `probe-docx.sh`.

**Result: two documents taken to 47/47 in Google** - `table-with-no-header-row` (`n_out` 28 -> 0, share@5px
94.31 -> 98.03) and `320_balance_sheet_statutory` (`n_out` 54 -> 0, share@5px 91.08 -> 99.58) - by one
construct: bound the cumulative row excess, do not shift it. **Both arms were probes on the shipped
`.docx` at the time of writing; the bound landed later the same day, commit `89263eab`
(`ROW_EXCESS_MAX_OVER_TW=60`), and `table-with-no-header-row` was then re-measured 47/47 in Google on
the engine's own output - see `18-EXCESS-BOUND-LANDED-WITH-ROW-CLASS-CEILING-04DEC-fixer.md`.**

---

## 1. `table-with-no-header-row`: 46/47 → **47/47**, and it is not a check trick

Four arms, all measured in Google this slot on the same build of the document.

| arm | change | passed | `n_out` | budget | med dy | worst pt |
|:--|:--|:--|--:|--:|--:|--:|
| control | none (engine as it stands) | 46/47 | **28** | 11 | +0.7 | 3.99 |
| A | `w:trHeight` 370 → 365 on **8** of the 10 tall rows | 46/47 | **64** | 11 | −2.1 | 3.32 |
| **B** | `w:trHeight` 370 → 365 on **4** of the tall rows (17, 19, 22, 24) | **47/47** | **0** | 11 | +0.2 | 1.8 |

Independent confirmation, not check 18: `share@5px` between the source PDF and the two Google exports
(the pipeline's own ink metric, `benchmarks/p2w.py:position()` at 150 dpi, via the metric script the
risk-test sub-agent wrote):

| | share@5px | share@1px |
|:--|--:|--:|
| control | 94.31 | 59.66 |
| **arm B** | **98.03** | **67.97** |

+3.72 pt of page-wide ink landing where the source put it, +8.31 at one pixel. The page moved, not just
the number.

## 2. What the failing runs actually are — four arms were spent on the wrong mechanism

The control's 28 out-of-tolerance runs are **not** mostly table rows. In order of magnitude:

```
3.99 pt  size 6.4  "Vehicle log sheet  ·  MH-12-KT-4471  ·"     <- running footer
3.99 pt  size 6.4  "Page 1 of 1"                                <- running footer
3.73 pt  size 7.0  "Columns, in order: date, from, to, dista..." <- caption below the table
3.72 pt  size 7.4  "Total distance for the month: 3,890 km"      <- caption below the table
3.18 pt  size 7.4  one whole row (8 runs)
2.68 pt  size 7.4  three whole rows (24 runs)
```

The tolerance is `clamp(0.35*size, 1.5, 4.5)` — **2.24 pt at size 6.4, 2.59 pt at 7.4**. The furniture is
the worst offender and the table rows are 0.09–0.59 pt over their own tolerance. The previous run's four
arms all moved the ten tall rows together; that moves the error from the bottom of the table to the top
(arm A: med +0.7 → −2.1, `n_out` 28 → 64) because the excess is **cumulative**, not a block offset.

## 3. The source, measured directly

The page's 26 table rows sit at **exactly 18.40 pt** apart (PyMuPDF, text baselines 91.38 → 551.38, 25
gaps, every one 18.40). The engine declares 350 tw on 16 rows and 370 tw on 10, and those lay 17.48 and
18.98 — an alternation that is 0.02 pt short on the short rows and **0.58 pt tall on the tall rows**. The
tall rows' excess accumulates down the table; nothing crosses tolerance until the fifth tall row, and from
there to the foot of the page every row is out. That is why the furniture at the bottom is the worst:
it sits below all ten of them.

The rungs are quantised, not linear (the previous run measured 355/360/365 byte-identical, 370 a full
0.75 pt rung higher). 18.40 lies between two rungs and no single declaration reaches it — which is why a
**constant** correction cannot work and a **bounded** one does: charge the lower rung to a tall row only
once the accumulated excess has crossed a threshold. Arm B does that by hand on four rows and lands every
run inside tolerance.

## 4. `320_balance_sheet_statutory`: the same shape, a second table, and a measured knob

Same class, same document family, measured because the 21-solo census puts it at `med_dy` +7.2,
`worst` 16.2 in Google — real displacement, not a proxy artefact.

| arm | declared row height | passed | `n_out` | budget | med dy | worst |
|:--|:--|:--|--:|--:|--:|--:|
| control | 280 tw (14.0 pt) on 16 rows | 46/47 | **54** | 4 | +7.2 | 16.2 |
| C | 260 tw (13.0 pt) | 45/47 (also breaks 25_invisible_text) | 62 | 4 | −6.3 | 10.9 |
| **D** | **270 tw (13.5 pt)** | 46/47 | **11** | 4 | +0.4 | 7.9 |
| **E** | D **+** the second table's five `atLeast` rows at `exact` 250 tw | 46/47 | **7** | 4 | +0.4 | 4.2 |
| **F** | E, second table at `exact` 240 tw | **47/47** | **0** | 4 | +0.2 | 2.2 |

The control's dy is a clean ramp: −3.6 at the head of the table, +11.4 at its foot, **+1.0 pt per row**,
while the page draws its rows 14.0 pt apart. Declaring 270 tw flattens the ramp (med +7.2 → +0.4) and cuts
`n_out` 54 → 11 — five times closer to the budget of 4 — but it does not close it: the 11 survivors are
the **second** table on the page (rows 16–20, which carry no `w:trHeight` at all and are sized by their
content) and the signature block below it, at +3.6 to +7.9. The page has two tables with the same defect
and the fix is the same knob on the second one.

## 5. What is left, precisely

* `table-with-no-header-row`: the engine rule is *bound the cumulative excess, do not shift it* — when a
  table's declared heights alternate across ≥8 rows and the accumulated excess over the page's own row
  edges exceeds ~1.5 pt, charge the lower rung to the next tall row. Arm B is that rule applied by hand.
  **One document, measured clean, ready to implement.**
* `320_balance_sheet_statutory`: **measured clean.** 270 tw on the first table, then the second table's
  five `atLeast` rows at `exact` 250 and finally `exact` 240: `n_out` 54 → 11 → 7 → **0**, 46/47 → **47/47**,
  and `share@5px` **91.08 → 99.58** on the independent ink metric. The 250 arm left one block — the six
  signature lines — at +3.6 to +4.2, which is the second table's own inflation accumulating into the spacer
  beneath it; taking the rows to 240 closes it. Two tables, two knobs, both the same construct.
* No engine change was made in that run, so no corpus number moved then; the landing came afterwards,
  in `89263eab`. Both arms below are XML-level probes against the shipped `.docx`, exactly reproducible
  with the commands below.

## 6. Reproduce

```
cd tools/engine-verify && java -cp "$CP" ConvertOne /scratch/work/p2w/corpus/<name>.pdf /scratch/work/ramp
python3 /scratch/work/ramp/edit.py <built>.docx <arm>.docx "17:365,19:365,22:365,24:365"
bash tools/p2w-bench/probe-docx.sh <name> --docx /scratch/work/ramp/<arm>.docx --json <arm>.json
```

`edit.py` rewrites only the named `<w:tr>`'s `w:trHeight` inside `word/document.xml` and re-zips every
member unchanged. 12–23 s an arm, Drive Doc kept, nothing deleted.

## 7. A third document, measured at the end of the slot: the same ramp, not the same fix

`bus-timetable-station-left-times-right` (21-solo, `med_dy` +4.2): control **155 out of 177 runs**, budget
11, med +4.2, worst 5.9 — the same accumulating pitch, on a table of ~20 rows, so +0.3 pt a row. It is not
the same *fix*: 155 of 177 runs are out, which means the ramp starts at the top of the table, not five rows
in, and the rows to charge are the whole table rather than its foot. Recorded here so the next run does not
mistake the number for a different mechanism — the arm is the same, the row set is not.
