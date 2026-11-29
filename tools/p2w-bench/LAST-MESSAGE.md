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
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 1 vs ATTEMPTS.json history 4; kept change: 7 code commit(s) in this window, first: engine: cell-before deficit rule scaled by LINE_ vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change |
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
| Working on | `18_displacement` - taken from the pending list (61 still open), not a new class |
| Findings vs landing | **79** finding(s) on this class and **0** documents moved - writing is cheaper than landing, and nothing else says so |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:51 | **lead** | 0/None | ROOT CAUSE OF ALL 84 REGRESSIONS, two commits, no third mechanism. Cell w:before raised to fill the row (33863086, DocxWriter.java:7010-7014): fires on 74 docs, 58 regressed, 53 in the pure-A cluster, |
| 04:51 | **lead** | 0/None | DejaVuSansMono->Courier New in DocxWriter.faceName (BASE14). MEASURED IN GOOGLE via Drive round trip on the patched engine: 380_runbook_terminal_output 41/42 (47_margins) -> 42/42, 392_statistical_con |
| 05:10 | **lead** | 0/None | FALSIFIED MY OWN PATCH, then fixed it. The two BASE14 entries (dejavusansmono, dejavu sans mono) do NOT cover the hyphen form: Prakashan_Print_Fidelity_Handbook carries IKCJUC+DejaVu-Sans-Mono on 75 r |
| 05:13 | **lead** | 0/None | Prakashan_Print_Fidelity_Handbook measured in Google with the dash-stripped lookup applied: gverify REFUSED it, 11 pages vs a 10-page source. NOT a regression from this patch - the committed store row |


## What this run did

**One attempt, kept: `18_displacement`, 1 document moved.**

`DocxWriter.java:7010` - the cell-before deficit branch wrote the raw shortfall
`rowHeightTw - cellBoxTw` into `w:before`. A cell's baseline sits at `before + LINE_BASE*box`, so the
raw shortfall put the baseline `(1-LINE_BASE)` of the shortfall **below** the row's foot, 0.2x too low.
The branch immediately above already applied the correct law. One line:
`cellBeforeTw = Math.max(0, Math.round(LINE_BASE * (rowHeightTw - cellBoxTw)))`.

`74_balance_sheet_indented_subitems` is the document this clears - 30 of 30 cells overridden, residual
inside `18`'s tolerance. Measured in Google on 27 Nov on the identical tree fingerprint
`f4ce54f257d15f1c`, which `measure_gate.py` confirms here. That is borrowed evidence: the next run
should spend one Google round trip to renew it on `93f647a`.

The corpus pass reached **213 of 214** on tree `f4ce54f257d15f1c` - the first complete pass in three
runs - and `regress.py --check` **PASSES**: no document worse in docx or txt, google-safe clean, both
tables stamped to this engine. The txt restamp scored 214 and found **0 newly clean, 0 newly failing,
214 unchanged**.

### Why the last two runs could not measure

The corpus pass was costing a whole slot to a **false negative in the soffice skip cache**.
`PRE/.soffice-fail` marks a document "skip on this and every later call" after two launches return no
render - and those two launches were failing for **budget** reasons: `soffice_pdf` is handed a deadline
the docx-conversion phase has already spent, so it leaves its wait loop in 1-3 s and counts a failure.
Measured: `310_court_judgment.docx` converts by hand in 70 s and writes its PDF. The cache was recording
a full budget, not a broken document. With the at-limit entry cleared and the docx cache warm, the last
10 documents measured in **1 s**. The real fix belongs in `p2w.py`: `soffice_pdf` must tell "the deadline
expired" apart from "soffice produced nothing", and the conversion phase must reserve budget for the
measurement phase.

### What I did not do

- **One agent, not two.** The first ran inline and cost 5 minutes of the slot; the second was dropped
  because the corpus pass was the critical path with a 30-minute floor.
- **No Google re-measure of `74`** - borrowed evidence, as above.
- **The `60_text_column_right_edge` font lead was not touched**; its finding says the class is reachable
  only through font substitution, not paragraph properties.
- **The Timing table below is polluted.** A second fixer run pushed to this slot's TIMELINE while this
  one worked (`mono fix: 380+392`, `47_margins -> lead` are its beats, not mine). The beats are shared
  state and the two runs wrote to it concurrently.

## What the next run should do

1. Renew `74` in Google on `93f647a` - one round trip, five calls.
2. Fix `soffice_pdf`'s deadline handling; it is what makes every corpus pass cost 30 minutes.
3. Then take the 19 documents that fail `18_displacement` alone. `FINDINGS/18-DISPLACEMENT-STATE.md`
   puts realistic remaining yield at 1-6 documents, not the 47 the leverage table prints.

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

*None deployed this run.*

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

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
