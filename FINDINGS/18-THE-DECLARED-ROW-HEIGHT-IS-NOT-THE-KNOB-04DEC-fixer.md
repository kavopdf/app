# `18_displacement`: the declared row height is not the knob, and the shipped dither is the best of four

**04 Dec 2026 · fixer · engine `ffc0602ac3221d26` · 21 documents re-measured in Google, 4 probe arms**

## What this run was asked to do

`pending.py` item 4: `18_displacement` is **kept, 0/122 moved, never ratcheted at corpus scale**. Item 1
was an unlanded finding whose closing sentence was *"the next run should not spend its slot on a constant
box value"*.

The store's whole `18_displacement` verdict was measured on engine `e2e92d44fae74de4`. The tree contains
engine `ffc0602ac3221d26` — commit `89263eab`, *"engine: bound a table's cumulative row excess, with a
row-class ceiling"*, landed 04 Dec and **never measured at corpus scale**. So the first question was not
"what should I change" but "does the store still describe this engine".

## 1. The ratchet, measured in Google

All **21 documents that fail ONLY `18_displacement`** were rebuilt on `ffc0602` and pushed through Google
(`gverify-stage` → `GOOGLEDRIVE_UPLOAD_FROM_URL` → export → `gverify.py --collect`). Nothing was inferred
from LibreOffice.

| | before (store, engine `e2e92d44`) | after (Google, engine `ffc0602`) |
|:--|:--|:--|
| `table-with-no-header-row` | 46/47, fails 18 | **47/47 PASS** |
| the other 20 | 1 check left, `18_displacement` | **still exactly 1 check left, `18_displacement`** |

**One document became clean and twenty did not move — and none of the twenty lost a check.** That is the
ratchet's answer: the excess-bound rule is worth **one** document on this population, and it is safe on
the other twenty. `regress.py --check` PASS, `measure_gate.py` READY (243/244 scored, 1 exempt).

The one document that moved is not a coincidence: it is the document the excess-bound rule was written
for. The rule bounds a table's *cumulative* row excess; the twenty that did not move fail on something
the rule does not reach.

## 2. What the residual actually is, read off one document

`marksheet-university-consolidated`: 164 runs, 16 out, budget 9. Full dy profile against the source
baseline, top to bottom of the page:

```
header          +0.14 +0.20 +0.28 +0.31
table 1 header  -2.54 -2.54
table 1 body    -2.06 -2.06 -1.56 -1.56 -1.56 -1.06 -1.06 -0.56 -0.56
table 2         -0.58 -0.08 +0.42 +0.92 +1.42
lower blocks    +1.89 +1.90 +1.88
footer          +2.15
```

A **monotonic ramp**, −2.54 pt at the top of the first table to +2.15 pt in the footer. Table 2's five
rows sit on a uniform 18.40 pt source pitch and step **exactly +0.50 pt each**. This is a cumulative
pitch error, not a block offset — the same family as `table-with-no-header-row`, and the reason a uniform
shift cannot fix it (measured again on that document on 03 Dec: ±100 tw made it 3-4× worse).

## 3. Four arms: the declaration is not the knob

The engine declares `w:trHeight` alternating **350 / 370 tw** (13 × 350, 8 × 370) where the page draws a
uniform **18.40 pt = 368 tw**. That alternation looks like an artefact to be replaced. It is not.

Each arm is the shipped `.docx` with only `w:trHeight` changed, one Google round-trip each.

| arm | declared on every row | table-run dy span | n_out | verdict |
|:--|:--|--:|--:|:--|
| **control** (shipped 350/370) | dither, avg 18.00 pt | **+4.42** | **16** | best of four |
| **A** | 368 tw (the page's own pitch) | +23.92 | 131 | 8.2× worse |
| **B** | 358 tw (−10 tw) | +8.17 | 61 | 3.8× worse |
| **C** | 358/378 (same dither, +8 tw) | +14.17 | 107 | 6.7× worse |

The shipped dither is a **local minimum on this axis in both directions**. Declaring the page's own
18.40 pt is the *worst* single thing measured. Whatever Google does with `w:trHeight`, it is not a linear
height: the same declaration family that reaches 18.21 pt of laid pitch at a declared 18.00 reaches 19.54
at a declared 18.40.

**This closes the "tune the row height" family for the class.** Three runs have now spent arms on it —
constant box (03 Dec), literal per-row ramp and measured-ladder ramp (04 Dec, agent), and uniform/shifted
declaration (this run) — and every arm outside the shipped dither is worse.

## 4. Where the residual points

`table-with-no-header-row` was fixed by bounding the **cumulative** excess across a table. `marksheet`
is the same shape but its excess is **+0.21 pt per row**, below any rung the declaration can express, and
it is charged by the renderer after our declaration is read. The construct that could reach it is a
*measured* per-row correction — declare, render, read the laid pitch back, charge the difference — which
is a two-pass engine, not a constant. Nothing in this run's numbers supports a one-pass approximation of
it.

The 20 unmoved documents are not one population. Their shapes differ by an order of magnitude:

| shape | documents | n_out / budget | worst pt |
|:--|:--|--:|--:|
| near-miss, small uniform offset | `303_discharge_summary`, `two-tables-stacked-with-no-gap`, `72_bank_statement_no_rules_right_amounts` | 4/3, 5/4, 7/4 | 3.05, 2.95, 3.47 |
| many runs barely out | `price-list-2col-dense-right-aligned`, `341_shipping_manifest`, `bus-timetable-…` | 218/13, 194/16, 155/9 | 8.8, 21.4, 5.9 |
| one large displacement | `table-inside-two-column-page` | 46/4 | **69.2** |
| inverted ramp | `403_crossword_puzzle` | 14/2 | 10.6 (all negative) |

`table-inside-two-column-page` at 69.2 pt worst is not the same construct as `marksheet` at 0.21 pt/row
and should not be worked as one.

## Cost

21 Google round-trips (upload + export + collect) and 4 probe arms: about 9 minutes of wall clock after
the corpus was built. The corpus build was two slices, 240 s + 197 s.

## Nothing landed

No engine change was made, so no document moved because of this run. The one document that became clean
became clean because `89263eab` had already landed and had never been measured. The attempt is recorded
as `partial`: one document completed, the class not closed.
