# P2W Fixer - Run Report

**17 Dec 2026 · slot 10:57 → running IST · 30 min**

## Stage

**STAGE A.** The two counts that decide it, read from the tool at the end of the run:

    refused (page count), both gates: google 7 of 244, libreoffice 0 of 244

Nothing else may be taken while Google is above zero, so the whole run went to `00_page_count`.
The pod was cold at claim time (no corpus, no engine, no `.docx`); `pod-prep.sh` plus
`corpus-convert.py --ensure` built 244 of 244 on `cc26032089ec6e51`, which is what makes the store
current: `current against the engine in the tree (cc26032089ec6e51): google 244 of 244,
libreoffice 244 of 244`. Before that build the same line read `google 0 of 244` - an unmeasured tree.

## Patches in hand, and which one landed

Three, all built and all converted 244/244 through `corpus-convert.py`, all rendered through Google
Docs on this pod. **None landed: each was refuted by measurement.** The engine is back at
`cc26032089ec6e51`, the corpus rebuilt on it, `regress.py --check` PASS.

| arm | change | engine | Google refused |
|:--|:--|:--|--:|
| HEAD | — | `cc26032089ec6e51` | **7** |
| 116 | `lineRule=auto` + `autoScope=single` defaults + `footPart`'s box test gated on the mode | `7b2e638e2bc16a48` | **10** |
| 117 | the two defaults alone (the arm the 17 Dec run called "worth 2 of the 7") | `b998721c106b55bd` | **10** |
| 118 | the two defaults + the foot band taken from the flow's real text bottom | `1a770b6f9aac3d8c` | **11** |

Every arm clears `eq-matrix-05` 2 -> 1 and `script-devanagari-heavy-08` 2 -> 1, and every arm adds five
or six refusals (`07_stamp_over_table`, `300_prescription_rx`, `341_shipping_manifest`,
`360_restaurant_menu`, `bank-statement-horizontal-rules-only` 1 -> 2 under all three, plus
`301_lab_report_panel` under 118). Controlled on the same instrument in the same run: the
HEAD-construct build of `bank-statement-horizontal-rules-only`, uploaded by the same route, rendered
**1 page** where the arm's build rendered **2**.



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
| **Self-check** | **5 disagreement(s)** - gverify-lo engines: 1 engine over the 41 row(s) that are not this tree's document vs 203 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (38 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (234 h ago) vs the gate is answering with a snapshot older than two days |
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
| 11:21 | **reverted** | None/None | ATTEMPT 116 (auto scoped to one-sheet PLUS a footPart test gated on the mode). Built (engine 7b2e638e2bc16a48), converted all 244 through corpus-convert, and rendered 115 of the 161 changed documents |
| 11:22 | **reverted** | None/None | ATTEMPT 117 (the two defaults alone: p2w.lineRule=auto, p2w.autoScope=single - the arm a 17 Dec run called 'worth 2 of the 7 refusals' and did not land because the gate blocked it). Built (engine b998 |
| 11:26 | **reverted** | None/None | ATTEMPT 118 (auto scoped + the foot band taken from the flow's real text bottom instead of the declared box, so the footPart move survives the construct). Built (engine 1a770b6f9aac3d8c), converted al |

## Why nothing moved, in this run's own words

> Three arms, one construct, and the number that decides them was never the one the previous run read.
>
> All three arms this run were variants of the same thing: the `auto` line construct, scoped to a
> one-sheet source. The arm exists because Google does not implement `lineRule="exact"` and charges a
> full line height on top of `w:before`, which is the defect behind most page-count refusals. Measured
> 15 Dec, scoped to nothing it cleared 7 of 13 refusals and made the three multi-sheet forms worse, so
> `autoScope=single` was written to keep it away from them.
>
> Arm 116 applied the two defaults and gated `footPart`'s box test on the mode. Arm 117 was the two
> defaults alone. Arm 118 took the foot band from the flow's real text bottom. Each was built with
> `corpus-convert.py --ensure` (the full toolchain, OCR sidecars included), converted 244/244, and
> rendered through Google Docs by uploading the built `.docx` from a pinned public branch and exporting
> Google's own PDF.
>
> They all clear the same two documents: `eq-matrix-05` 2 -> 1 and `script-devanagari-heavy-08` 2 -> 1.
> They all add five or six refusals: `07_stamp_over_table`, `300_prescription_rx`,
> `341_shipping_manifest`, `360_restaurant_menu`, `bank-statement-horizontal-rules-only` 1 -> 2 under all
> three, and `301_lab_report_panel` 1 -> 2 under 118 as well. Net: 7 refusals become 10, or 11.
>
> The control that makes this a measurement and not a claim: the HEAD-construct build of
> `bank-statement-horizontal-rules-only`, uploaded by the same route in the same run, rendered 1 page.
> So the route is not the cause and the construct is.
>
> The mechanism is in `footPart()` and it is not a dose. That transform moves a page's last body line
> into a section footer because Google answers a space-before larger than the room left on the sheet
> with a page break. Under `exact` the overrun rewrite block (gated on `!autoFlowLines()`) shaves the
> foot paragraph's gap before the test runs, so the test sees a box that fits and the move happens.
> Under `auto` that block never runs, the gap keeps its full source value, the foot-band test refuses the
> move, and the line stays in the body at the foot of the sheet - where Google breaks the page under it.
> Taking the band from the flow's real text bottom (arm 118) does not rescue it either: it moves a line
> into a footer on a page that had room, and costs `301_lab_report_panel` a page as well.
>
> The lesson is about how the arm was judged, and it is the reason this run exists. The previous run
> measured this construct on the seven refusals and on the six `w:before-any` mark rows, and on that
> evidence called it worth two refusals. The construct rewrites 161 documents. It was never rendered on
> the other 155, and it is there that it loses more than it wins. A change whose blast radius is 161
> bodies is not judged on the 7 documents that motivated it.
>
> What the next arm should take from this: `footPart` is load-bearing on at least five documents, so a
> lost `FOOTERGAP` line is a refusal and not a layout detail; and the cell row box is the mechanism this
> run did not reach - `googleExtraTw` is incremented at two flow-line sites only, so on a page whose
> height is `w:trHeight` no payment arm can fire, and the arithmetic closes on the page that splits
> (041122 page 7: 16,649 tw of `w:trHeight`, `extra = 0`, 3,358 tw short of the sheet).

### The run before this one said

> All three arms were aimed at a page the model already describes, and every one died on a measurement
> rather than on an opinion.
>
> The first one was aimed at a defect the code really has. `DocxWriter.java:2715` abandons an auto
> rewrite only when it came out SHORTER and paid nothing; nothing stops a rewrite that comes out LONGER
> than the sheet on a page the exact model had inside it. The census over all 244 found that on 36
> pages of 28 documents, and on 041122-Account_Opening_Form page 1 the rewrite takes a page that fits
> (16742 of 16836) to 28894 - 12,058 twips over the sheet. That document and its filled variant are two
> of the seven live Google refusals, so the arithmetic looked like the whole answer.
>
> It is not. Built and measured on Google through Drive, against a HEAD control rebuilt on this pod and
> measured on the same instrument in the same run: HEAD gives 12 pages, the arm gives 19. The rewrite is
> load-bearing. The `w:line="240" w:lineRule="auto"` it writes is what makes Google lay the page at the
> pitch the writer believes; take it away and Google lays the exact page far taller than the model's
> `google=` figure ever predicted. So `AUTOPAGE google=` is not a prediction of the exact page, and any
> arm built on reading it as one is building on a number that has now been measured wrong.
>
> What the control export did give is the real shape of 041122: its pages 1 and 2 break at y=661 and
> y=662 on an 842 pt sheet. Google is breaking a page with 180 pt of blank paper under it, and the page
> carries more characters than the source page did. That is a keep-together decision, not a height, and
> it is where the next arm on those two documents has to look.
>
> The second arm was the one repair out of six in the 17DEC charge finding that survived a source audit:
> `autoSlackTw >= 0` to `wantTw > 0` at line 2784, so a page the rewrite landed OVER the sheet still
> owes and gets paid. On itr-computation-with-slab-table the arithmetic is real - `autoSlackTw = -245`,
> `wantTw = 1776` - and the guard was the only thing between the page and a payment. It is still inert:
> the whole corpus was converted under it and itr's `word/document.xml` is byte-identical, because 6619
> of that page's 6639 twips of growth sit inside table cells and `shaveGapThatCanPay` refuses a gap
> inside a table. It changes exactly two documents, property-tax-receipt and admit-card, and no refusal
> names either. Dropped without a Drive measurement, because there is no page-count question left to ask
> of it.
>
> Both arms are in the tree as reverted, both recorded in ATTEMPTS.json, neither committed as an engine
> change. The engine in the tree is the engine that was measured: `cc26032089ec6e51`, corpus rebuilt on
> this pod, 0 of 244 `word/document.xml` differ from the pre-arm snapshot, `regress.py --check` PASS.
>
> The third arm was built on the one hard fact the control export gave: 041122 declares 88 table rows
> and exactly one of them is taller than the 180 pt of blank paper its page 1 breaks over - 4630 twips -
> and every row carries `w:cantSplit`, the tag that stops a row breaking across a page. Remove the tag
> and the renderer should be able to split that row and fill the page.
>
> Measured through Drive on the same instrument in the same run: 14 pages against HEAD's 12. Removing
> `w:cantSplit` costs two sheets. The tag is not the blocker, it is protective - Google lays that row
> taller than the 231 pt declared, and a split row re-wraps each half taller still.
>
> So all three arms died the same death, and it is a useful death: on every one of them the writer's own
> model of the page was the thing that was wrong, and every structural change made Google lay the page
> taller, not shorter. The next arm on 041122 should stop asking who breaks the page and ask why a row
> declared 4630 twips is laid at more - the same undercharge that lets eq-matrix-05 fit its model by 8390
> twips and still spill.
>
>
> Both arms were aimed at a page the model already describes, and both died on a measurement rather
> than on an opinion.
>
> The first one was aimed at a defect the code really has. `DocxWriter.java:2715` abandons an auto
> rewrite only when it came out SHORTER and paid nothing; nothing stops a rewrite that comes out LONGER
> than the sheet on a page the exact model had inside it. The census over all 244 found that on 36
> pages of 28 documents, and on 041122-Account_Opening_Form page 1 the rewrite takes a page that fits
> (16742 of 16836) to 28894 - 12,058 twips over the sheet. That document and its filled variant are two
> of the seven live Google refusals, so the arithmetic looked like the whole answer.
>
> It is not. Built and measured on Google through Drive, against a HEAD control rebuilt on this pod and
> measured on the same instrument in the same run: HEAD gives 12 pages, the arm gives 19. The rewrite is
> load-bearing. The `w:line="240" w:lineRule="auto"` it writes is what makes Google lay the page at the
> pitch the writer believes; take it away and Google lays the exact page far taller than the model's
> `google=` figure ever predicted. So `AUTOPAGE google=` is not a prediction of the exact page, and any
> arm built on reading it as one is building on a number that has now been measured wrong.
>
> What the control export did give is the real shape of 041122: its pages 1 and 2 break at y=661 and
> y=662 on an 842 pt sheet. Google is breaking a page with 180 pt of blank paper under it, and the page
> carries more characters than the source page did. That is a keep-together decision, not a height, and
> it is where the next arm on those two documents has to look.
>
> The second arm was the one repair out of six in the 17DEC charge finding that survived a source audit:
> `autoSlackTw >= 0` to `wantTw > 0` at line 2784, so a page the rewrite landed OVER the sheet still
> owes and gets paid. On itr-computation-with-slab-table the arithmetic is real - `autoSlackTw = -245`,
> `wantTw = 1776` - and the guard was the only thing between the page and a payment. It is still inert:
> the whole corpus was converted under it and itr's `word/document.xml` is byte-identical, because 6619
> of that page's 6639 twips of growth sit inside table cells and `shaveGapThatCanPay` refuses a gap
> inside a table. It changes exactly two documents, property-tax-receipt and admit-card, and no refusal
> names either. Dropped without a Drive measurement, because there is no page-count question left to ask
> of it.
>
> Both arms are in the tree as reverted, both recorded in ATTEMPTS.json, neither committed as an engine
> change. The engine in the tree is the engine that was measured: `cc26032089ec6e51`, corpus rebuilt on
> this pod, 0 of 244 `word/document.xml` differ from the pre-arm snapshot, `regress.py --check` PASS.
>
> The third arm was built on the one hard fact the control export gave: 041122 declares 88 table rows
> and exactly one of them is taller than the 180 pt of blank paper its page 1 breaks over - 4630 twips -
> and every row carries `w:cantSplit`, the tag that stops a row breaking across a page. Remove the tag
> and the renderer should be able to split that row and fill the page.
>
> Measured through Drive on the same instrument in the same run: 14 pages against HEAD's 12. Removing
> `w:cantSplit` costs two sheets. The tag is not the blocker, it is protective - Google lays that row
> taller than the 231 pt declared, and a split row re-wraps each half taller still.
>
> So all three arms died the same death, and it is a useful death: on every one of them the writer's own
> model of the page was the thing that was wrong, and every structural change made Google lay the page
> taller, not shorter. The next arm on 041122 should stop asking who breaks the page and ask why a row
> declared 4630 twips is laid at more - the same undercharge that lets eq-matrix-05 fit its model by 8390
> twips and still spill.
>
> Accounts share 100% of their significant words - **the same blocker, named twice** (the cut is 50%).

Accounts share 16% of their significant words - a different account (the cut is 50%).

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
| `page-count attempt history: Explore agent, read ATTEMPTS.jso` |  | - | - | not recorded |
| `pagination hypotheses: general-purpose agent, ranked H1-H8 f` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 10:57 → running · 30 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 51 |
| Longest silence | **20.9 min** — from 11:00:54, after `corpus-slice: 228 of 228 converted` |
| Silences over 2 min | 2 |
| Time with no tool call | **25 min of 29 = 86%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `##` |
| build - compiling the engine | **1 min** | `#` |
| fix - diagnose and change the engine | **25 min** | `###################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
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
