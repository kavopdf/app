# P2W Fixer - Run Report

**20 Dec 2026 · slot 02:18 → running IST · 26 min**

## Stage, and the two refusal counts that decide it

| | |
|---|---|
| **Stage** | **B - the pending list.** Stage A is clear: no refusal stands on either renderer |
| Google, page-count refusals | **0 of 243** |
| LibreOffice, page-count refusals | **0 of 244** |
| Pending rows | **191** at claim, **191** at close |
| **Google, pass every check offered** | **13 of 243** - the primary renderer |
| **LibreOffice, pass every check offered** | **62 of 244** - the secondary one, never quoted alone |

## Patches in hand, and what landed

| | |
|---|---|
| Landed this run | **0** |
| In hand, measured, not landed | **1** - `-Dp2w.autoEm=1.10`, and it improves the top three rows on the LibreOffice leg: `mutual-fund-statement` 19.50 -> 0.31, `payslip-label-left-amount-right` 9.27 -> 5.52 (under its 5.59 baseline), `06_rect_paid_stamp_red_transparent` 3.66 -> 1.90 |
| Why not landed | it changes the emitted box on every rewritten page and this run could not re-measure Google page counts across the corpus. Landing on that gap is the trade Stage A forbids |
| Rows closed | **0** |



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
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:06_rect_paid_stamp_red_transparent` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 02:31 | **reverted** | 0/42 | five arms measured on both legs; footer pays 3225 tw (161 pt) of cell growth against Google's measured 26 pt, landing 133 pt high. keepauto=0 byte-identical; gap restored = 3 Google pages; pinned-only |
| 02:44 | **reverted** | 0/38 | same defect family as row 1: the last flow paragraph is a footer whose gap pays the page's charged cell growth. -Dp2w.autoEm=1.10 takes LibreOffice share5 9.27 -> 5.52, below the 5.59 15 Nov baseline; |
| 02:45 | **reverted** | 0/42 | -Dp2w.autoEm=1.10 takes LibreOffice share5 3.66 -> 1.90 (median 1.92 -> 1.44); still above the 0.00 baseline so the row does not close, and the arm is not landable without a corpus Google page-count p |

## Why nothing moved, in this run's own words

> Row 1 was worked with five arms, each measured on both renderers, and nothing was landed. What this
> run established is the exact size of one number the pipeline has been asserting.
>
> The defect is in the emitted bytes and it is arithmetic. The footer paragraph of
> `mutual-fund-statement` is written `w:before="2452" w:line="240" w:lineRule="auto"`; the engine at
> `e46dc8b21^` drew the same footer at `w:before="5677" w:line="9" w:lineRule="exact"`. The 3225-twip
> difference (161.25 pt) is the `cellGrowTw` the page is charged for the height Google adds inside table
> cells, and the footer's gap pays all of it. Google's own export of that page grows the body about
> **26 pt** - the first table line moves 492.4 -> 518.6 pt - so the footer lands at **678.3 pt** where
> the source drew it at **811.4 pt**: 133 pt high, in Google and in LibreOffice both. That is the whole
> of `18_displacement` on this document.
>
> Four arms were refuted on the first leg they could be measured on. `-Dp2w.keepauto=0` produces a
> `.docx` byte-identical to HEAD's, every zip entry - it is not this document's lever.
> `-Dp2w.autoEm=1.05` reads 1.26 against 1.10's 0.31. Restoring the footer's gap to 5677 tw is
> **3 Google pages** for a 2-page source: the page genuinely needs a shave, because Google's body is
> 26 pt taller and the footer's own two lines then cross the sheet - so the shave is right and only its
> size is wrong. Narrowing it to `min(cellGrowTw, cellGrowPinnedTw)` makes the LibreOffice leg worse
> (19.50 -> 24.23), so the pinned share is not the smaller number on this page.
>
> One arm is a real candidate and is not landed: `-Dp2w.autoEm=1.10` takes this document's LibreOffice
> share5 **19.50 -> 0.31** with the signature `clean/none` and holds Google at 2 pages of 2. It changes
> the emitted box on every rewritten page, and this run could not re-measure Google's page count across
> the corpus to prove that no document becomes refused. Landing it on that gap is exactly the trade
> Stage A exists to forbid, so it waits for a run that can afford the page-count pass.
>
> A second agent fitted the same charge against `displacement.med_dy` for all 244 records:
> `k = 0.0180 em/line` (CI 0.0100-0.0220), MAE **28.63 pt**, against **578.60 pt** at the 1.18 em the
> engine asserts - 20x. This document's own out-runs read 0.0189 em/line against the 0.1906 em/line the
> charge implies. And `med_dy` does not grow with page depth (r = -0.123), which is the opposite sign
> to what any per-line charge predicts: a per-line constant is a scale estimate, not a predictor, and
> the next run should not land one as if it were.
>
> A correction this run had to make to itself: the first three Google arms all read 4 pages, and the
> reason was not the arms. `git checkout HEAD -- DocxWriter.java` restores the source and does **not**
> rebuild, so they measured the previous engine. Every number above was re-taken after
> `build-engine.sh`, and the arms whose measurement was made on a stale binary were discarded rather
> than reported.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-20 02:31** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `regrgeneral-purpose-01` | fit the per-line Google charge against displacement. | 02:36 | - | - |
| `regrgeneral-purpose-02` | split the 86 regression rows into document damage, i | 02:43 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 02:18 → running · 26 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 41 |
| Longest silence | **10.3 min** — from 02:20:12, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **20 min of 25 = 81%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **16 min** | `##################` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `heartbeat from a run that does not hold fixer: gverify: measuring 2 remaining docs through Google`
- `regression:mutual-fund-statement -> reverted`
- `regression:payslip-label-left-amount-right -> reverted`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 193. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 193 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B - the pending list. MEASURED THIS RUN, not read from the store: Google refused 0 and LibreOffice refused 0 of 244. The store carries no pages_src/pages_out for any of the 244, so its zero is an absent field, not a comparison - the three documents the 15:13 relay called refused were measured on the engine in the tree this run through release p2w-19dec-fixer-3pg with gpage.py: 041122-Account_Opening_Form 9 for 9, Account_Opening_Form_Fillable_filled 9 for 9, Prakashan_Print_Fidelity_Handbook 10 for 10, and the same three are 9/9/10 in LibreOffice. The relay's '11 for 9' does not reproduce; Stage A has nothing to take. PENDING FIRST: 195 rows. Row 1 regression:eq-fraction-03 has 3 of 5 attempts spent - all three measured and reverted (FINDINGS/THE-1-18EM-CHARGE-CANNOT-BE-SCOPED-ON-A-PAGE-PROPERTY-3-ARMS-MEASURED-19DEC-agent.md). DO NOT guess a fourth constant on that charge: 59 of the 89 regression rows and 69 of the 195 pending rows sit on documents the commit that landed it (e46dc8b21) made worse - 114 worse, 3 better, 126 unchanged - and the charge is 12.3 pt per LINE against Google's measured 6.25 pt median page growth on exactly the population it wrecks (FINDINGS/66-PERCENT-OF-THE-PENDING-LIST-IS-ONE-COMMITS-DEBT-19DEC-agent.md). Fit the charge to benchmarks/gverify/*.json displacement.med_dy for all 244 before building again.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## Three rows, one arm

Rows 1 to 3 of the pending list are the same defect family - the last flow paragraph on the page is
a footer whose gap pays the page's charged cell growth - and one arm moves all three:

| row | HEAD share5 | `-Dp2w.autoEm=1.10` | baseline | closes? |
|---|---:|---:|---:|:--|
| `mutual-fund-statement` | 19.50 | **0.31** (`clean/none`) | 12.05 | yes, if Google holds |
| `payslip-label-left-amount-right` | 9.27 | **5.52** | 5.59 | yes, if Google holds |
| `06_rect_paid_stamp_red_transparent` | 3.66 | **1.90** | 0.00 | no, still above its baseline |

Google page count held at 2 of 2 on row 1 through a real Drive round trip. Rows 2 and 3 were not
rendered through Google this run, which is exactly why the arm is not landed.

## The second agent: the pending list is not all document damage

The 191-row queue was taken apart against the committed history, and the regression rows split three
ways - 86 of them, not 89:

| kind | rows | what it is |
|---|---:|---|
| damage to a document | **10** | `word/document.xml` changed inside the interval that wrote the score |
| the instrument | **46** | the row first crossed its baseline on a commit that touched only `RANKING.csv` / `CENSUS` - 27 on `0d7d7a223` (8 Dec, 244 rows replaced in one file) and 19 on `560986db8` (27 Nov) - or moved with the bytes frozen |
| undecidable | **30** | the score was written inside a 17-day hole in the byte manifest (29 Nov - 16 Dec), and the 15 Nov baseline has no committed byte record at all |

The baseline table's provenance is not stated anywhere in it: last written 2026-12-03 by
`586327f1e`, 115 of its 213 original values rewritten since 17 Nov, no engine, scorer, renderer or
date field, and `RENDERER-REBASELINE.json` says it was measured by "a LibreOffice build nobody
recorded". Only one of the 56 commits to `benchmarks/p2w.py` since 14 Nov changes the `share5`
arithmetic (`559552528`, orientation normalisation) and it can only lower a score, so it cannot
explain a rise.

**This is recorded, not acted on.** No row was deleted, re-sorted or exempted on it: the next run
should confirm row by row, with the byte proof, before the list shrinks.
