# P2W Fixer - Run Report

**17 Dec 2026 · slot 14:56 → running IST · 30 min**

**Stage A. Google refused 7 of 244, LibreOffice refused 0 of 244 — page-count rows were the only work, and nothing else was touched.**

The seven Google refusals are `041122-Account_Opening_Form` (12 for 9),
`Account_Opening_Form_Fillable_filled` (12 for 9), `Prakashan_Print_Fidelity_Handbook` (12 for 10),
`330_cad_drawing_sheet` (2 for 1), `eq-matrix-05` (2 for 1), `itr-computation-with-slab-table`
(2 for 1) and `script-devanagari-heavy-08` (2 for 1). All seven are `[page-count]` rows in
`pending.py`, and `gverify.py --report` now names them instead of only counting them.

## What this run measured, and why nothing landed

Two arms of the table-spacer lever, built, converted and put in front of Google Docs on all seven
rows — 14 Google page counts, one Drive round trip each, nothing left in Drive:

| document | source | head | whole gap | whole gap where the page has room |
|---|---:|---:|---:|---:|
| `330_cad_drawing_sheet` | 1 | 2 | **1** | 2 |
| `script-devanagari-heavy-08` | 1 | 2 | **1** | **1** |
| `eq-matrix-05` | 1 | 2 | 2 | 2 |
| `itr-computation-with-slab-table` | 1 | 2 | 2 | 2 |
| `041122-Account_Opening_Form` | 9 | 12 | **14** | 12 |
| `Account_Opening_Form_Fillable_filled` | 9 | 12 | **14** | 12 |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 12 | **19** | 12 |

**Patches in hand: two. Which landed: neither, and that is the finding.**

- The whole-gap arm closes two rows and takes `Prakashan_Print_Fidelity_Handbook` from 2 surplus
  pages to 9. It does not land, and it **refutes** the 15 Dec relay's "safe to land by whoever has
  the measurement budget" — landing it would have broken a document on the primary renderer.
- The room-clamped arm closes one row and regresses none of the seven, but it changes
  `word/document.xml` on 103 of 244 documents and Google is measured on 7 of them. It does not land
  either.

The tree is reverted to `cc26032089ec6e51`, the corpus cache rebuilt on it, and `regress.py --check`
passes on the full corpus. Attempts were recorded on all seven rows.

**Rows closed: 0.** Seven measured attempts, on `page-count:330_cad_drawing_sheet`,
`page-count:script-devanagari-heavy-08`, `page-count:041122-Account_Opening_Form`,
`page-count:Account_Opening_Form_Fillable_filled`, `page-count:Prakashan_Print_Fidelity_Handbook`,
`page-count:eq-matrix-05`, `page-count:itr-computation-with-slab-table`.

**What remains.** The seven refusals stand. The class splits three ways and an arm aimed at one
cannot be judged on the others: spacer geometry (`330`, `script-devanagari-08` — both provably
closeable, blocked only by the blast radius), one tall `cantSplit` row that moves whole (`041122`,
60.9 pt over), and **uncharged anchored-shape carrier paragraphs** (`Prakashan`: 36 on sheet 10,
62 on `041122` sheet 9, each laid by Google as a real line box and charged 0 by the writer). That
last one is the largest unexploited lever in the seven.

**Google is primary: 13 documents clean against every check offered, 7 refused. LibreOffice: 76
clean, 0 refused.**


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
| **Self-check** | **4 disagreement(s)** - gverify-lo engines: 1 engine over the 41 row(s) that are not this tree's document vs 203 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (42 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (238 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 7 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.57%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **237** re-measured on this engine - **0** of the 237 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **7** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 15:24 | **reverted** | None/None |  |
| 15:24 | **reverted** | None/None |  |
| 15:24 | **reverted** | None/None |  |
| 15:24 | **reverted** | None/None |  |
| 15:24 | **reverted** | None/None |  |
| 15:24 | **reverted** | None/None |  |
| 15:24 | **reverted** | None/None |  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Because every construct that can clear one of the seven needs a truthful model of Google's line height, and the truthful model is already written, already measured, and already refused by the gate.
>
> The chain, measured this run rather than argued:
>
> 1. `script-devanagari-heavy-08` is 5.8 pt over its sheet. The writer's model reads it as 135.9 pt of room, so no arm fires and the page is emitted as written. The model is not wrong about the layout; it is wrong about Google's line box, which is 1.555 em on NotoSerifDevanagari against the writer's flat 1.18. My own two-paragraph probe, uploaded once, read 31.10 pt of advance at 20 pt = 1.555 em, and that matches the probe an earlier run today took independently.
>
> 2. Charging the real em per face was built and measured earlier today and reverted: 3 of 244 documents moved, no refusal cleared, and `76_devanagari_table` - a document Google renders correctly - lost 49 pt of ink because a second arm, calibrated to 1.18, fires 766 tw earlier on the larger charge. One number is read by six arms and three of them were tuned against the old value.
>
> 3. Charging the Google excess on every flow line is attempt 119: it clears two refusals and costs three documents one check each, and `regress.py --check` refuses it. That is the only construct that makes the model see these pages, and it is blocked on three documents, not on a missing idea.
>
> 4. So every remaining arm is a compensation written against a model that is optimistic. I measured three of them on Google itself this run and all three fail for that reason: `lineRule="atLeast"` clears the page count and mislays the page by 142 pt; the line-box re-parameterisation with the measured em removes 70 percent of the drift and not all of it; folding the carrier into the table above it does not move `330_cad_drawing_sheet` at all, because its page 1 ink already reaches 595.5 of a 595.3 pt sheet.
>
> 5. The one construct that does work - clamping the trailing `w:before` to the room actually left - needs the room, and the writer cannot compute it: for this document the model says 135.9 pt of room where Google has 29.18. The 16 Dec diagnosis printed 241 tw for that clamp; I measured it on Google twice and 241 tw does NOT clear the document. 205 tw does, at 840.9 of 841.89 pt, twice from two separate uploads. A clamp that works to 1 pt of margin is not a fix.
>
> Nothing was landed because every candidate either mislays the page or costs a document that Google renders correctly today. The honest next step is the per-arm split the sub-agent mapped: one new accumulator, two increments, one hoist, and one arm - EVENSHAVE at `DocxWriter.java:2874` - reading the per-face number, with every other reader keeping the 1.18 dose it was measured at.
>
>
>
>
>
>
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
>
>
> Nothing moved because the one arm that would have moved it — the body-line Google charge, scoped to
> one-sheet sources — clears two refusals and, at the same time, rewrites three pages that Google was
> not spilling. The model cannot tell those pages apart: all five read `written + extra > budget`, and
> the writer has no term that says which page Google actually spills. The gate's rule is absolute, so
> the arm is recorded, not landed. The full measurement is in
> `FINDINGS/17DEC-THE-LINE-CHARGE-CLEARS-TWO-REFUSALS-AND-COSTS-THREE-DOCUMENTS-ONE-CHECK-fixer.md`.
>
> Accounts share 13% of their significant words - a different account (the cut is 50%).
>
> Accounts share 27% of their significant words - a different account (the cut is 50%).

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

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 14:56 → running · 30 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 27 |
| Longest silence | **20.4 min** — from 15:03:40, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **23 min of 28 = 81%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `##` |
| build - compiling the engine | **5 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `###############` |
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
