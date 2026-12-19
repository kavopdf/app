# Fixer report - 2026-12-20 04:16

```
# P2W Fixer - Run Report

**20 Dec 2026 · slot 04:16 → running IST · 23 min**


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
| **Self-check** | **7 disagreement(s)** - gverify engines: 1 engine over the 1 row(s) that are not this tree's document vs 243 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 211 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 04:39 | **lead** | 1/None | DOSE-RESPONSE FOUND, NOT LANDED. The first-line placement is the auto branch's box: boxTw = AUTO_LINE_EM * size * 20 = 1.15 * 10.5 * 20 = 242, and spacing() writes before' = before + line - box. Lower |
| 04:39 | **reverted** | 0/None | p2w.pitchinline=1 measured and REFUSED: share5 19.50 -> 39.26, share10 0.03 -> 9.06, median 1.92 -> 2.88, max 5.76 -> 7.20. Moving the whole pitch into w:line takes the document from a rigid 2pt shift |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> **Stage B, and both refusal counts are zero.** `gverify.py --report` this turn: Google refused 0 of
> 244, LibreOffice refused 0 of 244. Clean side by side, Google first: **Google 13 of 244** pass every
> check offered, **LibreOffice 62 of 244**. All 244 pairs on both halves are measured on the engine in
> the tree, so neither number is a sum over two engines. `pending.py` prints **194 rows** - 86
> regression, 83 open, 11 defect-group-big, 9 defect-group, 3 agent, 2 defect-group-closed - and row 1
> is `regression:mutual-fund-statement`.
>
> The :50 run's heartbeat was 64.6 min old against `CLAIM_STALE_MIN["fixer"] = 45`, so the slot was
> force-released with the reason recorded and then claimed at 04:16. The pod was warm: 244 PDFs, the
> JDK, the compiled engine, 244 converted documents. So this run had time to measure rather than to
> set up.
>
> Row 1 is where it spent it. `share10` at 0.03 with `max` at 5.76 pt is not scattered damage - it is
> **one rigid offset** sitting just past the 5 px threshold. The 15 Nov baseline decays smoothly
> (33.32 -> 11.87), which is scattered error, and scores 12.05. **The current document is
> geometrically tighter than the baseline and scores worse**, because share5's threshold lands in the
> middle of a uniform shift. That is the shape of the number, and it is why this row cannot be paid
> down by any engine change aimed at `share5` in general.
>
> A global offset change was tested on the data before it was tested on the engine, and refused there:
> it would move 244 documents to fix one. Adding twips to each page's first line is the `pageFirst`
> construct the brief already measured as a page-count trade (Prakashan 10 -> 11 sheets); Google page
> count is primary and sits at zero refusals, so it was refused rather than rebuilt.
>
> No engine change was committed, and that is the correct outcome, not a failure: there is nothing to
> measure against a full corpus, so `regress.py --check` passes because there is nothing to check. Two
> commits were pushed - the finding with its measurements, and the attempt record.
>
> **The one thing worth doing next.** `RANKING-BASELINE.csv` has no `renderer` column at all - it stops
> at `pages` - while `RANKING.csv` ends in `renderer`, and `RENDERER-REBASELINE.json` records four
> documents whose *identical `.docx` bytes* score 5.82 -> 15.51, 8.10 -> 12.47, 2.80 -> 6.39 and
> 5.23 -> 8.47 across that boundary. `pending.py:_regressions()` compares the two CSVs with no renderer
> test, so a `share5` rise is not attributable to the engine and 86 rows at the top of the queue rest
> on that comparison. The next run should not delete those rows and must not re-sort `pending.py`: it
> should give the comparison the stamp it is missing, so a row can say "rise, instrument unattributable".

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

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `regrA-02` | which commit made this document worse and is it a re | 04:38 | - | - |
| `regrB-01` | how do the 194 pending rows break down and are the d | 04:38 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 04:16 → running · 23 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 54 |
| Longest silence | **9.0 min** — from 04:25:51, after `relay: row 1 regression:mutual-fund-statement - measuring HEAD to repr` |
| Silences over 2 min | 3 |
| Time with no tool call | **19 min of 23 = 85%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **8 min** | `###########` |
| other - not attributed to a tool | **4 min** | `######` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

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
