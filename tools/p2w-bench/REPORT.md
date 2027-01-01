# Fixer report - 2027-01-01 09:13

```
# P2W Fixer - Run Report

**01 Jan 2027 · slot 09:13 → running IST · 43 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **46** |
| **Clean - every check offered, derived by truthnow.py** | **46** of 244 |
| Engine the count describes | 0bb317f05f7da4c8 |
| Age of that measurement | 635 min |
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
| **Self-check** | **2 disagreement(s)** - .txt age: measured 9.3 h ago vs nothing re-measures it on a schedule; subagents: 2 deployed vs no FINDINGS filename carries 18_dA-predicate-, pipeconvert-cach - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (113 h ago) |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.38%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **46** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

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
>   `w:line="240" auto` as 240 twips where the reader lays `AUTO_LINE_EM*size`). It REPAIRS
>   `334_patent_document`'s 25.93 pt clause-3 tail, but it also produces 5 new page-count refusals and
>   loses `59_shape_anchor` on 334 and 382. A sub-agent this run rebuilt the lever, recovered all 33
>   moved documents, and tested 20 docx-visible quantities and every two-term conjunction: **no
>   predicate separates the winners from the losers**, and 334 and `itr-computation-with-slab-table`
>   are on both sides, so no predicate over any quantity can work. That closes the lever's only route
>   to a landing.
> * attempt 111 — correct the same over-read in the shave. It moves 334 from -25.93 pt to -6.23 pt
>   (still failing, tolerance 2.45 pt) and turns `041122-Account_Opening_Form` into a 9 -> 13 page
>   refusal. 0 documents become clean.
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

### The run before this one said

>
>
>
>
> Attempt 111 built the narrowing attempt 109's own finding named as untried - the DejaVuSans auto
> box ceilinged at the written w:line HEAD already declares (240 twips, size <= 9.76 pt) - and the
> ceiling did not close the refusal direction: Google refused 0 -> 1 on 300_prescription_rx while
> clean stayed 46.
>
> What the measurement proved: the refusal is not the page's declared height growing above 240. The
> construct rewrites 300_prescription_rx's 25 auto paragraphs (w:line="240" auto) as w:before="79"
> w:line="189" exact, so spacingTw reads 268 twips where HEAD read before'+240 - the sum MOVES in
> either direction, and the squeeze that kept the sheet at one page stops firing. A scope that
> holds the declared page sum FIXED (before + line as HEAD wrote it) is the untried one.
>
> No document became clean in Google; LibreOffice went 80 -> 81 on the secondary renderer only,
> which does not pay for a primary refusal.
>
>
>
>
>
>
> Accounts share 6% of their significant words - a different account (the cut is 50%).

Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2027-01-01 00:38** - 9.3 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-predicate-01` | does a docx-visible predicate separate the winners o | 09:55 | 09:56 | 1 min |
| `pipeconvert-cache-01` | is the corpus conversion cache keyed on the .docx co | 09:55 | 09:56 | 1 min |

## Timing

| | |
|:--|:--|
| Slot window | 09:13 → running · 43 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 59 |
| Longest silence | **29.3 min** — from 09:24:07, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **29 min of 41 = 71%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `####` |
| build - compiling the engine | **3 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **29 min** | `###############` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 1 distinct beat(s) that matched no phase. They said:

- `committed the corpus cache key fix; running selfcheck`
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

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
