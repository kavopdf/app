# P2W Fixer - Run Report

**17 Dec 2026 · slot 13:35 → running IST · 18 min**


## The stage, and the two numbers that decide it

**STAGE A.** Google refused **7** of 244, LibreOffice refused **0** of 244. While either is above
zero the only legal row is `[page-count]`, and that is the only row this run took. No class was
opened and the pending list was not re-sorted.

| | |
|---|---:|
| **Documents clean in Google** (primary) | **13** of 244 |
| Documents clean in LibreOffice (secondary) | **76** — on the same 237 documents Google was scored on |
| Refused, page count - Google | **7** of 244 |
| Refused, page count - LibreOffice | **0** of 244 |


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |

## Progress

| Check-instances passing | **9536** of 10315 (92.4%) on 237 documents |
| Check-instances still failing | **779** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify-lo engines: 1 engine over the 41 row(s) that are not this tree's document vs 203 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (40 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (237 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.57%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **237** re-measured on this engine - **0** of the 237 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **7** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 13:50 | **reverted** | 0/7 | Removed the carriesRtlText scope from the even-shave arm and raised EVEN_SHAVE_STEP_TW 128->160, to let the arm pay a non-RTL page's Google debt out of its own gaps (itr reads 1111 tw of debt over 10 |

## Why nothing moved, in this run's own words

> Because the seven refusals that remain are not a line-box problem, and the one arm that could be
> tuned to reach them cannot pay for them.
>
> The writer's own Google model was measured page by page this run, with `-Dp2w.debugGaps=1`. For
> **four** of the seven it says the page has room - 330_cad_drawing_sheet by 38 pt, eq-matrix-05 by
> 191 pt, script-devanagari-heavy-08 by 66 pt, Prakashan by 5557 tw on its first page - and Google
> still adds a sheet. An arm that pays a modelled debt cannot fire on a page with no modelled debt,
> so every shave in this file is structurally unable to touch them. What is on those pages is a
> page-positioned shape in a trailing carrier paragraph, and text-box text that Google flattens into
> the flow and re-lays from the top of the sheet. That is a construct problem, not a spacing problem.
>
> The other three the model already knows are over, by more than `EVEN_SHAVE_MAX_TW` (1200 tw) on the
> pages that matter: 041122 reads 17983, 14732 and 23790 tw of excess; Fillable the same; itr reads
> 1111 tw against a 1080-tw cap. Attempt 120 raised the per-gap cap to 160 tw and removed the RTL
> scope that had confined the arm to the one document it was first proved on. It fired on 25 pages
> instead of 2 - and on 21 documents that are not refused at all, while on the three of the seven it
> does reach it fires on the wrong page. Reverted, because 21 pages of gap displacement is a real cost
> and it bought no refusal.
>
> The change that would work is not a constant. `loFaceEm` is a measured per-face line-height table on
> the LibreOffice side; the Google side has a flat `GOOGLE_LINE_EM = 1.18` for every face, and the
> Devanagari substitute face lays about 1.7 em. Giving the Google arm the same table, with 1.18 as the
> fallback for an unmeasured face, leaves every unmeasured face byte-identical - so it can be measured
> on a handful of documents instead of all 244. That is the next run's change, and it is written up in
> `FINDINGS/THE-SEVEN-GOOGLE-REFUSALS-MEASURED-PER-PAGE-17DEC-agent.md`.

### The run before this one said

> Nothing moved because the one arm that would have moved it — the body-line Google charge, scoped to
> one-sheet sources — clears two refusals and, at the same time, rewrites three pages that Google was
> not spilling. The model cannot tell those pages apart: all five read `written + extra > budget`, and
> the writer has no term that says which page Google actually spills. The gate's rule is absolute, so
> the arm is recorded, not landed. The full measurement is in
> `FINDINGS/17DEC-THE-LINE-CHARGE-CLEARS-TWO-REFUSALS-AND-COSTS-THREE-DOCUMENTS-ONE-CHECK-fixer.md`.

Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-17 11:01** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Google page-count refusal diagnosis - 7 docs, per-extra-page` |  | - | - | not recorded |
| `Why fixer runs die at release - release gate has no ownershi` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 13:35 → running · 18 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 19 |
| Longest silence | **11.5 min** — from 13:38:26, after `reading the engine pagination model for exact line height` |
| Silences over 2 min | 2 |
| Time with no tool call | **14 min of 17 = 82%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| fix - diagnose and change the engine | **14 min** | `##################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **1 min** | `##` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 38 min, last heartbeat`
- `00_page_count -> reverted`
- `fixer released (dead claim, not this run's)`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 151 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 7, LibreOffice refused 0 - read live off gverify.py --report on engine b7c0aa5cdc44e916, 244 of 244 measured. CORRECTED 17 Dec 01:20: this said 9 on an engine the tree no longer had. The store now carries seven page_count_refused rows (041122, Fillable, Prakashan, 330_cad_drawing_sheet, eq-matrix-05, itr-computation-with-slab-table, script-devanagari-heavy-08); 300_prescription_rx and price-list-right-aligned-amounts left the list when the unpaid-cell-growth arm landed on 16 Dec. FINDINGS/THE-NINE-REFUSALS-RE-MEASURED-ON-THE-TREE-ENGINE-17DEC-relay.md still says nine - it predates that arm; gverify.py --report is the tool that owns the number. THAT NUMBER IS NOW CURRENT: the nine refusals were stamped 7cef7b3b4a2da27c from 15 Dec until 17 Dec, when each was uploaded once, rendered by Drive and re-recorded through gverify --collect; the SEVEN still refuse at the same page counts (tools/p2w-bench/PAGE-COUNT-REFUSALS.json carries the extra-page census and marks 300_prescription_rx and price-list-right-aligned-amounts superseded). CORRECTED 17 Dec 03:00 by the fixer run: this sentence said "all nine", which the store has not carried since the unpaid-cell-growth arm landed on 16 Dec - the same field said "seven" three sentences earlier. It was corrected once already this run and the correction was lost when a later commit of this file took the older copy; check this sentence survived before quoting nine. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## What landed

One commit, `7f2562409`, and it is pipeline, not documents.

**`round.py --release-dead-fixer`** - a dead predecessor's claim can be freed in the minute it is
found instead of after `CLAIM_STALE_MIN`. Measured this run: the :50 run claimed at 12:01:20, beat
for the last time at 12:39:37 while "writing the report", and stopped. `--release-fixer --force`
answered *"refused: 0 agent(s) with --force"*, because every gate in `release()` asks what the
caller did and the caller had just arrived. The slot aged out: 55 minutes of a 45-minute slot lost,
1.24 slots per death. `release(dead=True)` releases only a claim this sandbox does not hold, and
only once it is already stale by the same limit `claim()` reaps on; it refuses the caller's own
claim, so a live run cannot reach its own slot through it, and every existing gate is untouched
when the flag is absent. Five unit cases pass: foreign+stale releases, foreign+fresh refuses,
own+stale refuses, foreign with a fresh beacon refuses, no claim refuses. Both regression gates PASS
on the full corpus.

## Rows closed

**0.** Attempt 120 proved the even-shave arm cannot pay any of the seven; that closes a hypothesis,
not a row. `00_page_count` stays open with 7 documents.

## What remains

The seven, and the measurement that says what the next run should do: four of them have no modelled
debt at all, so the fix is the constructs on those pages - a page-positioned shape in a trailing
carrier paragraph, and text-box text Google flattens into the flow. The one clean model error is
`script-devanagari-heavy-08`, where `GOOGLE_LINE_EM` is a flat 1.18 for every face while `loFaceEm`
is a measured table and the Devanagari face lays about 1.7 em. Give the Google arm the face table
the LibreOffice arm already has, with 1.18 as the fallback: an unmeasured face stays byte-identical,
so it can be measured on a handful of documents instead of 244.

## Timing

| | |
|---|---:|
| Slot claimed | **13:35** |
| Attempts recorded | **1** on `00_page_count` (attempt 120, reverted) |
| Kept | **0** |
| Agents deployed | **2**, both before the tenth minute |
| Run began | **13:15** (the relay found the :50 claim dead and took the slot at 13:35) |

## One thing this run got wrong, and corrected

Its own unit test drove `release(dead=True)` through a monkeypatched `load()` and so released the
slot the run was holding: `RUN.json` was archived as a 15.5-minute killed run and `fixer_started`
was re-stamped. Both were put back to the truth from `TIMELINE.jsonl` (claim at 13:35:23) and the
false archive row was removed. The patch is sound; the test should have run against a copy of the
state file, not the live one. That is written into the finding as well.
