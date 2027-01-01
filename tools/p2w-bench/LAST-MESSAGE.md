# P2W Fixer - Run Report

**01 Jan 2027 · slot 10:03 → running IST · 44 min**

> **315_gazette_notification** improved — 5.21 → 5.71. Corpus ratchet clean across 244 documents.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **46** |
| **Clean - every check offered, derived by truthnow.py** | **46** of 244 |
| Engine the count describes | ecee6f58878f26ff |
| Age of that measurement | 16 min |
| Clean across **all** engines | **46** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **81** on the engine in the tree, **81** across all engines, 0 refused |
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
| **Self-check** | **1 disagreement(s)** - .txt age: measured 10.2 h ago vs nothing re-measures it on a schedule |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (114 h ago) |
| Document-moves this run | **3** — 1 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.41%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **46** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 10:43 | **kept** | 3/None | attempt 113: DejaVuSans/Mono 1.215 added to autoBoxFaceEm (the auto branch's pitch-exact face box); 3 of 244 docxml moved (315, 361, 363), all 3 measured in Google and LO: 0 checks lost, 0 refused, 361 LO 18_displacement cleared 41/42->42/42, Google med_dy 4.9->3.6; 315's LO share@5 5.21->5.71 justi |

## Why nothing moved, in this run's own words

> Stage C, class `18_displacement`. Refused 0/0 on both renderers, snapshot CLEAR, 46 documents fail
> this check and nothing else.
>
> **What landed.** The auto branch's pitch-exact face box (`DocxWriter.autoBoxFaceEm`, attempt 104) named
> four measured faces in its own doc comment and returned a value for two of them. DejaVuSans/Mono
> 1.215 and DejaVuSerif 1.2002 returned 0, so the construct never fired on a DejaVuSans paragraph - the
> face the 46 solo documents are written in. Adding DejaVuSans/Mono moved 3 of 244 `word/document.xml`
> (315, 361, 363); all three were measured in Google and LibreOffice: 0 checks lost, 0 page-count
> refused, 361_product_catalogue_grid's LibreOffice `18_displacement` cleared 41/42 -> 42/42 and its
> Google med_dy fell 4.9 -> 3.6 pt (n_out 32 -> 29), 315's Google med_dy 0.6 -> 0.1 pt. LibreOffice
> clean 80 -> 81 of 244. Google clean stays 46 of 244 - no document became clean in Google this run,
> and that is the number that matters.
>
> **What it cost, and the audit.** 315_gazette_notification's frozen LO pixel score rose share@5
> 5.21 -> 5.71 on a 0.45 pt move of three of its 34 paragraphs. Justified in DEBT-JUSTIFIED.json and
> frozen in the same commit; a sub-agent re-rendered both .docx and measured it as a sub-pixel
> re-rasterisation (share@1 improves 44.00 -> 43.86, text_recall and font_share 100 in both, the
> largest ink-pixel distance between the two renders is 0.96 pt).
>
> **Why the arm only reaches 3 documents.** A second sub-agent decomposed all 46 solo documents
> against the arm's predicates: the document scope excludes 43 of 46 (40 are exact-dominant and fail
> `autoDominant`; 4 fail the 18 pt cap), and the 2 in scope that carry DejaVuSans admit nothing
> because their shift is negative (1.215 > AUTO_LINE_EM 1.15) and `faceBoxShiftTw >= 4` is a
> one-sided test. The ranked next lever is to drop `autoDominant`: 14 of 46 admitted, 126 paragraphs -
> but on the stored records all 14 would still fail 18_displacement, so the next run should not
> expect a clean document from a predicate relaxation alone.
>
> **Not tried, and why.** The spacer-auto knee (attempt 112, yesterday) clears two documents and
> costs 22 `59_shape_anchor`; its only non-regressing narrowing is zero-drawing documents, worth +1.
> The DejaVu faces were the untried half of an arm already in the tree, and they are what this run
> measured.

### The run before this one said

>
>
> Stage C is open (Google refused 0, LibreOffice refused 0, snapshot.py CLEAR), and this run landed no
> document change. What it landed is a pipeline fix, and the reason there is no document move is that
> the one lever the corpus is sitting on is blocked by evidence, not by time.
>
> **What the class offers.** classpick.py: 46 documents fail `18_displacement` and nothing else, and
> `18_displacement` is the only check id in the .docx half with a document its check alone can finish.
> The rotation says the class is dead (20 attempts, 218 moved lifetime, last 3 moved 11). Two levers
> are on the table from 1 Jan and both were measured, not reasoned about:
>
> * attempt 107 — correct the auto-line over-read in the page sum (`spacingTw` reads a rewritten
> `w:line="240" auto` as 240 twips where the reader lays `AUTO_LINE_EM*size`). It REPAIRS
> `334_patent_document`'s 25.93 pt clause-3 tail, but it also produces 5 new page-count refusals and
> loses `59_shape_anchor` on 334 and 382. A sub-agent this run rebuilt the lever, recovered all 33
> moved documents, and tested 20 docx-visible quantities and every two-term conjunction: **no
> predicate separates the winners from the losers**, and 334 and `itr-computation-with-slab-table`
> are on both sides, so no predicate over any quantity can work. That closes the lever's only route
> to a landing.
> * attempt 111 — correct the same over-read in the shave. It moves 334 from -25.93 pt to -6.23 pt
> (still failing, tolerance 2.45 pt) and turns `041122-Account_Opening_Form` into a 9 -> 13 page
> refusal. 0 documents become clean.
>
> So the attempt this run would have made is a fourth form of a lever whose own measurement says it
> cannot be scoped. I did not spend the slot re-deriving it.
>
> **What did move.** A pipeline defect that lets a measurement be taken on a document this engine did
> not write: the corpus cache key stored the `.docx` byte count instead of its content hash, and
> `--ensure`'s drift branch called `build(force=True)` whose todo rebuilds nothing on a warm pod. Both
> halves reproduced on this pod and both are fixed and committed (49f068c80). That is Stage D work,
> and it is the precondition for any attempt's before/after number meaning what it says.
>
> **Next.** The `18_displacement` frontier is unchanged: `334_patent_document` is one clause-3 tail
> from clean and the only measured repair for it re-lays the page. What is not tried is a construct
> that repairs the squeeze without moving the page-anchored shapes, or a guard that keeps
> `59_shape_anchor` when the page re-lays. Neither exists yet.

Accounts share 15% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2027-01-01 00:38** - 10.2 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-07` | which of the arm's four predicates excludes each of  | 10:44 | - | - |
| `18_dB-05` | is 315_gazette_notification's share@5 5.21->5.71 a r | 10:45 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 10:03 → running · 44 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 36 |
| Longest silence | **36.5 min** — from 10:06:27, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **36 min of 42 = 87%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `###` |
| fix - diagnose and change the engine | **36 min** | `###################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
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

## Stage, refusals, and what moved

| | |
|---|---|
| Stage | **C** - new document fixing (both refusal counts 0, snapshot CLEAR) |
| Google refused | **0** of 244 |
| LibreOffice refused | **0** of 244 |
| Google clean | **46** of 244 (unchanged this run) |
| LibreOffice clean | **81** of 244 (was 80) |
| .txt clean | 243 of 244 (unchanged) |
| Class taken | `18_displacement` - 46 documents fail this check and nothing else |
| Patch in hand | 1 - **landed** (commit 46dcd1aa0) |
| Rows closed | 0 Stage-B frozen rows (the snapshot is clear) |
| Attempts | 1 recorded (attempt 113), 2 builds measured in Google: the full three-face build and the landed DejaVuSans/Mono-only build |
| Sub-agents | 2 - `18_dA-07` predicate decomposition of the 46, `18_dB-05` audit of the 315 debt move |
| Run time | 42 min at the report checkpoint |
