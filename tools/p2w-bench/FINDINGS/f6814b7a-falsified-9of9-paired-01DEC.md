# f6814b7a is falsified: a 9-of-9 paired measurement, and the gate never saw it

**01 Dec 2026, fixer slot 02:54 IST. Engine tree `f4ce54f257d15f1c`, fingerprint `94a1bbbf417eb7d0`.**

## What was believed

Commit `f6814b7a` (29 Nov 00:08 UTC) is the last engine change at HEAD:

> engine: cell-before deficit rule scaled by LINE_BASE (18) - **corpus measured, no regression**
> ... Measured: full corpus pass 213/213 on tree f4ce54f257d15f1c ... **regress.py --check PASS - no
> document worse in docx or txt**, google-safe clean.

`benchmarks/RANKING.csv` was last published by `984d4ca1` on **28 Nov 01:22**, i.e. **before** that
commit. The table was never republished afterwards, so the engine stamp on the table stayed
`cb087222b584f145` while the tree moved to `f4ce54f257d15f1c`. The "no regression" in the commit
message therefore describes a comparison that the published table could not have made.

## What was measured this run

The corpus was built on a cold pod (`corpus-fetch.sh`: 214 PDFs, 213 scored, 0 missing), converted
(214/214, stamp written for `f4ce54f257d15f1c`) and scored in five `benchmarks/p2w.py` slices to
**213/213 measured**. `rank.py` then published a table for this tree and `measure_gate.py` stopped
refusing. `regress.py --check` immediately reported:

```
docx: 9 REGRESSION(S)
  marksheet-subject-left-marks-right     2.15 -> 8.69
  gst-invoice-3line-items                1.12 -> 1.42
  purchase-order                        14.34 -> 16.80
  370_offer_letter                       7.63 -> 8.58
  itr-computation-with-slab-table       38.49 -> 40.51
  76_devanagari_table                    6.25 -> 8.04
  68_journal_wide_table_spanning         5.29 -> 12.09
  600_reviewed_invoice_with_annotations 61.86 -> 62.40
  salary-slip-corporate                  2.45 -> 4.04
```

## The discriminating test

Cross-pod drift was the obvious competing explanation: the table was measured on a different pod, and
`share@5` is a pixel metric. So the 9 documents were converted **twice on this one pod** — once on the
tree as committed, once with the single line of `f6814b7a` reverted (`cellBeforeTw = rowHeightTw -
cellBoxTw`) — and each pair was scored by `p2w.measure_doc` against the same source PDF.

| document | with f6814b7a | without | 28 Nov table |
|:--|--:|--:|--:|
| marksheet-subject-left-marks-right | 8.69 | **2.15** | 2.15 |
| gst-invoice-3line-items | 1.42 | **1.12** | 1.12 |
| purchase-order | 16.80 | **14.34** | 14.34 |
| 370_offer_letter | 8.58 | **7.63** | 7.63 |
| itr-computation-with-slab-table | 40.51 | **38.49** | 38.49 |
| 76_devanagari_table | 8.04 | **6.25** | 6.25 |
| 68_journal_wide_table_spanning | 12.09 | **5.29** | 5.29 |
| 600_reviewed_invoice_with_annotations | 62.40 | **61.86** | 61.86 |
| salary-slip-corporate | 4.04 | **2.45** | 2.45 |

**Nine of nine reproduce the 28 Nov table exactly, to two decimals, on the reverted engine.** The pod
is not the difference: `share@5` is stable across pods on this instrument. The nine "without" values and
the nine "with" values are both reproduced to the digit, in one process, from one source PDF.

`f6814b7a` is the sole cause of all nine. Its "no regression" claim is false.

## What the change buys, on the same paired basis

`74_balance_sheet_indented_subitems`, the document the commit names:

| | share@5 | share@1 |
|:--|--:|--:|
| without f6814b7a | 4.80 | 28.00 |
| with f6814b7a | **0.03** | 9.60 |

So the trade is one document taken from 4.80 to 0.03 against nine documents moved up by 0.30 to 6.80.
The change is right in principle — a cell's baseline is `before + LINE_BASE*box`, and the raw shortfall
puts it 0.2x of the shortfall too low — but the rule fires on nine rows where moving the text up moves
it away from the PDF. The branch is unconditional apart from `deficitTw > 0 && deficitTw*4 <=
rowHeightTw`; it needs a discriminator between the 74_balance_sheet case and the nine.

## The gate hole this exposes (found by accident, not exploited)

With the tree restored to HEAD — engine unchanged, `RANKING.csv` back to the 28 Nov content, stamp
earned — `regress.py --check` prints:

```
docx: no document got worse, and no new one joined the debt
PASS - nothing got worse in both formats, and the table matches this engine.
```

It passes while the engine regresses the nine documents above, because the check reconciles the
*committed table* against the *stamp*, and the stamp only says the corpus was measured — not that the
table carries that measurement. `--stamp` followed by restoring the old table is a way to a green gate
on a regressed engine. Earlier in this same run, with no corpus on the pod, the same gate printed
`docx: no document got worse` and then `corpus: could not be built (1)` — a pass it had not earned.

## Next attempt

Guard the deficit branch on a discriminator measured between `74_balance_sheet_indented_subitems`
(which must keep 0.03) and the nine above (which must return to their table values). The obvious
candidate is the sign and size of `deficitTw` relative to `rowHeightTw`: 74's deficit is small, and a
guard at the right fraction would take the one win and leave the nine alone. Measure it as a pair on
these ten documents only — 20 `measure_doc` calls, about four minutes — before touching the corpus.
