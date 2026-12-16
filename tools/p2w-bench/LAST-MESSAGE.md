# P2W Fixer - Run Report

**17 Dec 2026 · slot 01:20 → 01:47 IST · 26 min**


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
| **Self-check** | **6 disagreement(s)** - kept change: 1 code commit(s) in this window, first: instrument: the even-shave census, and the page- vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; gverify-lo engines: 1 engine over the 20 row(s) that are not this tree's document vs 224 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (29 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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

## Why nothing moved, in this run's own words

It did not move a document, and it did not expect to: the one arm it could measure is refuted by
its own precondition. What it did move is the measurement - from 195 of 244 documents with 47
verdicts whose .docx was not on the pod, to 244 of 244 on the engine in the tree on both
renderers. Every number in the tables below is now the number the tool owns.

## What this run actually did

**The measurement was 47 documents short, and is now whole.** On arrival `gverify.py --report` read
*195 verified … 4 refused* with **47 of 244 verdicts carrying a `word/document.xml` hash whose .docx
was not on the pod**. That 4 was not the refusal count, it was the refusal count over the part of the
corpus that happened to exist. The corpus was converted 244/244 (`corpus-slice.py`, two slices), the
LibreOffice leg re-measured 244/244 (20 stale rows), the pixel leg re-measured 243/243
(`gate.py --budget 250`, seven calls, `OK: no regressions against baseline`, RANKING/CENSUS
republished), and the tree stamped (`regress.py --stamp`). The number the next run reads is now the
number the tool owns: **7 Google, 0 LibreOffice.**

**One measured attempt on the page-count class, and it is a refutation.** The rank-1 untried arm on
the board was the even-shave scope swap (`carriesRtlText(pg)` → `!ctx.autoPage`, `DocxWriter:2874`).
I added `evenShaveCensus()`, printed under `-Dp2w.debugGaps`, which reports per page the numbers that
scope every arm in this family and that no tool printed before: the Google excess over the sheet, and
the most the page's own top-level gaps can give under the 128-twip per-gap cap. Then I built it and
ran it.

`shaveEvenly` returns 0 and writes nothing when `cap < over`. On the seven refusals:

- `itr-computation-with-slab-table` — over 1111, cap 920. **Cannot fire.** The arm was ranked first on
  a claimed `want 744 / cap 799`; on this engine it is 191 twips short.
- `eq-matrix-05`, `330_cad_drawing_sheet`, `script-devanagari-heavy-08` — **not over at all** (the page
  has slack: -3829, -765, -1328).
- the two Account Opening Forms — 3 sheets owed, and the arm reaches only a 40-twip page.
- `Prakashan` — 2 sheets owed, 1 086 twips reachable.

Applied and built anyway: **4 documents changed bytes, 0 page counts moved on either leg, 0 of 7
refusals cleared.** The only page it shaves in full is `310_court_judgment`, which is **not refused**
and which this exact mechanism is already measured to cost `share@5px` 1.01 → 58.69. The arm is
exactly backwards. Reverted; the census stays
(`FINDINGS/17DEC-THE-EVEN-SHAVE-SCOPE-SWAP-IS-MEASURED-REFUTED-fixer.md`).

**Two numbers that did not describe their thing, fixed at the source.** `PAGE-COUNT-REFUSALS.json`
lists nine documents while the store carries seven — the two superseded entries are now marked
superseded rather than deleted. `HANDOFF.json`'s `next` field carried *both* "the store now carries
seven" and "all nine still refuse at the same page counts"; the second is replaced.

**A guard that swallowed the hard rule.** `skip.py --attempt 00_page_count` answered *"Reset it first"*
— the row stood at 94 attempts and `SKIPPED` — for the one row kind OWNERSHIP 4.1 makes mandatory
while refusals stand. The mandatory branch below it already refused to park a page-count row; the
entry guard ran first and made it unreachable. A mandatory row's skip is now lifted instead of obeyed,
tally and history kept. Attempt 96 is recorded.


### The run before this one said

> The slot I claimed was dead: the :50 run's beacon was 57 minutes old against a 45-minute window, so I
> force-released nothing and claimed at 01:20. Phase is `fix`, STAGE A is the only legal row, and the
> two numbers that decide it are **Google 7 refused, LibreOffice 0 refused** — 244 verified, and
> every check offered passes on **13** of them in Google against **68** in LibreOffice. Google is
> primary and it is the 13 that matters.
>
> One attempt, on `[page-count]`, and it failed on the gate's own number. The measurement behind it is
> the run's real product: **Google's line box is a property of the face, and the engine charges one
> constant — 1.18 em — for every face in the corpus.** I measured eight faces through Drive on a probe
> document (one-line paragraphs, `w:before=600 w:line=13 exact`, 11 pt, box = advance − 30 pt): Times
> New Roman 1.150, Liberation Serif and Sans 1.200 (Google substitutes Arial), DejaVuSans 1.215
> (Verdana), NotoSans 1.362, NotoSansDevanagari 1.304, NotoSerifDevanagari 1.555, NotoSerifTamil 1.561.
> Confirmed on a real corpus document, not just the probe: `script-devanagari-heavy-08` lays its lines
> 47.16 pt apart on a 601 tw `w:before`, so the box Google laid is 1.556 em against the 1.18 the writer
> charges. That is 4.1 pt a line the page's own sum never sees.
>
> And that is the whole of that document's defect. It is 5.8 pt over its sheet: 20 pt of gap clears it,
> measured — head renders 2 pages with the trailing practice sentence alone on page 2, and the same
> document with 400 tw removed from `w:before` renders 1 page with its last ink at 834.5 of 842. The
> writer's model reads the page 67 pt SHORT of the paper, so no arm fires and the page is emitted
> exactly as written.
>
> So I built the per-face charge (measured faces above the 1.18 default only, so it can only ever charge
> more, and only where the charge was too small), converted all 244 documents, and diffed the bytes:
> 3 of 244 moved — `76_devanagari_table`, `77_arabic_rtl_document`, `script-mixed-indian-07` — and no
> refusal cleared. Then the LibreOffice leg, head against arm, on the same instrument that reproduces the
> committed table to the digit: `77_arabic_rtl_document` 73.12 → 71.81 and `script-mixed-indian-07`
> 6.39 → 2.80, but **`76_devanagari_table` 12.25 → 12.97, a document that was fine and is not one of the
> seven**. The corrected charge makes the pinned-growth arm fire 766 tw earlier on it and shave 49 pt of
> ink from a page that was already right.
>
> One document worse is a refusal, so the change is reverted: tree back on `b7c0aa5cdc44e916`, corpus
> re-converted, 0 of 244 `word/document.xml` differ from HEAD, `regress.py --check` PASS. What landed is
> the measurement — the finding, the reverted patch, and attempt 94 on the row — because the next run
> should not have to take eight Drive round trips to learn what a face lays.
>
> Why the correction alone cannot land: four arms read `googleExtraTw` and three of them were tuned
> against 1.18. The pinned-growth arm is the one that cost a document. The next attempt is one arm
> re-based on the per-face charge, measured on the same three documents, which are the only three the
> charge moves at all. The other open measurement is the Computer Modern faces (`CMR10`, `CMMI10`,
> `CMEX10`, `CMSY10`) that carry `eq-matrix-05`'s last equation — that document is 191 pt of model slack
> against 205 pt of spilled content, and I did not measure those faces, so its model error stays
> unexplained rather than explained.
>
> Two agents were deployed. The first mapped all seven refusals against the shave arms in
> `DocxWriter.java`; its cheapest untested lever is a scope swap at the even-shave arm
> (`carriesRtlText(pg)` → the rewrite's own predicate), which this run did not try. The second went at
> the three multi-sheet forms and answered the question the 16 Dec audit left open: a PER-PAGE payment
> does work on five of the seven overflowing segments of each account form, but **pages 5 and 6 of both
> forms hold 13,195 tw of debt and exactly zero `w:before`** — 92 and 77 paragraphs of continuous text,
> no table, no gap — so no shave of any size can reach them, and `Prakashan`'s page 9 is short 6,288 tw
> because 6,197 tw of its in-cell gap sits inside one `hRule="exact"` row where it cannot shorten
> anything. That is the shape of the remaining work: the cheap gaps are gone, and what is left on the
> three forms is debt that lives in flowed text, not in white space.

## The txt

| | |
|:--|:--|
| Measured | **26 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `4PWS-01` | map each of the 7 Google page-count refusals to the  | 01:45 | - | - |
| `463M-01` | which page of 041122 / Fillable / Prakashan overflow | 01:45 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 01:20 → 01:47 · 26 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 20 |
| Longest silence | **18.2 min** — from 01:27:13, after `heartbeat from a run that does not hold fixer: classify stage: regener` |
| Silences over 2 min | 3 |
| Time with no tool call | **24 min of 26 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `###########` |
| other - not attributed to a tool | **3 min** | `###########` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `baseline released`
- `heartbeat from a run that does not hold fixer: classify stage: regenerating the capability table`
- `fixer released (forced)`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 151 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 7, LibreOffice refused 0 - read live off gverify.py --report on engine b7c0aa5cdc44e916, 244 of 244 measured. CORRECTED 17 Dec 01:20: this said 9 on an engine the tree no longer had. The store now carries seven page_count_refused rows (041122, Fillable, Prakashan, 330_cad_drawing_sheet, eq-matrix-05, itr-computation-with-slab-table, script-devanagari-heavy-08); 300_prescription_rx and price-list-right-aligned-amounts left the list when the unpaid-cell-growth arm landed on 16 Dec. FINDINGS/THE-NINE-REFUSALS-RE-MEASURED-ON-THE-TREE-ENGINE-17DEC-relay.md still says nine - it predates that arm; gverify.py --report is the tool that owns the number. THAT NUMBER IS NOW CURRENT: the nine refusals were stamped 7cef7b3b4a2da27c from 15 Dec until 17 Dec, when each was uploaded once, rendered by Drive and re-recorded through gverify --collect; all nine still refuse at the same page counts (FINDINGS/THE-NINE-REFUSALS-RE-MEASURED-ON-THE-TREE-ENGINE-17DEC-relay.md, tools/p2w-bench/PAGE-COUNT-REFUSALS.json carries the extra-page census). The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run


### The run before this one said

> The slot I claimed was dead: the :50 run's beacon was 57 minutes old against a 45-minute window, so I
> force-released nothing and claimed at 01:20. Phase is `fix`, STAGE A is the only legal row, and the
> two numbers that decide it are **Google 7 refused, LibreOffice 0 refused** — 244 verified, and
> every check offered passes on **13** of them in Google against **68** in LibreOffice. Google is
> primary and it is the 13 that matters.
>
> One attempt, on `[page-count]`, and it failed on the gate's own number. The measurement behind it is
> the run's real product: **Google's line box is a property of the face, and the engine charges one
> constant — 1.18 em — for every face in the corpus.** I measured eight faces through Drive on a probe
> document (one-line paragraphs, `w:before=600 w:line=13 exact`, 11 pt, box = advance − 30 pt): Times
> New Roman 1.150, Liberation Serif and Sans 1.200 (Google substitutes Arial), DejaVuSans 1.215
> (Verdana), NotoSans 1.362, NotoSansDevanagari 1.304, NotoSerifDevanagari 1.555, NotoSerifTamil 1.561.
> Confirmed on a real corpus document, not just the probe: `script-devanagari-heavy-08` lays its lines
> 47.16 pt apart on a 601 tw `w:before`, so the box Google laid is 1.556 em against the 1.18 the writer
> charges. That is 4.1 pt a line the page's own sum never sees.
>
> And that is the whole of that document's defect. It is 5.8 pt over its sheet: 20 pt of gap clears it,
> measured — head renders 2 pages with the trailing practice sentence alone on page 2, and the same
> document with 400 tw removed from `w:before` renders 1 page with its last ink at 834.5 of 842. The
> writer's model reads the page 67 pt SHORT of the paper, so no arm fires and the page is emitted
> exactly as written.
>
> So I built the per-face charge (measured faces above the 1.18 default only, so it can only ever charge
> more, and only where the charge was too small), converted all 244 documents, and diffed the bytes:
> 3 of 244 moved — `76_devanagari_table`, `77_arabic_rtl_document`, `script-mixed-indian-07` — and no
> refusal cleared. Then the LibreOffice leg, head against arm, on the same instrument that reproduces the
> committed table to the digit: `77_arabic_rtl_document` 73.12 → 71.81 and `script-mixed-indian-07`
> 6.39 → 2.80, but **`76_devanagari_table` 12.25 → 12.97, a document that was fine and is not one of the
> seven**. The corrected charge makes the pinned-growth arm fire 766 tw earlier on it and shave 49 pt of
> ink from a page that was already right.
>
> One document worse is a refusal, so the change is reverted: tree back on `b7c0aa5cdc44e916`, corpus
> re-converted, 0 of 244 `word/document.xml` differ from HEAD, `regress.py --check` PASS. What landed is
> the measurement — the finding, the reverted patch, and attempt 94 on the row — because the next run
> should not have to take eight Drive round trips to learn what a face lays.
>
> Why the correction alone cannot land: four arms read `googleExtraTw` and three of them were tuned
> against 1.18. The pinned-growth arm is the one that cost a document. The next attempt is one arm
> re-based on the per-face charge, measured on the same three documents, which are the only three the
> charge moves at all. The other open measurement is the Computer Modern faces (`CMR10`, `CMMI10`,
> `CMEX10`, `CMSY10`) that carry `eq-matrix-05`'s last equation — that document is 191 pt of model slack
> against 205 pt of spilled content, and I did not measure those faces, so its model error stays
> unexplained rather than explained.
>
> Two agents were deployed. The first mapped all seven refusals against the shave arms in
> `DocxWriter.java`; its cheapest untested lever is a scope swap at the even-shave arm
> (`carriesRtlText(pg)` → the rewrite's own predicate), which this run did not try. The second went at
> the three multi-sheet forms and answered the question the 16 Dec audit left open: a PER-PAGE payment
> does work on five of the seven overflowing segments of each account form, but **pages 5 and 6 of both
> forms hold 13,195 tw of debt and exactly zero `w:before`** — 92 and 77 paragraphs of continuous text,
> no table, no gap — so no shave of any size can reach them, and `Prakashan`'s page 9 is short 6,288 tw
> because 6,197 tw of its in-cell gap sits inside one `hRule="exact"` row where it cannot shorten
> anything. That is the shape of the remaining work: the cheap gaps are gone, and what is left on the
> three forms is debt that lives in flowed text, not in white space.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-17 02:29** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `4PWS-01` | map each of the 7 Google page-count refusals to the  | 01:45 | - | - |
| `463M-01` | which page of 041122 / Fillable / Prakashan overflow | 01:45 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 01:20 → 01:47 · 26 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 20 |
| Longest silence | **18.2 min** — from 01:27:13, after `heartbeat from a run that does not hold fixer: classify stage: regener` |
| Silences over 2 min | 3 |
| Time with no tool call | **24 min of 26 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `###########` |
| other - not attributed to a tool | **3 min** | `###########` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `baseline released`
- `heartbeat from a run that does not hold fixer: classify stage: regenerating the capability table`
- `fixer released (forced)`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 151 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 7, LibreOffice refused 0 - read live off gverify.py --report on engine b7c0aa5cdc44e916, 244 of 244 measured. CORRECTED 17 Dec 01:20: this said 9 on an engine the tree no longer had. The store now carries seven page_count_refused rows (041122, Fillable, Prakashan, 330_cad_drawing_sheet, eq-matrix-05, itr-computation-with-slab-table, script-devanagari-heavy-08); 300_prescription_rx and price-list-right-aligned-amounts left the list when the unpaid-cell-growth arm landed on 16 Dec. FINDINGS/THE-NINE-REFUSALS-RE-MEASURED-ON-THE-TREE-ENGINE-17DEC-relay.md still says nine - it predates that arm; gverify.py --report is the tool that owns the number. THAT NUMBER IS NOW CURRENT: the nine refusals were stamped 7cef7b3b4a2da27c from 15 Dec until 17 Dec, when each was uploaded once, rendered by Drive and re-recorded through gverify --collect; all nine still refuse at the same page counts (FINDINGS/THE-NINE-REFUSALS-RE-MEASURED-ON-THE-TREE-ENGINE-17DEC-relay.md, tools/p2w-bench/PAGE-COUNT-REFUSALS.json carries the extra-page census). The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## Committed

`9f68aa189` on `main` — 30 files. The instrument, the finding, the `skip.py` guard, the attempt
records, the refreshed measurement (RANKING.csv, CENSUS, STATE.json, 20 LibreOffice rows),
PAGE-COUNT-REFUSALS.json and HANDOFF.json. `regress.py --check` **PASS** before the commit and the
post-commit gate passed again. Instrument verified byte-neutral: `310_court_judgment`'s
`document.xml` is `810dd79176d10499` before and after the rebuild, and 8 documents match HEAD byte
for byte with it in the tree.

## What remains

The seven Google refusals, and the mechanism is now the question rather than the scope. Every refused
page is over by more than its top-level `w:before` stock can pay — 191 to 9 000 twips short — so the
surplus sheet does not come from the gap stock, and no dose of the even shave can reach it. The
census says where to look next: the forms' and `Prakashan`'s surplus is 3, 3 and 2 whole sheets of
drawing and image content on pages the model believes fit, which is the anchor-charge and shape-
coalescing family, not the spacing family. The instrument that measures the first family is now in
the tree; the one that measures the second does not exist yet.

One thing I could not explain and did not paper over: `eq-matrix-05`'s `document.xml` is not
reproducible across two builds of one engine (`a8490b6b` from the 02:04 build, `f8180b4e` twice
since, with and without debug flags). The four documents that differ are the image-heavy ones, so the
OCR sidecar is the likely cause. The store's currency key is that same hash, so this is worth its own
run.
