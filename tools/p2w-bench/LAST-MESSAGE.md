# P2W Fixer - Run Report

**19 Dec 2026 · slot 18:18 → running IST · 1h 07m**

## Which stage, and the two numbers that decide it

**STAGE B.** `gverify.py --report` printed `0 refused (page count)` for Google and for LibreOffice,
so the order moves to the pending list. `pending.py` printed **194** when the run began and prints
**194** now - the two rows this run closed are still OPEN on their own checks, and what changed is
their kind, from `[regression]` to `[open]`.

The Stage A number has a caveat that is not this run's to hide, and the report says it itself:
`google: 0 of 244 row(s) carry a page number at all - the other 244 are NOT page-count clean, they
are page-count UNMEASURED`. The five documents this run moved were measured through Drive on
sha256-verified release assets; `041122` and `Account_Opening_Form_Fillable_filled` read **9 for 9**,
the same reading the 17:50 run reached independently. Stage A stays cleared on two measurements.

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

**A full rebuild of all 244 through `corpus-convert.py --force` moves exactly 2 documents' bytes**
against the committed `benchmarks/DOCX-HASHES.json`, and they are the two this change restores.
Every other document, including the two forms and the recorded trade, rebuilds to its committed
hash. Google page counts on those two: 3 for 3 and 2 for 2. `gcheck.py` re-measured all five touched
documents on the final bytes, 0 refused. `regress.py --check` **PASS**, `DEBT-SNAPSHOT.json` unmoved
at 169.

## What this run found and did not fix

1. **`corpus-convert.py::convert_one` could not convert anything.** It read `_side`, which is
   defined only in the corpus path: `NameError: name '_side' is not defined` on every document. Fixed
   here.
2. **`_page_fit` is not idempotent.** A second application moves `041122` `1639bfff` -> `657b4879`
   and the Fillable form `b6848c4a` -> `f1a82acb`; a third is a fixed point. The gate written here
   copies the file first, so it is safe against it; a caller that applies the pass twice is not.
3. **No Google record carries a page number**, so the refusal count rests on the status field alone.
   This run added five measured page counts through `gcheck.py` but they are not written into the
   records - the store still says 0 of 244.


4. **Row 1 of the pending list was taken and measured, and the post-passes are innocent on it.**
   `gst-invoice-multipage-item-table` reads `share5 28.55` on the real conversion path **with all
   three post-passes and with none of them** - identical - against a 10.44 baseline. The deficit is
   in the writer, so the next attempt on that row must bisect engine commits, not post-passes.

5. **Google carries no displacement data at all**, and the reason is a key collision: `checks` is a
   dict of per-check results in the LibreOffice store and a size-mtime fingerprint string in the
   Google store, so a Google record reads `"checks": "410325-1797661692"`. That is why `0 of 244`
   Google rows carry a page number, and why the "fit the charge to `med_dy` for all 244" instruction
   in `report.py`'s next-run line has no Google data to fit. Measured over the store: 244 of 244
   LibreOffice records carry `18_displacement.detail.med_dy`, **0 of 244** Google records do. And
   the direction does not separate the regression rows: of the 78 measured, 49 are displaced down
   and **29 up**, so no single downward charge can be the payer for that population.

An earlier draft of this run's finding claimed the corpus cache key was the defect, on a probe
harness that skipped `ReadingOrder.apply()`. It is corrected in the finding and the correction is
kept there, because the wrong number was plausible enough to be believed twice - and the same
harness produced a second wrong number on row 1 before it was caught.


> **5 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 45 documents |
| 3 or more | 137 documents |



> **5 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 45 documents |
| 3 or more | 137 documents |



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
| **Self-check** | **7 disagreement(s)** - .txt age: measured 10.2 h ago vs nothing re-measures it on a schedule; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 215 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree |
| Document-moves this run | **5** — 5 attempt(s), 3 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:gst-invoice-multipage-item-table` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:45 | **kept** | 3/None | page-fit is gated on its own measurement: the pass is undone where it makes the document's share5 worse. very-long 41.32->2.36, table-across 32.40->0.54, one-page-rotated 67.85->43.32, the two documen |
| 18:46 | **kept** | 1/None | page-fit gated on its own measurement (see FINDINGS/19DEC-PAGE-FIT-IS-GATED-ON-ITS-OWN-MEASUREMENT-19DEC-relay.md): the pass is undone where it makes share5 worse; Google page count re-measured on the |
| 18:46 | **kept** | 1/None | page-fit gated on its own measurement (see FINDINGS/19DEC-PAGE-FIT-IS-GATED-ON-ITS-OWN-MEASUREMENT-19DEC-relay.md): the pass is undone where it makes share5 worse; Google page count re-measured on the |
| 19:25 | **reverted** | 0/None | the three post-passes are innocent on this document: real-path conversion with them disabled and with them applied both read share5 28.55, identical, against a 10.44 baseline. The deficit is in the wr |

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

## The txt

| | |
|:--|:--|
| Measured | **2026-12-19 09:16** - 10.2 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `cach-01` | cache-key blast radius: a full 244 conversion throug | 19:22 | - | - |
| `fres-01` | fresh-pod table mismatch: not a pod artifact - the t | 19:22 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 18:18 → running · 1h 07m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 62 |
| Longest silence | **32.6 min** — from 18:49:58, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **61 min of 67 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **23 min** | `###############` |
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

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 196. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 196 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B - the pending list. MEASURED THIS RUN, not read from the store: Google refused 0 and LibreOffice refused 0 of 244. The store carries no pages_src/pages_out for any of the 244, so its zero is an absent field, not a comparison - the three documents the 15:13 relay called refused were measured on the engine in the tree this run through release p2w-19dec-fixer-3pg with gpage.py: 041122-Account_Opening_Form 9 for 9, Account_Opening_Form_Fillable_filled 9 for 9, Prakashan_Print_Fidelity_Handbook 10 for 10, and the same three are 9/9/10 in LibreOffice. The relay's '11 for 9' does not reproduce; Stage A has nothing to take. PENDING FIRST: 195 rows. Row 1 regression:eq-fraction-03 has 3 of 5 attempts spent - all three measured and reverted (FINDINGS/THE-1-18EM-CHARGE-CANNOT-BE-SCOPED-ON-A-PAGE-PROPERTY-3-ARMS-MEASURED-19DEC-agent.md). DO NOT guess a fourth constant on that charge: 59 of the 89 regression rows and 69 of the 195 pending rows sit on documents the commit that landed it (e46dc8b21) made worse - 114 worse, 3 better, 126 unchanged - and the charge is 12.3 pt per LINE against Google's measured 6.25 pt median page growth on exactly the population it wrecks (FINDINGS/66-PERCENT-OF-THE-PENDING-LIST-IS-ONE-COMMITS-DEBT-19DEC-agent.md). Fit the charge to benchmarks/gverify/*.json displacement.med_dy for all 244 before building again.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
