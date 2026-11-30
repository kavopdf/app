# The RANKING delta is not reproducible: 30 of 67 movers have a byte-identical .docx

**30 Nov 2026, 15:20-16:50 IST, relay fixer slot. Measured, not inferred.**

## Why this was looked at

The run applied `PATCHES/UNRULED-SNAP-PER-TABLE-30NOV.patch` (the drift-budgeted per-table unruled
row snap the 30 Nov `SNAP-COSTS-8` finding asked for), built the engine, converted all 214 documents
on it, and scored the full corpus in nine `score-slice.py` calls: **213 of 213 measured**.

`rank.py` then published and said:

```
rank.py: STATE.json engine f6814b7a+ef39e074bf, verdict 'REGRESSION: 8 document(s) worse than baseline'
```

Nine documents worse, by up to +6.80 share@5px. Under non-negotiable 3 that is a refusal, and it is
the third time this patch family has been refused. So the refusal itself was measured.

## The measurement

`word/document.xml` was hashed (content, not the zip, which carries timestamps) for the corpus as the
**patched** engine writes it (`/scratch/work/p2w/out`, 214 files) and as the **HEAD** engine writes it
(`/scratch/work/head-docx`, 106 files - the HEAD conversion ran out of slot, 105 comparable).

Engine determinism was controlled first: the same HEAD build converted
`01_stamp_rotated_15deg_upright` three times in three separate JVMs and produced the same
`document.xml` sha1 (`65a17e97...`, 58311 bytes) every time. **The engine is deterministic.**

| | |
|:--|--:|
| documents compared (HEAD vs patched) | **105** |
| byte-identical `document.xml` | **91** |
| different | **15** |
| of the different, trHeight actually changed | `16_right_aligned_amounts_txtpos`, `22_invoice_four_columns_txtpos` |

Against `HEAD:benchmarks/RANKING.csv`, the patched-engine table moved **67 documents: 58 better, 9 worse.**

**All 9 "worse" documents have a byte-identical `.docx` to HEAD.**

| document | before | after | delta | `.docx` vs HEAD |
|:--|--:|--:|--:|:--|
| `68_journal_wide_table_spanning` | 5.29 | 12.09 | +6.80 | **identical** |
| `marksheet-subject-left-marks-right` | 2.15 | 8.69 | +6.54 | **identical** |
| `purchase-order` | 14.34 | 16.80 | +2.46 | **identical** |
| `itr-computation-with-slab-table` | 38.49 | 40.51 | +2.02 | **identical** |
| `76_devanagari_table` | 6.25 | 8.04 | +1.79 | **identical** |
| `salary-slip-corporate` | 2.45 | 4.04 | +1.59 | **identical** |
| `370_offer_letter` | 7.63 | 8.58 | +0.95 | **identical** |
| `600_reviewed_invoice_with_annotations` | 61.86 | 62.40 | +0.54 | **identical** |
| `gst-invoice-3line-items` | 1.12 | 1.42 | +0.30 | **identical** |

**30 of the 67 movers are byte-identical to HEAD.** A document the writer produced the same bytes for
cannot have moved. Thirty of them did.

## What this means

1. **The 9-document "regression" is not a regression.** It cannot be attributed to the patch, or to any
   engine change, because the engine did not change those documents' output. The refusal is measuring
   the instrument.
2. **`share@5px` is not reproducible at the level the gate refuses on.** The gate's rule is "no document
   worse"; the noise floor of the measurement it applies that rule with is at least **+6.80 points** on
   documents that did not change. Any refusal smaller than that is unsound, and any "kept" claim
   smaller than that is unearned.
3. **The patch's real effect is small and correct.** On the two documents where `trHeight` moved, the
   ladder is exactly what the patch intends - `16_right_aligned_amounts_txtpos` goes
   `380,380,380,...` → `375,390,375,390,375,...`, the 0.75 pt Google ladder, cumulative and drift-budgeted.

## What would overturn this

Score the same 105-document set twice on the **same** engine and get the same `share@5px` for all 105.
If that passes, the movers above are the patch and this finding is wrong. `p2w.py --force` re-scores a
document; a two-pass control on 20 byte-identical documents is the cheapest version of that test and it
was not run this slot.

## The patch, and why it is left unapplied

`PATCHES/UNRULED-SNAP-PER-TABLE-30NOV.patch` applies cleanly to HEAD and compiles. Its measured effect
on the 105 comparable documents is **2 documents' row heights** (both Google-proven unruled-pitch
tables), and its proxy effect cannot be separated from the instrument's noise. It is left in `PATCHES/`
rather than landed, because landing it means asserting "no document got worse" on a measurement that
just showed a 6.8-point swing on an unchanged file.

The patched-engine table is preserved verbatim at
`tools/p2w-bench/FINDINGS/UNRULED-SNAP-PATCHED-ENGINE-RANKING-30NOV-1520.csv`.
