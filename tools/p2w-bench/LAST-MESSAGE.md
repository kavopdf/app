# P2W Fixer - Run Report

**06 Dec 2026 · slot 02:55 → running IST · 51 min**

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
| Kept attempts vs documents clean | **3** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - run window: RUN.json says this run began at 02:55 vs TIMELINE.jsonl records the claim at 01:54, so the window was reset and the duration is short; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  221 clean of 241 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  231 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (51 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |


## Queue

| | |
|:--|:--|
| **Item 1 - land the column fix** | **Not worked: already at HEAD.** `627669db` carries the five changes, the patch in `FINDINGS/` does not apply, `regress.py --check` passes. No attempt spent. Third handoff in a row naming as READY TO LAND something HEAD already carries. |
| **Item 2 - word placement** | **Worked: attempt 1 of 3, measured, not landed.** |
| Item 3 - drawn marks | **Not worked: already at HEAD.** `TxtWriter.Marks`/`Ticks` emit 8 of 8 ticks on `391_survey_questionnaire_grid`, measured this run. `MASTER-HANDOFF` §"#3 NOT STARTED" contradicts `FINDINGS/TXT-DRAWN-MARKS-LANDED-05DEC-agent.md`; the code agrees with the landed file. |
| Item 4 - comic labels | Not started - depends on #3. |

| | |
|:--|:--|
| Attempts made | **1** - on `TXT_WORD_PLACEMENT` |
| Rows closed | **0** |
| Rows skipped this run | **0** |
| Documents moved by the attempt | **0** |
| Structure fails, `STRUCTURE-LAST.json` | **33** of 244 measured |
| Structure fails, measured live at HEAD this run | **33** of 244 - reproduces the store exactly |
| Pending rows remaining | **51** |
| .txt files changed by the attempt | **214** of 244 |
| .txt files whose non-space content changed | **0** of 244 |

## Why nothing moved, in this run's own words

**Both blockers the handoff named are real, both are fixed, and the fix moves zero charged checks.**

Blocker 1: `TXT_CHARW` was 6.0 because a lazy init took the first line's size. `convert` now reads the
document twice and `docCharWidth(Result)` is a port of `TxtWriter.documentCharWidth` - weighted median
of `lineSize`, weighted by trimmed line length. `406_passport_mrz_page` measures `charW = 3.6`.

Blocker 2: `gap` is 0.0 on every pair because the page separates words with a SPACE GLYPH. The trigger
is now `endsWithSpace(sb)`. The line the arithmetic was done for reads
`REPUBLIC        OF   INDIA` with **OF at column 27**, the expected value.

Then it was measured on the corpus: structure **33 → 33**, `t15` **22 → 22**, `t16`/`t17`/`t18`
**7/5/2 → 7/5/2**, documents clean **+0**. `txt-position.py` displaced > 3 columns: `406_passport`
17 → 15, `18_centred_heading_left_body` 168 → 164, `table-of-contents-dot-leaders` 46 → 44,
`electricity-bill` 70 → 65, `364_event_ticket` 37 → 40.

**Why, measured.** Placement only pads forward. Where the page's advance is narrower than the cell -
4.33 pt against a 6.0 pt cell on `18_centred_heading_left_body_txtpos` - the text already runs ahead
of the grid and `target < sb.length()` on every word. That is the majority of the `t15` documents: 135
page characters cannot be squeezed into 90 cells without deleting characters. So `t15` is not charging
a displacement the writer can remove by placing words - it divides page width by the PDF's median WORD
advance while the .txt is laid out at `0.6 x dominant size`. Two rulers, one document.

**Not landed** because "if this works, which documents become CLEAN?" answers **none**, and the second
read doubles corpus conversion (1.8 min → 3.5 min at 6 workers). Tree back at HEAD, engine rebuilt,
cache restored to the HEAD output and re-verified at 33. Full record in
`FINDINGS/TXT-WORD-PLACEMENT-BOTH-BLOCKERS-FIXED-ZERO-CHECKS-MOVE-06DEC-fixer.md`.

## Corpus regression, per document, against `RANKING-BASELINE.csv`

| | |
|:--|--:|
| Documents compared | **243** of 244 (`416_many_tiny_pages` is exempt, empty on both sides) |
| **Worse than 15 Nov** | **84** |
| **Better** | **52** |
| Unchanged | **107** |
| Mean share5 | **6.7140 → 7.6548**, **+0.9408 pt, +14.01%** |
| Median share5 | 0.61 → 1.39 |
| Sum of deltas | +228.61 (worse docs +575.18, better docs -346.57) |

All 84 are named, worst first, in `STAGE0-SHARE5-DIFF.md` and `stage0-diff.csv`, both written this
run. The -14.01% above reproduces to the digit, so the 05 Dec table and this diff are one population.

## Subagents

*Two deployed in the first ten minutes.*

| Agent | What it returned |
|:--|:--|
| Stage 0 share5 diff | The 84 / 52 / 107 split above, plus the finding that `RANKING.csv` is STALE: published at `ffa91ef` on engine `80af8cbf`, while HEAD's docx fingerprint is `ebbffd9f`. `measure_gate.py` confirms NOT READY live. |
| Drawn marks | `391_survey_questionnaire_grid` already emits **8 of 8** ticks at HEAD - the queue item is done. Its census: 8 squares, 16 tick strokes (8 at 3.72x5.00, 8 at 1.68x2.40), not the 2x2/4x5 the finding rounded to. It also built a patch widening the tick detector to 11 pt boxes (4 ticks in `checkbox-ticked-06` and `checkbox-mixed-07`), measured 241 of 244 .txt byte-identical - **not landed**: it closes no check either. |

## The txt

| | |
|:--|:--|
| Measured | **4.2 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **231** (94.7%) |
| Failing at least one check | **13** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 9 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 02:55 → running · 51 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 6 |
| Longest silence | **23.5 min** — from 03:23:10, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **23 min** | `#####################` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 103 item(s) you can close - run pending.py and take them in its order before the class below. gate: give GOOGLE-SAFE-MARK.json per-document carrier counts, then attribute the +51 w:drawing / +44 w:before-any / +9 w:spacing-letter that three PdfToWord commits (5f025c38, f4fc9555, 2f2def0e) added after the 04 Dec mark - no commit can pass until it is attributed or fixed

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
