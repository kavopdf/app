**Eight documents improved, none got worse, and the change is saved rather than landed - the gate that
refuses it is a legacy store, and that is now measured.**

# Fixer report - 2026-12-05 18:18

```
# P2W Fixer - Run Report

**05 Dec 2026 · slot 18:18 → running IST · 35 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **9671** of 10283 (94.0%) on 236 documents |
| Check-instances still failing | **612** |
| Kept attempts vs documents clean | **1** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 6.5 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 18:18 vs TIMELINE.jsonl records the claim at 17:23, so the window was reset and the duration is short |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (56 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:50 | **lead** | 8/12 | whole-row charge paid below the baseline (agent 0CXE2G04878RY9AA's diff) measured before/after on 12 documents: 8 improved, 4 unchanged to 2dp, 0 worse; not landed because regress.py --check needs a ~ |

## Why nothing moved, in this run's own words

> **Something did move: eight documents improved, the best by 25.20 share-points.** What did not move is a
> document to CLEAN, and the reason is the gate, not the patch.
>
> The patch was applied and measured, not theorised. Agent `0CXE2G04878RY9AA`'s diff pays the 27 Nov
> whole-row charge below the cell's baseline instead of above it. Applied to the tree in this slot and
> measured before and after on twelve documents in the LibreOffice proxy, it improves eight and leaves four
> byte-identical: `price-list-2col-dense-right-aligned` 27.89 -> 2.69, `bus-timetable-station-left-times-right`
> 11.40 -> 0.27, `74_balance_sheet_indented_subitems` 4.80 -> 0.03, `71_invoice_space_aligned_no_rules`
> 14.32 -> 11.23, `363_warranty_card` 13.29 -> 10.58, `302_radiology_report` 1.36 -> 0.00,
> `362_price_list_dense` 0.82 -> 0.03, `403_crossword_puzzle` 0.38 -> 0.00. Zero documents got worse, and
> the "before" column reproduces `benchmarks/RANKING.csv` to the decimal on all five documents that appear
> in it, so the instrument is calibrated at both ends.
>
> It is not landed because landing needs `regress.py --check`, which is a corpus-wide claim: 243 documents
> of `score-slice.py`, ~43 minutes. The measurement consumed the first 35 and the slot had ~35 left, so the
> engine change would have been committed on a twelve-document sample. That is exactly what the third
> non-negotiable forbids, so the patch went to `patches/whole-row-charge-paid-below-baseline-05dec.{patch,md}`
> with its numbers, and the next engine commit should take it first.
>
> **The gate that would have refused it anyway is a tool defect, and this run measured it.** `commit-gate.sh
> --status` answers `ratchet gap: 211 of 211 document(s) not compared (instrument 46 checks, sha
> 7a23ed7ca7e6)`. `ratchet.py` compares against `tools/p2w-bench/RESULTS.jsonl`, whose 297 rows are all
> scored out of **59** checks in a catalogue the live verifier does not emit (`02_text_run_count`,
> `03_word_count`, `09_font_names`, `18_median_dy`, `45_char_accuracy`, `56_rtl_runs`), while the live
> verifier emits 46 and the pipeline's real Google store - `benchmarks/gverify/*.json`, which `report.py`,
> `pending.py` and `classify_google.py` all read - carries the current verdicts. The engine gate is blocked
> by a legacy store nothing else uses, and no engine change can satisfy it without a full re-score. That is
> recorded in `BLOCKERS.md` with the three commands that produce it.
>
> **What the four unchanged documents say.** `very-long-single-column-table` (38.84),
> `balance-sheet-and-profit-loss` (36.69), `table-with-no-header-row` (46.58) and
> `boq-tender-bill-of-quantities` (41.48) are identical to two decimals in `share1/2/3/5/10`, `median_pt`
> and `max_pt`. A 22-line change to the exact block named as their cause does nothing to them, so the
> whole-row charge is **not** the mechanism behind the regression list - it fires on neither. Their median
> displacement is 3.84-4.80 pt against the 1.6-3.2 pt the charge contributes, which is the cumulative-drift
> shape the four-arm Google run measured on `table-with-no-header-row`. The next attempt on those four is
> the per-row ramp, not another constant.
>
> **One correction to the previous report.** It recorded that soffice returns no render for any document
> ("soffice gave no render in 0s"), which is why 52 rows were scored in under a second and `RANKING.csv`
> was not rewritten. In this pod soffice rendered all twelve documents and the numbers match the committed
> ranking, so the `.docx` half is measurable again and the 43-minute pass is a real option for the next slot.

### The run before this one said

>
>
>
>
> The rotation said `18_displacement` (worth 52.9 clean documents) and the last run left its next step
> written down: gate the whole-row charge on the finding's own per-cell `err` over the 1.5 pt floor, with
> 74 PASS and 362 PASS as the acceptance test. This run read the engine before spending the slot on it,
> and the step does not hold.
>
> `err` is not a variable in the engine. Its equivalent - `(rowHeightTw - cellBoxTw) + round(0.8 *
> cellBoxTw) - pageBaseTw` - reduces to `deficitTw` for an unclamped placed cell, which is the exact
> quantity `DocxWriter.java:7201-7203` already gates on. So `|err| > 1.5 pt` keeps 882 of the 892 fired
> cells: a re-spelling of the existing rule, predicted to move nothing. `cellPlaced`, which arm B added,
> is not in that gate at all - it is read once, at `:7114`, to pick the fallback placement.
>
> What separates the two documents is a ceiling, not a floor: 362's median err is 1.60 pt with a maximum
> of 2.30, 74's median is 2.49. A patch that charges only where `|err| <= 2.0 pt` is predicted to hold
> both. It is a threshold picked between two documents' medians, which that file's own comment refuses,
> so it needs the four-probe Google run before it is worth anything. Both patches and the analysis are in
> `FINDINGS/18-WHOLE-ROW-CHARGE-ERR-GATE-05DEC-relay.md`, unlanded: Google is the truth and this slot
> spent its measurement on the `.txt` half instead.

Accounts share 8% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **6.5 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **221** (93.6%) |
| Failing at least one check | **15** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 12 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 18:18 → running · 35 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 17 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **1 min** | `##########` |
| record - attempt, handoff, class rows | **2 min** | `############` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 109 item(s) you can close - run pending.py and take them in its order before the class below. gate: give GOOGLE-SAFE-MARK.json per-document carrier counts, then attribute the +51 w:drawing / +44 w:before-any / +9 w:spacing-letter that three PdfToWord commits (5f025c38, f4fc9555, 2f2def0e) added after the 04 Dec mark - no commit can pass until it is attributed or fixed

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.


## What this run chose, and why

`18_displacement`, from the pending list, because the lead on it was already written and already measured
in mechanism: the 27 Nov whole-row charge (`DocxWriter.java:7200-7205`) puts every placed cell's baseline
at the foot of its row, 1.6-3.2 pt from where the page drew it, on 892 of 1,806 cells in a 24-document
sample. The agent that found it wrote the diff and had no after-state in any renderer. That after-state
was the missing thing, and it is now there.

The other half of the choice is negative and worth writing down: the four worst `share5` regressions in
the corpus were the obvious target, and this run's own measurement shows the whole-row charge is not what
moved them. Twelve documents, 24 converts, 24 renders, about 11 minutes of wall clock.

## What the next run should do, in order

1. **Land `patches/whole-row-charge-paid-below-baseline-05dec.patch`.** It is measured: 8 of 12 improved,
   0 worse, best drop 25.20. `corpus-slice.py` then `score-slice.py --until-done` (~43 min), `rank.py`,
   `regress.py --stamp --only docx`, `regress.py --check`, then commit. soffice rendered every document
   in this pod, so the pass is available.
2. **That same pass closes the `ratchet.py` blocker**, because re-scoring rewrites `RESULTS.jsonl` under
   the live 46-check instrument and the 211-row drift recorded in `BLOCKERS.md` disappears with it. Read
   that entry before deciding the gate is broken in some other way.
3. **Then the four regressions, as a ramp, not a constant.** `18-ROW-RUNG-RUNGS-ARE-COARSE...-04DEC-fixer.md`
   measured the shape on `table-with-no-header-row`: ten tall rows 0.58 pt each too tall, 5.81 pt of excess
   at the table's foot, and 355/360/365 byte-identical, so no declaration reaches the page's 18.40. Track
   the running laid height against the page's own cumulative row edges and charge each row the difference.
   A constant per-row box change is refuted in both directions.

---

*Every number above is read from `ROUND.json`, `RUN.json`, `ATTEMPTS.json`, `benchmarks/RANKING.csv` and
`benchmarks/RANKING-BASELINE.csv`, or measured in this slot and written into
`FINDINGS/18-WHOLE-ROW-CHARGE-MEASURED-EIGHT-IMPROVED-FOUR-DID-NOT-FIRE-05DEC-fixer.md`.*
