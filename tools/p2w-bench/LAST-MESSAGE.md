# P2W Fixer - Run Report

**28 Dec 2026 · slot 07:02 → running IST · 2h 44m**

**Stage B is CLOSED this run.** The gate snapshot is CLEAR (68 frozen, 0 open, 132 deferred) and Stage C is open for the first time. Google refused 0 of 244, LibreOffice refused 0 of 244. Google clean **30 of 244**, LibreOffice clean **75 of 244**, .txt 242 of 244.

**Rows closed: 1** - `defect-group-big:field` reached 10/10 and is SKIPPED by its limit. Both arms this run were on it and both were refused by the page-1 top-gap guard and reverted:
- **attempt 9/10** - page-1 ascent box with the first body paragraph excluded (forced exact). `word/document.xml` moved on exactly 1 of 244; Google 24/47 -> 24/47 (no check gained, none lost; med_dy -38.7 -> -19.5 pt, page 1 worst_pt 335.84 -> 288.58). Refused: `w:before-first-para 1 now, the mark has 0`.
- **attempt 10/10** - same box, first body paragraph left on HEAD's own auto path. Still `w:before=1156` on the first paragraph (the box shortens the page and the squeeze loop moves it). Refused, reverted.

No patch in hand was kept. After both reverts: engine 2adf93eb9e144e04, corpus 244/244 reconverted, 244 docxml hashes equal to the store, `regress.py --check` PASS.

**Two sub-agents deployed (both landed).** One: the census of `benchmarks/gverify/*.json` - `18_displacement` fails 206 of 244 and is the ONLY failing check on **53** documents (Google clean 30 -> 83 if cleared); no other check is a sole failure on even one document. Two: an audit of `18_displacement` - no untried Google-safe lever on the 53, the class is PARKED at 43 attempts.

**What remains:** Stage C (new document fixing, target 243 of 244 on Google, LibreOffice and .txt); `classpick.py` suggests `04_chars_missing`; 133 deferred pending rows; one ratchet row open (`ratchet:51_field_values`); 221 tools self-checked, 0 broken.

---


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **30** |
| **Clean - every check offered, derived by truthnow.py** | **30** of 244 |
| Engine the count describes | 2adf93eb9e144e04 |
| Age of that measurement | 272 min |
| Clean across **all** engines | **30** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **53** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9862** of 10639 (92.7%) on 244 documents |
| Check-instances still failing | **777** |
| Kept attempts vs documents clean | **47** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **30** of those 0 were scored on the check code in the tree (sha1:7f52ee3e2); the other -30 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.08%** — mean 6.71 → 14.91 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **30** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:31 | **reverted** | None/None | ATTEMPT 7/10 (28 Dec, fixer slot 07:02 IST) - THE ASCENT BOX ON THE 9-PAGE FORM WITHOUT THE FOUR autoFlowLines GATES IS REFUTED IN GOOGLE THE SAME WAY ATTEMPT 6 WAS. Attempt 6 (reverted) dropped the one-sheet term from DocxWriter.widgetAuto(), which did TWO things: put the ascent box on every paragr |
| 07:57 | **reverted** | None/None | ATTEMPT 8/10 (28 Dec, fixer slot 07:02 IST) - THE ASCENT BOX SCOPED TO PAGE 1 ONLY (the page that carries every valued widget) IS REFUTED BY THE GOOGLE-SAFE GUARD, NOT BY A LOST CHECK. Attempt 7 proved the box itself costs 25_invisible_text on Account_Opening_Form_Fillable_filled at document scope.  |
| 09:33 | **reverted** | None/None | ATTEMPT 9/10 (28 Dec, fixer slot 08:59 IST) - THE PAGE-1 ASCENT BOX WITH THE FIRST BODY PARAGRAPH EXCLUDED IS STILL REFUSED BY THE PAGE-1 TOP-GAP GUARD AND GAINS NO GOOGLE CHECK. Change: static curPageNo set beside ctx.pageNo++, widgetBox() = LINE_MODE==0 && docWidgets>0 && curPageNo==1; the ascent  |
| 09:33 | **reverted** | None/None | ATTEMPT 10/10 (28 Dec, fixer slot 08:59 IST) - THE PAGE-1 ASCENT BOX WITH THE FIRST BODY PARAGRAPH LEFT ON HEAD'S OWN AUTO PATH IS REFUSED BY THE SAME PAGE-1 TOP-GAP GUARD. What attempt 9 proved wrong: forcing the first paragraph to the exact branch writes w:before=1178 on it (HEAD writes 0), so the |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said


## The txt

| | |
|:--|:--|
| Measured | **2026-12-28 08:06** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-02` | is there a guard-safe page-1 variant and any untried | 08:10 | 02:27 | cross-day |
| `defeB-02` | what run becomes 25_invisible_text and is it a check | 08:10 | 02:01 | cross-day |

## Timing

| | |
|:--|:--|
| Slot window | 07:02 → running · 2h 44m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 242 |
| Longest silence | **46.2 min** — from 08:10:46, after `pending.py: reading the pending gate` |
| Silences over 2 min | 19 |
| Time with no tool call | **122 min of 162 = 75%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **15 min** | `##` |
| build - compiling the engine | **1h 08m** | `#########` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 11m** | `##########` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 62 min, last heartbeat`
- `Stage B defect-group-big:field attempt 7/10: the ascent box on the 9-page form with the four autoFlowLines gat`
- `fixer: dead claim cleared by a new claim - ran 54 min, last heartbeat`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 132. Read from the store by this report, not from HANDOFF.

STAGE C: new document fixing, target 243 of 244 clean on Google and LibreOffice and .txt. Google clean 30 of 244. The sub-agent census of benchmarks/gverify/*.json (FINDINGS/28DEC-AGENT-STAGE-C-TARGETS-18_DISPLACEMENT-SOLE-FAILURE-ON-53-OF-244-28DEC-agent.md): 18_displacement fails 206 of 244 and is the ONLY failing check on 53 documents (Google clean 30 -> 83 if cleared); no other check is the sole failure on even one document. 51 documents fail exactly two checks. 18_displacement is PARKED at 43 attempts (state skipped) and the second sub-agent found NO untried google-safe lever on the 53 (all construct families measured and refused; w:position is on google_safe IGNORED). classpick.py suggests 04_chars_missing (open lead). PENDING FIRST is still the live list: 133 rows, deferred, not blocking. Also open: the ratchet row for 51_field_values (kept, 2/243 moved, never ratcheted at corpus scale).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
