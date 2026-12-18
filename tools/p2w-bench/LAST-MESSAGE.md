# 18 DEC FIXER - STAGE A, GOOGLE 4 REFUSED / LO 0, ONE ARM CLEARED A REFUSAL AND WAS REFUTED ON THE PIXEL LEG

**Stage A.** slot 08:54 -> running IST. Google refused **4**, LibreOffice refused **0** - both read live off `gverify.py --report`
after the corpus was built and fully scored on this pod. While either is above zero the only legal row
is `[page-count]`, and that is the only kind touched.

**No patch landed. No refusal count was lowered. The one arm that reached Google 4 -> 3 was refuted by
its own pixel leg at corpus scale, reverted, and recorded as attempt 150.**

| | Google | LibreOffice |
|---|---:|---:|
| documents clean, every check offered | **13** | **68** |
| documents refused (page count) | **4** | **0** |

The four refusals, unchanged: `041122-Account_Opening_Form` 12/9, `Account_Opening_Form_Fillable_filled`
12/9, `Prakashan_Print_Fidelity_Handbook` 12/10, `eq-matrix-05` 2/1.

**What the pitch-in-line arm bought, before it was refuted:** `eq-matrix-05` 2 -> 1 (CLEARED,
450 characters preserved, ink bottom 817.3 of 842.0 pt) and `Prakashan` 12 -> 11. **What it cost:**
`410_form_xobject_reused` 0.00 -> 62.44, `417_rotate180_and_mirrored` 5.50 -> 66.79,
`script-bengali-02` 2.84 -> 63.71 and four more. The 8-document pixel screen had read 8 of 8 "same".
The cost is structural - preserving the advance while moving height into the box lifts every baseline
by `0.2 * delta`, and cancelling the lift grows the advance by the same amount.

**Left standing:** engine reverted to `d68eac4fcd2fedff`, corpus rebuilt on it, all 243 re-scored on
HEAD, `regress.py --check` **PASS**. Finding:
`FINDINGS/PITCH-IN-LINE-IS-REFUTED-AT-CORPUS-SCALE-18DEC-fixer.md`.

**New this run, and Stage-A work for the next one:** scoring HEAD's engine for the first time exposed
`script-mixed-indian-07` at **32.46** against a frozen baseline of **6.39** - a regression hidden for
weeks because `benchmarks/RANKING.csv` was measured on `7cef7b3b4a2da27c` and never on the engine in
the tree.

---

# P2W Fixer - Run Report

**18 Dec 2026 · slot 08:54 → running IST · 57 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 5 documents |

## Progress

| Check-instances passing | **9193** of 9945 (92.4%) on 228 documents |
| Check-instances still failing | **752** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify engines: 2 engines over the 12 row(s) that are not this tree's document: 19282927258e6ed6=8, 7cef7b3b4a2da27c=4 vs those rows are a sum across builds; 232 row(s) are the tree's document; gverify-lo engines: 2 engines over the 48 row(s) that are not this tree's document: d68eac4fcd2fedff=45, 7cef7b3b4a2da27c=3 vs those rows are a sum across builds; 196 row(s) are the tree's document; oldest Google stamp: 2026-12-15T16:01:44 (60 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.57%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **228** re-measured on this engine - **12** of the 240 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 12 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **4** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:51 | **reverted** | 0/None | pitch-in-line (-Dp2w.pitchinline) folded into w:line by default: Google eq-matrix-05 2->1 CLEARED, Prakashan 12->11, forms 12/12 - refusals 4->3 - but the full-corpus pixel leg reads 1 document worse |

## Why nothing moved, in this run's own words

> Nothing moved because the one construct that cleared a Google refusal had a cost the pipeline had
> never measured, and measuring it at full corpus scale is what refuted it.
>
> The pitch-in-line arm (`-Dp2w.pitchinline`, already in the tree gated OFF and never measured at
> corpus scale) folds the line pitch out of `w:before` and into `w:line`. It works on the primary
> renderer: eq-matrix-05 went 2 pages to 1 - CLEARED, against a control converted in the same session
> - and Prakashan went 12 to 11. Google refusals 4 -> 3, content byte-identical.
>
> It is refuted by its own pixel leg. Landing it and scoring all 243 documents made rank.py read seven
> documents displaced hard: 410_form_xobject_reused 0.00 -> 62.44, 417_rotate180_and_mirrored
> 5.50 -> 66.79, script-bengali-02 2.84 -> 63.71, script-malayalam-06 5.29 -> 57.95, checkbox-blank-05
> 0.00 -> 54.07, 20_numbered_list_separate_column_txtpos 0.02 -> 52.88, 412_page_labels_roman
> 0.00 -> 52.76.
>
> The cost is structural, not a tuning error. A line's baseline is `before + 0.8 * box`. Moving the
> pitch out of `before` and into the box lifts every baseline by `0.2 * delta`; cancelling that lift
> makes the advance grow by the same amount. No setting preserves both, so a reader that ignores
> `exact` cannot be charged the page's pitch without the text moving.
>
> The 8-document pixel screen read 8 of 8 "same" before the corpus pass, and so did the 6-document
> screen on 16 Dec. A screen that size cannot see this arm's cost. That is the finding: the corpus pass
> is not a formality, and the 16 Dec arm was correctly not landed.
>
> Three further arms were refuted without spending a build, each by a measurement rather than an
> argument: routing ruled-table cell boxes to the page carrier has ZERO dose on these four documents
> (0 of 2653/2656/502/36 anchors sits inside a w:tc); moving the final paragraph's anchors out of it
> changes nothing (still 2 pages); and pinning the 11 `atLeast` rows exact at natural height changes
> nothing (still 2 pages), as does stripping all 36 anchored shapes - so the surplus sheet is the text
> flow, not the drawing objects.
>
> Separately, scoring HEAD's engine for the first time exposed a regression nobody could see while the
> committed table was measured on an older engine: script-mixed-indian-07 renders 32.46 against a
> frozen baseline of 6.39. That is Stage-A work for the next run and it is left visible, not frozen.

### The run before this one said

> The four Google page-count refusals were not cleared because the only construct the engine has
> for a page it believes is over budget makes the page TALLER, not shorter.
>
> Attempt 147 charged the 35 anchored text-box wrapper paragraphs of eq-matrix-05 at the size of the
> text they carry (243 tw each at 10.5 pt) instead of charging them nothing, which is what the engine
> did. The charge is correct: Google's own export of the same bytes lays 1063 pt of text where the
> model billed 650 pt. But raising the charge pushes the page into the auto construct, and the engine
> prints its own verdict on that construct: AUTOPAGE exact=16778 google=20649 auto=26760. Auto is
> 6,000-9,000 twips ABOVE what Google lays, not below it. So the rewrite inflates the sheet it was
> meant to compress: 041122 12 -> 14, Fillable 12 -> 14, Prakashan 12 -> 19, eq-matrix-05 2 -> 2.
>
> That is the mechanism behind the 182-document cost of the autoBox arm, and it is why the
> 17DEC-THE-UNCHARGED-TAIL three-change plan cannot work as written: change 1 raises the charge and
> changes 2 and 3 make more pages take the construct that raises them.
>
> The class needs a construct that lays FEWER or SHORTER line boxes in Google, not a different charge.
> eq-matrix-05 page 1 draws 40 line bottoms at a 13.4 pt median gap on an 841.89 pt sheet and Google
> lays each as its own box, so the page carries 78 lines where the sheet holds 62.

Accounts share 11% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 04:30** |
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
| Slot window | 08:54 → running · 57 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 237 |
| Longest silence | **8.2 min** — from 08:57:20, after `Stage A: corpus built on d68eac4f, Google 4 refused / LO 0, reading fi` |
| Silences over 2 min | 6 |
| Time with no tool call | **25 min of 57 = 45%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `#` |
| build - compiling the engine | **4 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **48 min** | `###################` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 10 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 12 min, last heartbeat`
- `eq-matrix-05 Google 2->1 with the folded-pitch line box; testing the other three refusals`
- `score-slice: slice 1 starting, 243 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 150 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 7, LibreOffice refused 0 - read live off gverify.py --report on engine b7c0aa5cdc44e916, 244 of 244 measured. CORRECTED 17 Dec 01:20: this said 9 on an engine the tree no longer had. The store now carries seven page_count_refused rows (041122, Fillable, Prakashan, 330_cad_drawing_sheet, eq-matrix-05, itr-computation-with-slab-table, script-devanagari-heavy-08); 300_prescription_rx and price-list-right-aligned-amounts left the list when the unpaid-cell-growth arm landed on 16 Dec. FINDINGS/THE-NINE-REFUSALS-RE-MEASURED-ON-THE-TREE-ENGINE-17DEC-relay.md still says nine - it predates that arm; gverify.py --report is the tool that owns the number. THAT NUMBER IS NOW CURRENT: the nine refusals were stamped 7cef7b3b4a2da27c from 15 Dec until 17 Dec, when each was uploaded once, rendered by Drive and re-recorded through gverify --collect; the SEVEN still refuse at the same page counts (tools/p2w-bench/PAGE-COUNT-REFUSALS.json carries the extra-page census and marks 300_prescription_rx and price-list-right-aligned-amounts superseded). CORRECTED 17 Dec 03:00 by the fixer run: this sentence said "all nine", which the store has not carried since the unpaid-cell-growth arm landed on 16 Dec - the same field said "seven" three sentences earlier. It was corrected once already this run and the correction was lost when a later commit of this file took the older copy; check this sentence survived before quoting nine. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
