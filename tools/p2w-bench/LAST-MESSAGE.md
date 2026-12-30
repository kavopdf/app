# P2W Fixer - Run Report

**31 Dec 2026 · slot 00:17 → running IST · 24 min**


## The headline, in the run's own words

**STAGE C. Google refused 0 of 244, LibreOffice refused 0 of 244, GATE-SNAPSHOT CLEAR (68 frozen,
0 still open). Google clean 41 of 244, LibreOffice 76 of 244, .txt 243 of 244 - unchanged: nothing
landed this run, and no document got worse.**

**Attempt 83 on `18_displacement`, reverted.** Google sizes a styled paragraph's line box from the
paragraph style's `w:sz`, not from the run's - measured on `342_packing_list` with seven
one-document Google renders: HEAD control median dy 14.82 pt, `Heading1` style `w:sz` 32 -> 26 reads
11.61 pt. Worth 3.3 pt on a 14.8 pt displacement; a corpus-wide version moves 103 documents toward
zero and 42 away with no docx-visible predicate. NOT LANDED.

**Two sub-agents, both landed in HANDOFF.json.** (1) heading-style exposure census over the 244
built `.docx`: 148 documents carry the construct, 103 improve / 42 worsen, no predicate. (2) a
131-feature discriminant search, 50 solo-18 vs 41 clean: the separation is document type, not a
mechanism - the displacement has the same sign inside and outside table cells in 34 of 34 documents,
is page-wide rather than accumulated, and its one mechanism-shaped candidate (`fsp_exact`) was
refuted by measurement: Google honours `w:lineRule="exact"`.

**0 rows closed, 1 attempt, 0 of 244 `word/document.xml` moved, engine unchanged
`49ac8ef1d5b9c21b`.** Commit `fa1fd8fdb` pushed. selfcheck `--save` exit 0.


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **41** |
| **Clean - every check offered, derived by truthnow.py** | **41** of 244 |
| Engine the count describes | 49ac8ef1d5b9c21b |
| Age of that measurement | 134 min |
| Clean across **all** engines | **41** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **76** on the engine in the tree, **76** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **50** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9917** of 10639 (93.2%) on 244 documents |
| Check-instances still failing | **722** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **41** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **41** of those 41 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 18_dB-09 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (80 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.03%** — mean 6.71 → 14.71 |
| Regressions | **149** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **41** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 00:35 | **reverted** | None/None | attempt 83 (31 Dec, this run): THE PARAGRAPH STYLE'S w:sz IS THE LINE BOX GOOGLE LAYS. Seven one-document Google renders of 342_packing_list through gone.py (--no-collect, --allow-foreign, kept under /scratch/work/exp), each a single byte edit of the built docx, measured with gdisp.py against the so |

## Why nothing moved, in this run's own words

> **Stage C, and the only class that blocks it is `18_displacement`.** 194 of 244 documents fail it and
> 50 fail nothing else. Both refusal counts are 0 and the gate snapshot is CLEAR, so the stage is open;
> what is missing is a construct that clears the check.
>
> **What this run measured, and why it did not land.** Google sizes a styled paragraph's line box from
> the paragraph style's `w:sz`, not from the run's. On `342_packing_list` that is a real, repeatable
> 3.3 pt over-charge: the HEAD control render reads median dy 14.82 pt, and setting the `Heading1`
> style's `w:sz` from 32 to 26 (the run's own size) reads 11.61 pt. Deleting every `w:pStyle` reads
> 10.86, deleting only the first paragraph's reads 11.11, and neither the paragraph mark's own
> `w:pPr/w:rPr` size (15.28) nor the document defaults (15.32) move it at all - so the size Google reads
> is the one on the style. `stylesXml()` declares `Heading1` 32, `Heading2` 28, `Heading3` 24 while the
> runs the engine writes under them are the page's own sizes.
>
> It is 3.3 pt on a 14.8 pt displacement, so no document becomes clean, and a corpus-wide version is
> mixed-sign: a sub-agent's census over the 244 built `.docx` found 148 documents carrying the
> construct, 103 whose `med_dy` would move toward zero and 42 whose `med_dy` would move away, with no
> docx-visible predicate separating them (best single feature 82 %). That is the same failure mode as
> attempts 67 and 80, and `regress.py` gates on LibreOffice, which this edit also changes.
>
> **The second sub-agent killed the class's working assumption.** A 131-feature discriminant search
> over the 244 `.docx` (50 solo-18 vs 41 clean) tops out at 86/91 = 0.945 accuracy, and the top twelve
> features are all one variable - "this document contains a data table". Three tests kill the table
> mechanism: in the 34 documents carrying displaced runs both inside and outside cells, the cell median
> |dy| is 13.93 pt and the body median 16.66 pt, the same sign in 34 of 34; the spread of `abs_pt`
> within a document is 3.0 pt, so it is a page-wide offset rather than an accumulation down the rows;
> and nothing in the row structure predicts magnitude (`n_tr` partial r +0.244). The one
> mechanism-shaped candidate it named, `fsp_exact` at partial r +0.583, was refuted by measurement:
> doubling every `w:line` on a `w:lineRule="exact"` paragraph took the median from 14.82 to 46.49 pt,
> so Google honours exact line spacing in twips.
>
> **So why nothing moved: no arm was left that both changes Google and survives the gate.** Attempts
> 49-83 have now measured and refuted the line-box constants, the per-face tables, `trHeight`, the
> rule carriers, the spacer spend, the paragraph mark, the document defaults and the exact-line
> branch. What remains untried is the between-rows rule carrier, which the 30 Dec census predicted
> would fail on the second residual.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-30 23:12** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-05` | does removing the heading styles w:sz move Google di | 00:40 | - | - |
| `18_dB-09` | which docx-visible feature separates the 50 solo-18  | 00:40 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 00:17 → running · 24 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 45 |
| Longest silence | **11.9 min** — from 00:23:32, after `Stage C, 18_displacement: probing the Google-only vertical inflation (` |
| Silences over 2 min | 3 |
| Time with no tool call | **17 min of 23 = 72%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **9 min** | `##########` |
| measure or build - a conversion, screen or compile writes no beacon | **11 min** | `############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 110 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 110 item(s) you can close - run pending.py and take them in its order before the class below. Stage C. 47_margins: three of the four lead-tab guards (!ctx.inColumn, p.align==0, i==0 floor) are now MEASURED to exclude 0 of 244 docxml (FINDINGS/30DEC-47_MARGINS-THREE-OF-THE-FOUR-GUARDS-EXCLUDE-NOTHING-MEASURED-30DEC-fixer.md) - do not re-run them; the only unprobed guard is tickStopTw<0 (needs the tick stop and the lead tab merged into one w:tabs). 18_displacement: the insideH three-term arm (26 solo documents, FINDINGS/30DEC-18_DISPLACEMENT-ONE-CHECK-AWAY-CENSUS-51-DOCS-30DEC-agent.md). Do not retry trHeight tuning, footer parts, or the wrap-charge family.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
