# P2W Fixer - Run Report

**01 Jan 2027 · slot 03:58 → running IST · 38 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **46** |
| **Clean - every check offered, derived by truthnow.py** | **46** of 244 |
| Engine the count describes | 0bb317f05f7da4c8 |
| Age of that measurement | 315 min |
| Clean across **all** engines | **46** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **80** on the engine in the tree, **80** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **46** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9923** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **716** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **46** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **46** of those 46 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (107 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.38%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **46** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:22 | **reverted** | 0/46 | attempt 109: the auto box for the DejaVuSans face with the 9.5pt floor dropped (boxExactAutoEm returns 1.215 for DejaVuSans/Mono). Built, 244 converted, 41 document.xml moved, all 41 measured on BOTH renderers (Google via release p2w-probe-autobox-01jan, LO via --lo-stale 41). Google clean 46 -> 46  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## Attempt 109 in detail, and the two sub-agents

- **The lead attempt 108 left is refuted.** `foldTopGapIntoMargin` moves the first paragraph's
  `w:before` into `w:pgMar w:top` (800 tw on `table-with-no-header-row`, 144 tw on
  `303_discharge_summary`), and a real Google render of the tree's own 303 .docx puts the first
  baseline at **20.79 pt against the source's 22.00** — dy **-1.21**, not +15. Nothing was dropped.
- **What 18_displacement is on these documents: a ramp.** Read line by line off that render, 303's
  dy runs +1.13 at the top to +15.70 at the bottom. The store's `med_dy 15.0` is the median of a
  ramp, not a block move.
- **The change (attempt 109).** `DocxWriter.boxExactAutoEm` returned 0 for `DejaVuSans` /
  `DejaVuSansMono` and for every size under 9.5 pt, so a page the AUTOPAGE rewrite turns auto lost
  the box-exact construct the exact branch already carries for that face. The arm returns 1.215 for
  those faces and drops the floor. Built, 244 converted, **41 of 244 document.xml moved**, all 41
  measured on both renderers (Google: release `p2w-probe-autobox-01jan`, suffix `att109`; LO:
  `gverify.py --lo-stale 41`).
- **Result.** Google clean 46 -> 46, LibreOffice 80 -> 83, **Google refused 0 -> 1**
  (`300_prescription_rx`, 2 pages against a 1-page source), **LibreOffice refused 0 -> 1**
  (`350_question_paper`). 303's worst dy 15.70 -> 8.56 pt, out-of-tolerance lines 17 -> 10.
  Refuted and reverted; engine back at `0bb317f05f7da4c8`; corpus rebuilt; gate PASS.
- **Sub-agent `18_dlinebox-em-01`** measured Google's line box in 50 cells: it is a per-face
  constant with no size rounding — DejaVuSans/DejaVuSansMono **1.2153** (Google substitutes
  Verdana), DejaVuSerif **1.2000**, Arial and Times New Roman **1.1499**.
- **Sub-agent `18_d303-residual-01`** found where the arm's residual is: **+7.002 pt of the
  +9.530 pt worst dy sits at one step**, the empty spacer paragraph (gap 227 tw, under
  `SPACER_FOLD_MIN_TW = 301`) into the table's first row — untouched by the arm. The floor cannot
  simply be lowered: it was set because the fold raised n_out on `table-with-no-header-row` (247),
  a solo-18 document.

## The txt

| | |
|:--|:--|
| Measured | **2027-01-01 00:38** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dlinebox-em-01` | what is Google's line box em per substituted face an | 04:35 | 04:35 | not recorded |
| `18_d303-residual-01` | which lines still carry a vertical error in the arm  | 04:35 | 04:35 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 03:58 → running · 38 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 32 |
| Longest silence | **20.9 min** — from 04:01:04, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **33 min of 37 = 89%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `#####` |
| fix - diagnose and change the engine | **20 min** | `#################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 106 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. 18_displacement: the cell Google-box arm is refuted (attempt 100, 16 docx moved, all 16 measured in Google: 0 clean, 2 checks gained, 3 lost, med_dy worse on 12 of 16) - do not re-widen DocxWriter's googleBoxTw arm past ctx.autoPage. NEW LAW measured by sub-agent B this round (its finding file is not in the repository; the measurement is quoted here): Google lays a table row at max(w:trHeight, cell content) + the border strokes and in a cell it IGNORES w:line, charging w:before + its own box; eway-bill's 27.1 pt = ~+12.1 pt of exact-line spacer over-charge + ~+9 pt of 0.5 pt border strokes over 18 ruled rows - 7 pt rung, and NOT row pitch. The border stroke is a renderer disagreement (LibreOffice charges 0) so it cannot come out of w:trHeight without shortening LibreOffice's row. The build-time proxy for the attempt-98 face-box predicate does NOT exist (sub-agent A, same round, no finding file in the repository).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
