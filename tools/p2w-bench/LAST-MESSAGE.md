# P2W Fixer - Run Report

**20 Dec 2026 · slot 01:14 → 01:44 IST · 30 min**

> **415_inline_images** fixed — 89.04 → 0.00. Corpus ratchet clean across 244 documents.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 46 documents |
| 3 or more | 136 documents |

## Progress

| Check-instances passing | **9714** of 10591 (91.7%) on 243 documents |
| Check-instances still failing | **877** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **7 disagreement(s)** - gverify engines: 1 engine over the 1 row(s) that are not this tree's document vs 243 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 212 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree |
| Document-moves this run | **0** — 0 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:59_landscape_mixed_portrait` by hand instead |

## Why nothing moved, in this run's own words

> Row 1 was worked with a real change, measured on both legs, and it was reverted on evidence -
> one document got worse. What this run established is the size of the number the pipeline has
> been compensating against.
>
> The engine's spacer comment claims Google draws `w:line` exact at **21.6 %** of the declaration.
> Measured this run through Drive, dose-response, one render per arm on `362_price_list_dense`:
> HEAD med_dy **+16.2** (254 of 257 runs out); spacer zeroed **-2.2** (so a 15.2 pt declaration is
> charged **18.38 pt**); all-in-`w:before` **+13.0**, which is what the 1:1-before model predicted
> before the render. That solves to `w:before` 1:1 and `w:line` at **1.70x**. The second document
> agrees to the twip: `59_landscape_mixed_portrait` page 2 charges 24.36 pt for 19.5 pt declared
> (**1.82x**) and the change moved its table **4.86 pt** - the over-charge exactly. A control arm
> (same bytes re-uploaded) reproduced +16.2, so the instrument is faithful.
>
> So `SPACER_SPEND_FRAC` 0.70 -> 1.00 is a real win: row 1 goes med_dy 6.1 -> 1.2, n_out 38 -> 12 of
> 39 runs, worst_over_tolerance 3.57 -> 1.83, `59_shape_anchor` anchors 30 -> 15; LibreOffice clean
> 62 -> 82 on the full re-score. It was built, all 244 converted, **243 of 243 re-scored**, published
> and gated - and then reverted, because `table-across-page-break-repeated-header` went share5
> **2.01 -> 32.40**. Word and LibreOffice suppress `w:before` at the top of a page and Google honours
> it, so on a spacer that starts a page the all-before form removes the gap from the LibreOffice leg.
> The narrowing was tried and refuted in the same run: a writer-side guard on `ctx.newPage ||
> ctx.flowY < 0f` does not fire (the emitted bytes for that document were unchanged), because the
> page top is the renderer's decision. And no partial fraction exists - `before'+1.76*line'` equal to
> the declaration with the sum held constant forces `line'=0`. All or nothing.
>
> Zero documents became clean. One row closed (attempts exhausted, 5 of 5, now skipped and revisited
> in the last cycle). The finding is committed and the patch is on a branch, so the next run starts
> from the law instead of from the 21.6 % figure.

### The run before this one said

> One attempt, on **row 1, `59_landscape_mixed_portrait`**, and it was measured, not guessed. Both
> renderers failed `18_displacement` only (LibreOffice 41/42, Google 40/42). Matching the source
> against a LibreOffice render run by run on page 2: the first ink is within 1.20 pt, then the
> annexure table drifts a constant 0.5 pt per row - source pitch 18.00 pt, render 17.50 pt, exactly
> `ROW_RUNG_UNDER_TW` compounding on a uniform grid - reaching -4.48 pt, which is 1.46 pt past the
> check's 3.02 pt tolerance at size 9.5.
>
> Change: `ROW_RUNG_GRID_BUDGET_TW = 50`, so a uniform grid may spend 50 twips of rung in total (five
> rows) instead of ten rows - a row count cannot bound a sum. Built, corpus converted 244 of 244,
> measured after: worst drift -4.48 → -3.60 pt, 23 of 244 documents moved, the check still fails.
> **Reverted**, not frozen: it closes nothing, it moves 23 documents, and its changed set could not be
> re-rendered through Google inside the slot; `regress.py --check` correctly refused the commit on the
> unmeasured engine. Rows closed: **0**.
>
> The rung is about 2.7 pt of the 4.48. Rows 1 and 2 are unchanged under the cap, so roughly 1.8 pt
> comes from a second contribution in the same table. That is the next run's question, and the answer
> is not a smaller budget - that would be a rule for one document.

Accounts share 19% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 01:31** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Row-1 compounding-rung census` |  | - | - | not recorded |
| `Pipeline state reconciliation` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 01:14 → 01:44 · 30 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 1 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **13 min** | `####################` |
| other - not attributed to a tool | **1 min** | `##` |

The unattributed row is 1 distinct beat(s) that matched no phase. They said:

- `heartbeat from a run that does not hold fixer: gverify: measuring very-long-single-column-table through Google`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 191. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 191 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B - the pending list. MEASURED THIS RUN, not read from the store: Google refused 0 and LibreOffice refused 0 of 244. The store carries no pages_src/pages_out for any of the 244, so its zero is an absent field, not a comparison - the three documents the 15:13 relay called refused were measured on the engine in the tree this run through release p2w-19dec-fixer-3pg with gpage.py: 041122-Account_Opening_Form 9 for 9, Account_Opening_Form_Fillable_filled 9 for 9, Prakashan_Print_Fidelity_Handbook 10 for 10, and the same three are 9/9/10 in LibreOffice. The relay's '11 for 9' does not reproduce; Stage A has nothing to take. PENDING FIRST: 195 rows. Row 1 regression:eq-fraction-03 has 3 of 5 attempts spent - all three measured and reverted (FINDINGS/THE-1-18EM-CHARGE-CANNOT-BE-SCOPED-ON-A-PAGE-PROPERTY-3-ARMS-MEASURED-19DEC-agent.md). DO NOT guess a fourth constant on that charge: 59 of the 89 regression rows and 69 of the 195 pending rows sit on documents the commit that landed it (e46dc8b21) made worse - 114 worse, 3 better, 126 unchanged - and the charge is 12.3 pt per LINE against Google's measured 6.25 pt median page growth on exactly the population it wrecks (FINDINGS/66-PERCENT-OF-THE-PENDING-LIST-IS-ONE-COMMITS-DEBT-19DEC-agent.md). Fit the charge to benchmarks/gverify/*.json displacement.med_dy for all 244 before building again.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

---

# This run, in its own words

**Stage B.** Google refused **0 of 243**, LibreOffice refused **0 of 244** — Stage A is clear, the
pending list is the work. Pending **192** at claim, **191** at close. Platform clock: run started
00:57 IST, closed 02:20 IST — **83 minutes** (the slot window in the table above is the ROUND.json
record, which a claim cycle reset mid-run; the platform clock is the one to trust).

## The row that was taken

Row 1, `regression:59_landscape_mixed_portrait` — **attempts 3 → 5 of 5, now skipped** (revisited in
the last stage of the last cycle, not deleted). Google 40/42, LibreOffice 41/42.

**The change.** `SPACER_SPEND_FRAC` 0.70 → 1.00 in `DocxWriter.java`: put the whole table-spacer gap
into `w:before`, which Google honours 1:1, instead of leaving 30 % of it in `w:line`.

**Why.** The engine's own comment says Google draws `w:line` exact at **21.6 %** of the declaration.
That is a different construct's law. Measured through Drive this run, one render per arm, on
`362_price_list_dense` (spacer `before=212 line=92`, 15.2 pt declared):

| arm | med_dy | n_out of 257 |
|---|---:|---:|
| HEAD (0.70) | +16.2 | 254 |
| control — same bytes re-uploaded | +16.2 | 254 |
| spacer zeroed | −2.2 | 254 |
| all in `w:before` | +13.0 | 254 |

`w:before` is 1:1 (the +13.0 was predicted before that render); `w:line` is charged **1.70×**.
`59_landscape_mixed_portrait` page 2 agrees to the twip: **24.36 pt** charged for 19.5 pt declared
(**1.82×**), and the change moved its table **4.86 pt** — the over-charge exactly.

**Measured before and after, full corpus.** 244 converted, **243 of 243 re-scored on
`65f09ffcee4c1ab5`**, `rank.py` published. On the row: med_dy **6.1 → 1.2**, n_out **38 → 12** of 39
runs, worst_over_tolerance **3.57 → 1.83**, `59_shape_anchor` anchors **30 → 15**. Across the corpus
LibreOffice clean went **62 → 82**; 144 documents carry the construct and the mean over-charge
removed is **9.62 pt**.

**Reverted, not frozen.** `table-across-page-break-repeated-header` share5 **2.01 → 32.40**
(median_pt 1.44 → 3.36, worst page 3 → 2). Word and LibreOffice suppress `w:before` at the top of a
page and Google honours it, so on a spacer that starts a page the all-before form removes the gap
from the LibreOffice leg. The narrowing was attempted and refuted in the same run: a guard on
`ctx.newPage || ctx.flowY < 0f` does not fire — that document's emitted bytes were unchanged
(`before=243 line=1`) — and no partial fraction exists, because holding `before + line` constant
while requiring Google to charge the declaration forces `line = 0`.

**Patch in hand: 1, not landed.** `tools/p2w-bench/PATCHES/SPACER-SPEND-FRAC-1.00-20DEC-unlanded.patch`,
pushed to branch `spacer-spend-frac-20dec`. Tree reverted byte-identical to HEAD, corpus reconverted
on `76ea28c21e01ef34`.

## Attempts and rows closed

| row | attempts | outcome |
|---|---|---|
| `regression:59_landscape_mixed_portrait` | 3 → **5 of 5** | reverted; row skipped, revisited in the last cycle |

Rows closed: **1** (by exhausting its attempts with measured evidence, not by ignoring it).
Documents that became clean: **0**.

Measured and refused before a corpus pass was spent on them, so not counted as attempts:

* exact line box on the page-2 heading — byte-identical to HEAD (med_dy 6.1, n_out 38), no effect.
* the spacer over-charge screened across the corpus: it removes 2–16 pt on 122 documents but
  **closes zero** — no document's med_dy lands inside ±1.5 pt.

## What remains, and what the next run should know

* **The 21.6 % figure is wrong by 8×.** Correct it wherever it is quoted; every arm built on it has
  been over-paying.
* **`18_displacement` is not one defect.** 217 of the documents that fail at least one check fail it; **49 fail only it**.
  But the offset across those 49 is not the spacer: regressing med_dy on the spacer declaration over
  the 33 that carry the pattern gives R² **0.006–0.035** with a **+13 pt intercept**. A page-level
  offset survives, and that is the thing to find.
* **LibreOffice does not see this class.** Measured this run: `362_price_list_dense` share5 **0.07**,
  `325_demat_holdings_statement` **0.55**, `table-with-merged-cells` **0.72** — clean in LibreOffice
  while Google offsets the page 14–16 pt. An arm tuned on the LibreOffice leg reads as perfect and
  changes nothing the user sees.
* **The 19 Dec handoff's "fit the charge to med_dy" is a units error** — a per-line charge compared
  against a per-document median. Fitted over 212 documents: slope **−0.017 ± 0.016 pt/line,
  R² 0.0057**. No per-line constant exists to fit.
* **Pipeline defect found and recorded:** `round.py --heartbeat` commits a beacon to LOCAL main on
  every beat. This run accumulated **172** local-only commits that way, and `--claim-fixer` then
  refused with "the claim never reached origin" until local main was reset onto origin/main. A
  beacon must not write to the branch it is reporting on.
