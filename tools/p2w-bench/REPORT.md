# Fixer report - 2026-12-09 02:56

```
# P2W Fixer - Run Report

**09 Dec 2026 · slot 02:56 → running IST · 1h 35m**

> **311_fir_police_form** improved — 5.59 → 0.00. Corpus ratchet clean across 244 documents.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **10** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       0 clean of 54 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       0 clean of 0 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **3** — 3 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **72** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+25.76%** — mean 6.71 → 4.98 |
| Regressions | **34** (a rise over 0.05 on share5) — salary-slip-factory-wages, 41_coloured_headings_white_bg, 365_recipe_card |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **54** scored re-measured on this engine (dd21d45cfe8859ad) - every row was measured on `8ed6314ca0c29f8c` (54 of 54), newest 2026-12-08T20:08:59. **0** of the 54 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 54 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **190** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **47** — improved, not fixed |
| Classes solved | 0 of 29 clear — 29 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `18_displacement` by hand instead |
| Committed | **18** files in 1 commit(s) from `5de0d24` — CENSUS.csv, CENSUS.md, DEBT-JUSTIFIED.json, DocxWriter.java, ENGINE-STAMP.json, GATE-REVERTED.txt, HANDOFF.json, HANDOFF.md, LAST-MESSAGE.md, RANKING.csv, REPORT.md, RUN-HISTORY.json, RUN-LOG.md, RUN.json, STATE.json, TI |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:34 | **reverted** | 3/8 | one-line table cell box, hairline -> min(rowLineTw, LINE_FACTOR*cellSz), so a renderer with no exact line spacing lays before+natural instead of before+a hairline. 8 table documents vs HEAD: better 36 |
| 03:34 | **kept** | 3/3 | the 0.5 prose-column edge test (eeab1df6e) measured as a trade over the whole corpus: it buys one t16_columns pass (magazine-2col-pullquote-spanning) and breaks the rows of three documents - 315_gazet |
| 04:30 | **kept** | 3/244 | row rung withdrawn on uniform grids (5de0d2407): 311_fir_police_form 5.59->0.00, 404_sudoku_grid 3.63->0.27, 372_timesheet_grid 0.22->0.00; 244 converted / 243 scored; regress PASS both formats |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>

## The txt

| | |
|:--|:--|
| Measured | **10 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 02:56 → running · 1h 35m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 623 |
| Longest silence | **10.8 min** — from 02:56:21, after `attempt.py: recording an attempt` |
| Silences over 2 min | 14 |
| Time with no tool call | **47 min of 94 = 51%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `##` |
| build - compiling the engine | **14 min** | `####` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **57 min** | `##############` |
| record - attempt, handoff, class rows | **4 min** | `#` |
| other - not attributed to a tool | **5 min** | `#` |

The unattributed row is 12 distinct beat(s) that matched no phase. They said:

- `baseline released (forced)`
- `docpick.py engine key fixed: store had 244 records, tool said empty; committing`
- `attempt 1 on 364_event_ticket: one-line cell box = page line advance; corpus pass running`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.08 | -51.74 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `eq-fraction-03` | 31.73 | 2.75 | -28.98 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 270 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
