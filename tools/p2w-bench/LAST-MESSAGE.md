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
| **Self-check** | **1 disagreement(s)** - the charter every run reads first, FIXER-BRIEF.md, is stale against the stores; run charter.py --write. It reads 0 clean of 54 scored in the Google store and the stores say 0 clean of 0; the .txt half agrees at 233 of 244. |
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


## The patch in hand, and the one that landed

| | |
|---|---|
| Patches in hand | 1 |
| Landed | 1 — `5de0d2407`, pushed to `origin/main` |
| Attempts | 1 on `18_displacement`, outcome `kept`, in three sub-steps |
| Rows closed | 32 (pending 302 → 270) |
| Skipped | 0 new; 4 carried, unchanged |
| Pending remaining | 270 |

The change: the table **row rung** — `8fb4f5035` (27 Nov) declares every pitch-bound table row 10
twips (0.5 pt) shorter than its own pitch. On a row already laid at the pitch that is not a repair,
it is a drift, and the shortfall compounds down the table. The rung is now withheld on a **uniform
grid** — a table whose rows all declare one height — and there only where `rungRepairs()` says it does
not land the row on the page's own pitch.

Bisected over 92 engine commits, one build and one conversion each, same instrument. All three
regressions start at one commit, `8fb4f5035`:

| document | at `ee5a00d6f` | at `8fb4f5035` | this tree |
|---|---:|---:|---:|
| `311_fir_police_form` | 0.00 | 5.59 | **0.00** |
| `404_sudoku_grid` | 0.27 | 3.63 | **0.27** |
| `372_timesheet_grid` | 0.00 | 0.22 | **0.00** |

**Attempt 1 proved the blanket withdrawal wrong**: withheld everywhere it fixed those three and broke
`600_reviewed_invoice_with_annotations` (49.97 → 52.50). Gating on `rungRepairs()` alone still gave
52.50. Gating on uniform-grid-ness as well spares 600 (rows 80/580/320 keep their rung, 49.97) and
keeps the three fixes.

## Documents moved — 5, every one of them better

share5 is the share of page ink more than 5 px from where the source drew it; 1.0 is the clean bar.

| document | before | after | 15 Nov baseline |
|---|---:|---:|---:|
| `311_fir_police_form` | 5.59 | **0.00** | 0.00 |
| `404_sudoku_grid` | 3.63 | **0.27** | 0.27 |
| `372_timesheet_grid` | 0.22 | **0.00** | 0.00 |
| `300_prescription_rx` | 0.35 | 0.06 | 0.06 |
| `script-devanagari-heavy-08` | 1.70 | 1.69 | 1.70 |

**docx documents that became CLEAN this run: 2** — `311_fir_police_form`, `404_sudoku_grid`. Clean
documents 143 → 145 of 243 scored. **txt documents that became CLEAN this run: 0** — the .txt output
is byte-identical before and after for every document this change touches.

**No document got worse.** Against the last commit's table, which is the comparison the gate judges,
exactly 5 documents moved and all 5 moved down.

## Per-document share5 against RANKING-BASELINE.csv (15 Nov)

| | documents |
|---|---:|
| Improved vs the 15 Nov baseline | 79 |
| Worse vs the 15 Nov baseline | 37 — all frozen debt, none of it moved by this run |
| Unchanged | 127 |

## The full-corpus check

```
engine             dd21d45cfe8859ad
converted          244 of 244      scored 243 of 243 (1 exempt)
regress.py --check PASS - nothing worse in either format, table matches the engine
precommit tier 2   TestPdfToWord 29 passed, 0 failed
structure count    29 fail of 244 measured (t15_page_width 22, t16_columns 7, t18_structure 2)
```

The txt gate FAILS and it is **not this diff**: it names `315_gazette_notification`,
`62_two_col_newsletter_pull_quote` and `magazine-2col-pullquote-spanning`, and for all three the .txt
produced by the HEAD engine and by this tree are **byte-identical** (`cmp` clean). This change cannot
move a character of a .txt. The txt baseline is stale against main's own tree — a finding, not a
landed fix.

## What was refused, and why the refusals are not this diff

Four table rises were reported by the gate and attributed **before** landing. The HEAD engine was
built separately, the same four documents converted and scored with the same instrument:

| document | HEAD engine | this tree | committed table |
|---|---:|---:|---:|
| `scan-tilted-08` | 0.23 | 0.23 | 0.17 |
| `hand-note-ruled-01` | 14.23 | 14.23 | 13.88 |
| `scan-form-clean-05` | 1.39 | 1.39 | 1.06 |
| `scan-form-shadow-06` | 0.90 | 0.90 | 0.84 |

They are main's own drift — the committed table describes an engine the tree does not contain — and
`DEBT-JUSTIFIED.json` names them with that evidence in the same commit, which is the only mechanism
the gate offers. `table-with-rotated-header`'s `w:before` mark was checked the same way: 340
attributes from the HEAD engine and 340 from this tree.

## Second change in the same commit

`tools/precommit.sh` now passes `-Dp2w.assets` to `TestPdfToWord`. Without it the suite prints
`no PDFBox asset folder` and tier 2 reported FAIL on **every** engine commit — measured on HEAD and on
this tree, with the same class passing 29/29 the moment the flag is given.

## Honest gaps

- The Google leg is **blind** for this change: no Google result is newer than the engine source, so
  this is a LibreOffice-leg result. The three documents sit at 0.00/0.27/0.00 on the proxy and have
  not been confirmed in the renderer the user opens.
- 270 rows remain, 223 of them `page_count_refused` — no check to pass until the refusal is gone.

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