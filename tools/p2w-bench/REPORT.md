# Fixer report - 2027-01-01 21:02

```
# P2W Fixer - Run Report

**01 Jan 2027 · slot 21:02 → running IST · 32 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **47** |
| **Clean - every check offered, derived by truthnow.py** | **47** of 244 |
| Engine the count describes | 84eaae32edcc7944 |
| Age of that measurement | 620 min |
| Clean across **all** engines | **47** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **81** on the engine in the tree, **81** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9924** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **715** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **47** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **47** of those 47 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 9.2 h ago vs nothing re-measures it on a schedule |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (124 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.41%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **47** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 21:28 | **reverted** | None/None | attempt 122 (1 Jan): THE PRE-TABLE SPACER'S AUTO LINE ON THREE DRAWING-CARRYING SOLO-18 DOCUMENTS. The landed spacer-auto form (attempt 112/114) is scoped !w:drawing && !w:pict, so 44 of the 45 solo-18 documents never take it. Applied the same form as a post-pass to 303, 302 and 342 and measured all |

## Why nothing moved, in this run's own words

> Attempt 122 changed one thing - the pre-table spacer's exact line to the AUTO line that attempts
> 112/114 landed - on the three solo-18 documents that carry a w:drawing and therefore never take it.
> Measured in Google on all three, it moved the page exactly as the charge law predicts (med_dy
> 15.0 -> 9.5 and 12.6 -> 7.7 against a predicted -5.50 and -4.92 pt), and it cleared nothing:
> 0 documents gained a check, 342_packing_list LOST 59_shape_anchor in Google and LibreOffice. So it
> is reverted.
>
> The reason it cannot land is arithmetic, not scope: the spacer is about 5 pt of a 12-15 pt
> displacement. What is left after it is a staircase, one term per flow line - Google lays a line at
> FACE_EM x size (DejaVuSans 1.2153, DejaVuSerif 1.2000) while the engine's auto construct writes
> w:before = pitch - 1.15 x size - and no declared quantity in word/document.xml equals it. The
> construct that removes it exists (autoBoxFaceEm / boxExactExactEm) but is out of scope on these
> documents and returns 0 for DejaVuSerif. That is the next attempt, on 302 first.

### The run before this one said

> Stage C, class `18_displacement`, 115 attempts, no engine change this run.
>
> **What this run did.** Two sub-agents were deployed on the two leads HANDOFF.md still left open,
> and both closed them with numbers:
>
> 1. **417_rotate180_and_mirrored is not a reading-frame defect.** The docx emits each page's lines
> in the source's own reading order at the source's own pitch (cumulative `w:before + w:line`
> 62.00 / 102.00 / 120.00 / 138.00 pt against the source's 61.89 / 101.89 / 119.89 / 137.89 —
> a constant +0.11 pt). The 12.00 pt step per line is `1.1499 x 11 - 0.6485`: all eight
> paragraphs are written `w:line="13" w:lineRule="exact"` and Google ignores the hairline box,
> laying its own 1.1499 em Arial box per line. The sign flip is a second term — Google drops
> page 2's page-top `w:before="1227"` (61.35 pt). No construct: the box-exact arm was already
> measured on 417 (Google 41/42 unchanged, LO share@5 5.50 -> 13.06) and the page-top gap is
> unreachable in flow.
> 2. **334_patent_document's residue is the squeeze.** After attempt 111's phantom-shave correction
> it sits at -6.23 pt: solve 5644 tw, squeeze f 0.97146136 -> 5483 (161 tw = 8.05 pt), the auto
> box gives back 0.455 pt, page drift 1.38 pt. No construct changes those 161 tw without the
> page-sum model that attempt 74 refuted. The 041122 refusal is avoidable by a docx-visible
> scope and the scope buys nothing — 334 stays at -6.23 pt.
>
> **Why nothing landed.** No attempt was built, because neither reading produced a construct that
> changes a number: the class is dead on every lever the ledger holds (row pitch staircase, table
> spacer exact/auto line, face box, cell box, heading style, insideH->pBdr, the exact-line-box
> pass), and the two open leads are now closed with the arithmetic above. What would reopen the
> class is a construct that changes what **Google lays** for a body paragraph whose `w:line` is
> declared below Google's own face box — the box-exact arm exists but its document scope has been
> searched 20 predicates deep with no separator found.
>
> Google clean 47 of 244, LibreOffice clean 81 of 244, refused 0 and 0 on both renderers, the
> Stage B snapshot CLEAR, `.txt` at 243 of 244.

Accounts share 17% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2027-01-01 12:21** - 9.2 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-02` | which declared vertical charge in the docx explains  | 21:33 | - | - |
| `18_dB-02` | what accounts for the residual dy after the pre-tabl | 21:33 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 21:02 → running · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 45 |
| Longest silence | **19.3 min** — from 21:09:04, after `Stage C: reading handoff, choosing the 18_displacement construct` |
| Silences over 2 min | 2 |
| Time with no tool call | **21 min of 31 = 69%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **11 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **19 min** | `##############` |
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. Take the pitch-exact face box with BOTH DejaVu faces (1.2153 and 1.2000 - attempt 113 left DejaVuSerif out) under a scope that admits an anchored document, and measure it on 302_radiology_report FIRST (2 anchors, 30 of 33 runs out, worst/tol 7.06) - the cost to watch is that every paragraph top moves by (r_face - 1.15) x size against the anchored shapes, which is the 59_shape_anchor rock that killed attempts 112, 117 and 119. Do NOT re-run: the pre-table spacer auto line on drawing-carrying documents (this attempt, measured), the in-cell empty exact paragraph (r -0.128), the exact-line-box pass (linebox.py rewrites 0 paragraphs on 303/302/342 - their flow paragraphs are lineRule=auto).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
