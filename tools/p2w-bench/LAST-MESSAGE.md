# P2W Fixer - Run Report

**02 Jan 2027 · slot 23:00 → running IST · 1h 24m**

> **Stage C. Google clean 47 → 48 of 244, LibreOffice 81 of 244, refused 0 of 244 on both renderers, snapshot CLEAR.**
> Attempt 125 LANDED: the negative-shift pitch-exact face box under a 9 pt size cap — 334_patent_document is CLEAN in Google, 0 documents worse.

## The stage and the two refusal counts that decide it

| | |
|---|---:|
| Stage | **C** — new document fixing |
| Google refused (page count) | **0 of 244** |
| LibreOffice refused (page count) | **0 of 244** |
| Snapshot (the gate) | **CLEAR** — 68 frozen, 0 still open, 106 deferred |
| Google clean | **48 of 244** (was 47) |
| LibreOffice clean | **81 of 244** (was 81) |
| Class | 18_displacement (reopened this run, since classpick named it the only class that can pass the 56 ceiling) |

## Patches in hand, and which one landed

| # | what | outcome |
|---|---|---|
| 124 | two-sided `faceBoxShiftTw` (`Math.abs(...) >= 4`) — the DejaVuSans direction | **measured, then REVERTED** |
| 125 | the same, scoped: negative shift only when the document's tallest `w:sz` ≤ 9 pt | **LANDED** (commit c27ea517d, engine 67b6838169db6e7a) |

**Attempt 124** (engine accb05f18911e9a9): 10 of 244 word/document.xml moved, all 10 measured in Google and LibreOffice. Google clean 47 → 48 (334 cleared, n_out 2 → 0) but the pixel table deepened the debt on four documents — 302_radiology_report 1.75 → 6.44 (share5 0.00 → 6.44, it was pixel-perfect), 315 5.71 → 6.11, 340 27.67 → 27.69, 350 58.84 → 63.81 — and 302 lost its LibreOffice clean. `regress.py --stamp --only docx` refused; reverted under OWNERSHIP 4d (engine, corpus and benchmarks restored, `regress.py --check` PASS).

**Attempt 125** (engine 67b6838169db6e7a): the sub-agent census of the 10 moved documents found one docx-visible bound that admits 334 and excludes all four losers — tallest written `w:sz` ≤ 9 pt (334: 9.0; losers 12/14/11/10). `faceBoxNegOk = autoBoxFaceDocOk && tallestWrittenPt ≤ 9 pt`; `faceBoxOn = … && (shift ≥ 4 || (faceBoxNegOk && shift ≤ −4))`. 3 of 244 word/document.xml moved: 334_patent_document, 382_architecture_diagram, 394_map_with_legend, all three measured in Google and LibreOffice (release p2w-att125-faceboxneg9-01jan, suffix att125neg9): 334 Google 42/42 CLEAN; 382 and 394 unchanged in checks and in share@5. docx table rescored 243/243 on the tree engine, rank.py published, `regress.py --stamp --only docx` — no document joined or deepened the debt, `regress.py --check` PASS, txt gate PASS.

## Rows closed, attempts, and what remains

- Attempts this run: **2** on `18_displacement` (124 reverted, 125 kept). No Stage B frozen row was open (snapshot CLEAR).
- Documents moved: 13 word/document.xml builds measured (10 for 124, 3 for 125); one document became clean (334_patent_document).
- Sub-agents: **2**, both reading questions, neither edited the engine. (A) the attempt-124 predicate census — 58 docx-visible features, 5090 admission sets; found the ≤9 pt bound and proved no predicate on the construct's own terms separates the losers (315 worse and 363 better received the identical change). (B) whether one `w:spacing` triple can be pitch-exact for both readers — no: under `auto` the charges are equal only at L=0, under `exact` only at 9.87654 pt (not a half point); the closest is `atLeast` with `w:line ≈ 230` at 10 pt, 0.006 pt/line short in Google instead of 0.0509 em.
- Remains: 196 documents still fail at least one check in Google; 44 of them are one check from clean. The 9 pt cap is an empirical scope, not a proof — the next run should look for the structural reason 302 (0.00 → 6.44) and 350 pay the LO lift while 334 does not.



## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **48** |
| **Clean - every check offered, derived by truthnow.py** | **48** of 244 |
| Engine the count describes | 67b6838169db6e7a |
| Age of that measurement | 6 min |
| Clean across **all** engines | **48** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **81** on the engine in the tree, **81** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9925** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **714** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **48** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **48** of those 48 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 12.1 h ago vs nothing re-measures it on a schedule; subagents: 2 deployed vs no FINDINGS filename carries 18_dB-lolift-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (127 h ago) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.40%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **48** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 00:21 | **kept** | None/None | attempt 125 (1 Jan, this run): THE NEGATIVE-SHIFT FACE BOX UNDER A 9 PT SIZE CAP - LANDED. Attempt 124 (two-sided faceBoxShiftTw) cleared 334 in Google but deepened the pixel debt on 302/315/340/350 and was reverted. Sub-agent census of the 10 moved documents found one docx-visible bound that separa |
| 23:50 | **reverted** | None/None | attempt 124 (1 Jan, this run): THE TWO-SIDED PITCH-EXACT FACE BOX. faceBoxOn's one-sided faceBoxShiftTw >= 4 can never admit a face whose Google box is larger than HEAD's 1.15 em (DejaVuSans 1.215, shift -11 tw at 8.5 pt); made it Math.abs(...) >= 4 at both call sites. Engine accb05f18911e9a9, 244/2 |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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

## The txt

| | |
|:--|:--|
| Measured | **2027-01-01 12:21** - 12.1 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-predicate-02` | does any docx-visible predicate separate attempt 124 | 00:23 | 00:24 | 1 min |
| `18_dB-lolift-01` | is there a w:spacing triple that is pitch-exact for  | 00:24 | 00:24 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 23:00 → running · 1h 24m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 125 |
| Longest silence | **21.9 min** — from 23:49:52, after `pending.py: reading the pending gate` |
| Silences over 2 min | 7 |
| Time with no tool call | **52 min of 83 = 63%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `##` |
| build - compiling the engine | **17 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **53 min** | `###############` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `stage C, reopening 18_displacement, prepping pod`
- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 221 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 105 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. Take the pitch-exact face box with BOTH DejaVu faces (1.2153 and 1.2000 - attempt 113 left DejaVuSerif out) under a scope that admits an anchored document, and measure it on 302_radiology_report FIRST (2 anchors, 30 of 33 runs out, worst/tol 7.06) - the cost to watch is that every paragraph top moves by (r_face - 1.15) x size against the anchored shapes, which is the 59_shape_anchor rock that killed attempts 112, 117 and 119. Do NOT re-run: the pre-table spacer auto line on drawing-carrying documents (this attempt, measured), the in-cell empty exact paragraph (r -0.128), the exact-line-box pass (linebox.py rewrites 0 paragraphs on 303/302/342 - their flow paragraphs are lineRule=auto).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
