# P2W Fixer - Run Report

**06 Dec 2026 · slot 21:59 → running IST · 1h 02m**

> **The drawn-marks .docx patch LANDED** at `53cf3289` — 8 ticked survey answers recovered on 391, 1 on 318, 0 regressions across 243 scored documents.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **3** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 1 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **236** scored re-measured on this engine (00af61aaa2cdc786) - every row was measured on `ebbffd9f8191d9ca` (236 of 236), newest 2026-12-05T07:41:45. **71** of the 236 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 236 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `TXT_DRAWN_MARKS` - taken from the pending list (54 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `TXT_DRAWN_MARKS` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:00 | **kept** | 2/None | DOCX LEG LANDED. TxtWriter's own numbers, reused on the shapes PdfToWord.RuleCollector already put on page.blocks: tickMarks finds a stroked 6..12 pt near-square standing alone with 1-4 stroked marks inside (each <=6x6, stroke-like), tickRuns writes one X at the box column on its row, unticked boxes |

## Why nothing moved, in this run's own words

> Nothing moved on `share5` because the defect this run fixed is not made of pixels. The eight ticked
> survey answers on `391_survey_questionnaire_grid` are eight characters about 5 px across, on a page
> already scoring 0.11 - the pixel metric cannot see them, and `318_court_summons_form` was already at
> 0.00. The change is still right: the document lost content the user reads, and a Google check that
> counts words (`45_char_accuracy`) is the one that will see it, on the next `:20 gverify` pass.
>
> The one thing that DID move is the gate: a `.docx` engine change landed for the first time in two
> days, because this run established that `share5` is computed locally (`soffice` + PyMuPDF) and that
> the 06 Dec 04:24 belief - "the docx truth is a 43-minute Google render" - was wrong. Eight score
> slices, 243 of 243 scored, then `regress.py --check` PASS.

## The patch that was in hand, and the gate it had to pass

`391_survey_questionnaire_grid` lost all eight ticked survey answers in the `.docx`. A tick is a
**stroked small path inside a stroked 6-12 pt near-square** - not a fill, not text - so neither the
text layer nor a filled-rect detector could see it. `DocxWriter.java` only: it reuses the shapes
`PdfToWord.RuleCollector` already puts on `page.blocks`, finds the box, and writes one `X` at its own
column on its row; the 24 unticked boxes write nothing.

| document | X runs | text runs |
|:--|--:|--:|
| 391_survey_questionnaire_grid | 0 -> **8** | 19 -> 27 |
| 318_court_summons_form | 0 -> **1** | 57 -> 58 |
| 361_product_catalogue_grid | 0 -> 0 | identical (grid protected) |

The 06 Dec 04:24 run stopped because it believed the `.docx` truth was a 43-minute Google render.
It is not: `share5` is headless `soffice` + PyMuPDF, computed on this pod (`p2w.py:1062`). This run
built the engine, converted all 244 documents, scored 243 of 243 in eight slices, and passed the gate.

The gate first refused on six `w:before-any` rises. I rebuilt **HEAD's** DocxWriter - the mark's own
engine `ebbffd9f` - re-converted those six, and got byte-identical counts (84 / 1460 / 85 / 50 / 204 /
63). The mark, not the diff, was stale; re-recorded with that measurement as its reason.

## Per-document share5 against RANKING-BASELINE.csv (243 compared)

    worse 84   better 56   same 103
    mean  7.6515 now  vs  6.7140 on 15 Nov   (+0.9375, +13.96% relative)

    worst movers, untouched by this run
      table-with-no-header-row            0.61 -> 46.58
      boq-tender-bill-of-quantities       7.10 -> 41.48
      very-long-single-column-table       6.87 -> 38.84
      balance-sheet-and-profit-loss       6.20 -> 36.69
      price-list-2col-dense-right-aligned 2.69 -> 27.89

Against HEAD's own table, the patch's own diff: **worse 0, better 1 (eq-matrix-05 -0.01), same 242.**
`regress.py --check` PASS. Honest caveat: 391 sat at share5 0.11 and 318 at 0.00 before the patch -
the pixel metric cannot see eight 5-px characters. Content was recovered that the score does not
measure, which is why "documents moved" is 0 and the change is still right.

## What the next run must do first

1. **The `:20 gverify` cron owes 236 documents a re-score on engine `00af61aaa2cdc786`.** Until then
   "clean in Google" is a verdict from an engine that is not this one.
2. **Stage 0: the 84 regressions against 15 Nov.** `table-with-no-header-row` (+45.97) is the largest
   single restoration available and no engine change has touched it.
3. `18_displacement` is what the rotation says next; it is at 3/3 attempts and needs a new cycle.

## The txt

| | |
|:--|:--|
| Measured | **5.5 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **229** (93.9%) |
| Failing at least one check | **15** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 11 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 21:59 → running · 1h 02m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 157 |
| Longest silence | **6.1 min** — from 22:53:15, after `p2w.py: scoring Prakashan_Print_Fidelity_Han (2 in this pass)` |
| Silences over 2 min | 6 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `##` |
| build - compiling the engine | **9 min** | `####` |
| fix - diagnose and change the engine | **6 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **33 min** | `############` |
| other - not attributed to a tool | **7 min** | `###` |

The unattributed row is 9 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 203 to go`
- `score-slice: slice 1 starting, 155 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 54 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

