# The cell fill is retired by its own premise - 23 documents better, 6 worse, refused on itr-computation

**08 Dec 2026, fixer slot 20:54 IST.** Attempts on `pending.py` rows 1 and 3. No change landed on main.
The measured patch is on `fixer/fill-retired-08dec`.

---

## 1. Where this started

`pending.py` row 1 was `regression:10_stamp_as_image` (2 of 5 attempts). Two things were already in the
repository and neither run had used them together:

* A **bisect** of both regression rows, from git history alone, named one commit as their origin:
  `338630864` "engine: a single-line cell is written at its row's height, because Google lays the cell".
  It raised a cell's `w:before` to its row's height. `10_stamp_as_image` 0.00 -> 4.68,
  `80_gstin_pan_cin_ifsc_table` 2.01 -> 6.45. `accfd2637` then deepened the first (4.68 -> 5.90).
* A **refused patch** on branch `fixer/rung-atleast-08dec`: the row rung turned off entirely,
  43 better / 14 worse, refused on `script-gujarati-04`.

So the work was not "find the construct". It was **scope the construct**.

## 2. Attempt 3 of 5 - gate the rung on `rungRepairs`. REFUTED.

`rungRepairs(rowHeightTw, pitchTw)` was already written in the file: `laidTw(rowH) > pitch` **and**
`laidTw(rowH - rung) <= pitch`. It already gates `rungToPitch` and counts `pitchRungRows`. The row loop
took the rung on the weaker `pitchBinds` alone. Hypothesis: gating it on `rungRepairs` keeps the rung
where it repairs and drops it where it drifts, so the 43 better survive and the 14 worse disappear.

One-document measurement, engine built, `measure1.py`:

| document | HEAD | rung gated on rungRepairs |
|---|---:|---:|
| `10_stamp_as_image` | 5.90 | **5.90** (unchanged) |
| `itr-computation-with-slab-table` | 17.08 | **45.85** |

Refuted twice over. The document the row is about did not move, and a document the patch was supposed
to protect got far worse - worse than with the rung removed entirely (39.87), which a restriction can
produce and a monotone improvement cannot.

**What it proved:** the rung cannot be scoped by a pitch test, because the two legs want opposite things.
LibreOffice honours the declaration exactly, so a rung makes every row 0.5 pt short and the loss
accumulates down the table - that is what `share5` measures. Google lays the declaration on a 0.75 pt
staircase (`laidTw`), and the rung is what drops the declaration into the bucket below so Google lands on
the page's pitch. Removing the rung to win the LO leg is the trap the charter names: LibreOffice is a
proxy. Reverted, no patch.

## 3. Attempt 1 of 5 on row 3 - retire the fill. Measured, 23 better / 6 worse, refused.

The fill block's premise is stated in its own comment: *"Google lays the row at the cell's content
height"* - i.e. Google is believed to ignore `w:trHeight`, so the cell is pushed down to make Google lay
the row at its height. **That premise was refuted on 04 Dec and the refutation is in the same file**:
`laidTw()` records that Google lays a declared height at `(round(declared_pt / 0.75) + 1) * 0.75`,
exact to 0.00 pt on four tables in three documents. Google honours the declaration. The fill is a repair
for a defect that does not exist.

`MAX_FILL_TW` 48 -> 0, whole corpus, 244 converted / 243 scored, `rank.py` published:

```
documents moved   29
better            23
worse              6
newly clean        2
```

Better, the largest:

| document | HEAD | patch |
|---|---:|---:|
| `360_restaurant_menu` | 43.78 | 34.43 |
| `03_stamp_vertical_90deg` | 22.32 | 14.10 |
| `price-list-2col-dense-right-aligned` | 6.67 | 2.69 |
| **`80_gstin_pan_cin_ifsc_table`** | **5.41** | **2.01 - its exact 15 Nov baseline** |
| `374_org_chart` | 8.84 | 5.92 |
| `302_radiology_report` | 1.36 | 0.00 |
| `balance-sheet-two-columns-of-figures` | 1.61 | 0.57 |
| `362_price_list_dense` | 0.82 | 0.03 |
| `73_marksheet_subject_marks_grade` | 0.41 | 0.00 |
| `72_bank_statement_no_rules_right_amounts` | 0.16 | 0.00 |

Worse, all six:

| document | HEAD | patch |
|---|---:|---:|
| `itr-computation-with-slab-table` | 17.08 | 31.23 |
| `600_reviewed_invoice_with_annotations` | 49.97 | 52.77 |
| `salary-slip-corporate` | 2.38 | 4.04 |
| `marksheet-subject-left-marks-right` | 16.80 | 18.42 |
| `payslip-label-left-amount-right` | 4.44 | 5.59 |
| `gst-invoice-3line-items` | 1.12 | 1.42 |

`regress.py --check` refuses one document worse, so **this cannot land as it stands.** The patch is on
`fixer/fill-retired-08dec` with these numbers in its message, so the next run re-measures instead of
re-deriving.

### The two discriminators, and why both failed

The six must be documents where the fill is doing real work. Two scopes were built and measured on all
six plus two of the better ones:

1. `&& !pitchBinds` - keep the fill only on rows whose height is not the page's pitch.
2. `&& !cellPlaced` - keep it only on cells whose before/box pair was **not** taken from a measured
   baseline. This is the guard the comment in the cell loop *claims* exists ("Where cellPlaced is true
   the before/box pair came from a measured baseline inside the row ... not a shortfall the writer may
   spend") and **does not**: `cellPlaced` occurs at three places in `DocxWriter.java` and in none of them
   in the fill's condition.

Both arms reproduce the fill-off numbers **to the hundredth on all six**. So the fills that help the six
are on cells that are both pitch-bound and placed - the fill is doing its real work exactly where the page
measured the baseline, which is the opposite of what the block was written to do. A third discriminator
on the shortfall size cannot separate them either: `MAX_FILL_TW = 48` already admits every shortfall the
six contain, and the 23 better ones fire under the same bound.

## 4. What the next run should try, in order

1. **Instrument, do not guess.** Print `(document, row, deficitTw, cellPlaced, pitchBinds)` for the fills
   that fire on `itr-computation-with-slab-table` and on `360_restaurant_menu`, and diff the two lists.
   Every scope tried so far was a guess at that difference and every one failed; the list is the answer.
2. `itr-computation-with-slab-table` is worth its own row. It moves under the fill (17.08 / 31.23) **and**
   under the rung (17.08 / 39.87). It is the one document that both levers damage, so it is a good probe
   for whichever lever is tried next, and it is the single document blocking a 23-document patch.
3. The `cellPlaced` guard the comment describes should be written or the comment corrected. As it stands
   the file documents a guard that is not in the code, and two runs have now trusted it.

## 5. Numbers for the report

```
rows worked          2 (pending.py 1 and 3)
attempts made        3 on the tree, 2 credited (one per row)
rows closed          0
patches in hand      2 (rung-atleast-08dec from 12:14, fill-retired-08dec from this run)
patches landed       0
documents moved      29 (23 better, 6 worse) on the fill patch
documents CLEAN      2 newly clean by share5<=1.0; 0 newly clean in Google
structure count      27 fail / 244 measured
```
