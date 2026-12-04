# `18_displacement`: the laid row height is the declaration rounded to whole pixels plus one, measured exactly on four tables — and `320`'s pitch is not on that grid at all

**04 Dec 2026 · fixer · engine `ffc0602ac3221d26` (tree unchanged at the end of this run) · 13 arms measured in Google**

Every number is Google Docs, through `tools/p2w-bench/probe-docx.sh` (publish to `probe-docx`, upload
from URL, export, `verify_google.py`). Row geometry is read from the exported PDF's own text baselines,
not from a check.

## 1. The law

    laid_pt = ( round( declared_pt / 0.75 ) + 1 ) × 0.75

Google lays a declared `w:trHeight` at the declaration **rounded to whole 96-dpi pixels (0.75 pt) and
then charged one pixel of its own**. Four tables, three documents, all exact to 0.00 pt:

| document | table | declared | declared pt | laid pt (measured) | law |
|:--|:--|--:|--:|--:|:--|
| `320_balance_sheet_statutory` | 1, 16 rows | 280 tw | 14.0 | **15.00** | (19+1)×0.75 = 15.00 |
| `320_balance_sheet_statutory` | 2, 5 rows | 260 tw | 13.0 | **13.50** | (17+1)×0.75 = 13.50 |
| `303_discharge_summary` | 1, 5 rows | 300 tw | 15.0 | **15.75** | (20+1)×0.75 = 15.75 |
| `341_shipping_manifest` | 1, 25 rows | 260 tw | 13.0 | **13.50** | (17+1)×0.75 = 13.50 |

The law is why every "one rung under" rule in this tree is right *some* of the time and wrong the rest:
the laid height is not a continuous function of the declaration, it is a **staircase** whose steps are
0.75 pt, and a declaration is a member of a bucket, not a value.

## 2. The staircase, measured directly on `320` table 1 (16 rows), six arms

Declared height swept on the shipped `.docx`, everything else untouched:

| t0 declared | laid pitch (export) | passed | `n_out` | budget | med dy | worst pt |
|--:|--:|:--|--:|--:|--:|--:|
| 240 (12.0) | 12.75 | 44/47 | 66 | 4 | −11.8 | 44.8 |
| 250 (12.5) | 13.50 | 45/47 | 62 | 4 | −6.3 | 10.9 |
| 260 (13.0) | 13.50 | 45/47 | 62 | 4 | −6.3 | 10.9 |
| **270 (13.5)** | **14.25** | **46/47** | **7** | 4 | **+0.4** | **4.2** |
| 280 (14.0) | 15.00 | 46/47 | 54 | 4 | +7.2 | 16.2 |
| 290 (14.5) | 15.00 | 46/47 | 54 | 4 | +7.2 | 16.2 |

**250 and 260 are identical. 280 and 290 are identical.** Those pairs are the buckets, and they are the
signature of the law, not of noise. This also explains the 04 Dec observation that "arm A is arm B of the
3 Dec run to the decimal" and that the ±100 tw box arms were cumulative-drift shaped: they were moving
between buckets and the median moved with them.

## 3. `320`'s table 1 cannot be laid at its own pitch, and that is arithmetic

The page draws table 1 at **14.0 pt**. The staircase's members near it are 13.5 and 14.25. **14.0 is not
a member.** The closest member is 14.25, which is +0.25 pt on every one of 16 rows, so the table's foot
is 4 pt low however it is declared — and that is exactly the residual the best arm leaves:

    snap arm (270 / 240): 46/47, n_out 9, med +0.4, worst 4.3
    the nine out-runs, all of them table 1, all descending:
      +4.27 Note 12 - Revenue from operations      +4.06 Warehousing services
      +4.06 1,42,80,110                            +3.86 Handling and value added services
      +3.86 25,40,340                              +3.66 Less: discounts and rebates
      +3.66 (1,20,000)                             +3.46 Total
      +3.46 1,68,20,450

**So no rule that writes one declaration per table can finish `320`.** The remaining lever is MIXING
rungs down one table — about 11 rows at 14.25 and 5 at 13.5 average to 14.0 — which is the shape the
existing `ROW_EXCESS_BUDGET_TW` block already has, with the budget measured in laid pixels rather than
in twips. That is the next run's work, and it is now bounded by an exact law instead of a heuristic.

## 4. The patch that follows from the law, and why it was NOT committed

The inversion — declare `15*(k-1)` twips with `k = round(rowHeightTw/15)` — reproduces the two hand edits
already known to take `320` clean (table 1 → 270, table 2 → 240) exactly, on the engine, with no hand
editing. Saved as `18-SNAP-TO-THE-LAID-RUNG-04DEC-fixer.patch`, gated on the row's own measured foot
clearance (`clearanceTw >= dropTw + 20`), and measured on three documents:

| document | control (Google) | with the snap | verdict |
|:--|:--|:--|:--|
| `320_balance_sheet_statutory` | 46/47, `n_out` **54** | 46/47, `n_out` **9** (270 / 240) | big improvement, **not clean** (§3) |
| `303_discharge_summary` | 46/47, `18` `n_out` 4 | 46/47, `18` `n_out` **0**, but `59_shape_anchor` 0 → 1 | **swaps a check** |
| `341_shipping_manifest` | 46/47, `n_out` **194** | 46/47, `n_out` **302**, worst **239.1 pt** | **much worse** |

It is not committed because **it makes `341` worse by 108 out-runs and a 239 pt displacement** — a
structural break, not a drift, which means a row shortened to 12.75 pt was shortened below what its own
content needs. The clearance gate cannot see that: it measures the gap under the *lowest baseline*, and a
row whose content floor is what sets its height has no gap to measure. A safe landing must therefore
re-derive the content floor in LAID pixels as well (`content_pt + 0.75`, rounded up to the staircase),
which is a second change on the same loop and needs its own arms.

**No document became clean this run. Nothing was committed to `app/`.**

## 5. What this settles, for the next run

1. **The staircase is the mechanism.** Stop tuning twip constants; compute `k` and pick the bucket.
2. **`320` is unachievable by a per-table constant** (§3). Do not spend another slot on one.
3. **The rung's real competitor is the content floor, not the foot clearance.** `341` is the falsifier:
   any patch must keep a row at or above `ceil(content_pt/0.75)*0.75`.
4. **`303` is not the regression the 30 tw arm suggested.** At the snapped declaration it keeps 46/47 and
   takes `18_displacement` to `n_out` 0; the check it loses is `59_shape_anchor`, which is a *different*
   defect (a rule moving 0.75 pt inside a table whose total height did not move).
