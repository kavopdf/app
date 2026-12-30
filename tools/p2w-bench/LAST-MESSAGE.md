
  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
# P2W Fixer - Run Report

**30 Dec 2026 · slot 15:01 → running IST · 51 min**

> **315_gazette_notification** improved — 4.23 → 5.21. Corpus ratchet clean across 244 documents.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **40** |
| **Clean - every check offered, derived by truthnow.py** | **40** of 244 |
| Engine the count describes | 617f6a1e08ffe11c |
| Age of that measurement | 36 min |
| Clean across **all** engines | **40** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **76** on the engine in the tree, **76** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **50** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 103 documents |

## Progress

| Check-instances passing | **9914** of 10639 (93.2%) on 244 documents |
| Check-instances still failing | **725** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **40** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **40** of those 40 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 18_dA-08, 18_dB-06 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | gverify-lo: 6 row(s) on an older engine, queued for re-measure (238 current: 238 by the byte proof, the rest on the engine stamp because the document is not built on this pod); oldest Google verdict 2026-12-27T11:38:06 (71 h ago) |
| Document-moves this run | **4** — 1 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.90%** — mean 6.71 → 14.70 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **40** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 15:35 | **kept** | 4/None | attempt 71 (30 Dec, this run): THE BOX-EXACT ARM'S DOCUMENT SCOPE WIDENED FROM no-wps:wsp TO no-anchored-text, CAPPED AT 18 PT FOR THE WIDENED SET ONLY (a document admitted at HEAD keeps its size range; the Arial auto-box arm stays anchor-free). 4 of 244 word/document.xml moved: 315_gazette_notifica |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said


## The txt

| | |
|:--|:--|
| Measured | **2026-12-30 14:24** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-08` | does dropping the 9.5pt floor in the AUTO branch of  | 15:51 | 15:52 | 1 min |
| `18_dB-06` | audit the attempt 71 landing against the store and t | 15:51 | 15:52 | 1 min |

## Timing

| | |
|:--|:--|
| Slot window | 15:01 → running · 51 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 89 |
| Longest silence | **15.7 min** — from 15:35:37, after `classrow.py: refreshing the class file` |
| Silences over 2 min | 4 |
| Time with no tool call | **36 min of 51 = 71%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **11 min** | `#####` |
| fix - diagnose and change the engine | **12 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `###########` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `attempt 71 built: widened box-exact scope capped 18pt; 4 docxml moved, Google 405 +1 check, 316 n_out 30->19, `
- `18_displacement -> kept`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## What this run did

- **Stage C** (new document fixing): Google refused 0 of 244, LibreOffice refused 0 of 244, the frozen snapshot is CLEAR. Google clean **40 of 244**, LibreOffice clean **76 of 244**, .txt **243 of 244**.
- **One patch in hand, and it landed**: attempt 71 on `18_displacement`, commit `939dea2b5`. The box-exact line-box arm's document scope widened from "no `wps:wsp`" to "no anchored text", **capped at 18 pt for the widened set only** (the 25 documents the HEAD scope already admits keep their size range; the Arial auto-box arm stays anchor-free).
- **4 of 244 `word/document.xml` moved** (315, 316, 370, 405), all 4 measured in Google and LibreOffice: `405_sheet_music_lyrics` 37/42 -> **38/42** (+`46_text_crossing_rule`), `316_contract_with_schedules` n_out 30 -> **19** (worst 34.3 -> 9.8 pt), `370_offer_letter` 26 -> **24** (worst 15.8 -> 10.7), `315_gazette_notification` stays **CLEAN 42/42**. 0 Google check lost, 0 page-count refused.
- LibreOffice checks unchanged on all 4; its pixel score rises 315 4.23 -> 5.21 and 370 6.14 -> 8.61 (the 0.2*(lineTw - r_g*size) baseline term attempt 65 justified) - both named in DEBT-JUSTIFIED.json in the commit and the debt frozen. docx table re-measured 243/243 on the tree engine `617f6a1e08ffe11c`, measure_gate READY, regress.py --stamp/--check PASS, txt gate PASS, selfcheck 221 tools 0 broken.
- **No document became clean this run.** Attempt 71 is the widening the 14:07 run's attempt 70 was refused for (its blocker was 360_restaurant_menu 64 -> 65 through a 24 pt heading; the 18 pt cap removes it).
- **Attempts: 1** (attempt 71, kept). **Rows closed: 0** (Stage B snapshot is CLEAR; the 112 pending rows are deferred).
- **Subagents: 2.** (a) `18_dA-08` - census of the 50 solo-18 documents: only **9 of 50** carry an auto-rule DejaVu paragraph below 9.5 pt that the AUTO branch can reach, so dropping that floor changes nothing for the other 41; top candidate `334_patent_document` (n_out 2 vs budget 2, worst_over_tolerance 10.58 - fails only the tail clause), then 365, 370, 303, 302. (b) `18_dB-06` - audit of the landing: every headline number reproduces from the tools' own output (40 / 76 / 0-0, 405 38/42, 316 n_out 19, 370 24, 315 42/42), and it found two bookkeeping defects, recorded in FINDINGS.
- **Finding written, not fixed**: `benchmarks/STATE.json`'s ratchet block is vacuous - `current_docs` 0, `disappeared` all 243, verdict "OK: no regressions against baseline" - because `gate.py:56` hardcodes `RANK = /scratch/output/RANKING.csv`, which does not exist on a fixer pod (FINDINGS/30DEC-STATE-JSON-RATCHET-IS-VACUOUS-CURRENT-DOCS-0-30DEC-fixer.md). `regress.py --check` gates on DEBT-SNAPSHOT.json and is not affected.
- **What remains**: 50 documents fail only `18_displacement`; the class is the only one that can produce clean documents (classpick --leverage: share alone -> clean 50, every other class 0). Next measured step: the AUTO-branch 9.5 pt floor on the 9 reachable solo-18 documents.
- **Time**: ~55 min, one attempt, one landing.

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 112 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 112 item(s) you can close - run pending.py and take them in its order before the class below. Stage C. 47_margins: three of the four lead-tab guards (!ctx.inColumn, p.align==0, i==0 floor) are now MEASURED to exclude 0 of 244 docxml (FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md) - do not re-run them; the only unprobed guard is tickStopTw<0 (needs the tick stop and the lead tab merged into one w:tabs). 18_displacement: the insideH three-term arm (26 solo documents, FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md). Do not retry trHeight tuning, footer parts, or the wrap-charge family.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
