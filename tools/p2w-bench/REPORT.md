# Fixer report - 2027-01-01 21:59

```
# P2W Fixer - Run Report

**01 Jan 2027 · slot 21:59 → running IST · 37 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **47** |
| **Clean - every check offered, derived by truthnow.py** | **47** of 244 |
| Engine the count describes | 84eaae32edcc7944 |
| Age of that measurement | 683 min |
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
| **Self-check** | **2 disagreement(s)** - .txt age: measured 10.3 h ago vs nothing re-measures it on a schedule; subagents: 2 deployed vs no FINDINGS filename carries 18_dA-342offset-, 18_dB-stairguard - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (125 h ago) |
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
| 22:33 | **reverted** | None/None | attempt 123 (1 Jan, this run): DIAGNOSIS, two sub-agent readings, no engine change. (A) 342_packing_list's 11.28 pt offset at the table header row decomposed to 0.01 pt: six flow paragraphs above the table +7.47, the w:line=47 exact spacer +3.03, the header cell's own baseline offset inside the row  |

## Why nothing moved, in this run's own words

> Stage C, class `18_displacement`. Google refused 0 of 244, LibreOffice refused 0 of 244, `snapshot.py`
> CLEAR, Google clean 47 of 244 / LibreOffice 81. The gate hands out `18_displacement` - dead by the
> ledger (117 recorded attempts) but the only class in the .docx half with a document its check alone
> can finish: 188 documents fail it, 45 fail nothing else.
>
> **What this run did.** No engine change. Attempt 123 is a diagnosis: two sub-agents, both landed, both
> committed under FINDINGS.
>
> **What the sub-agents found.**
>
> `342_packing_list`'s 11.28 pt offset at the table header row decomposes to 0.01 pt: the six flow
> paragraphs above the table **+7.47**, the `w:line="47" w:lineRule="exact"` spacer **+3.03**, the
> header cell's own baseline offset inside its row **+0.78**, page top margin **0.00**. The 5.66 pt step
> from the header row to row 1 is **+0.50** (trHeight 320 tw -> laid 330 tw, the 15-twip bucket, the same
> +0.50 every row carries) **plus 5.16 pt**, because the bold 7 pt header run content-drives that row to
> 21.66 pt against the 16.5 pt its declaration lays. The face-box term the engine's table carries
> (1.2153 em) is only 3.35 pt of the 7.47: the residual is a substituted-face **line box of 1.2946 em
> per line with ascent 1.054 em**, against DejaVuSans's 0.943 em ascent - a number no table the writer
> reads carries.
>
> And a **docx-visible guard for the staircase rung exists**: every `w:tr` with `w:trHeight hRule="atLeast"`
> must declare more than its own tallest `w:tc` cell content height (`slack_min > 0`). 88 of 244 documents
> admitted; it excludes **both** attempt-106 losers (`eway-bill`, `purchase-order`, both slack 0) and
> keeps **both** gainers (`bank-statement-5-pages` slack 156, `table-across-page-break-repeated-header`
> slack 116). 2956 candidate predicates were swept and 21 features cannot separate at any cut - drawings
> and anchors, `w:pict`, tallest `w:sz`, `lineRule` auto vs exact, the `w:trHeight` values, table and row
> counts, `cantSplit`.
>
> **Why it was not built.** The guard is a 2-positive / 2-negative separation and has never been measured
> in Google; attempt 106 gained 2 checks and **0 documents clean** even with its two losses excluded. So
> the arm buys progress inside a class and needs its own full-corpus Google + LibreOffice leg to be
> honest about that. Building it is the next run's first job, and the guard is the part that has never
> been tried.

### The run before this one said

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

Accounts share 18% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2027-01-01 12:21** - 10.3 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-342offset-01` | where does the 11.28 pt offset at 342_packing_list's | 22:35 | 22:35 | not recorded |
| `18_dB-stairguard-01` | is there a docx-visible predicate that admits the st | 22:35 | 22:35 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 21:59 → running · 37 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 49 |
| Longest silence | **27.6 min** — from 22:04:30, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **27 min of 36 = 76%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **27 min** | `#################` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 7 min, last heartbeat`
- `two sub-agents landed; about to build the staircase-rung guard`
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
