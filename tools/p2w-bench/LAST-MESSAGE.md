# P2W Fixer - Run Report

**31 Dec 2026 · slot 15:55 → 16:51 IST · 55 min**


## Stage

| | |
|:--|:--|
| Stage | **C - new document fixing** (refusals zero on both renderers, gate snapshot CLEAR: 68 frozen, 0 still open, 107 deferred) |
| Google refused (page count) | **0** of 244 |
| LibreOffice refused (page count) | **0** of 244 |
| Google clean, every applicable check | **45** of 244 |
| LibreOffice clean | **79** of 244 |
| .txt clean | **243** of 244 |
| Patches in hand / landed | **0 / 0** - attempt 98 was built, converted (244/244), measured in Google on all 125 moved documents, and **reverted** (clean 45 -> 44 if landed) |
| Rows closed | 0 frozen rows owed (snapshot CLEAR); 0 pending rows worked - the gate ranks `18_displacement` first |
| Attempts this run | 1 - `18_displacement`, attempt 98, reverted, 125 of 244 moved, 2 completed (clean), 3 lost clean |
| Sub-agents | 2 - A: scaled `w:line` advance law (fits 0.1842*box_prev + 0.8157*box_this, k=0.8157 not 0.8); B: gain/loss predicate (k = -med_dy/shortfall, 0<k<=42 separates 16/16) |
| What remains | 199 documents not clean in Google; 47 one check from clean, all `18_displacement` |
| Run took | 55 min (15:55 -> 16:51 IST) |

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **45** |
| **Clean - every check offered, derived by truthnow.py** | **45** of 244 |
| Engine the count describes | 7e2fef3ec862abd5 |
| Age of that measurement | 261 min |
| Clean across **all** engines | **45** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **79** on the engine in the tree, **79** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9922** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **717** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **45** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **45** of those 45 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (96 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-114.18%** — mean 6.71 → 14.38 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **45** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 16:37 | **reverted** | 5/None | attempt 98 (31 Dec, this run): the attempt-95 face box widened to every paragraph WITH the previous line's Google box (0.2*box_prev + 0.8*box_this) - measured on a synthetic Google probe (release p2w-probe-linebox-31dec): the auto line box is exactly 1.1499 em of the written w:sz at every size 7-20  |

## Why nothing moved, in this run's own words

> Stage C is open (Google refused 0 of 244, LibreOffice refused 0 of 244, snapshot CLEAR), so the slot
> went to the class the gate ranks first: `18_displacement` (190 documents, 47 one check from clean).
>
> **What was measured first.** A synthetic Google probe (release `p2w-probe-linebox-31dec`) settles the
> question the 15:00 run left open. Google's `w:lineRule="auto"` line box is exactly **1.1499 em of the
> written `w:sz`** at every size from 7 to 20 pt, for Times New Roman and Arial, linear, with no 0.1 pt
> quantisation; `w:before` is additive. So the previous finding's "the box looks quantised to a 0.1 pt
> grid" is REFUTED, and attempt 95's box constant is right. The same probe measures the advance from a
> line of one size to the next: `0.2*box_prev + 0.8*box_this`, to 0.03 pt. (Sub-agent A then measured
> the same law for scaled `w:line` values and fitted the true split at 0.1842/0.8157 — Google's
> baseline sits at 0.8157 of its auto box, not 0.8.)
>
> **What was built.** Attempt 98: the attempt-95/97 face box widened to every paragraph AND weighted by
> the previous line's Google box (`boxTw = round(0.2*prevBox + 0.8*boxThis)`), with `prevBox` carried
> from the last auto paragraph written. Engine `b60dd8c7790a41cc`, 244/244 converted, **125 of 244
> `word/document.xml` moved**, all 125 rendered in Google (release `p2w-att98-prevbox-31dec`, suffixes
> `att98prev`..`att98h`).
>
> **What it measured.** 5 improved, **2 gained CLEAN** (`61_two_col_abstract_spanning` 41->42,
> `annual-review-2col-uneven-columns` 41->42) but **3 LOST CLEAN** (`70_magazine_drop_cap_photo_caption`
> 42->41 with med_dy 0.7 -> 9.6, `checkbox-mixed-07`, `legal-pleading-us-01`) and 8 more lost a check.
> Clean **45 -> 44** if landed. Reverted; engine, corpus and store are back at HEAD `7e2fef3ec862abd5`;
> `regress.py --check` PASS.
>
> **Why it fails.** The weighted term is an extrapolation: the probe measured 0.2/0.8 only for
> `w:line=240` on both lines. In 70 the previous line is the 34 pt drop cap written `w:line="60"` and
> the body follows a floored `w:line="208"` line; weighting by those scaled boxes moved the page +9.6 pt
> where attempt 97 had moved it +3.6. And both attempts gain and lose the same kind of document: they
> gain two-column abstracts whose engine pitch is exact at HEAD and whose Google advance is short by
> the half-point floor, and lose documents whose HEAD advance already cancelled an engine pitch that
> overshoots by the same amount. Sub-agent B tested that on the store: no docx-visible feature
> separates them, but `k = -med_dy / (per-line shortfall)` does, 16/16 with the threshold between 41.8
> and 51.5 lines. The box is not the discriminating variable; whether the engine's own pitch model
> equals the page's pitch is.
>
> **Stage D.** `selfcheck.py`: 221 tools, 221 parse clean, 0 broken; nothing in the pipeline was
> repaired because nothing was broken.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-31 13:26** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-02` | does the 0.2*box_prev+0.8*box_this advance law hold  | 16:49 | - | - |
| `18_dB-02` | does any docx/store-visible predicate separate the 5 | 16:49 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 15:55 → 16:51 · 55 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 93 |
| Longest silence | **14.1 min** — from 16:16:48, after `corpus-slice: 73 of 73 converted` |
| Silences over 2 min | 5 |
| Time with no tool call | **38 min of 55 = 69%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `###` |
| build - compiling the engine | **14 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **33 min** | `#############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 107 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 107 item(s) you can close - run pending.py and take them in its order before the class below. 18_displacement: measure Google's TNR line box per w:sz (synthetic probe at sz 16/17/18/19/20) - attempt 97 (widening attempt 95's face box to all paragraphs) gained 61 but lost 70 and 3 others because the 1.1499em box over-corrects at w:sz=18; the box looks quantised to a 0.1pt grid (8.5->9.8, 9.0->10.5)

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
