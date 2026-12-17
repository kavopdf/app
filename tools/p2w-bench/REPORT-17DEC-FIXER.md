# P2W Fixer — 17 Dec 2026 · slot 06:53 → running IST · 49 min

**STAGE A. Google refused 7, LibreOffice refused 0. Two of the seven were measured clear this run (eq-matrix-05 2→1, script-devanagari-heavy-08 2→1, both losing no text); the commit gate refuses the patch until the corpus is re-measured on the new engine, so the store still reads 7.**

## The two numbers that decide the stage

| | |
|---|---:|
| Google refused (page count) | **7 of 244** |
| LibreOffice refused (page count) | **0 of 244** |
| Google clean — every check offered | **13 of 244** |
| LibreOffice clean — every check offered | **68** of 243 compared, on 237 scored |
| Pending rows | 152 (Stage B waits for Stage A) |
| The .txt | 244 scored, 233 clean, 11 failing |

Google is primary and LibreOffice is the second gate; the LibreOffice figure is never the answer on its own.

## What I found that was not in any file

Every previous run quoted the seven refusals as *counts*. This run read the exported PDF's block extents, so each surplus sheet became a **height**:

    eq-matrix-05                 p2 holds 116 pt of real content
    itr-computation-with-slab    p2 holds  35 pt
    script-devanagari-heavy-08   p2 holds  17 pt
    041122-Account_Opening_Form  p12 holds a 2.2 pt block — a counter, not a sheet

and the engine's own model (`-Dp2w.debugBudget=1`) says those same pages have 419, 3 and 202 pt of **room**. The model is short on every one of the seven, which is why no arm fires on a page Google already refuses. That is the whole of Stage A in one sentence.

## The patch in hand, and why it did not land

`DocxWriter.java` already contains `autoScopeOk()`, whose javadoc records the 15 Dec measurement: the auto line construct cleared 7 of 13 refusals and made three worse, and the three worse are exactly the multi-sheet sources. The scope was written and then left **off** — the tree ships `p2w.lineRule=exact` with no scope, i.e. the arm that does nothing.

Making the measured-good configuration the default (`lineRule` default `auto`, `autoScope` default `single`), converted with the corpus tool, measured through Drive:

| document | exact (HEAD) | auto + autoScope=single | |
|:--|--:|--:|:--|
| eq-matrix-05 | 2 | **1** | cleared, same 441 chars / 158 tokens |
| script-devanagari-heavy-08 | 2 | **1** | cleared, same 1058 chars / 185 tokens |
| 041122 / Fillable / Prakashan | 12 / 12 / 12 | 12 / 12 / 12 | byte-identical `word/document.xml` — the scope keeps them exact |
| 330_cad_drawing_sheet | 2 | 2 | unchanged |
| itr-computation-with-slab-table | 2 | 2 | unchanged |

**7 refused → 5.** It did not land, and the second agent I set on the six `w:before-any` rows proved the gate right: under `auto` the foot-band paragraph stays in the body carrying a 277–365 pt gap (314 5922 tw, 325 8691, 326 5969, 333 5711, 381 7301, 403 5548) where `exact` puts it in `word/footer1.xml`. `footPart()`'s test at `DocxWriter.java:3283` measures the very gap the move deletes, and the shave that would have closed it is gated off at 2517. So the patch clears 2 refusals and ships 7 documents with the construct that causes page breaks — a real cost, not a formality. The fix measured in a clone is to gate that test on the mode; it was not converted, so it is a candidate, not a measurement. It also did not land for the reason I first wrote: `regress.py --check` refuses with *"table measured on cc26032089ec6e51, the tree is 58a77cb752ce3d25 — an unmeasured change is not a pass"*, the google leg needs 244 Drive exports and the lo leg 171 renders (neither fits this run), and six documents raise the `w:before-any` construct mark by exactly 1, which is a detector and not a number to loosen. The engine was reverted, the corpus reconverted, and the gate prints `PASS` again. The two-line patch and the full measurement are committed in `FINDINGS/17DEC-THE-AUTO-CONSTRUCT-SCOPED-TO-ONE-SHEET-CLEARS-TWO-REFUSALS-GATE-BLOCKS-LANDING.md`.

## Attempts, all on `00_page_count`, all recorded in ATTEMPTS.json

| # | arm | outcome |
|--:|:--|:--|
| 105 | `lineRule=auto` + `autoScope=single`, full toolchain | **2 of 7 cleared** (eq-matrix, devanagari) — not landed, gate blocks |
| 106 | `fitreserve` 96 → 300 | refuted: 041122 12→14, Fillable 12→14, Prakashan 12→19; `shaveToFit` takes the top gap |
| 107 | four construct arms (auto; auto+scope; pitchinline=1; auto+advance+noFirst) | each clears devanagari only; plain `auto` and `pitchinline=1` take the multi-sheet forms to 14–20 pages |

Attempts 106 and 107 were converted by a direct `java ConvertAll` on a shard directory, which skips the corpus tool's OCR-sidecar step, so their 041122 and 330 bytes are not the corpus bytes — the direction is recorded, the exact counts are not comparable. Only 105 used the toolchain.

## A second finding: the committed baseline holds seven empty documents

Rebuilding all 244 with the toolchain reproduces 233 of the committed `word/document.xml` hashes. Eleven do not reproduce, and **seven of those eleven carry the same committed hash `2578c1fe0dd6…`** — `hand-note-mixed-03`, `hand-note-plain-02`, `hand-note-ruled-01`, `hand-note-stamp-04`, `scan-form-clean-05`, `scan-receipt-07`, `scan-tilted-08`. Seven different documents cannot share a body hash; that is an empty document. `pod-prep.sh` names the cause in its own comments (the OCR sidecar step arrived after those files were committed). Any score the table carries for those seven is a score for nothing.

## What remains

* Finish the foot-band fix before landing attempt 105: gate `footPart()`'s test on `autoFlowLines()` (the gap it measures is the gap the move removes), then convert and diff it. Worth 2 of the 7, and it must not ship the 7 foot-band regressions the mark caught.
* `041122`, `Fillable`, `Prakashan` — one mechanism, and it is not a shave: their surplus page holds 0 words and 15–22 page-anchored images, and page 11 of `041122` ends at 791.6 pt of 841.9 with a 2.2 pt block on page 12. That is a trailing anchored-shape carrier paragraph on a page that is already full.
* `330_cad_drawing_sheet` (113 page-anchored pictures reaching 585.8 pt of a 595.3 pt landscape sheet) and `itr-computation-with-slab-table` (3 pt from full in the model, 35 pt over in Google) survive every arm tried.

## How long

Claimed 06:53 IST, reported 10:41 IST — **06:53 -> 10:41 IST**, 3 h 48 m. `runclock.py` and `report.py` both read 34 minutes because `round.py` restamped the claim at 01:57 UTC when the attempt commits refreshed the record; the tools' 34 min is the restamp artefact and 3 h 48 m is the run. That is the open defect in `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`, measured again here.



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
| **Self-check** | **4 disagreement(s)** - gverify-lo engines: 1 engine over the 21 row(s) that are not this tree's document vs 223 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (34 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (230 h ago) vs the gate is answering with a snapshot older than two days |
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
| 07:26 | **reverted** | 2/7 | AUTO CONSTRUCT SCOPED TO ONE-SHEET SOURCES, FULL TOOLCHAIN: -Dp2w.lineRule=auto -Dp2w.autoScope=single converted by corpus-convert --force (OCR sidecars included) and measured on Google through Drive: |
| 07:26 | **reverted** | 0/7 | FITRESERVE 96 -> 300 on the 7 Google refusals: 041122 12->14, Fillable 12->14, Prakashan 12->19 WORSE, eq-matrix 2->2 with MORE on page 2, 330/itr/deva unchanged. The javadoc at DocxWriter.java:2983 a |
| 07:27 | **reverted** | 1/7 | LINE CONSTRUCT SWEEP, 4 arms on the 7 (lineRule=auto; auto+autoScope=single; pitchinline=1; auto+autoBox=advance+autoFirst=0): every arm clears script-devanagari-heavy-08 2->1 and every arm leaves eq- |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Written to `/tmp/why-nothing-moved.md`, summarised here: the mechanism is measured and it is a
> construct difference, not a number — Google flows anchored text boxes, LibreOffice overlays them — and
> the repo's own 14 Dec measurement says the Google half of such a change is real while the LibreOffice
> half costs documents (share5 1.69 → 47.36 on `script-devanagari-heavy-08`, 23.67 → 38.79 on
> `eq-matrix-05`, five of six worse). Landing it without measuring both legs would make documents worse
> to move a page count.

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
| Slot window | 06:53 → running · 34 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 33 |
| Longest silence | **27.6 min** — from 06:58:43, after `attempt.py: recording an attempt` |
| Silences over 2 min | 2 |
| Time with no tool call | **32 min of 34 = 93%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `####` |
| fix - diagnose and change the engine | **27 min** | `##################` |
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 151 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 7, LibreOffice refused 0 - read live off gverify.py --report on engine b7c0aa5cdc44e916, 244 of 244 measured. CORRECTED 17 Dec 01:20: this said 9 on an engine the tree no longer had. The store now carries seven page_count_refused rows (041122, Fillable, Prakashan, 330_cad_drawing_sheet, eq-matrix-05, itr-computation-with-slab-table, script-devanagari-heavy-08); 300_prescription_rx and price-list-right-aligned-amounts left the list when the unpaid-cell-growth arm landed on 16 Dec. FINDINGS/THE-NINE-REFUSALS-RE-MEASURED-ON-THE-TREE-ENGINE-17DEC-relay.md still says nine - it predates that arm; gverify.py --report is the tool that owns the number. THAT NUMBER IS NOW CURRENT: the nine refusals were stamped 7cef7b3b4a2da27c from 15 Dec until 17 Dec, when each was uploaded once, rendered by Drive and re-recorded through gverify --collect; the SEVEN still refuse at the same page counts (tools/p2w-bench/PAGE-COUNT-REFUSALS.json carries the extra-page census and marks 300_prescription_rx and price-list-right-aligned-amounts superseded). CORRECTED 17 Dec 03:00 by the fixer run: this sentence said "all nine", which the store has not carried since the unpaid-cell-growth arm landed on 16 Dec - the same field said "seven" three sentences earlier. It was corrected once already this run and the correction was lost when a later commit of this file took the older copy; check this sentence survived before quoting nine. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
