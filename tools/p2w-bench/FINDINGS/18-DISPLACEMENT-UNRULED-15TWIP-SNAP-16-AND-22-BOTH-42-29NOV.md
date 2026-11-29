# The unruled half of the row law closes `18_displacement` on two documents: 16 and 22 both 41/42 -> 42/42 in Google

**29 Nov 2026 · fixer slot 07:13 → · Google renders via `probe-docx.sh` (15-20 s each), engine `d59155081f7800a2`**

**Measured, not committed.** The patch is beside this file (`18-DISPLACEMENT-UNRULED-15TWIP-SNAP-29NOV.patch`,
47 lines) and the gate is what refused it — see the last section. The Google numbers below are real renders.

## The construct

Google lays an **unruled** table row on a 15-twip grid:

```
laidTw = 15 * round(d / 15)        i.e. 0.75 pt, the same ladder the ruled rows use, minus the rule rung
```

A page pitch that is not on that ladder — 19.00 pt (380 tw) on `16`, 19.00/18.00 on `22` — is laid 18.75 and
the error **accumulates down the table**. Measured before the change on `16`: dy runs +0.13 at the header to
−4.64 by row 17, −0.25 pt a row, `n_out 24` of 64 against a budget of 4.

The repo had already built the cancelling dither and refuted it — **but on `320`, a RULED table**, where the
shortened row left its rule behind and `46_text_crossing_rule` and `59_shape_anchor` charged the shrink
(`…DITHER-CLOSES-18-BUT-COSTS-46-AND-59-28NOV`). **An unruled table has no rules to strand**, and the row it
must give up here is 5 tw (0.25 pt), not 20 tw. So the same arithmetic, restricted to `!ruledTable`, is a
different construct with a different price.

The choice is made against the **accumulated** error, carried down the table:

```
desired = rowHeightTw + drift;   snap = 15 * round(desired / 15);
drift  += rowHeightTw - snap;    rowHeightTw = snap;      // floored at the type's own line
```

`380 tw` a row becomes `375, 390, 375` — 18.75, 19.50, 18.75 pt, 380 tw a row on average, no drift.

## What Google did

| document | before (HEAD) | after (this patch) |
|---|:--|:--|
| `16_right_aligned_amounts_txtpos` | 41/42, `med_dy` −2.8, `worst_dy` 4.6, `n_out` 24/4 | **42/42**, `med_dy` −1.3, `worst_dy` 1.8, **`n_out` 0/4** |
| `22_invoice_four_columns_txtpos` | 41/42, `med_dy` −3.6, `worst_dy` 6.3, `n_out` 41/4 | **42/42**, `med_dy` −2.0, `worst_dy` 3.1, **`n_out` 0/4** |

Two documents go from failing one check to clean, in the renderer the user opens, each on a 16-19 s Google
render. Both were among the six documents on this engine that failed `18_displacement` and nothing else.

## One error on the way, recorded because it is the cheap trap

The first build snapped `rowLineTw` (the type's own line) instead of `rowHeightTw` (the page's pitch). On a
table whose content is taller than its type that is a row 11 pt tall where the page drew 19 pt: `16` went to
`med_dy` −25.7, `worst_dy` 79.1, `n_out` 52/64 and `22` to −46.5 / 97.3. One Google round trip caught it. The
base of the snap is the pitch, never the type.

## Why it is not committed: the gate, not the construct

`regress.py --check` reports **"docx: no document got worse"** and **"txt: no document worse than baseline"**
on the patched engine, and `google-safe` passes. The commit is refused by the *stamp*, not the comparison:

```
ENGINE CHANGED (docx): table measured on f4ce54f257d15f1c, the tree is d59155081f7800a2
            An unmeasured change is not a pass. Re-measure, then --stamp.
```

`benchmarks/RANKING.csv` is produced by a corpus-wide LibreOffice scoring pass, and `pod-prep.sh` converts the
corpus but does not re-score it. `regress.py --stamp` refuses until the table is committed after the engine,
and the pre-commit hook refuses that commit until the stamp matches — the deadlock `_measured_on_this_tree()`
exists for, but `benchmarks/STATE.json` holds no completed measurement for this tree. `measure_gate.py` says
NOT READY for the same reason. `tools/p2w-bench/txt/RANKING-TXT.csv` was re-scored this slot
(`restamp_txt.py --run --apply`, 214 rows, 209 clean); the docx side has no equivalent single command in
`TOOLBOX.md`, and the 214-document conversion alone took four 240 s slices.

**The next run should do one thing first: re-score `benchmarks/RANKING.csv` on the tree, `--stamp`, then apply
this patch and commit.** The construct is proved; only the table is stale.
