# Fixer report - 2026-11-29 04:23

```
# P2W Fixer - Run Report

**29 Nov 2026 · slot 04:23 → 05:26 IST · 1h 03m**

> **1 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Progress

| Check-instances passing | **0** of 0 (0.0%) on 0 documents |
| Check-instances still failing | **0** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **58** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 1 vs ATTEMPTS.json history 4; kept change: 7 code commit(s) in this window, first: engine: cell-before deficit rule scaled by LINE_ vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; subagents: 2 deployed vs no FINDINGS filename carries 18_d-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **1** — 4 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **could not be read** - 0 of 206 scored were read as current, which is a failed read and not a measurement. No count is stated rather than a zero |
| Who re-measures them | the **:20 gverify** cron, once the read works |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (62 still open), not a new class |
| Findings vs landing | **79** finding(s) on this class and **0** documents moved - writing is cheaper than landing, and nothing else says so |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:51 | **lead** | 0/None | ROOT CAUSE OF ALL 84 REGRESSIONS, two commits, no third mechanism. Cell w:before raised to fill the row (33863086, DocxWriter.java:7010-7014): fires on 74 docs, 58 regressed, 53 in the pure-A cluster, |
| 04:51 | **lead** | 0/None | DejaVuSansMono->Courier New in DocxWriter.faceName (BASE14). MEASURED IN GOOGLE via Drive round trip on the patched engine: 380_runbook_terminal_output 41/42 (47_margins) -> 42/42, 392_statistical_con |
| 05:10 | **lead** | 0/None | FALSIFIED MY OWN PATCH, then fixed it. The two BASE14 entries (dejavusansmono, dejavu sans mono) do NOT cover the hyphen form: Prakashan_Print_Fidelity_Handbook carries IKCJUC+DejaVu-Sans-Mono on 75 r |
| 05:13 | **lead** | 0/None | Prakashan_Print_Fidelity_Handbook measured in Google with the dash-stripped lookup applied: gverify REFUSED it, 11 pages vs a 10-page source. NOT a regression from this patch - the committed store row |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> # Why no document moved this run
>
> Two attempts, both measured, neither landed. The reason is the same for both and it is a property of
> the gate, not of the evidence.
>
> **Attempt 1 — 47_margins, `DejaVuSansMono` -> `Courier New`.** Nine lines in
> `DocxWriter.faceName()`'s `BASE14`, the map that already sends `liberationmono` to `Courier New` for
> exactly this reason. The change is **measured in Google**, not proxied: engine rebuilt, three
> documents converted, each uploaded and created as a Google Doc, exported to PDF and scored.
> `380_runbook_terminal_output` 41/42 (`47_margins`) -> **42/42**;
> `392_statistical_console_output` 41/42 (`47_margins`) -> **42/42**; the clean control
> `362_price_list_dense` 42/42 -> **42/42** with 84 runs moved to the new face. That is 50 -> 52 clean
> documents.
>
> It did not land because `regress.py` refuses any `.docx` change until the whole corpus is re-measured
> on the new engine - `engine_fingerprint()` hashes every `.java` in the engine, so nine added lines
> move the stamp - and `gverify.py --collect` writes the 42-check verdicts but **not** `share5`, the
> column the `.docx` table is built from. The blast radius is measured, not guessed: `pymupdf` over all
> 214 PDFs shows **15** declare a DejaVu mono face, so 15 Google renders would settle it, not 214. The
> re-measure did not fit in what was left of the slot. Patch reverted, probe rows restored, evidence in
> `FINDINGS/29NOV-MONO-FACE-TO-COURIER-MEASURED-IN-GOOGLE-2-CLEAN-0545-fixer.md`.
>
> **Attempt 2 — 18_displacement, the 84 regressions.** Root-caused, completely. Every one of the 84
> `.docx` regressions against the 15 Nov baseline falls into two commits, and the partition is exact:
> raising a cell's `w:before` to fill the row (`33863086`, `DocxWriter.java:7010-7014`) fires on 74
> documents and 58 of them regressed; declaring `trHeight` 10 tw under the pitch (`8fb4f503`) fires on
> 62 and 31 regressed; on the 96 documents where neither fires, **zero** regressed. Reverting the cell
> fill alone restores 53/53 to 15 Nov geometry with no page-count change in 214, but it also moves 13
> documents that are not regressions - so the falsification test the previous runs never ran is now
> run, and it says "this is a trade, not a revert". The direction of that trade is not stated by
> anything in the repo: there is no committed 15 Nov `gverify` baseline to compare the 34 collateral
> documents against. Landing it blind would be gambling 34 documents to win 29.
>
> So: one class is diagnosed to the line and one document pair is proven in the renderer the user
> opens, and neither is committed, because committing either needs a measurement that costs more than
> the slot had left. That is what the next run inherits, with the blast radius already counted.
>
>
> # Why no document moved this run
>
> Two attempts, both measured, neither landed. The reason is the same for both and it is a property of
> the gate, not of the evidence.
>
> **Attempt 1 — 47_margins, `DejaVuSansMono` -> `Courier New`.** Nine lines in
> `DocxWriter.faceName()`'s `BASE14`, the map that already sends `liberationmono` to `Courier New` for
> exactly this reason. The change is **measured in Google**, not proxied: engine rebuilt, three
> documents converted, each uploaded and created as a Google Doc, exported to PDF and scored.
> `380_runbook_terminal_output` 41/42 (`47_margins`) -> **42/42**;
> `392_statistical_console_output` 41/42 (`47_margins`) -> **42/42**; the clean control
> `362_price_list_dense` 42/42 -> **42/42** with 84 runs moved to the new face. That is 50 -> 52 clean
> documents.
>
> It did not land because `regress.py` refuses any `.docx` change until the whole corpus is re-measured
> on the new engine - `engine_fingerprint()` hashes every `.java` in the engine, so nine added lines
> move the stamp - and `gverify.py --collect` writes the 42-check verdicts but **not** `share5`, the
> column the `.docx` table is built from. The blast radius is measured, not guessed: `pymupdf` over all
> 214 PDFs shows **15** declare a DejaVu mono face, so 15 Google renders would settle it, not 214. The
> re-measure did not fit in what was left of the slot. Patch reverted, probe rows restored, evidence in
> `FINDINGS/29NOV-MONO-FACE-TO-COURIER-MEASURED-IN-GOOGLE-2-CLEAN-0545-fixer.md`.
>
> **Attempt 2 — 18_displacement, the 84 regressions.** Root-caused, completely. Every one of the 84
> `.docx` regressions against the 15 Nov baseline falls into two commits, and the partition is exact:
> raising a cell's `w:before` to fill the row (`33863086`, `DocxWriter.java:7010-7014`) fires on 74
> documents and 58 of them regressed; declaring `trHeight` 10 tw under the pitch (`8fb4f503`) fires on
> 62 and 31 regressed; on the 96 documents where neither fires, **zero** regressed. Reverting the cell
> fill alone restores 53/53 to 15 Nov geometry with no page-count change in 214, but it also moves 13
> documents that are not regressions - so the falsification test the previous runs never ran is now
> run, and it says "this is a trade, not a revert". The direction of that trade is not stated by
> anything in the repo: there is no committed 15 Nov `gverify` baseline to compare the 34 collateral
> documents against. Landing it blind would be gambling 34 documents to win 29.
>
> So: one class is diagnosed to the line and one document pair is proven in the renderer the user
> opens, and neither is committed, because committing either needs a measurement that costs more than
> the slot had left. That is what the next run inherits, with the blast radius already counted.
>
>
> # Why no document moved this run
>
> Two attempts, both measured, neither landed. The reason is the same for both and it is a property of
> the gate, not of the evidence.
>
> **Attempt 1 — 47_margins, `DejaVuSansMono` -> `Courier New`.** Nine lines in
> `DocxWriter.faceName()`'s `BASE14`, the map that already sends `liberationmono` to `Courier New` for
> exactly this reason. The change is **measured in Google**, not proxied: engine rebuilt, three
> documents converted, each uploaded and created as a Google Doc, exported to PDF and scored.
> `380_runbook_terminal_output` 41/42 (`47_margins`) -> **42/42**;
> `392_statistical_console_output` 41/42 (`47_margins`) -> **42/42**; the clean control
> `362_price_list_dense` 42/42 -> **42/42** with 84 runs moved to the new face. That is 50 -> 52 clean
> documents.
>
> It did not land because `regress.py` refuses any `.docx` change until the whole corpus is re-measured
> on the new engine - `engine_fingerprint()` hashes every `.java` in the engine, so nine added lines
> move the stamp - and `gverify.py --collect` writes the 42-check verdicts but **not** `share5`, the
> column the `.docx` table is built from. The blast radius is measured, not guessed: `pymupdf` over all
> 214 PDFs shows **15** declare a DejaVu mono face, so 15 Google renders would settle it, not 214. The
> re-measure did not fit in what was left of the slot. Patch reverted, probe rows restored, evidence in
> `FINDINGS/29NOV-MONO-FACE-TO-COURIER-MEASURED-IN-GOOGLE-2-CLEAN-0545-fixer.md`.
>
> **Attempt 2 — 18_displacement, the 84 regressions.** Root-caused, completely. Every one of the 84
> `.docx` regressions against the 15 Nov baseline falls into two commits, and the partition is exact:
> raising a cell's `w:before` to fill the row (`33863086`, `DocxWriter.java:7010-7014`) fires on 74
> documents and 58 of them regressed; declaring `trHeight` 10 tw under the pitch (`8fb4f503`) fires on
> 62 and 31 regressed; on the 96 documents where neither fires, **zero** regressed. Reverting the cell
> fill alone restores 53/53 to 15 Nov geometry with no page-count change in 214, but it also moves 13
> documents that are not regressions - so the falsification test the previous runs never ran is now
> run, and it says "this is a trade, not a revert". The direction of that trade is not stated by
> anything in the repo: there is no committed 15 Nov `gverify` baseline to compare the 34 collateral
> documents against. Landing it blind would be gambling 34 documents to win 29.
>
> So: one class is diagnosed to the line and one document pair is proven in the renderer the user
> opens, and neither is committed, because committing either needs a measurement that costs more than
> the slot had left. That is what the next run inherits, with the blast radius already counted.
>
>
>
> Accounts share 2% of their significant words - a different account (the cut is 50%).
>
> Accounts share 96% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 94% of their significant words - **the same blocker, named twice** (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **5.7 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_d-01` | 18_displacement state of play: 19 documents fail 18  | 05:40 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 04:23 → 05:26 · 1h 03m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 71 |
| Longest silence | **5.4 min** — from 04:46:11, after `mono fix: 380+392 42/42 in Google, converting corpus to find blast rad` |
| Silences over 2 min | 7 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **7 min** | `####` |
| fix - diagnose and change the engine | **7 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **12 min** | `######` |
| record - attempt, handoff, class rows | **4 min** | `##` |
| report - the report and the chain | **6 min** | `###` |
| other - not attributed to a tool | **5 min** | `##` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `mono face mapped, rebuilding engine`
- `47_margins -> lead`
- `18_displacement -> lead`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 33 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
