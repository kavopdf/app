# P2W Fixer - Run Report

**19 Dec 2026 · slot 13:13 → running IST · 32 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 45 documents |
| 3 or more | 137 documents |

## Progress

| Check-instances passing | **9759** of 10639 (91.7%) on 244 documents |
| Check-instances still failing | **880** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 215 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; gate snapshot: taken 2026-12-07 17:06 (285 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 13:12 | **kept** | 1/5 | ARM: charge a row as max(laid(w:trHeight), tallest cell content) AND clamp an exact/atLeast line up to the face's natural box (Nastaliq 2.500 em, Naskh 1.703 em, both measured in Google 19 Dec by probe-face-em's method through Drive). Built: 244 converted in 1.7 min. Measured before: Prakashan Googl |
| 13:12 | **lead** | 0/5 | ARM: measure where the 93 pt goes. Google 39/42, page 1 spans 31.1-742.7 against the source's 36.0-835.4; the [08] row marks are 21.6 pt apart in the render and 26.6 pt in the source. 35 of the document's 70 paragraphs declare w:line below 200 with lineRule=auto (w:line=17 is 7 percent of a line) an |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **2026-12-19 09:16** |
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
| Slot window | 13:13 → running · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 36 |
| Longest silence | **10.9 min** — from 13:32:41, after `page-fit landed (Prakashan 11->10 Google); measuring the 5 changed doc` |
| Silences over 2 min | 3 |
| Time with no tool call | **24 min of 31 = 79%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `###` |
| build - compiling the engine | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `##################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 199 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 76ea28c21e01ef34 - [page-count] is the only legal row. THE THREE: 041122-Account_Opening_Form (11 for 9), Account_Opening_Form_Fillable_filled (11 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10). THE CAUSE IS NOW MEASURED TO HALF A POINT (attempts 207-211, all on the shipped bytes through probe-docx.sh): page 7's table is emitted with a 22.8 pt third column where the page draws 96.8 pt, so that cell's text wraps into 6-8 lines at Google's 2.25 pt clamp and 2.70 pt pitch (declared w:line=24 exact, w:sz=2). Row 22 adds up exactly: declared content 34.80 pt, drawn 56.52 pt (+15.00 pitch, +5.40 w:before at 1.25x, +1.32 line box), row real 57.00 pt against 40.80 declared; page 7 declared 559.60 pt and drew 660.00. THE ARM, MEASURED THIS RUN: give that column the page's width - grid 363/10636/456 -> 363/9162/1936 - and page 7's last rule moves 684.5 -> 602.5 pt, the four tall rows go 52/73/58/57 -> 49/48/42/42, the section loses 82 pt and the 226.5 pt Verification row fits page 7. Add 100 tw off each of the 15 short rows and page 7 reaches 815.5 pt of an 820 pt body with only ONE row left over: 827 tw = 41.35 pt carrying the page number 7. Shaving further moves nothing - those rows are content-bound at 13 pt by column 2's 10 pt text at 12 pt pitch. SO THE NEXT ARM IS THAT ROW, NOT THE TABLE: a trailing row whose only content is the page number is a page FOOT and must not cost 41.35 pt of flow at the bottom of a full page - put it in the section footer, or drop it from the flow where the page has already been charged its bottom (the POST_TABLE_TW trick at 4 pt). On this evidence that takes both forms to 10 pages. It does not reach 9: the Instruction section (pages 9-10) spills on its own 2,220 tw row, a second separate arm. REFUTED THIS RUN, do not rebuild: sz=2 on every unsized text run (11 -> 11, page 8 ink 433.9 -> 482.3 UP); shaving the declaration alone (11 -> 11); scaling the whole grid to the page's band (11 -> 11 - it keeps the wrong RATIO, 531.8:22.8 instead of 175.7:96.8); and an edge-count automation of the column measurement (a band holds 15-170 edges for a table the page draws 4 columns of - see the finding's 7c). FINDING: FINDINGS/THE-ROW-GROWTH-IS-PER-PARAGRAPH-AND-THE-1PT-TEXT-IS-CLAMPED-TO-2.2PT-19DEC-relay.md. LANDED THIS RUN, not a document: attempt.py's heartbeat wrote fixer_started on every attempt, moving the run's own window forward and desynchronising the sandbox marker so round.py --heartbeat stood down on every beat after the first attempt; it now writes fixer_last_beat and the beacon lands (commit 1d0d4eae4).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## What moved, and the two numbers that decide the stage

| | before this run | after |
|---|---:|---:|
| **Google refused (page count)** | **1 of 244** | **0 of 244** |
| **LibreOffice refused (page count)** | **0 of 244** | **0 of 244** |
| Google verdicts on the engine in the tree | 0 of 244 | **244 of 244** |

Both refusal counts read zero, so **STAGE A is complete** - the user's first order of 10 Dec - and
the work is in **STAGE B**, the pending list, 199 row(s),. Stage C (new document fixing to 243 of
244) is still behind it: Google 13 clean of 244, LibreOffice 62 of 244.

## The patch that closed it

`tools/p2w-bench/page-fit.py`, landed and pushed as `b510180e9`:

* an `exact`/`atLeast` line **below the face's own box is not laid** by Google - the model now
  clamps it up to the face's natural box;
* a table row is charged `max(laid(w:trHeight), tallest cell content)`, with the cell's own `tcW`
  and the engine's wrap proxy;
* the face is looked up on the name the writer emits (`Noto-Nastaliq-Urdu`, hyphenated);
* `shave_table`'s slack keeps its declaration basis, and `shrink_cell` will not shave a line box
  already at its floor.

The previous run's spec proposed the same charge and predicted +1 845 tw on Prakashan's section 06;
built as written it gave **+88**. One Drive render of the unfixed build, read by baseline, showed
the Urdu cell laying nine lines at a **16.25 pt pitch** - 2.5 em of 6.5 pt - against a declared
`w:line="55" w:lineRule="exact"` (2.75 pt). The writer faithfully emitted the source's 2.75 pt pitch
and **Google refuses an exact line below the glyph box**. That is the whole surplus sheet.

The face boxes are measured, not assumed: **Noto Nastaliq Urdu 2.500 em** (pitch 50.00 pt at 20 pt),
**Noto Naskh Arabic 1.703 em** (34.06 pt), both through Drive by `probe-face-em.py`'s method and both
matching the fonts' own hhea metrics. The spec named this as its falsifier F1 and could not take it.

## Prakashan, before and after

| | before | after |
|---|---:|---:|
| Google pages | **11 (refused)** | **10 = source** |
| Google checks | 27/47 | **28/47** |
| LibreOffice pages | 10 | **10** |

## Regression

`regress.py --check` PASS on the full corpus. Five documents changed `word/document.xml`, all five
the pass's own radius, all five re-rendered in Google and collected: Prakashan 28/47, 041122 26/47,
the Fillable 24/47, one-page-rotated-180-degrees 42/47, table-across-page-break 45/47. The four
multi-column documents the new charge pushes over budget come back **byte-identical** behind the
pass's explicit-page-break gate. No document joined or deepened the debt (169 frozen, unchanged).

## What remains

STAGE B, the 199 pending row(s) in `pending.py`'s own order, starting at `regression:350_question_paper`
(a lead in hand: 35 of its 70 paragraphs declare `w:line` below 200 under
`lineRule="auto"` and Google clamps each to the glyph box, so the page compacts ~5 pt per block;
not landed because 67 of 244 documents carry such a paragraph and 67 Google renders did not fit).
