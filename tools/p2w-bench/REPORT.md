# Fixer report - 2027-01-02 03:00

```
# P2W Fixer - Run Report

**02 Jan 2027 · slot 03:00 → running IST · 27 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **48** |
| **Clean - every check offered, derived by truthnow.py** | **48** of 244 |
| Engine the count describes | 67b6838169db6e7a |
| Age of that measurement | 190 min |
| Clean across **all** engines | **48** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **81** on the engine in the tree, **81** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9925** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **714** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **48** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **48** of those 48 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (130 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.40%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **48** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:24 | **lead** | 0/244 | attempt 128 (2 Jan, this run): DIAGNOSIS ONLY, two sub-agent measurements, no engine change. (A) THE GOOGLE ROW-STAIRCASE CEILING IS 0 OF 44 per-row: laidTw(d) excess is 449.6 pt over 648 rows (36% of mean /dy/) but removing it per row clears none (1 by whole-document subtraction, 3 sign-aware, all  |

## Why nothing moved, in this run's own words

> No engine change was built this run. Attempt 128 is a diagnosis: two sub-agents (2 of 2 used), both
> landed, both committed under FINDINGS. What they measured closes the door the 01 Jan run left open,
> and re-confirms a door already closed.
>
> **1. The Google row-staircase is not the lever — its ceiling is 0 of 44.**
>
> `laidTw(d) = (round(d/15)+1)*15` is the height Google lays a declared `w:trHeight` at, so every
> table row is laid one 0.75 pt bucket above its declaration. Over the 44 documents whose only failing
> Google check is `18_displacement` that excess is **449.6 pt across 648 rows** (mean 10.2 pt a
> document, max 34.2), about **36 % of the mean |dy|**. But removing it per row — the physically right
> model, each run credited only the rows above it — clears **0 of the 44**. Subtracting the whole
> document's excess from every run clears 1 (`73_marksheet_subject_marks_grade`), sign-aware clears 3;
> both are upper bounds because the stored `out_runs` are only the top 40 by |dy| and the dy of runs
> inside tolerance is not stored. Pearson(excess, med_dy) = 0.12; the excess is a function of row
> count (0.96), not of how far the page moved.
>
> **2. The residual is a constant whole-page offset, and the huge tail is not one mechanism.**
>
> Position-verified (each out_run matched to its source span, unique-text anchors only): **30 of 44 are
> ramps** (the staircase, median 0.51 pt/row against the predicted 0.67), 6 uniform, 6 scatter. After
> the staircase the dominant term is a **constant page offset of +5.5 pt median** (IQR 0.2-13.0).
>
> The very large outliers (30-566 pt) are the checker pairing a repeated cell value with a different
> row — `341_shipping_manifest`'s `INNSA` 328.3 = 29.3 + 23 x 13.00 pt. That is a real defect in
> `verify_google.py::_match` (nearest unused render run of the same normalised text, greedy, no
> distance gate), but it is **not** the cause of failure: the 31 Dec finding `18_dA-93` proved 47 of 47
> solo documents fail regardless of pairing, because the failure is carried by runs whose text occurs
> exactly once on the page. So no run should be spent on the matcher.
>
> **3. The genuinely worst runs sit at the foot of the page.**
>
> Top 5 of the 10 largest `worst_dy`: 15 of 50 runs are a trailing body-paragraph block at 89-97 % of
> page height, in the docx the body paragraph(s) after the last table, displaced **-82.7 to -191.5 pt**
> (negative — the docx closes the page-foot gap). None is in a header or footer, none follows a page
> break or a drawing. 30 are the duplicate-text matcher artifact; 5 are unique-text table runs at
> +6.5 to +14.6 pt.
>
> So the class is now measured to two remaining terms, both small and neither a single construct: a
> +5.5 pt whole-page offset and a page-foot block of -83 to -192 pt on the documents whose last element
> is a table. No engine change was built because no construct in hand addresses either at the size the
> tolerance needs.

### The run before this one said

> No engine change was built this run. Both sub-agent readings are committed under FINDINGS and both
> close a door that the last ten attempts were still pushing on.
>
> **1. The exact-line over-charge is real, and it is not a page-level shift.** Google ignores
> `w:lineRule="exact"`: a paragraph that CARRIES runs is laid at `r_face x w:sz` (Arial/TNR 1.1499),
> an EMPTY one at `max(2.65 pt, 2.29 x declared)`. On `balance-sheet-two-columns-of-figures` the
> 13.44 pt uniform offset decomposes to: pre-table spacer `w:line="76" exact` (declared 3.80, Google
> 8.95) **+5.15**, between-tables spacer `w:line="1"` **+2.60**, header-cell hairline **+0.96**,
> data-cell hairlines **+1.17**, residual **+3.91** — and the four flow paragraphs above the table
> are the four runs still INSIDE tolerance, so `w:pgMar/@w:top` and the flow `w:before`s are right.
> On `table-with-merged-cells` the 15.50 pt is the hairline cell box (`w:line="10" exact` at 7.0 pt:
> Google lays 8.05 pt, declared 0.50) **+7.56**, the spacer **+6.39**, the row border **+1.25**.
>
> **2. That family is now measured to its ceiling, and the ceiling is one document.** Modelling all
> three terms over the 44 documents whose only failing Google check is `18_displacement`, and
> removing ALL of them, clears exactly **1** — `303_discharge_summary`, by 0.48 pt. The corpus total
> of the three terms is 636.6 pt (empty spacers 328.9, exact paragraphs with runs 240.6, auto-line
> face drift 67.2) against displacements that reach 100-566 pt; the residual `stored dy - charge` is
> above tolerance on 32 of the 44. Nearest miss: `41_coloured_headings_white_bg` (3 runs left out
> against a page budget of 2, three over-corrected to -4.5 pt).
>
> **So no further spacer / cell-box / face-box arm can clear this class at scale.** What is left in
> the residual on the table documents is a **Google table-row-pitch law nobody has measured**:
> `table-with-merged-cells` advances 38.05 pt per row against a source pitch of 36.8 with
> `trHeight` 18 pt and cell content 11.9 pt, and no one of the three terms accounts for it.
>
> Both sub-agents were used (2 of 2), both returned a number, and neither was a substitute for an
> attempt: no change in the tree, so no before/after measurement of my own.
>
>
> No engine change was built this run. The two levers that could move the 44 solo `18_displacement`
> documents were each measured this run and each is blocked by a measured wall:
>
> 1. **The pitch-exact face box** (the DejaVuSans/DejaVuSerif direction of `faceBoxShiftTw`) cannot be
> widened past the 9 pt size cap that attempt 125 landed: its Google gain is exact pitch, but
> LibreOffice's box is the smaller one (1.1641 em against Google's 1.2153), so every rewritten line
> rises in LibreOffice. This run measured that the gap CANNOT be closed with `w:line`: Google honours
> `w:line` under `lineRule="auto"` exactly and linearly (ratio 1.00000 at 7 values x 2 faces x 2
> sizes), and LibreOffice truncates the same multiple to a whole percent, so `(L/240)*r_g` is greater
> than `pct*r_lo` for every L. The construct can be made LO-cheaper, never LO-free.
> 2. **The spacer charge** (an exact line is charged max(2.65 pt, 2.29 x declared)) is already an auto
> line on the 16 drawing-free documents (attempt 114, landed); widening it to drawing-carrying
> documents lost 59_shape_anchor on 22 documents in attempt 112 and the one docx-visible predicate
> proposed to separate them (the sub-agent of attempt 112) admits a known loser and refuses a known gainer.
>
> And on the 44 documents themselves the two levers were decomposed this run: spacer charge alone clears
> 0 of 44, face-box drift alone clears 0 of 44, both together clear 2 (`303_discharge_summary`,
> `370_offer_letter`) - and both levers' current scopes each exclude 303 (tallest w:sz 13 pt > 9 pt; the
> document carries a drawing). So a single-lever arm cannot move this class at all, and the arm that
> could (both levers, one scope) has no docx-visible predicate yet.
>
>
>
>
> Stage C, class `18_displacement`. Google refused 0 of 244, LibreOffice refused 0 of 244, `snapshot.py`
> CLEAR, Google clean 47 of 244 / LibreOffice 81. The gate hands out `18_displacement` - dead by the
> ledger (117 recorded attempts) but the only class in the .docx half with a document its check alone
> can finish: 188 documents fail it, 45 fail nothing else.
>
> **What this run did.** No engine change. Attempt 123 is a diagnosis: two sub-agents, both landed, both
> committed under FINDINGS.
>
> **What the sub-agents found.**
>
> `342_packing_list`'s 11.28 pt offset at the table header row decomposes to 0.01 pt: the six flow
> paragraphs above the table **+7.47**, the `w:line="47" w:lineRule="exact"` spacer **+3.03**, the
> header cell's own baseline offset inside its row **+0.78**, page top margin **0.00**. The 5.66 pt step
> from the header row to row 1 is **+0.50** (trHeight 320 tw -> laid 330 tw, the 15-twip bucket, the same
> +0.50 every row carries) **plus 5.16 pt**, because the bold 7 pt header run content-drives that row to
> 21.66 pt against the 16.5 pt its declaration lays. The face-box term the engine's table carries
> (1.2153 em) is only 3.35 pt of the 7.47: the residual is a substituted-face **line box of 1.2946 em
> per line with ascent 1.054 em**, against DejaVuSans's 0.943 em ascent - a number no table the writer
> reads carries.
>
> And a **docx-visible guard for the staircase rung exists**: every `w:tr` with `w:trHeight hRule="atLeast"`
> must declare more than its own tallest `w:tc` cell content height (`slack_min > 0`). 88 of 244 documents
> admitted; it excludes **both** attempt-106 losers (`eway-bill`, `purchase-order`, both slack 0) and
> keeps **both** gainers (`bank-statement-5-pages` slack 156, `table-across-page-break-repeated-header`
> slack 116). 2956 candidate predicates were swept and 21 features cannot separate at any cut - drawings
> and anchors, `w:pict`, tallest `w:sz`, `lineRule` auto vs exact, the `w:trHeight` values, table and row
> counts, `cantSplit`.
>
> **Why it was not built.** The guard is a 2-positive / 2-negative separation and has never been measured
> in Google; attempt 106 gained 2 checks and **0 documents clean** even with its two losses excluded. So
> the arm buys progress inside a class and needs its own full-corpus Google + LibreOffice leg to be
> honest about that. Building it is the next run's first job, and the guard is the part that has never
> been tried.
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).
>
> Accounts share 20% of their significant words - a different account (the cut is 50%).

Accounts share 21% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2027-01-02 01:22** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_drowstair-01-01` | Independently quantify the Google laid-height stairc | 03:13 | 03:16 | 3 min |
| `18_dresid-02-01` | Find the dominant residual term on the 44 solo-18 do | 03:17 | 03:24 | 7 min |

## Timing

| | |
|:--|:--|
| Slot window | 03:00 → running · 27 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 64 |
| Longest silence | **7.2 min** — from 03:17:01, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **10 min of 24 = 45%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **16 min** | `###############` |
| fix - diagnose and change the engine | **7 min** | `#######` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 105 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. Stage C, class 18_displacement. The exact-line lever family is now MEASURED TO ITS CEILING: removing all of it clears 1 of the 44 solo docs (303_discharge_summary). Do NOT build another spacer/cell-box/face-box arm - the ceiling is proved in FINDINGS/02JAN-EXACT-LINE-LEVER-CEILING-IS-1-OF-44-RESIDUAL-IS-TABLE-ROW-PITCH-02JAN-agent.md. The residual on the table documents is a Google TABLE-ROW-PITCH law: merged-cells advances 38.05 pt/row against a source pitch of 36.8 with trHeight 18 and content 11.9, and none of the three exact-line terms explains it. Measure that law with a probe before building anything.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
