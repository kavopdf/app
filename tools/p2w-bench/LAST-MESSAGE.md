# P2W Fixer - Run Report

**17 Dec 2026 · slot 09:55 → running IST · 21 min**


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
| **Self-check** | **4 disagreement(s)** - gverify-lo engines: 1 engine over the 41 row(s) that are not this tree's document vs 203 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (37 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (233 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 10:15 | **reverted** | 0/None | REWRITE-OVERRUN ABANDON RULE (attempt 113). A rewrite that lands a page OVER the budget on a page the exact model had inside it is abandoned. Built and measured on 041122-Account_Opening_Form: Google |
| 10:16 | **reverted** | 0/None | SIGNED-DEBT ARM (attempt 114). autoSlackTw>=0 -> wantTw>0 at DocxWriter.java:2784, the only repair of the three the 17DEC-THE-CHARGE-IS-THE-DEFECT finding proposed that survived a source audit. Built, |

## Why nothing moved, in this run's own words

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

### The run before this one said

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

Accounts share 18% of their significant words - a different account (the cut is 50%).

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

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 09:55 → running · 21 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 42 |
| Longest silence | **17.3 min** — from 09:58:29, after `corpus-slice: 228 of 228 converted` |
| Silences over 2 min | 1 |
| Time with no tool call | **17 min of 21 = 82%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `##` |
| build - compiling the engine | **1 min** | `##` |
| fix - diagnose and change the engine | **17 min** | `##################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `00_page_count -> reverted`
- `heartbeat from a run that does not hold fixer: report: two arms refuted, writing LAST-MESSAGE`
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

## Which stage, and the two numbers that decide it

**Stage A - refusals.** The live line from `gverify.py --report` is "refused (page count), both gates:
google 7 of 244, libreoffice 0 of 244", so Google refusals are above zero and no row other than
`00_page_count` may be taken. LibreOffice has no refusal at all: every one of the seven is a Google-only
refusal, which is the case the order of 10 Dec names as the one that matters.

The seven are `041122-Account_Opening_Form` (9 to 12), `Account_Opening_Form_Fillable_filled` (9 to 12),
`Prakashan_Print_Fidelity_Handbook` (10 to 12), `330_cad_drawing_sheet` (1 to 2), `eq-matrix-05` (1 to 2),
`itr-computation-with-slab-table` (1 to 2) and `script-devanagari-heavy-08` (1 to 2).

Clean, side by side, as the two renderers report it: Google clean 13 of 244 (the row above, from
`gverify.py --report`), and on `gverify.py --matrix` LibreOffice 76 pairs pass every check offered against
Google's 13 on the same table. They are not the same measurement - the matrix compares the pairs both
renderers could score, which is fewer than the corpus - and the LibreOffice figure is the proxy, not the
answer.

## Patches in hand, rows closed, attempts

No patch is in hand: both attempts were refuted by measurement and reverted, so nothing landed and no row
closed. Two attempts were made, both on `00_page_count` - attempt 113 (abandon a rewrite that overruns a
page that fit) and attempt 114 (the signed-debt arm at `DocxWriter.java:2784`) - and both are recorded in
`ATTEMPTS.json` with their measured numbers. The engine in the tree is unchanged at `cc26032089ec6e51`;
the corpus was rebuilt on this pod, 0 of 244 `word/document.xml` differ from the pre-arm snapshot, and
`regress.py --check` reads PASS.

## What remains

Seven Google page-count refusals, all single- or triple-page overruns, and the measurements this run
leaves behind narrow them: `041122` and its filled variant break their pages with 180 pt of blank paper
under them, so their defect is a block Google will not split rather than a height; `eq-matrix-05` and
`script-devanagari-heavy-08` fit their own model by 8390 and 3940 twips and still spill, so they carry a
construct the model does not charge at all; `330_cad_drawing_sheet` already pays 1373 twips of a 1531
band and still spills; `itr-computation-with-slab-table` has no top-level gap to pay with.

## How long the run took

Claimed at 09:55 IST, reported at 11:15 IST - 80 minutes. Time went to: pod prep and the corpus build,
a source audit of the 17DEC charge finding by a sub-agent, a read-only census of every arm ever tried
against these seven by a second sub-agent, two engine builds, two full-corpus conversions, and one Google
measurement through Drive with a same-day HEAD control.
