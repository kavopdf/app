# Fixer report - 2026-12-20 04:16

```
# P2W Fixer - Run Report

**20 Dec 2026 · slot 04:16 → running IST · 21 min**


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
| **Self-check** | **6 disagreement(s)** - gverify engines: 1 engine over the 1 row(s) that are not this tree's document vs 243 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 211 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:mutual-fund-statement` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:35 | **lead** | 0/None | MEASURED, NO CHANGE LANDED. HEAD reproduces share5 19.50 (share10 0.03, median 1.92pt, max 5.76pt, recall 100). The whole document is a RIGID vertical displacement: a single global dy=+4px (1.92pt) ta |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Nothing moved because nothing could land, and the reason is arithmetic that the pipeline had not
> measured before this run.
>
> `18_displacement` is the whole of the near-miss population: **49 of 244** documents fail it and only
> it, and **217 of 244** fail it at all. Forty of the 49 are ruled tables. The class is parked at 3/3
> with 23 historical attempts, every one of them steered by a `med_dy` summary. This run changed the
> instrument instead of the argument: it staged the docx, uploaded it, converted it to a Google Doc,
> exported the PDF and read the **table row pitch** straight out of the export with PyMuPDF. No earlier
> attempt on the class had done that.
>
> The control came back exact - `table-with-no-header-row` on the HEAD docx scored `46/47, fail
> 18_displacement, med_dy 11.1, worst_dy 371.7, n_out 196`, digit for digit the committed store. So the
> instrument is trustworthy and the arms below are real measurements.
>
> **The drift is 0.75 pt per ruled row.** Source row pitch 18.40 pt. LibreOffice 18.40 - it lays the
> declared `w:trHeight`, and the engine declares those so that their mean is the page's pitch, which is
> why this document reads `med_dy 0.5, n_out 2 of 215` in LibreOffice and passes the table outright.
> Google 19.15, uniformly, every row, and 0.75 x 40 rows is the 30 pt that `med_dy 11.1` and
> `worst_dy 371.7` are made of.
>
> **The 0.75 is the rule, not its width.** `tblBorders` at `sz=2`, `sz=4` and `sz=8` all lay 19.15;
> all-`nil` lays 18.40. And Google honours no row-height knob the engine owns: `hRule="exact"` is
> ignored and costs more (19.90); `w:tcMar` on all 208 cells is a byte change with an identical render;
> `w:trHeight=353` does not pull the row down because the content is what binds; `w:before=0` and
> `w:line=1` both land on `declared + 0.75`. That is eight arms, six of them refutations.
>
> **The arm that fixes the pitch still cannot land.** `tblBorders` to `nil` puts the pitch on the
> source's 18.40, and on `table-with-no-header-row` it takes `med_dy` 11.1 -> 3.9. But `n_out` rises
> 196 -> 210, `bus-timetable-station-left-times-right` does not move at all (10.1 / 536.8 either way),
> and `mobile-bill` goes 16.4 -> 9.7 while **gaining `59_shape_anchor`** - it fails only
> `18_displacement` in the committed store, so that is a document made worse on a check. OWNERSHIP
> section 4d does not allow that to land for any reason, and it is right not to: a fix that trades one
> check for another is the trade this pipeline exists to refuse.
>
> So the engine is byte-identical to HEAD, `regress.py --check` passes because there is nothing to
> check, and the run's product is a mechanism rather than a patch. That is the honest shape of it. The
> next arm is named and cheap: the charge is for `w:tblBorders` membership, so the rule has to move
> somewhere Google does not charge for - a paragraph bottom border (`w:pBdr`) or an anchored line - or
> the row height has to be carried by `w:after` instead of `w:trHeight`. Each is one render to refute.
>
> A ninth arm, run after the finding was first written, moved the rule off the table: `tblBorders`
> `nil` plus a `w:pBdr` bottom border on all 208 cell paragraphs reaches the source's 18.40 pt pitch
> and takes `med_dy` to 3.9. That proves the charge is specifically `w:tblBorders` membership - and
> refutes the arm on geometry, not on the check: 148 segments totalling 7 598 pt against the source's
> 29 full-width strokes totalling 14 797 pt, a median segment of 59 pt against 510. The rule stops
> being a rule. So the row-height half of the defect now has a measured lever, and the rule half does
> not, which is a better place for the next run than where this one started.
>
> Two sub-agents then worked the residual, and between them they moved the question on further than the
> arms did. The first decomposed the borders-removed render: 213 of 215 matched runs sit between +2.91
> and +5.16 pt, so what is left is a **constant offset, not a scatter**, and it begins as a +7.07 pt step
> at the table's top edge and decays to +4.8 by the last row. That also explains why `n_out` rose when
> `med_dy` fell - a uniform offset puts every run out at once, where an accumulation leaves a few
> accidentally near their baseline. The second priced the third shape (`w:after`) and closed it without
> a render: the file already measured that content-equals-pitch lays `pitch + rule` in LibreOffice too.
> It also caught a stale claim in this run's own finding - the engine charges the rule **once**, in
> `w:line`, and the comment saying "in BOTH places" was superseded by the code beneath it. The finding
> is corrected in place rather than left standing.
>
> So the next arm is neither the pitch nor the rule. It is the first-row step at the top of the table,
> which accounts for about 208 of the 210 out-runs, plus the running foot for the other two.
>
> The third arm is the one that finally moves the document, and it is a different mechanism from the
> border charge. The engine writes a spacer paragraph immediately before each table with its pitch as
> `w:before=172` plus a 3.75 pt hairline `w:line` under `lineRule="exact"`. LibreOffice lays 12.35 pt.
> Google ignores `exact` and lays the paragraph mark's own line box, so the gap from the last prose line
> to the first table row comes out 30.42 pt against the source's 22.60. Taking 141 tw out of that one
> `w:before` on the HEAD docx, measured on a live Google render: gap 30.42 -> 23.37, `med_dy` 11.1 ->
> 5.3, `worst_dy` 371.7 -> 193.9, `n_out` 196 -> 164 against a budget of 11. The two mechanisms are
> independent and additive - 0.75 pt per ruled row, plus one 7.8 pt step at every table's top - and
> neither alone clears the check.
>
> It is still not landed, and for the same reason as everything else this run: 141 tw is this
> document's own measurement, and a general rule has to come from how the engine sizes its spacers
> against what Google charges a spacer paragraph. Guessing that number is the mistake the pipeline has
> made before and this run is not going to repeat it in order to have something to commit.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 04:29** |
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
| Slot window | 04:16 → running · 21 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 26 |
| Longest silence | **9.0 min** — from 04:25:51, after `relay: row 1 regression:mutual-fund-statement - measuring HEAD to repr` |
| Silences over 2 min | 2 |
| Time with no tool call | **17 min of 19 = 91%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **8 min** | `############` |
| other - not attributed to a tool | **4 min** | `######` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `fixer released (forced)`
- `fixer: dead claim cleared by a force release - ran 8 min`
- `relay: row 1 regression:mutual-fund-statement - measuring HEAD to reproduce 19.50`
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

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
