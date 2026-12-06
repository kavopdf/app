# 18_displacement: the whole-row-charge patch's fire condition has NO discriminator between the documents it fixes and the six it breaks

**06 Dec 2026 · fixer slot 14:31 IST · engine in tree (reverted) + `patches/whole-row-charge-paid-below-baseline-05dec.patch` · 14 documents measured before and after · NOT LANDED**

## Why this run existed

`FINDINGS/18-WHOLE-ROW-CHARGE-CORPUS-MEASURED-AND-REFUTED-06DEC-agent.md` left one instruction for the next
attempt: the patch is one mechanism, so re-measure a narrower rule - "refuse to fire when the cell is the
LAST row's content or when `deficitTw` is more than half `rowHeightTw` - both broken documents are that
shape". This run tested that instruction and the premise behind it.

## The control reproduces the published numbers exactly

Before touching the guard, the unmodified patch was re-measured on the six documents the corpus pass says
it breaks. `before` is `/scratch/work/p2w/out` (the tree's own conversion), `after` is a fresh conversion
with the patch compiled in; both sides scored with `benchmarks/p2w.py:measure_doc`, the instrument the
published table uses.

| document | before | after | delta | published |
|:--|--:|--:|--:|--:|
| `marksheet-subject-left-marks-right` | 10.71 | 17.93 | **+7.22** | +7.22 |
| `68_journal_wide_table_spanning` | 5.29 | 9.60 | **+4.31** | +4.31 |
| `salary-slip-corporate` | 2.45 | 4.04 | **+1.59** | +1.59 |
| `326_itr_computation` | 2.38 | 3.81 | **+1.43** | +1.43 |
| `purchase-order` | 14.34 | 15.14 | **+0.80** | +0.80 |
| `600_reviewed_invoice_with_annotations` | 51.25 | 51.95 | **+0.70** | +0.70 |

Every row reproduces the 06:56 finding to the decimal. So the pod, the compile and the instrument are the
same ones that produced the corpus pass, and anything measured below is comparable to it.

## The prescribed guard, measured - it removes almost none of the damage

`r < keepRows - 1` was added to the fire condition (the patch fires only when the cell is NOT the last row
of its table), compiled, and the same six documents re-measured.

| document | no guard | last-row guard | what the guard bought |
|:--|--:|--:|--:|
| `marksheet-subject-left-marks-right` | +7.22 | +6.09 | -1.13 |
| `68_journal_wide_table_spanning` | +4.31 | +4.02 | -0.29 |
| `salary-slip-corporate` | +1.59 | **+1.66** | **+0.07 worse** |
| `326_itr_computation` | +1.43 | +1.24 | -0.19 |
| `purchase-order` | +0.80 | +0.80 | **0.00 - it never fired on a last row** |
| `600_reviewed_invoice_with_annotations` | +0.70 | +0.70 | **0.00** |

All six still regress. One gets worse. Two are untouched because they never fired on a last row. **The
"cell is the LAST row's content" half of the prescription is refuted.**

The other half - "`deficitTw` is more than half `rowHeightTw`" - cannot be tested because it cannot happen:
the fire condition already carries `deficitTw * 4 <= rowHeightTw` from the original code, so a deficit above
a quarter of the row never reaches the branch. It is refuted by construction, not by measurement.

## The reason it cannot work: the fire condition is the SAME on both sides

An instrumented build printed every cell the patch fires on, for the six broken documents and the two
largest winners (`price-list-2col-dense-right-aligned`, 245 fires; `bus-timetable-station-left-times-right`,
165 fires).

| document | fires | deficit/rowH median | max | before/rowH median | max | lines in cell | last-row fires |
|:--|--:|--:|--:|--:|--:|--:|--:|
| `marksheet-subject-left-marks-right` | 12 | 0.193 | 0.193 | 0.764 | 0.768 | 1 | 2/12 |
| `68_journal_wide_table_spanning` | 49 | 0.195 | 0.195 | 0.776 | 0.776 | 1 | 7/49 |
| `salary-slip-corporate` | 36 | 0.190 | 0.194 | 0.766 | 0.778 | 1 | 4/36 |
| `326_itr_computation` | 28 | 0.193 | 0.193 | 0.768 | 0.768 | 1 | 4/28 |
| `purchase-order` | 2 | 0.150 | 0.150 | 0.808 | 0.808 | 1 | 0/2 |
| `600_reviewed_invoice_with_annotations` | 14 | 0.193 | 0.193 | 0.768 | 0.825 | 1 | 2/14 |
| **`price-list-2col-dense-right-aligned`** | **245** | **0.192** | 0.195 | **0.774** | 0.774 | 1 | 6/245 |
| **`bus-timetable-station-left-times-right`** | **165** | **0.192** | 0.195 | **0.771** | 0.777 | 1 | 5/165 |

The two populations are the same distribution. Median shortfall 0.19 of the row on both sides, median
`w:before` 0.77 of the row on both sides, one paragraph per cell on both sides, last-row cells a small
minority on both sides (17 of 141 fires in the broken set, 11 of 410 in the fixed set).

**There is no threshold on any number this branch can see that separates +25.20 from +7.22.** A fourth
attempt built on a guard in the fire condition is a fourth attempt that will be refuted the same way, and
that is the useful part of this run: it closes a direction rather than leaving it open.

## What this says the next attempt must look at instead

The patch is unchanged on both sides up to the point where it emits the trailing paragraph; the only thing
that differs is what that paragraph does to the row afterwards. So the discriminator is downstream of the
fire condition and the candidates are:

1. **The row's own `w:trHeight` rule.** If it is `atLeast` the extra paragraph is absorbed and the row does
   not move; if it is `exact` the row clips and the text is pushed. Nothing in the patch reads the rule.
   `price-list` and `bus-timetable` are long tables of short rows; the six broken documents are forms and
   statements whose rows are tall. A `hRule` census over the two sets is one conversion and no measurement,
   and it is the cheapest thing to run next.
2. **Whether the row is the last row of a PAGE**, not of the table - a row at a page foot with a trailing
   paragraph is the shape that forces a page break, and a forced break moves everything after it. This is
   testable from the same instrumented build by printing `p2w.clipDbg`'s row band beside the fire line.
3. **`lastRowContentTw`.** The patch now adds `cellTailTw` to the number the writer uses to decide how much
   of the row's content it has accounted for. That is a change to a *decision input*, not only to the XML,
   and it is the one line in the diff whose effect is not local to the cell.

## State left behind

* The engine is **reverted to HEAD**. `git diff --stat` on `app/` is empty.
* `regress.py --check` prints **PASS** on the reverted tree.
* No corpus pass was attempted and none is implied: the change is not landable, and a corpus pass on a
  change measured to break six documents would have been 43 minutes spent confirming a refusal.
* The instrumented build and the probe script are not committed - the probe is `/scratch/work/probe.py`
  and it is 90 lines, reproduced by the table above.

## Cost

Two engine compiles (51 s each), 14 conversions, 22 `measure_doc` renders. About 21 minutes of wall clock.
