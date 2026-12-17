# P2W Fixer - Run Report

**17 Dec 2026 · slot 09:00 → 09:41 IST · 41 min**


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
| **Self-check** | **5 disagreement(s)** - gverify-lo engines: 1 engine over the 41 row(s) that are not this tree's document vs 203 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (36 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (233 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 09:14 | **reverted** | 0/244 | MERGE PAGE RULES - the arm FINDINGS/16DEC-THE-IMAGES-ONLY-SHEET-SPEC-agent.md specified and nobody had built. Built as written: page-level pass, one anchor per (lineRgb,lineWidth) group for the page's text-less stroke-only shapes, -Dp2w.mergeRules behind a property, geom()'s single <a:path> template |
| 09:33 | **reverted** | 0/244 | ATTEMPT 105 FINISHED, AND IT IS NET ZERO. FINDINGS/17DEC-THE-AUTO-CONSTRUCT-SCOPED-TO-ONE-SHEET-CLEARS-TWO-REFUSALS-GATE-BLOCKS-LANDING.md left two defaults unlanded (p2w.lineRule=auto, p2w.autoScope=single) plus a named candidate: gate footPart()'s xmlBottomTw on the mode so the foot paragraph move |
| 09:38 | **reverted** | None/None |  |

## Why nothing moved, in this run's own words

> The one arm this run built was aimed at a page the model can see, and the secondary renderer
> refused the payment.
>
> `-Dp2w.debugGaps=1` on the tree engine showed that of the four single-sheet Google refusals only
> `script-devanagari-heavy-08` has a judged slack inside the GOOGLE_UNDERCOUNT_TW band (1328 against
> 1531) with a shortfall (203 twips) that its own 12 gaps can pay under the one-line cap. The BODYGAP
> arm computes that 203 and calls `shaveLastBodyGap`, which returns 0 because the page's last block is
> not a body line. One line - `if (gaveTw == 0) gaveTw = shaveEvenly(pg, wantTw);` - pays it.
>
> Measured both legs on this pod. Google: the document goes 2 pages -> 1, 27 other changed documents
> unchanged, 0 worse, Google refused 7 -> 6. LibreOffice, against a HEAD control rebuilt on this pod
> from the same sources: 9 documents worse, 0 better, including `script-devanagari-heavy-08` itself
> (45/47 -> 43/47). Every twip an even shave takes out of a top-level w:before is a twip LibreOffice
> lays the line at, so 0.85 pt a gap still displaces lines (18_displacement) and moves anchors
> (59_shape_anchor).
>
> No scope rescues it: the document that gains carries one table and `317_rti_response`, which pays,
> carries none. A dose small enough for the LO leg is smaller than the 203 twips the page owes.
>
> The other three are not this defect and no payment arm reaches them: `330_cad_drawing_sheet` and
> `eq-matrix-05` FIT the model (slack 765 and 3829) and spill in Google, so the model undercounts by
> more than 1531 twips and there is no debt to aim at; `itr-computation-with-slab-table` reads -1111
> judged slack, and the payment at `:2784` is a sign test, so it pays nothing.
>
> The arm is kept as a patch, the attempt is recorded as 112 in ATTEMPTS.json, and the engine is at
> HEAD. What this run did move is the measurement: the LibreOffice half of the corpus went from 208 of
> 244 on the tree engine to 244 of 244, and the corpus was rebuilt and verified 244 of 244.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-17 06:19** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pA-07` | why the shave on 330_cad_drawing_sheet stops 267 tw  | 08:44 | - | - |
| `00_pB-03` | Google-side share5 of the four remaining refused doc | 08:44 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 09:00 → 09:41 · 41 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 1 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 152 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 7, LibreOffice refused 0 - read live off gverify.py --report on engine b7c0aa5cdc44e916, 244 of 244 measured. CORRECTED 17 Dec 01:20: this said 9 on an engine the tree no longer had. The store now carries seven page_count_refused rows (041122, Fillable, Prakashan, 330_cad_drawing_sheet, eq-matrix-05, itr-computation-with-slab-table, script-devanagari-heavy-08); 300_prescription_rx and price-list-right-aligned-amounts left the list when the unpaid-cell-growth arm landed on 16 Dec. FINDINGS/THE-NINE-REFUSALS-RE-MEASURED-ON-THE-TREE-ENGINE-17DEC-relay.md still says nine - it predates that arm; gverify.py --report is the tool that owns the number. THAT NUMBER IS NOW CURRENT: the nine refusals were stamped 7cef7b3b4a2da27c from 15 Dec until 17 Dec, when each was uploaded once, rendered by Drive and re-recorded through gverify --collect; the SEVEN still refuse at the same page counts (tools/p2w-bench/PAGE-COUNT-REFUSALS.json carries the extra-page census and marks 300_prescription_rx and price-list-right-aligned-amounts superseded). CORRECTED 17 Dec 03:00 by the fixer run: this sentence said "all nine", which the store has not carried since the unpaid-cell-growth arm landed on 16 Dec - the same field said "seven" three sentences earlier. It was corrected once already this run and the correction was lost when a later commit of this file took the older copy; check this sentence survived before quoting nine. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## The attempt this relay run measured (attempt 112, class `00_page_count`)

| | |
|:--|:--|
| Change | `DocxWriter.java:2829` - in the BODYGAP arm, `if (gaveTw == 0) gaveTw = shaveEvenly(pg, wantTw);` |
| Built | yes - engine compiled, corpus converted 244 of 244 |
| Measured before | Google `script-devanagari-heavy-08` 2 pages; refused 7 of 244 |
| Measured after | Google 1 page; 27 other changed documents unchanged, 0 worse; refused **6** |
| LibreOffice before -> after (HEAD control, same 28 sources) | 9 documents worse, 0 better |
| Compared against HEAD | yes - control rebuilt on this pod, because 9 of the 28 carried an older engine stamp |
| Verdict | **reverted** - `18_displacement` and `59_shape_anchor` on nine documents, including the one it fixes (45/47 -> 43/47) |
| Why | every twip an even shave takes out of a top-level `w:before` is a twip LibreOffice lays the line at |

The nine, control -> arm: `317_rti_response` 42/42 -> 40/42, `370_offer_letter` 47/47 -> 45/47,
`373_leave_application_form` 47/47 -> 44/47, `50_invoice_coloured_total_row` 40/42 -> 38/42,
`52_one_cm_margin_wide_body` 42/42 -> 39/42, `checkbox-blank-05` 42/42 -> 39/42,
`73_marksheet_subject_marks_grade` 42/42 -> 41/42, `salary-slip-factory-wages` 46/47 -> 45/47,
`script-devanagari-heavy-08` 45/47 -> 43/47.

## The measurement this run did move

| | at claim | at release |
|:--|--:|--:|
| Corpus built on the engine in the tree | 0 of 244 | **244 of 244** |
| Google results on the tree engine | 0 of 244 | **244 of 244** |
| LibreOffice results on the tree engine | 208 of 244 | **244 of 244** |

## Where the seven refusals actually stand

`-Dp2w.debugGaps=1` on the tree engine, the four single-sheet ones:

| document | written | extra | budget | judged slack | reachable by a payment arm? |
|:--|--:|--:|--:|--:|:--|
| `330_cad_drawing_sheet` | 10373 | 766 | 11904 | 765 | no - the page fits the model and spills in Google |
| `eq-matrix-05` | 8447 | 4560 | 16836 | 3829 | no - same |
| `itr-computation-with-slab-table` | 17081 | 866 | 16836 | -1111 | no - the rewrite landed it over the sheet and `:2784` is a sign test |
| `script-devanagari-heavy-08` | 12791 | 2717 | 16836 | 1328 | yes, and paying it is what LibreOffice refuses |

The three multi-sheet ones (`041122-Account_Opening_Form` 9 -> 12, `Account_Opening_Form_Fillable_filled`
9 -> 12, `Prakashan_Print_Fidelity_Handbook` 10 -> 12) are a real reflow: their surplus pages carry
143, 125 and 170 words. The engine's budget for `041122` page 9 is 138,187 tw and Google laid
214,886 tw - 3,835 pt, about 4.5 sheets - so no shave of the page's gaps reaches it.

## Stage

**STAGE A.** Google refused **7** of 244, LibreOffice refused **0** of 244, so `[page-count]` was the
only legal row and no pending row or new class was taken. `pending.py` holds 152 rows, all waiting
behind Stage A by the user's order of 10 Dec.

Files: `FINDINGS/17DEC-EVEN-SHAVE-FALLBACK-CLEARS-ONE-GOOGLE-REFUSAL-AND-COSTS-NINE-LO-DOCUMENTS-17DEC-relay.md`,
`PATCHES/17DEC-EVEN-SHAVE-FALLBACK-CLEARS-ONE-GOOGLE-REFUSAL-COSTS-NINE-LO-REFUTED.patch`,
`ATTEMPTS.json` class `00_page_count` attempt 112.
