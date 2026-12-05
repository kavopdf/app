# P2W Fixer - Run Report

**05 Dec 2026 · slot 17:58 → running IST · 2h 24m**

> The queue's item 1 was landed, measured with the instrument that actually charges it, and reverted. No document moved.

## The queue item

**Item 1 - land the column fix.** `FINDINGS/TXT-COLUMN-REORDER-FIXED-05DEC-agent.patch`, 184 lines, said to be finished and measured.

It applies clean. It was built, landed as `87aebf72`, measured, and reverted as `727e5623`. The reason is one measurement the commit gate does not run.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |
| **Documents moved this run** | **0** |

## The run, in numbers

| | |
|---|---:|
| Queue items worked | **1** - item 1, the column fix |
| Rows CLOSED | **0** |
| Real ATTEMPTS made | **1**, on `TXT_COLUMN_REORDER` (already at 3/3, so it is a revisit, not a fresh row) |
| Rows SKIPPED | **0 new** - `TXT_COLUMN_REORDER` stays skipped, now with 4 recorded attempts |
| Rows remaining | **55** in `pending.py` (0 need a decision, 53 regression-proxy rows are measurements, not work) |
| Documents that moved | **0** |
| Commits | 3 - the landing, its revert, and the record |
| Engine at release | `ef0f3dc7d378f4bb` - unchanged from where the slot found it |
| `regress.py --check` | **PASS** |

## What the attempt measured

The patch does exactly what its author measured:

| Document | Before | After | |
|---|---|---|---|
| `journal-2col-with-footnotes` | 9,57,9,57,9,57… | 9,9,9,9,9,9,9,9,9,9,9,9 | FIXED |
| `66_two_col_footnotes_bottom` | 10,10,10,10,57,10,57 | 10,10,10,10,10,10,10,10 | FIXED |
| `09_stamp_font_not_embedded` | - | byte-identical `.txt` | NO REGRESSION |
| `361_product_catalogue_grid` | - | byte-identical `.txt`, still a grid | PROTECTED |

Then the metric that decides it - `txt-gate/gate_metrics.py --one`, row integrity, before vs after:

| Document | rows_intact | |
|---|---|---|
| `journal-2col-with-footnotes` | 45 → **44** | 78.9% → 77.2% |
| `66_two_col_footnotes_bottom` | 13 → **11** | 61.9% → 52.4% |
| `61_two_col_abstract_spanning` | 20 → **19** | 69.0% → 65.5% |
| `09_stamp_font_not_embedded` | unchanged | |
| `361_product_catalogue_grid` | unchanged | |

The cause is in the file. The running head spans the gutter, so `pageOrderByColumn` cuts it in two:

    BEFORE  line 0   JOURNAL OF DOCUMENT ENGINEERING ... VOL. 41, NO. 2, PP. 118-131, 2026
    AFTER   line 0   JOURNAL OF DOCUMENT ENGINEERING
            line 64                                                          VOL. 41, NO. 2, PP. 118-131, 2026

`66_two_col_footnotes_bottom` loses its footer and signature block the same way (new broken rows at y=740.0 and y=805.9), and `61_two_col_abstract_spanning` loses its footer at y=805.9. That is a document getting worse, so the rule refuses it. The 15:56 and 18:55 refutations recorded in `ATTEMPTS.json` were right, and this slot's queue was written before them.

## The hole this found, which is the run's real product

`regress.py --check` **passes** this patch. Full `.txt` leg, 244 documents re-scored on the patched engine:

| | |
|---|---:|
| New failing checks vs `RANKING-TXT-BASELINE.csv` | **0** |
| Documents whose `failed_ids` moved | **0** (better 0, same 244, worse 0) |
| Clean `.txt` | 221 of 244, unchanged |

None of the twelve `verify_txt` checks charges row integrity, so a change that splits every running head in the corpus has nothing to fail. `regress-txt-gate.sh` is documented as "the gate a change to `TxtWriter` must pass", charges exactly this, and is **not wired into the commit hook**. Every future `TxtWriter` landing is judged by an instrument blind to its most likely defect.

## The txt

| | |
|:--|:--|
| Measured | **8.0 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **221** (93.6%) |
| Failing at least one check | **15** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 12 documents |

## The structure count

From `STRUCTURE-LAST.json`, unchanged this run: **37 fail of 244 measured**. `t15_page_width` 22, `t16_columns` 12, `t17_token_split` 5, `t18_structure` 2.

## Per-document share5 against the 15 Nov baseline

`benchmarks/RANKING.csv` vs `benchmarks/RANKING-BASELINE.csv`, 243 documents compared:

| | |
|---|---:|
| **Worse than baseline** | **84** |
| Better than baseline | 52 |
| Unchanged | 107 |
| Mean share5 | **7.65** vs baseline **6.71** - **-14.01%** |

Worst five, all worse than 15 Nov:

| Document | Baseline | Now |
|---|---:|---:|
| `table-with-no-header-row` | 0.61 | 46.58 |
| `boq-tender-bill-of-quantities` | 7.10 | 41.48 |
| `very-long-single-column-table` | 6.87 | 38.84 |
| `balance-sheet-and-profit-loss` | 6.20 | 36.69 |
| `price-list-2col-dense-right-aligned` | 2.69 | 27.89 |

No document moved this run, so this table is the state the slot found, not a result of it.

## What the next run should do with the column fix

Two items, both in `FINDINGS/TXT-COLUMN-LANDING-ATTEMPTED-AND-REVERTED-05DEC-fixer.md`:

1. **A spanning-line barrier.** Before the split, a line whose left edge is left of the gutter and whose right edge is right of it is a spanning line. Emit it in natural order and let it terminate the column run on both sides. Re-measure `rows_intact` on the five documents above - the bar is 45/13/20, i.e. not one row below its HEAD value.
2. **Wire the gate.** Either call `regress-txt-gate.sh` from `postcommit-gate.sh` when the diff touches `TxtWriter.java`, or teach `regress.py` to compare `rows_intact`. Until then, a `TxtWriter` regression can land on a PASS.

## Subagents

*None deployed this run.* The slot was claimed by the other fixer cron (3 min of activity on origin at the time of `--claim-fixer`), so the two-agent deployment was not started against a slot this run did not hold.

## Slot

`round.py --claim-fixer` returned **fixer busy** - the other fixer cron held the slot. This run did not claim it and did **not** release it, because releasing would have freed a claim it never held. All work is committed and pushed to `main`.

## Timing

| | |
|:--|:--|
| Slot window | 17:58 → running · 2h 24m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 110 |
| Longest silence | **66.9 min** — from 19:15:47, after `lastmessage.py: running report.py for the numbers` |
| Silences over 2 min | 11 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **48 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 32m** | `##############` |
