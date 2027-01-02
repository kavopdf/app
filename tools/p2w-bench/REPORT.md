# Fixer report - 2027-01-02 14:16

```
# P2W Fixer - Run Report

**02 Jan 2027 · slot 14:16 → running IST · 1h 02m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **49** |
| **Clean - every check offered, derived by truthnow.py** | **49** of 244 |
| Engine the count describes | 2b499e4bd64c16df |
| Age of that measurement | 7 min |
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
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 18_dLO18-01-01, 18_dSTAMPFAMILY- - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (142 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 15:07 | **reverted** | 30/43 | rungRepairs() asked of every table + only where the runged bucket is nearer the pitch (DocxWriter.java:132, :11516): 30 of 244 docx moved, LibreOffice 2 documents improved and 0 worse (insurance-policy-schedule 46/47 -> 47/47, gst-invoice-with-qr-code 43/47 -> 44/47), Google 0 improved and 1 worse ( |

## Why nothing moved, in this run's own words

> **The attempt was real and it moved 30 documents — in the right direction in LibreOffice and the
> wrong direction on one document in Google.**
>
> Attempt 123 (this run's 139), class `18_displacement`. Two lines in `DocxWriter.java`
> (`rungRepairs()` at :132 and its call site at :11516). The engine lowers a pitch-bound row's
> `w:trHeight` by a 10-twip rung so that Google's 15-twip staircase lands the row on the page's
> pitch, and it asked `rungRepairs()` — the only test of whether the rung actually lands on the
> pitch — **only on a uniform grid**. On a mixed-height table the rung was taken unconditionally.
> The change asks `rungRepairs()` of every table and requires the runged bucket to be the nearer of
> the two to the pitch.
>
> Sub-agent `LO18-01` is why that is worth doing: LibreOffice honours the declaration, and the
> declared row pitch `trHeight/20 + (before[k+1]-before[k])/20` is **17.90 pt against a source 18.40**
> on electricity-bill table 1, marksheet-university-consolidated table 1 and salary-slip-corporate
> table 1 — 0.50 pt per row, accumulating (electricity-bill dy −1.71 → −3.71 over four rows).
>
> Measured, all 30 moved documents scored in Google and all 38 stale LibreOffice records re-measured:
>
> * LibreOffice: two documents improved and none got worse — insurance-policy-schedule 46/47 →
>   **47/47** (18_displacement cleared) and gst-invoice-with-qr-code 43/47 → 44/47 (23_line_pitch
>   cleared).
> * Google: **0 improved, 1 worse** — script-tamil-01 40/47 → 39/47, gained `25_invisible_text`.
>
> `regress.py --check` refuses on that one regression and there is no override, so the engine is
> reverted, the corpus reconverted 244/244 at `2b499e4bd64c16df`, the store restored, the gate PASS.
> Attempt recorded `reverted`, moved 30. The blocker is one document's `25_invisible_text`, and no
> predicate tried here separates it.
>
> Also measured, negative: extending attempt 138's row-0 cell `w:before` cut from the FIRST table to
> ANY table admits **exactly the same 4 documents** — no new document, so it was not built.
> And the 8 store records queued for re-measure (the hand-note / scan-form family) were re-measured
> in Google on the tree engine: 8 of 8 still pass every check offered (41/41), so the store is
> 244 of 244 current.

### The run before this one said

>
>
> Stage C, class `18_displacement` (Google 48 of 244 clean, LibreOffice 81 of 244, refused 0/0,
> snapshot CLEAR, .txt at 243 of 244). One attempt this run, attempt 137, and it was REFUTED.
>
> Attempt 133 measured the FOOTERGAP shave at 3,280.7 pt across the 44 solo-18 documents and proposed
> gating it. This run built that gate: the scoped rewrite re-lays the page with autoCellBoxes(), so
> the shave of `cellGrowTw` out of the footer's `w:before` looked like a second charge of the same
> growth, and 341_shipping_manifest's live render agreed (autoTw 11,755 tw = the unshaved footer at
> 11,886 tw less the baseline offset). Gated on the rewritten page's own overrun, built, corpus
> converted 244/244, 33 word/document.xml moved, and all 33 measured in Google AND LibreOffice.
>
> 0 documents better, 31 unchanged, 2 newly PAGE-COUNT REFUSED (07_stamp_over_table 1 -> 2 pages,
> 360_restaurant_menu 1 -> 2 pages). Reverted, engine back at 8eaed717a7692fbb.
>
> Two sub-agents answered the question the refutation opened. `18_dautotwundercount-01` rendered the
> tree's own .docx in Google twice per document and named the term: `spacingTw()` charges a table by
> w:trHeight and skips every w:before/w:line inside a w:tbl, so autoTw under-counts the row growth
> Google lays (+716 tw on 07, +2,116 on 360, +398 on 341, +333 on 320, -74 on 390) and 341 also
> spills to 2 pages without the shave (604.88 pt on a 595.28 pt sheet). The shave is therefore NOT a
> double-count: it is paying a real overflow the model does not carry.
> `18_dfshavedose-01` dosed the .docx directly: the dose is 1:1 in Google's flow, 341's minimum shave
> is 190 < D <= 250 tw (about 221 tw) against the 3,450 the engine takes - 6.4% - and 320 and
> mobile-bill need 0. The dose is not docx-computable: the docx sum answers "0 tw needed" on 27 of
> the 29 shaved documents and is refuted by the render on 341.
>
> So the class is still 44 documents, and the family that looked like the largest term left in it
> (3,280.7 pt, 5x the exact-line family) is closed to any change that does not know the render
> measurement. Nothing landed this run.

Accounts share 11% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2027-01-02 10:18** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dLO18-01-01` | where the engine's declared layout diverges from the | 15:13 | 15:13 | not recorded |
| `18_dSTAMPFAMILY-01-01` | the mechanism behind the documents that fail a Googl | 15:13 | 15:13 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 14:16 → running · 1h 02m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 61 |
| Longest silence | **33.3 min** — from 14:30:46, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **50 min of 57 = 87%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `###` |
| fix - diagnose and change the engine | **36 min** | `###############` |
| measure or build - a conversion, screen or compile writes no beacon | **8 min** | `####` |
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
