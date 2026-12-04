> **UPDATE 04 Dec 12:xx (fixer):** still unlanded, and now measured again on the engine in the tree.
> `320_balance_sheet_statutory` reproduces at 47/47 with two hand edits (t0 280->270, t1 260->240) and
> the one-pass rule that would reach it is refuted on `303_discharge_summary` (46/47 -> 44/47).
> Read `18-320-IS-TWO-HAND-EDITS-AND-THE-FOOT-ROOM-GATE-IS-LOAD-BEARING-04DEC-fixer.md` before
> spending a slot here: the landing is a two-pass engine, not a constant.

# `18_displacement` on `table-with-no-header-row`: the rung set is coarse, the cell box is live, and neither one is the drift

**04 Dec 2026 · fixer · engine `e2e92d44fae74de4` · four arms measured in Google this slot**

## What was asked

`FINDINGS/18-DISPLACEMENT-13-REACHABLE-AND-THE-VERDICT-HID-TWO-FAULTS-03DEC-fixer.md` closed with a
requirement and an acceptance test:

> The next run must move `w:before` and `w:trHeight` **together** ... any candidate must beat `n_out` 28
> on this document before it is worth a corpus pass.

This run moved them together, and moved the box alone in both directions. The acceptance test is not met.
What the four arms do give is the shape of the laid-height function, measured, on this document.

## The declaration this document ships

Read out of the converted `.docx` (26 rows, one table):

```
w:trHeight   350 tw on 16 rows, 370 tw on 10 rows
w:before     194, 202, 210, 198, 206  (period 5, +4 tw a row, then wrap)
             and 370 lands exactly on the rows whose before is 210 and 206
```

So the two halves are not independent: the rows declared tall are the rows whose cell box already sits
0.2–0.4 pt lower. `PAGE-GEOMETRY-IS-QUANTISED-TO-WHOLE-POINTS-03DEC-agent.md` names the upstream cause —
the page's geometry is rounded to whole points before it is differenced, so a table the page draws at a
uniform 18.40 pt reaches the writer as 18.0/19.0 — and this table is that defect's fingerprint: the 18.0
rows declare 350 and the 19.0 rows declare 370.

## The four arms

`probe-docx.sh` end to end (publish to `probe-docx`, `GOOGLEDRIVE_UPLOAD_FROM_URL`, export, score). Each arm
is the shipped `.docx` with only the named attribute changed. 18 s an arm.

| arm | what changed on the ten 370 rows | passed | `n_out` | budget | med dy | worst pt |
|:--|:--|:--|--:|--:|--:|--:|
| **control** (3 Dec, same engine) | nothing | 46/47 | **28** | 11 | +0.7 | 3.99 |
| **A** this run | `w:trHeight` 370 → 350 **and** every `w:before` −10 tw | 46/47 | **188** | 11 | −5.8 | 137.6 |
| **B** | `w:before` −100 tw, `w:trHeight` untouched | 45/47 | 92 | 11 | −0.8 | 6.8 |
| **C** | `w:before` +100 tw, `w:trHeight` untouched | 45/47 | 100 | 11 | +2.2 | 7.7 |

### Arm A is arm B of the 3 Dec run, to the decimal

The 3 Dec run's arm B (350 on every row, box untouched) read `n_out` **188**, `worst_pt` **137.62**,
`med_dy` **−9.19 span**. This run's arm A — the same ten rows at 350, with their cell box pulled up by the
10 tw the declaration lost — reads `n_out` **188** and `worst_pt` **137.6**.

**So a 10-tw cell-box change is inert.** The declaration alone decides the row, and pulling the box up by
exactly the height the declaration gave back does not hold the row where it was. The "move both together"
instruction is answered: at this magnitude the box contributes nothing to the laid height.

### The box is live, but it is not a linear knob and it is not the drift

Arms B and C move the same box by ±100 tw (±5 pt) and both are worse than control on `n_out` (92 and 100
against 28) and both cost a check (45/47).

Read the medians: control +0.7, B −0.8, C +2.2. Moving the ten rows up by 5 pt moves the page's median
offset from +0.7 to −0.8 — it *reduces* the median displacement while *tripling* the number of runs
outside tolerance. That is the signature of a **cumulative drift**, not of a block offset: shifting the
tall rows uniformly corrects the rows near them and misplaces the rest. A uniform box change cannot null a
drift that accumulates across the table, in either direction, and control is a local minimum on that axis.

### The rungs, read off the three measured spans

The 3 Dec run's arms and this run's arm A give the laid height of a row at three declarations, from the
table's own span (10 rows differ, so span ÷ 10 is the per-row laid height):

| declared | span over the 10 rows | laid pt/row | vs the page's 18.40 |
|:--|--:|--:|--:|
| 350 | −9.19 | 17.48 | −0.92 |
| 355, 360, 365 (byte-identical renders) | −1.69 | 18.23 | −0.17 |
| 370 (control) | +5.81 | 18.98 | +0.58 |

The page's own 18.40 lies between two rungs and **no declaration reaches it**. 355, 360 and 365 produce
identical renders, so the mapping is quantised, not linear: there is no value to interpolate to. That
closes "find the declaration that lays 18.40" on this document, which is the question the last run left
open, and it does so with the same instrument and the same acceptance number the last run set.

## What this means for the construct

The ten tall rows are 0.58 pt each too tall and the sixteen short rows are 0.02 pt each too short, so the
table's 5.81 pt excess is **ten rows × 0.58**, not a page-wide shift. Since

- the declaration set cannot hit the page's pitch (measured above),
- a uniform box change on those rows makes the count worse in both directions (measured above), and
- the alternation the engine already produces is *load-bearing* — the 3 Dec run measured every uniform
  declaration worse by 4–7× —

the remaining construct is a **per-row** compensation that ramps across the table: the running laid height
must be tracked against the page's own cumulative row edges, and each row's box charged the difference
between them, not a constant. That is a different construct from every arm measured so far (all of which
are constant-per-row), and it is the one this table's numbers point at: the excess is proportional to the
row index, which is what a ramp nulls and a constant cannot.

Nothing was landed. No engine change was made this run, so no document moved and the corpus was not
re-converted.

## Cost

Four arms, four Drive uploads, four exports, four verifier runs: about 3 minutes of wall clock after the
document was built. The 10-tw arm and the ±5 pt arms are the first measurements of the box axis on this
document that hold everything else fixed, and they are why the next run should not spend its slot on a
constant box value.
