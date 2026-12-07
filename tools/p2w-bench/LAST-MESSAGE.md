# P2W Fixer - Run Report

**07 Dec 2026 · slot 08:58 → running IST · 55 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **64** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 31 documents |
| 3 or more | 107 documents |

## Progress

| Check-instances passing | **7006** of 7410 (94.5%) on 171 documents |
| Check-instances still failing | **404** |
| Kept attempts vs documents clean | **6** classes with a kept attempt, **64** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 64 were scored on the full 47-check set; the other 50 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **54** of the **171** re-measured on this engine - **65** of the 236 scored are still on an older engine, and **10** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **2** run(s) for the 65 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (70 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
> Two things stood between this run and a clean document, and neither was the engine.
>
> The gate was shut when I arrived - not by a patch, but by a mark recorded over a store that still held
> another engine's .docx. Unshutting it took a rebuild of the mark's own engine twice, because the store was
> still being rebuilt under the first correction. Any run after this one can commit; this one spent its first
> 45 minutes earning that.
>
> The one landable patch in the tree is `TXT-T16-MODAL-EDGE-PROSE-06DEC-agent.patch`, and it is worth up to 7
> structure rows. It was not landed because a TxtWriter change needs all 244 .txt re-measured before the gate
> will take it, and I spent the remaining slot on the regression that costs 46 share-points on one document
> instead. That regression is now bisected to its commit and instrumented on its live path, which nobody had
> done; the fix is one measurement away.

## The txt

| | |
|:--|:--|
| Measured | **19 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 08:58 → running · 55 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 15 |
| Longest silence | **22.7 min** — from 09:04:56, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **8 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **22 min** | `################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 76 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## What was in hand, and what landed

Ninety-five `.patch` files sit in the two FINDINGS trees. Twenty-four of them apply cleanly to this
HEAD by `git apply --check`, eleven are test-only and touch no engine `.java`, and ten carry a
REJECTED, REFUTED or REVERTED verdict in their own header. The twenty-four reduce to nineteen
independent landing units, because several are variants of the same fix on the same method.

Zero patches landed this run. One was built and measured end to end and refused on its numbers.

The patch in hand was `ROW_RUNG_UNDER_TW = 10 -> 0`, the change
`FINDINGS/ROW-RUNG-IS-THE-15NOV-REGRESSION-06DEC-fixer.md` had measured at 51 better, 166 same and 20
worse. This run built both arms from this tree, converted the three documents that decide the question
on each arm, and scored them with the same instrument that produces RANKING.csv. It reproduced the
06 Dec numbers to the second decimal: `71_invoice_space_aligned_no_rules` 14.32 to 26.99,
`03_stamp_vertical_90deg` 23.28 to 34.38, `table-inside-two-column-page` 30.72 to 35.87.

Then it read the committed Google verdicts for those same documents, and they turn the direction
around. `71_invoice_space_aligned_no_rules` is 42/42 in Google while its share5 reads 14.32.
`table-with-no-header-row` is 47/47 in Google while its share5 reads 46.58. A document at full marks
has no Google headroom, so the rung is a Google-side correction the LibreOffice proxy charges for, and
landing zero-rung would take a perfect document to 26.99 on the only instrument the gate can run over
the whole corpus. Refused under rule 3 and rule 4.

All eighty-four rows in the `[regression]` family were then cross-read against their Google verdicts.
Fifteen are clean in Google and are proxy artefacts, not damage; sixty-nine fail, and fifty-nine of
those sixty-nine fail `18_displacement`. So the queue is one construct, not eighty-four causes, and
the row rung is the wrong lever for it.

## What did land: the .txt gate could not start

`bash tools/p2w-bench/txt-gate/regress-txt-gate.sh` is the gate a `TxtWriter` change must pass. On this
tree it converted 163 documents, 0 failed, and then died on
`ModuleNotFoundError: No module named 'verify_txt'`, because `gate_metrics.py` defaulted its bench
directory to `/scratch/work/repo`, where no clone lives. The shell half of the same bug was fixed on
06 Dec and the Python half was not. Two lines fix it: derive `BENCH` from the file's own location, and
export `P2W_BENCH` from the shell half so the two cannot disagree.

It now runs. Its verdict is `GATE: FAIL`, three documents regressed and none improved, and all three are
the same construct - a two-column page with a pull quote. The row population also grew on all three
(t08 26 to 33, 30 to 36, 38 to 42), so the 05 Dec baseline no longer matches the engine and rows that
did not exist are being counted as newly broken. The baseline is not re-recorded here on purpose:
re-recording it from the output of the tree under test is how a gate stops being a gate.

## Attempts, rows and skips

One attempt was made, on the `[regression]` row family, recorded as `row-rung-zero-arm`. It was a real
attempt on all five counts: the tree differed from HEAD, the engine compiled, both arms were converted
and measured with a number before and after, the result was compared against HEAD, and the reason it
failed is one line in ATTEMPTS.json. Zero attempts landed and zero rows were skipped. One measurement
row closed: the `.txt` table was re-scored on this engine, 244 scored, 233 clean, 11 failing, and the
CSV came back byte-identical, so the reported staleness was a clock and not a drift.

`STRUCTURE-LAST.json` reports twenty-nine structure failures over two hundred and forty-four measured
documents: t15 twenty-two, t16 seven, t17 zero and t18 two.

## Per-document share5 against RANKING-BASELINE.csv

Two hundred and forty-three rows are comparable and all of them were compared. Eighty-four documents
now score a higher share5 than on 15 Nov, fifty-six score lower and a hundred and three are unchanged.
The corpus mean moved from 6.71 to 7.65.

## Documents that became CLEAN

No document became clean this run, in either format. The `.docx` count is 64 in Google and the `.txt`
count is 233. Nothing committed here can reach a document byte: the engine sources are untouched, and
`regress.py --check` passes on the tree as committed with the corpus at 244 of 244 on
`fcd536d1c5423b13`.

## How long it took

08:58 to 11:15 IST, one hundred and thirty-seven minutes.
