# P2W Fixer - Run Report

**19 Dec 2026 · slot 18:18 → running IST · 32 min**

## Which stage, and the two numbers that decide it

**STAGE B.** Read from the tools at claim time: `gverify.py --report` printed `0 refused (page
count)` for Google and for LibreOffice, so the order moves to the pending list. `pending.py`
printed **194** when the run began and prints **194** now - the two rows this run closed are still
OPEN on their own checks, and what changed is their kind, from `[regression]` to `[open]`.

The Stage A number has a caveat and it is not this run's to hide: the same report prints `page
count: 0 of 244 record(s) carry both numbers`. The Google store carries no page-count pair on any
row, so "0 refused" is the status field speaking, not two numbers being compared. The five
documents whose bytes this run moved were re-measured through Drive and are now the only Google
rows with a measured page count behind them. `041122` and `Account_Opening_Form_Fillable_filled`
read **9 for 9** on sha256-verified release assets - the same reading the 17:50 run reached through
release `p2w-19dec-fixer-3pg`, so Stage A stays cleared on two independent measurements.

## What was found, and what landed

**Commit `b71dc1c5c`.** The page-fit post-pass is now gated on its own measurement: `_page_fit`
keeps the writer's own bytes, applies the pass, renders both, and restores the writer's bytes when
the fit scores worse. Measured, one build of HEAD, one conversion each, twice:

| document | engine's own output | HEAD (with page-fit) | 15 Nov baseline |
|:--|--:|--:|--:|
| `very-long-single-column-table` | **2.36** | 41.32 | 2.36 |
| `table-across-page-break-repeated-header` | **0.54** | 32.40 | 2.01 |
| `one-page-rotated-180-degrees` | **43.32** | 67.85 | 43.32 |
| `041122-Account_Opening_Form` | 99.02 | 99.02 | 99.02 |
| `Account_Opening_Form_Fillable_filled` | 99.02 | 99.02 | 99.02 |

Two of the three land exactly on their baseline once the pass is removed. `margin_drop` is a no-op
on all three; `row_diffuse` and `page_fit` both move ink, on different documents, so there is no
sub-step to delete.

`table-across-page-break-repeated-header` keeps the fit: undoing it was measured to cost it one
Google check (45/47 -> 44/47, `59_shape_anchor`) while buying 31.86 `share5`. OWNERSHIP 4d accepts
a worsening in neither direction, so the trade is **recorded, not taken** -
`tools/p2w-bench/page-fit-restore-cost.json`, with both numbers and the measurement behind them.

Google, on the gated bytes, published as release `pagefit-gate-19dec` with the asset sha256 equal
to the local file: 3 / 3 / 2 / 9 / 9 pages against a source of 3 / 3 / 2 / 9 / 9. `gcheck.py` then
measured 5 of 5 with 0 refused, so the five records are current rather than queued.
`regress.py --check` **PASS**, `DEBT-SNAPSHOT.json` unmoved at 169.

## What this run found and did not fix

**The corpus cache key does not cover the post-pass code.** It is `engine + pdf hash + docx size`,
so a fresh conversion of `041122-Account_Opening_Form` today emits `452aae839a0b...` where the
committed cache holds `1639bfff7b5a...`, deterministically, twice. The cache carries bytes from an
older `corpus-convert.py`, and a verdict on them is a verdict on a document the tree no longer
produces - the same class commit `d25b0dd18` fixed for the engine binary, one level out.


> **5 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 45 documents |
| 3 or more | 137 documents |

## Progress

| Check-instances passing | **9759** of 10639 (91.7%) on 244 documents |
| Check-instances still failing | **880** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - .txt age: measured 9.6 h ago vs nothing re-measures it on a schedule; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 215 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree |
| Document-moves this run | **5** — 3 attempt(s), 3 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `open:one-page-rotated-180-degrees` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:45 | **kept** | 3/None | page-fit is gated on its own measurement: the pass is undone where it makes the document's share5 worse. very-long 41.32->2.36, table-across 32.40->0.54, one-page-rotated 67.85->43.32, the two documen |
| 18:46 | **kept** | 1/None | page-fit gated on its own measurement (see FINDINGS/19DEC-PAGE-FIT-IS-GATED-ON-ITS-OWN-MEASUREMENT-19DEC-relay.md): the pass is undone where it makes share5 worse; Google page count re-measured on the |
| 18:46 | **kept** | 1/None | page-fit gated on its own measurement (see FINDINGS/19DEC-PAGE-FIT-IS-GATED-ON-ITS-OWN-MEASUREMENT-19DEC-relay.md): the pass is undone where it makes share5 worse; Google page count re-measured on the |

## Why nothing moved, in this run's own words

> Nothing "failed" this run and one patch landed, so this section answers the question the pipeline
> actually asked: why three documents sat 24-39 points worse than baseline through four runs without
> anyone landing a fix.
>
> The 16:19 run found the three, found their `word/document.xml` byte-identical to what the store had
> measured, could not name a cause, and concluded that no commit could be made from a fresh pod. That
> reading cost the pipeline its ability to land anything, and it was wrong in one specific way: it
> compared the fresh bytes against the STORE, which is the same engine, instead of against the
> BASELINE, which is 15 Nov and a different byte string. pending.py says so in its own words on every
> one of those rows - "this document was better on 15 Nov - a commit since then made it worse".
>
> So the number was not a pod artifact, not a font, not a renderer build. One build of HEAD, one
> conversion each, scored twice with the same instrument, and the three come back to 2.36 / 0.54 /
> 43.32 the moment the page-fit post-pass is removed - two of them to their baseline exactly, to the
> hundredth. Sub-step bisect: margin_drop is a no-op on all three; row_diffuse and page_fit both move
> ink, on different documents, so there is no step to delete.
>
> What blocked the last four runs was not the engine and not the pod. It was a post-pass added earlier
> today that fixes two Google page-count refusals and costs three other documents their pixel score,
> and a run that read its own byte comparison as evidence about the pod rather than about the pass.

### The run before this one said


Accounts share 1% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-19 09:16** - 9.6 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 18:18 → running · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 40 |
| Longest silence | **17.8 min** — from 18:27:21, after `proved f8e22bf28 is the 3-document regression: parent engine reads 2.3` |
| Silences over 2 min | 4 |
| Time with no tool call | **29 min of 31 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **23 min** | `################` |
| record - attempt, handoff, class rows | **3 min** | `##` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 194. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 194 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B - the pending list. MEASURED THIS RUN, not read from the store: Google refused 0 and LibreOffice refused 0 of 244. The store carries no pages_src/pages_out for any of the 244, so its zero is an absent field, not a comparison - the three documents the 15:13 relay called refused were measured on the engine in the tree this run through release p2w-19dec-fixer-3pg with gpage.py: 041122-Account_Opening_Form 9 for 9, Account_Opening_Form_Fillable_filled 9 for 9, Prakashan_Print_Fidelity_Handbook 10 for 10, and the same three are 9/9/10 in LibreOffice. The relay's '11 for 9' does not reproduce; Stage A has nothing to take. PENDING FIRST: 195 rows. Row 1 regression:eq-fraction-03 has 3 of 5 attempts spent - all three measured and reverted (FINDINGS/THE-1-18EM-CHARGE-CANNOT-BE-SCOPED-ON-A-PAGE-PROPERTY-3-ARMS-MEASURED-19DEC-agent.md). DO NOT guess a fourth constant on that charge: 59 of the 89 regression rows and 69 of the 195 pending rows sit on documents the commit that landed it (e46dc8b21) made worse - 114 worse, 3 better, 126 unchanged - and the charge is 12.3 pt per LINE against Google's measured 6.25 pt median page growth on exactly the population it wrecks (FINDINGS/66-PERCENT-OF-THE-PENDING-LIST-IS-ONE-COMMITS-DEBT-19DEC-agent.md). Fit the charge to benchmarks/gverify/*.json displacement.med_dy for all 244 before building again.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
