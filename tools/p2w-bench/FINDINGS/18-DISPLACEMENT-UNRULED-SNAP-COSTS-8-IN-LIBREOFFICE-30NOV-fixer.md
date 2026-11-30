# The 15-twip unruled snap is real in Google and net-negative on the corpus: it buys 2 and costs 8

**30 Nov 2026 · fixer slot 08:04 → · engine `ceb70e4c2c89d5a3` (guarded), `d59155081f7800a2` (29 Nov, unguarded)**

The 29 Nov finding left a patch (`18-DISPLACEMENT-UNRULED-15TWIP-SNAP-29NOV.patch`) proven at 42/42 on
`16_right_aligned_amounts_txtpos` and `22_invoice_four_columns_txtpos` and blocked only by a stale table.
This run cleared the stale table and measured the patch on all 213 documents. The construct is real. The
patch is not landable.

## 1. The blast radius was never 2 documents

A subagent diffed the emitted `w:trHeight` for all 214 documents under both engines (not sampled):
**51 documents change**, 528 of 690 unruled pitch-binding rows. No border, rule, shape, grid or text value
changes anywhere; all 214 `.txt` are byte-identical.

## 2. The type-floor clamp defeats the dither in most of them

The 29 Nov patch ends with `if (snapTw < typeFloorTw) snapTw = ceil(typeFloorTw/15)*15`. On a row whose
content fills its pitch the nearest grid point is *below* the type's own line, so the clamp rounds **up**:
380 tw → 390 is +0.5 pt a row, +9.5 pt over the 19 rows of `390_wide_data_appendix`, and 15 documents grow
by more than 50 twips. That is the accumulation the snap exists to remove, in the opposite direction.

## 3. Two guards measured, both refuted

| variant | documents whose bytes move | 16 clean in Google | 22 clean in Google | documents worse in LibreOffice |
|---|--:|:--:|:--:|--:|
| 29 Nov, unguarded | 51 | 42/42 (proven) | 42/42 (proven) | not measured |
| this run, `snapTw >= typeFloorTw` (else keep the page's height) | **45** | moves (proven construct) | **no longer moves** | **8** |
| this run, `snapTw >= typeFloorTw && snapTw <= rowHeightTw` (never lengthen) | fewer | moves | moves | 3 of the 8 revert |

The first guard is refuted twice: it only removes 6 of 51 documents, and it removes `22`, which is one of
the two the patch was proven on. The second guard restores `22` and reverts `370_offer_letter`,
`76_devanagari_table` and `purchase-order`, and still leaves 5 documents worse.

## 4. The 8 regressions, measured, full 213-document LibreOffice score on the guarded engine

`rank.py` on engine `ceb70e4c2c89d5a3`, 213 rows, verdict `REGRESSION: 8 document(s) worse than baseline`:

```
68_journal_wide_table_spanning          5.29 -> 12.09
marksheet-subject-left-marks-right      2.15 ->  7.93
purchase-order                         14.34 -> 16.80
76_devanagari_table                     6.25 ->  8.04
itr-computation-with-slab-table        38.49 -> 39.93
salary-slip-corporate                   2.45 ->  3.75
370_offer_letter                        7.63 ->  8.58
600_reviewed_invoice_with_annotations  61.86 -> 62.38
```

Only three of them (`370`, `76`, `purchase-order`) are the growth case, so the rest are charged by the snap
itself, not by the clamp. Rule 3 refuses this, and the gate refuses it: the tree was reverted to HEAD and
nothing was committed to `app/`.

## 5. What the next run should take from this

The construct is proved on 16 and 22 and must not be thrown away. What is wrong is **the scope**: the snap
is applied to every unruled pitch-binding row of every table, and the two documents it helps are ones whose
row pitch is uniformly off the grid by a small amount. A per-TABLE decision (snap only when the table's
pitch is a single repeated value off the grid, and the drift returns to zero across the table) is the
narrowing that has not been tried; a per-ROW one has now been tried twice and costs more than it buys.

Both diffs are beside this file and are the exact code measured above.
