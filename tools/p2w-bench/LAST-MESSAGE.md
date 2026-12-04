# P2W Fixer - Run Report

**04 Dec 2026 · slot 14:24 → running IST · 34 min**

> No engine change was kept this run. Two things were: a Google measurement that refutes the
> regression list's top items, and the instrument change that stops the next run chasing them.

## What this run actually did

**The slot.** Free on origin. The first `--claim-fixer` was refused twice on a dirty tree - the
heartbeat had touched `TIMELINE.jsonl`, which `round.py` commits neither - and the third attempt hit a
rebase conflict on `ROUND.json` against a release commit that had landed while I was reading. Reset to
origin, claimed at 14:24, on origin.

**Two agents in the first ten minutes**, both returned inside the slot:

| agent | asked | came back |
|:--|:--|:--|
| table regression bisect | which commit caused 68 share5 regressions | **`8fb4f503`** (27 Nov) - `ROW_RUNG_UNDER_TW = 10` at `DocxWriter.java:54`, gate at `:6608-6626`. Bisected in-repo: `table-with-no-header-row` measures 0.61 at `ee5a00d6` and 47.48 at `8fb4f503`; rung off at HEAD returns it to 0.61. Also: rung=0 measured **4 better, 63 worse, 146 unchanged** - the rung is a global pitch change, not a clean revert |
| rung gate separator | what separates the rows it helps from the rows it hurts | **nothing, in the proxy.** Google quantises up (47/47) while LibreOffice honours the 0.5 pt exactly. The narrowest defensible predicate is worth **+2 documents** |

**The measurement the list has never had.** `pending.py` ranks 66 regressions by `share5`, a LibreOffice
number, against the 15 Nov baseline. 18 of those documents carried a Google verdict from a *different*
engine, so nobody knew whether the regression was real where the user opens the document. Twelve were
measured in Google on this engine's own output:

| document | share5 15 Nov -> HEAD | Google, this engine |
|:--|--:|:--|
| `electricity-bill` | 16.24 -> 36.78 (**+20.54**) | **47/47** |
| `mobile-bill` | 18.48 -> 30.09 (+11.61) | **47/47** |
| `invoice-line-items-qty-rate-amount` | +7.16 | **47/47** |
| `insurance-policy-schedule` | +9.37 | **47/47** |
| `very-long-single-column-table` | 6.87 -> 38.84 (+31.97) | 43/47 |
| `table-across-page-break-repeated-header` | 9.41 -> 33.52 (+24.11) | 42/47 |
| `gst-invoice-multipage-item-table` | +? | 43/47 |
| `bank-statement-5-pages` | +? | 42/47 |
| `mutual-fund-statement` | 12.05 -> 27.80 (+15.75) | 42/47 |
| `price-list-right-aligned-amounts` | +? | 40/42 |
| `payslip-label-left-amount-right` | +? | 39/42 |
| `375_attendance_register` | +? | 43/47 |

**A +20.5 share5 rise and 47/47 in Google are compatible.** That is the finding, and it is not one
document: `table-with-no-header-row`, the list's number one at **+45.97**, is in the store's Clean table
at 47/47. Seven of the 66 regressions are clean in Google on the full 47-check set; the other 59 now
carry their real Google failure list.

**The change, and what it is worth.** `pending.py` now reads the committed gverify store and sorts a
share5 rise that Google scores 47/47 to the END of the list, annotated, instead of first. Instrument
only - no engine change, 0 documents moved, so `regress.py --check` is untouched and still PASSES.
Verified independently of the change by re-deriving the split from `RANKING.csv`, `RANKING-BASELINE.csv`
and `benchmarks/gverify/*.json` in a separate script: 66 regressions, 7 clean in Google, 0 false
positives. The list now leads with `boq-tender-bill-of-quantities` (46/47, `60_text_column_right_edge`)
instead of a document that is already clean.

**Also fixed:** the charter's own numbers were stale against the stores (52 clean against the store's 54), one of report.py's three self-check disagreements. `charter.py --write` run and committed.

**`attempt.py` refused the record**: `--class regression-list-triage` is not a known class, and this
work moved no document, so there is nothing to record as an attempt. The work is in the two commits.



## The txt

| | |
|:--|:--|
| Measured | **9.2 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |
## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **54** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **33** documents - one class fix finishes each outright |
| 2 checks from clean | 27 documents |
| 3 or more | 73 documents |

The headline moved **53 -> 54** while four documents were measured 47/47 this slot, three of which had
no verdict on this engine before. I have not reconciled why the headline moved by one rather than four,
and I am flagging that rather than claiming the larger number: the store's clean count (54 of the 195 documents in the store) and
report.py's differ in which engine's verdict they admit, and that is the next run's first question.

## What the next run should do

1. **`18_displacement` is worth 52.2 clean documents** (`classpick.py --leverage`) and now has a real
   failure list on 59 documents instead of a share5 delta. It is the only class worth taking.
2. **Do not revert `8fb4f503`.** Three independent Google measurements say the rung is not damage where
   the user opens the document. The 59 remaining regressions need a Google column each, not a restore.
3. **The Google loop works and is fast**: `upload` -> `CREATE_FILE` -> `EXPORT` -> `DOWNLOAD` ->
   `gverify.py --collect`, four documents in one `asyncio.gather` batch in about 90 s. Twelve measured
   this slot; 49 corpus documents still have no verdict on this engine.
