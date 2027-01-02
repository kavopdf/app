# Fixer report - 2027-01-02 19:55

```
# P2W Fixer - Run Report

**02 Jan 2027 · slot 19:55 → running IST · 49 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **49** |
| **Clean - every check offered, derived by truthnow.py** | **49** of 244 |
| Engine the count describes | 2b499e4bd64c16df |
| Age of that measurement | 316 min |
| Clean across **all** engines | **49** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **81** on the engine in the tree, **81** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **43** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9926** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **713** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **49** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **49** of those 49 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 6.4 h ago vs nothing re-measures it on a schedule; subagents: 2 deployed vs no FINDINGS filename carries 18_ddejavu-face-, 18_dacquisition- - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (148 h ago) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.38%** — mean 6.71 → 14.26 |
| Regressions | **147** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **49** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 20:29 | **reverted** | 0/None | attempt 144 (2 Jan, fixer 19:51): DIAGNOSIS ONLY, two sub-agent measurements, no engine change built. (A) DejaVuSans Google face box: the engine's table value 1.215 em is RIGHT and attempt 123's 1.2946 em is wrong. Measured from the stored verdicts with an adjacent-paragraph estimator (dy(b)-dy(a) = |
| 20:43 | **reverted** | 0/None | attempt 145 (2 Jan, fixer 19:51): THE PITCH-EXACT FACE BOX ADMITTED ON AN EXACT-LINE-DOMINATED DOCUMENT (-Dp2w.faceboxAllDocs=1: autoBoxFaceDocOk = tallest<=18 && (autoDominant // flag)). Sub-agent acquisition-point measured that the face box is off on 41 of the 43 solo-18 because autoDominant() is  |

## Why nothing moved, in this run's own words

> Stage C, class `18_displacement`. Google 49 of 244 clean, LibreOffice 81 of 244, page-count refusals 0 on both, snapshot CLEAR, .txt 243 of 244. No engine change was built this run: two sub-agents were sent to two measured questions and both came back with a refutation and a ceiling, so there was nothing to build.
>
> **The class is at its measured ceiling and this run closed two more of its doors.**
>
> Sub-agent A refuted the one constant that looked actionable. Attempt 123 had reported the residual per-line box on 342_packing_list as 1.2946 em "against DejaVuSans's 1.2153 em the face table carries", which would have made the engine's face table wrong and one constant change the lever. Measured properly — from the stored verdicts, with an adjacent-paragraph estimator that solves r_face out of dy(b) − dy(a) = w:before(b) + box(b) − source pitch, admitted only where the two paragraphs are adjacent, single-face, single-size and both in the stored out_runs — the table is right: **DejaVuSans 1.2153 em, n = 15 pairs over 6 documents, sd 0.0008, 95 % CI [1.2149, 1.2157]**. The estimator's control reproduces the rest of the accepted table to four decimals (TNR 1.1499, Arial 1.1500, Courier New 1.1329, DejaVuSerif 1.1997). 1.2946 was a block total on a 31 Dec build contaminated by an exact spacer's +3.03 pt over-charge. The counterfactual build (1.215 → 1.2946) moves 22 of 244 word/document.xml, 4 of the 43 solo-18 — **not built, the constant is refuted**.
>
> Sub-agent B localised the +10..+20 pt offset the class has never attributed. It does **not** cluster on one element: 23 of the 43 solo-18 acquire it at an empty `w:lineRule="exact"` spacer (mean excess +4.75 pt), **16 at a text paragraph with `w:lineRule="auto"` (mean +0.48 pt per paragraph, accumulated — the 1.15 em the engine subtracts from `w:before` against the 1.2153 em Google lays)**, 1 at an exact-line text paragraph, 1 at a `w:trHeight` row, 2 with no crossing in the model. The declared-flow model reproduces the stored out_runs dy to a median |residual| of 2.92 pt over 42 documents. The spacer construct's ceiling is **1 of 43** — zeroing it everywhere leaves only `table-with-no-header-row` with no out-of-tolerance text — which matches the 02 Jan ceiling analysis and closes the spacer arm that attempts 112/114/119/120/122/131 spent.
>
> **What that leaves for the next run.** The 16 auto-line acquisitions are the one unattributed term with a named mechanism: the face box (`autoBoxFaceEm`) is gated by `faceBoxOn = autoBoxFaceDocOk && pitchExact && ctx.prevPitchExact && (shift >= 4 || (faceBoxNegOk && shift <= -4))`, and `faceBoxNegOk` requires `tallestWrittenPt <= FACEBOX_NEG_MAX_PT` (9 pt, attempt 125). On a document whose tallest written size is above 9 pt the DejaVuSans negative shift (−9 tw at 7.2 pt) is switched off and the +0.48 pt/paragraph accumulates. Widening that cap was **not** measured this run and is the construct to take next.
>
> **Attempt 145 — the construct sub-agent B named, built and measured, and it is a loss.** Sub-agent B's 16 auto-line acquisitions have a mechanism already in the engine: the pitch-exact face box (`autoBoxFaceEm`, attempt 95/104/113) writes the reader's own line box into `w:before` instead of the 1.15 em guess, and it is gated by `autoBoxFaceDocOk = tallest <= 18 && autoDominant(documentXml)`. Counted off the built corpus, **`autoDominant` is false on 41 of the 43 solo-18 documents** — the class is the exact-line-spaced table-row family, so the engine's only pitch-exact mechanism for the auto branch is switched off on exactly the documents the class is about (autoBoxFaceDocOk true on 2 of 43). I opened the gate behind `-Dp2w.faceboxAllDocs=1`, built engine `e517ce593c09243b`, converted 244 of 244, **31 of 244 `word/document.xml` moved**, and measured all 31 in Google and LibreOffice (release `p2w-att145-facebox-alldocs-02jan`, suffix `att145fb2`, 31 of 31 scored, 0 refused).
>
> Result: **0 documents gained a check, 2 lost one** (`balance-sheet-and-profit-loss` 46 → 45 and `landscape-page-inside-portrait-document` 46 → 45, both `44_header_footer`). `med_dy` moved a median **+0.3 pt** and the wrong way on 19 of 31; `n_out` unchanged on 20 of 31. The face box is the right size for Google — sub-agent A confirmed DejaVuSans 1.2153 em — but the offset it removes is 0.48 pt at one paragraph on a page-wide 15 pt shift, so no verdict moves. Reverted: engine back to HEAD, corpus reconverted to the byte (0 of 244 differ), both stores restored, `regress.py --check` PASS.

## The txt

| | |
|:--|:--|
| Measured | **2027-01-02 14:21** - 6.4 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_ddejavu-face-box-01` | is the DejaVuSans Google face box 1.215 em or 1.2946 | 20:31 | 20:31 | not recorded |
| `18_dacquisition-point-01` | where is the +10..+20 pt offset acquired on the 43 s | 20:31 | 20:31 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 19:55 → running · 49 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 56 |
| Longest silence | **27.7 min** — from 20:00:52, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **39 min of 48 = 81%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `####` |
| fix - diagnose and change the engine | **38 min** | `#################` |
| record - attempt, handoff, class rows | **2 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 104 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. 18_displacement: the LibreOffice leg is now measured and the rung is its carrier. A rung change that keeps script-tamil-01's 25_invisible_text is the open question - do NOT re-take attempt 123 unchanged. Do NOT extend attempt 138 to other tables (measured: same 4 documents). The 43 solo-18 Google documents have a measured compensation ceiling of 2 of 44 (73_marksheet landed, 303_discharge_summary left).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
