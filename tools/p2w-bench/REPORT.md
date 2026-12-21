# Fixer report - 2026-12-21 11:23

```
# P2W Fixer - Run Report

**21 Dec 2026 · slot 11:23 → running IST · 8 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 126 documents |

## Progress

| Check-instances passing | **9786** of 10637 (92.0%) on 244 documents |
| Check-instances still failing | **851** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **8** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 8 were scored on the full 47-check set; the other 8 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - gverify-lo engines: 1 engine over the 234 row(s) that are not this tree's document vs 10 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-18T08:55:19 (69 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: 27 of 68 frozen row(s) still open (taken 2026-12-07 17:06) vs the watermark is what blocks a new class, and it is not clear |
| Restamp proof | 158 restamped row(s), and 158 of them carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:07_stamp_over_table` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 11:30 | **reverted** | 0/None | Right-tab arm on a cell field that overflows its cell: honoured by LibreOffice (04_chars_missing 30 -> 0, max body dy +43.81 -> -6.09) and IGNORED by Google (35/42 -> 35/42, every check identical: 04_chars_missing 29, 43 95, 47 4, 59 1 on both byte sets). Google is primary, so the arm cannot land. R |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Nothing moved on the corpus because the patch that moves it cannot be landed unmeasured, and I
> chose to prove it rather than ship it half-checked.
>
> The work was one question: where does a table start in Google. `362_price_list_dense` is the
> cleanest specimen of the family that matters — 47 of the 244 documents fail `18_displacement` and
> nothing else, and `classpick.py --leverage` puts that check at 99.1 clean documents. This document
> is one page, a ruleless price grid, and it fails only that check in Google while passing all 42 in
> LibreOffice from the same bytes.
>
> Measured, six real Google exports through Drive:
>
> * the tree: body `dy` **+6.55** pt (257 of 258 runs out, tolerance 2.03) — Google only, LibreOffice
> is at +0.61;
> * spacer `before 212 → 0`, `line 92 → 304`: **+20.22**;
> * spacer `before 212 → 304`, `line 92 → 1`: **+3.37**.
>
> Those three points solve exactly: `dy = 15.66 − 0.99·before_pt + 0.30·line_pt`. `w:before` arrives
> at 99 %, `w:line` exact at 30 % — and the **intercept is the defect**. With no spacer at all the
> table would sit 15.66 pt low, and spending the whole gap in the one property Google honours 1:1 still
> leaves +3.37 pt. That is why tuning `SPACER_SPEND_FRAC` has never closed this family: the fraction
> moves 1.29 pt of `dy` per point of gap and the residual is out of its reach.
>
> What does reach it: the gap is carried by an **empty spacer paragraph**, and Google charges that
> paragraph a floor of its own. Delete the paragraph and carry the same gap in the `w:before` of every
> paragraph of the table's **row 0**: body `dy` **+6.55 → +0.63**, which is LibreOffice's own +0.61,
> and at `+294` tw rather than `+304` the document is **42/42 in Google and 42/42 in LibreOffice**.
>
> It is not in the engine. An engine change must be followed by a full-corpus measurement on both
> renderers before the commit gate will accept it — `score-slice.py` alone is "repeat until it says
> DONE (~43 min)", plus 244 Drive round trips for the Google leg — and this run could not do that
> honestly. So the mechanism is committed as a finding with the exact reproduction, the arm is scoped
> in the next run's first move (`!t.ruled` behind `-Dp2w.rowgap=1`, because a ruled table's top rule
> would be left one gap too high), and the row-0 correction term is flagged as a number to re-measure
> rather than a constant to assume.
>
> One more thing was cleared that was not a document: `18_displacement` was **SKIPPED at 3 attempts**
> while 47 documents fail it and nothing else, and seven pending rows said in their own text that no
> attempt could land until it was unskipped. A 3-attempt limit on a check 217 of 244 documents fail is
> not a proof it cannot close — it is the biggest lever in the pipeline switched off. Reset to open,
> with the measurement behind it. That is why pending reads 184 and not 185.
>
> A negative result worth the next run's build: `w:trHeight` is not the row-pitch lever.
> `341_shipping_manifest` runs 0.5 pt tall per row in Google (13.5 against the page's 13.0) and
> `trHeight 260 → 250` on all 25 rows moved `dy` by **0.00 pt**. That row is content-driven; the excess
> has to come out of the cell's own box.
>
> **And the obvious generalisation is refuted, measured, so the next run does not spend a build on
> it.** `tools/p2w-bench/tablegap.py` was written to make the transform executable rather than a hand
> edit, and it reproduces the clean result: `--delta 294` on `362` is **42/42 in Google**, `n_out` 0,
> `worst_over_tolerance` 1.92 against the tail clause's 2.0. Applied to **all 131 corpus documents that
> have a spacer directly above a table** (276 spacers) with each spacer's own `before + line`, and
> scored on the LibreOffice leg with `--docx` so the denominators are the stored ones:
>
> | | |
> |---|---:|
> | LibreOffice clean **before** | **25** |
> | LibreOffice clean **after** | **10** |
> | better / unchanged / **worse** | 6 / 86 / **39** |
> | **clean before, not clean after** | **16** |
>
> `23_timetable_grid_txtpos` 47 → 45, `311_fir_police_form` 47 → 45, `330_cad_drawing_sheet` 46 → 43,
> `07_stamp_over_table` 37 → 36; the only document it cleans is `35_four_typefaces_one_page` 40 → 42.
> So the mechanism is real and the broad arm is wrong: it costs 15 LibreOffice-clean documents to gain
> 1, which `regress.py --check` would and should refuse. The next question is what separates `362`
> from `23_timetable_grid_txtpos`, and the two spacer arms must be measured together with
> `SPACER_SPEND_FRAC`, not one after the other — the documents that gain and the documents that lose
> are the same three the 70 % fraction was fitted to on 27 Nov.
>
> **And the two scoping rules I would have handed over are both refuted by the same run's own second
> and third angles, which is why the hand-over is a Google panel and not an arm.** A screen built on
> the discriminator (`tablegap-screen.py`) measures `362_price_list_dense` at **LibreOffice `med_dy`
> +0.60**, so a LibreOffice-only "|dy| ≥ 2 pt" predicate calls the one proven document *unsafe* while
> Google puts it at 42/42. `59_shape_anchor` is not equivalent to it either (31 of 47). And on the 47
> documents that fail `18_displacement` and nothing else: **20 pass the predicate, 13 have a spacer to
> move, and the transform makes 0 of them LibreOffice-clean** — 2 better, 1 worse, 10 unchanged, every
> one still failing `18_displacement` afterwards and usually further from zero. Also worth knowing
> before anyone reads that census again: its `med_dy` column is the **Google** displacement, not the
> LibreOffice one (`313_power_of_attorney` carries 5.6 there and measures 0.48 in LibreOffice).
>
> So the state of the mechanism is: the construct is real and measured on `362` in both renderers; the
> broad arm is refuted (LibreOffice clean 25 → 10 over 131 documents); both scoping rules are refuted;
> and the Google-leg cost/benefit over the 47 is **still unmeasured**. The next run's first job is that
> Google panel — 13 documents, one `gmeasure.py --drive` each, nothing else — because every rule
> invented so far has died to a measurement.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 09:35** |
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
| Slot window | 11:23 → running · 8 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 26 |
| Longest silence | **4.0 min** — from 11:23:47, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **4 min of 7 = 54%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `##########` |
| fix - diagnose and change the engine | **2 min** | `#######` |
| record - attempt, handoff, class rows | **1 min** | `#####` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 182. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 182 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
