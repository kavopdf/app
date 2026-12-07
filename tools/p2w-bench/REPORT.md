# Fixer report - 2026-12-07 13:57

```
# P2W Fixer - Run Report

**07 Dec 2026 · slot 13:57 → 14:52 IST · 54 min**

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

| Check-instances passing | **9651** of 10283 (93.9%) on 236 documents |
| Check-instances still failing | **632** |
| Kept attempts vs documents clean | **6** classes with a kept attempt, **64** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 64 were scored on the full 47-check set; the other 50 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 4 vs ATTEMPTS.json history 3 |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **64** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (64 still open), not a new class |
| Committed | **19** files in 6 commit(s) from `2f6bab4` — ...-RUNG-GUARD-MEASURED-IN-GOOGLE-REFUTED-fixer.md, ...VLSC-HEADER-AT-NEGATIVE-Y-NOT-THE-RUNG-fixer.md, 18_dB-02-DISPLACEMENT-DIAGNOSIS-07DEC.md, ATTEMPTS.json, ATTEMPTS.json.bak, CLASS-HISTORY.jsonl, HANDOFF-ARCHIVE.jso |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 14:49 | **reverted** | 0/8 | rung guard A1 (laidTw(h-10)<laidTw(h)) built on engine 2b07472a2b9381a7 and measured in GOOGLE for the first time - table-inside-two-column-page unchanged 46/47 same check; very-long-single-column-tab |
| 14:50 | **lead** | 0/1 | page-by-page read of the source PDF against the Google export of the same .docx: row assignment correct (Google page 2 starts at row 35 as the source does), but the page header on page 2 is laid at y= |
| 14:51 | **reverted** | 0/1 | header before-spacing experiment, measured in Google without a build: took the HEAD .docx, set the three header paragraphs' w:before 1210 -> 0, uploaded, converted, exported. Result: HEAD page 1 first |

## Why nothing moved, in this run's own words

> # Why nothing moved this run
>
> The run took `pending.py` row 1 — `[regression] very-long-single-column-table` — and the one
> patch in hand for it (`FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch`, form A1,
> `git apply --check` clean, builds in 44 s).
>
> It did the measurement the previous run said was missing: the guard's effect on the two documents
> it costs, **in Google**, not in LibreOffice. Both were uploaded, converted to a Google Doc,
> exported to PDF and collected through `gverify.py --collect`.
>
> - `table-inside-two-column-page`: 46/47, fails `18_displacement` — **identical before and after**.
> - `very-long-single-column-table`: 43/47, the same four checks before and after — but page 1 goes
>   from **0 of 181 runs outside tolerance to 68 of 181**, and the document as a whole from 330 to
>   383 out-runs.
>
> So the hypothesis in `07DEC-RUNG-THREE-FORMS-MEASURED-NONE-LANDABLE-fixer.md` — that the
> LibreOffice rise on this document is proxy damage — is **refuted**. The rung is load-bearing in
> the renderer the user opens. The patch is a trade: six documents better in LibreOffice, one worse
> in Google. Under "no document gets worse" it cannot land, and it was reverted rather than kept.
>
> A fourth form (keep the rung on a *ladder* of identical rows, where the error compounds) measured
> identical to A1 on all eight probe documents, because the counter it depends on
> (`pitchRungRows`) is **zero** on every table in those documents — the rows take the rung through
> the ordinary `foot-room` path, not the pitch-rung exception. A threshold on `keepRows` alone would
> separate the two documents (35/35/29 against 26) but it is a tuned constant, not a rule, so it is
> not offered.
>
> Nothing was landed because the only landable candidate was measured, in Google, to make one
> document worse. That is the run's result: the guard is closed as a fix, and the construct that can
> fix `very-long-single-column-table` is named — its 96 rows are three stacked ruled tables at one
> pitch, and a per-row calibration cannot repair a cumulative ramp; the next attempt is a rule that
> makes the laid pitch equal the page's pitch across the whole ladder.

### The run before this one said

> # Why nothing moved this run
>
> The run took `pending.py` row 1 — `[regression] very-long-single-column-table` — and the one
> patch in hand for it (`FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch`, form A1,
> `git apply --check` clean, builds in 44 s).
>
> It did the measurement the previous run said was missing: the guard's effect on the two documents
> it costs, **in Google**, not in LibreOffice. Both were uploaded, converted to a Google Doc,
> exported to PDF and collected through `gverify.py --collect`.
>
> - `table-inside-two-column-page`: 46/47, fails `18_displacement` — **identical before and after**.
> - `very-long-single-column-table`: 43/47, the same four checks before and after — but page 1 goes
> from **0 of 181 runs outside tolerance to 68 of 181**, and the document as a whole from 330 to
> 383 out-runs.
>
> So the hypothesis in `07DEC-RUNG-THREE-FORMS-MEASURED-NONE-LANDABLE-fixer.md` — that the
> LibreOffice rise on this document is proxy damage — is **refuted**. The rung is load-bearing in
> the renderer the user opens. The patch is a trade: six documents better in LibreOffice, one worse
> in Google. Under "no document gets worse" it cannot land, and it was reverted rather than kept.
>
> A fourth form (keep the rung on a *ladder* of identical rows, where the error compounds) measured
> identical to A1 on all eight probe documents, because the counter it depends on
> (`pitchRungRows`) is **zero** on every table in those documents — the rows take the rung through
> the ordinary `foot-room` path, not the pitch-rung exception. A threshold on `keepRows` alone would
> separate the two documents (35/35/29 against 26) but it is a tuned constant, not a rule, so it is
> not offered.
>
> Nothing was landed because the only landable candidate was measured, in Google, to make one
> document worse. That is the run's result: the guard is closed as a fix, and the construct that can
> fix `very-long-single-column-table` is named — its 96 rows are three stacked ruled tables at one
> pitch, and a per-row calibration cannot repair a cumulative ramp; the next attempt is a rule that
> makes the laid pitch equal the page's pitch across the whole ladder.
>
>
> # Why nothing moved this run
>
> The run took `pending.py` row 1 — `[regression] very-long-single-column-table` — and the one
> patch in hand for it (`FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch`, form A1,
> `git apply --check` clean, builds in 44 s).
>
> It did the measurement the previous run said was missing: the guard's effect on the two documents
> it costs, **in Google**, not in LibreOffice. Both were uploaded, converted to a Google Doc,
> exported to PDF and collected through `gverify.py --collect`.
>
> - `table-inside-two-column-page`: 46/47, fails `18_displacement` — **identical before and after**.
> - `very-long-single-column-table`: 43/47, the same four checks before and after — but page 1 goes
> from **0 of 181 runs outside tolerance to 68 of 181**, and the document as a whole from 330 to
> 383 out-runs.
>
> So the hypothesis in `07DEC-RUNG-THREE-FORMS-MEASURED-NONE-LANDABLE-fixer.md` — that the
> LibreOffice rise on this document is proxy damage — is **refuted**. The rung is load-bearing in
> the renderer the user opens. The patch is a trade: six documents better in LibreOffice, one worse
> in Google. Under "no document gets worse" it cannot land, and it was reverted rather than kept.
>
> A fourth form (keep the rung on a *ladder* of identical rows, where the error compounds) measured
> identical to A1 on all eight probe documents, because the counter it depends on
> (`pitchRungRows`) is **zero** on every table in those documents — the rows take the rung through
> the ordinary `foot-room` path, not the pitch-rung exception. A threshold on `keepRows` alone would
> separate the two documents (35/35/29 against 26) but it is a tuned constant, not a rule, so it is
> not offered.
>
> Nothing was landed because the only landable candidate was measured, in Google, to make one
> document worse. That is the run's result: the guard is closed as a fix, and the construct that can
> fix `very-long-single-column-table` is named — its 96 rows are three stacked ruled tables at one
> pitch, and a per-row calibration cannot repair a cumulative ramp; the next attempt is a rule that
> makes the laid pitch equal the page's pitch across the whole ladder.
>
>
> # Why nothing moved this run
>
> The run took `pending.py` row 1 — `[regression] very-long-single-column-table` — and the one
> patch in hand for it (`FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch`, form A1,
> `git apply --check` clean, builds in 44 s).
>
> It did the measurement the previous run said was missing: the guard's effect on the two documents
> it costs, **in Google**, not in LibreOffice. Both were uploaded, converted to a Google Doc,
> exported to PDF and collected through `gverify.py --collect`.
>
> - `table-inside-two-column-page`: 46/47, fails `18_displacement` — **identical before and after**.
> - `very-long-single-column-table`: 43/47, the same four checks before and after — but page 1 goes
> from **0 of 181 runs outside tolerance to 68 of 181**, and the document as a whole from 330 to
> 383 out-runs.
>
> So the hypothesis in `07DEC-RUNG-THREE-FORMS-MEASURED-NONE-LANDABLE-fixer.md` — that the
> LibreOffice rise on this document is proxy damage — is **refuted**. The rung is load-bearing in
> the renderer the user opens. The patch is a trade: six documents better in LibreOffice, one worse
> in Google. Under "no document gets worse" it cannot land, and it was reverted rather than kept.
>
> A fourth form (keep the rung on a *ladder* of identical rows, where the error compounds) measured
> identical to A1 on all eight probe documents, because the counter it depends on
> (`pitchRungRows`) is **zero** on every table in those documents — the rows take the rung through
> the ordinary `foot-room` path, not the pitch-rung exception. A threshold on `keepRows` alone would
> separate the two documents (35/35/29 against 26) but it is a tuned constant, not a rule, so it is
> not offered.
>
> Nothing was landed because the only landable candidate was measured, in Google, to make one
> document worse. That is the run's result: the guard is closed as a fix, and the construct that can
> fix `very-long-single-column-table` is named — its 96 rows are three stacked ruled tables at one
> pitch, and a per-row calibration cannot repair a cumulative ramp; the next attempt is a rule that
> makes the laid pitch equal the page's pitch across the whole ladder.
>
>
> # Why nothing moved this run
>
> The run took `pending.py` row 1 — `[regression] very-long-single-column-table` — and the one
> patch in hand for it (`FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch`, form A1,
> `git apply --check` clean, builds in 44 s).
>
> It did the measurement the previous run said was missing: the guard's effect on the two documents
> it costs, **in Google**, not in LibreOffice. Both were uploaded, converted to a Google Doc,
> exported to PDF and collected through `gverify.py --collect`.
>
> - `table-inside-two-column-page`: 46/47, fails `18_displacement` — **identical before and after**.
> - `very-long-single-column-table`: 43/47, the same four checks before and after — but page 1 goes
> from **0 of 181 runs outside tolerance to 68 of 181**, and the document as a whole from 330 to
> 383 out-runs.
>
> So the hypothesis in `07DEC-RUNG-THREE-FORMS-MEASURED-NONE-LANDABLE-fixer.md` — that the
> LibreOffice rise on this document is proxy damage — is **refuted**. The rung is load-bearing in
> the renderer the user opens. The patch is a trade: six documents better in LibreOffice, one worse
> in Google. Under "no document gets worse" it cannot land, and it was reverted rather than kept.
>
> A fourth form (keep the rung on a *ladder* of identical rows, where the error compounds) measured
> identical to A1 on all eight probe documents, because the counter it depends on
> (`pitchRungRows`) is **zero** on every table in those documents — the rows take the rung through
> the ordinary `foot-room` path, not the pitch-rung exception. A threshold on `keepRows` alone would
> separate the two documents (35/35/29 against 26) but it is a tuned constant, not a rule, so it is
> not offered.
>
> Nothing was landed because the only landable candidate was measured, in Google, to make one
> document worse. That is the run's result: the guard is closed as a fix, and the construct that can
> fix `very-long-single-column-table` is named — its 96 rows are three stacked ruled tables at one
> pitch, and a per-row calibration cannot repair a cumulative ramp; the next attempt is a rule that
> makes the laid pitch equal the page's pitch across the whole ladder.
>
>
> # Why nothing moved this run
>
> The run took `pending.py` row 1 — `[regression] very-long-single-column-table` — and the one
> patch in hand for it (`FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch`, form A1,
> `git apply --check` clean, builds in 44 s).
>
> It did the measurement the previous run said was missing: the guard's effect on the two documents
> it costs, **in Google**, not in LibreOffice. Both were uploaded, converted to a Google Doc,
> exported to PDF and collected through `gverify.py --collect`.
>
> - `table-inside-two-column-page`: 46/47, fails `18_displacement` — **identical before and after**.
> - `very-long-single-column-table`: 43/47, the same four checks before and after — but page 1 goes
> from **0 of 181 runs outside tolerance to 68 of 181**, and the document as a whole from 330 to
> 383 out-runs.
>
> So the hypothesis in `07DEC-RUNG-THREE-FORMS-MEASURED-NONE-LANDABLE-fixer.md` — that the
> LibreOffice rise on this document is proxy damage — is **refuted**. The rung is load-bearing in
> the renderer the user opens. The patch is a trade: six documents better in LibreOffice, one worse
> in Google. Under "no document gets worse" it cannot land, and it was reverted rather than kept.
>
> A fourth form (keep the rung on a *ladder* of identical rows, where the error compounds) measured
> identical to A1 on all eight probe documents, because the counter it depends on
> (`pitchRungRows`) is **zero** on every table in those documents — the rows take the rung through
> the ordinary `foot-room` path, not the pitch-rung exception. A threshold on `keepRows` alone would
> separate the two documents (35/35/29 against 26) but it is a tuned constant, not a rule, so it is
> not offered.
>
> Nothing was landed because the only landable candidate was measured, in Google, to make one
> document worse. That is the run's result: the guard is closed as a fix, and the construct that can
> fix `very-long-single-column-table` is named — its 96 rows are three stacked ruled tables at one
> pitch, and a per-row calibration cannot repair a cumulative ramp; the next attempt is a rule that
> makes the laid pitch equal the page's pitch across the whole ladder.
>
>
> # Why nothing moved this run
>
> The run took `pending.py` row 1 — `[regression] very-long-single-column-table` — and the one
> patch in hand for it (`FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch`, form A1,
> `git apply --check` clean, builds in 44 s).
>
> It did the measurement the previous run said was missing: the guard's effect on the two documents
> it costs, **in Google**, not in LibreOffice. Both were uploaded, converted to a Google Doc,
> exported to PDF and collected through `gverify.py --collect`.
>
> - `table-inside-two-column-page`: 46/47, fails `18_displacement` — **identical before and after**.
> - `very-long-single-column-table`: 43/47, the same four checks before and after — but page 1 goes
> from **0 of 181 runs outside tolerance to 68 of 181**, and the document as a whole from 330 to
> 383 out-runs.
>
> So the hypothesis in `07DEC-RUNG-THREE-FORMS-MEASURED-NONE-LANDABLE-fixer.md` — that the
> LibreOffice rise on this document is proxy damage — is **refuted**. The rung is load-bearing in
> the renderer the user opens. The patch is a trade: six documents better in LibreOffice, one worse
> in Google. Under "no document gets worse" it cannot land, and it was reverted rather than kept.
>
> A fourth form (keep the rung on a *ladder* of identical rows, where the error compounds) measured
> identical to A1 on all eight probe documents, because the counter it depends on
> (`pitchRungRows`) is **zero** on every table in those documents — the rows take the rung through
> the ordinary `foot-room` path, not the pitch-rung exception. A threshold on `keepRows` alone would
> separate the two documents (35/35/29 against 26) but it is a tuned constant, not a rule, so it is
> not offered.
>
> Nothing was landed because the only landable candidate was measured, in Google, to make one
> document worse. That is the run's result: the guard is closed as a fix, and the construct that can
> fix `very-long-single-column-table` is named — its 96 rows are three stacked ruled tables at one
> pitch, and a per-row calibration cannot repair a cumulative ramp; the next attempt is a rule that
> makes the laid pitch equal the page's pitch across the whole ladder.
>
> Accounts share 100% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 94% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 94% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 94% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 94% of their significant words - **the same blocker, named twice** (the cut is 50%).

Accounts share 94% of their significant words - **the same blocker, named twice** (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **5.3 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `regrA-01` | which engine commit between 15 Nov and HEAD made the | 14:37 | - | - |
| `18_dB-02` | is one construct behind 18_displacement/27_text_off_ | 14:37 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 13:57 → 14:52 · 54 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 78 |
| Longest silence | **13.1 min** — from 14:06:14, after `corpus-slice: 60 of 183 converted` |
| Silences over 2 min | 7 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `###` |
| build - compiling the engine | **14 min** | `#######` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `##########` |
| record - attempt, handoff, class rows | **3 min** | `##` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 64 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
