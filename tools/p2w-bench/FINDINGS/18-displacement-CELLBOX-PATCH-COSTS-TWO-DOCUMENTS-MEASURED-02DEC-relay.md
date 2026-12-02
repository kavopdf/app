# The single-line cell-box patch is NOT free: the full score pass names two documents it makes worse

**02 Dec 2026, relay/fixer slot 22:11.** HEAD `dc17b08` (`2d7332b40254490c`); patched docx engine `ffff788a45e8e14f`.

## What the last two runs believed, and what the full measurement says

`FINDINGS/18-displacement-CELLBOX-PATCH-GATE-VERIFIED-ON-TODAYS-TREE-02DEC-relay.md` (14:29) and the 21:13
LAST-MESSAGE both concluded the patch was **not** blocked by a regression — only by an engine stamp it
had no time to earn. `regress.py --check` printed no `docx: N REGRESSION(S)` block, so "no document got
worse" was read as a fact about documents.

It was not. It was a fact about the stamp: with `RANKING.csv` measured on `2d7332b4` and the tree on
`ffff788a`, the gate had nothing to compare against and said so only in the engine-stamp clause. The
per-document comparison had never run.

This run paid the score pass and ran it.

| step | command | result |
|:--|:--|:--|
| applies | `git apply patches/18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC.patch` | clean |
| builds | `build-engine.sh` | `engine built - ConvertAll ready (54s)` |
| converts | `corpus-convert.py --ensure -j 4` | 214 of 214 on `ffff788a45e8e14f` |
| score | `score-slice.py` x 7 slices, ~30 documents a slice | **213 of 213 measured**, ~28 min |
| rank | `rank.py` | 213 rows; `verdict 'OK: no regressions against baseline'`; "`--stamp` can be earned" |
| stamp | `regress.py --stamp --only docx` | `stamped docx to engine b8a50f77715f28d9` |
| gate | `regress.py --check` | **REFUSED — 2 REGRESSION(S)** |

## The two documents the patch makes worse

Verbatim from `regress.py --check` after the stamp:

```
  docx: 2 REGRESSION(S)
    71_invoice_space_aligned_no_rules            26.99 -> 28.70   share@5 up 26.99 -> 28.70 vs the last commit
    purchase-order                               14.34 -> 14.97   share@5 up 14.34 -> 14.97 vs the last commit
```

`share@5` is the share of source glyphs whose position is wrong by more than 5 px; up is worse. The patch
costs `71_invoice_space_aligned_no_rules` 1.71 points and `purchase-order` 0.63 points.

This is the number the 21:13 report predicted from an earlier LibreOffice sample (`+0.03`–`+1.71`
share@5 on six narrow tables) and could not confirm. Confirmed, on the full corpus, with names.

## What it buys, on the same table

`rank.py` reported **no regressions against the 15 Nov baseline** and `google-safe` stayed clean, so the
patch is not a disaster — it is a trade. The 00:14 Google measurement of the one document it was built for
stands: `74_balance_sheet_indented_subitems` **41/42 -> 42/42 PASS**, a document clean in the renderer the
user opens. The cost is two LibreOffice documents a fraction worse.

**The gate has zero tolerance for that trade, and it is right to:** non-negotiable 3 is "no document gets
worse", not "no document gets worse by more than the noise floor".

## What would prove this wrong

- A `share@5` delta on those two documents measured on a *second* engine build of the same patch — if the
  two numbers move by more than ~1 point between builds, the 1.71 is build noise, not the patch, and the
  finding is void. Not run: no slot left.
- Google renders of `71_invoice_space_aligned_no_rules` and `purchase-order`. If Google does not see the
  cost, the case for a waiver is real; the `google-leg` line in this run's gate output read
  `BLIND - no Google result is newer than the engine source`, so this run cannot claim either way.

## The shape of the fix this implies

The predicate fires on every single-line table row whose cell box is under half the row width:

```java
if (rowParts <= 1 && rowTwHere > 1 && cellBoxTw * 2 < rowTwHere) {
    cellBoxTw = Math.max(1, Math.min((int) Math.round(rowTwHere / 2.0), rowHeightTw - 1));
}
```

`74_balance_sheet_indented_subitems` needs 30 of those boxes (the 14:29 finding counted 48 emitted
`<w:spacing>` pairs, 30 half-row). The two cost documents are the collateral. The next run's lever is a
predicate that keeps 74's 30 and drops the collateral — not another full-corpus pass on the same predicate,
which is now known to be refused.

## Measurement kept

`RANKING.csv` and `STATE.json` as scored on `ffff788a45e8e14f` were copied to `/scratch/work/` and are
**not** committed: the patch is not in the tree, so a table on its engine would be a stamp for an engine
that is not there. Re-earning it costs ~28 minutes of `score-slice`, and it is only worth re-earning on a
predicate that has been changed.

## Independent replication, same slot, different engine

`FINDINGS/18-DISPLACEMENT-CELLBOX-SCOPED-WHOLE-CORPUS-AND-GOOGLE-02DEC.md` (22:34, a concurrent run in
this slot) measured the *scoped* patch on engine `e3cd1f96ed3be97a` and named six regressions summing
+3.96 share@5. Two of its six are the two this run named on the *unscoped* patch and engine
`ffff788a45e8e14f`, with identical before/after pairs:

| document | this run (`ffff788a`, unscoped) | the 22:34 run (`e3cd1f96`, scoped) |
|:--|:--|:--|
| `71_invoice_space_aligned_no_rules` | 26.99 -> 28.70 (+1.71) | 26.99 -> 28.70 (+1.71) |
| `purchase-order` | 14.34 -> 14.97 (+0.63) | 14.34 -> 14.97 (+0.63) |

Two engines, two predicates, the same two documents, the same numbers to the second decimal. The cost is
a property of the construct, not of the predicate's width — which is why narrowing the predicate did not
remove it, and why the 22:34 run's Google sample (one document +1.00, three at 0.00) is the evidence that
closes the patch rather than the LibreOffice delta.
