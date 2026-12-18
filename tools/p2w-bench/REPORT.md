# Fixer report - 2026-12-18 05:19

```
# P2W Fixer - Run Report

**18 Dec 2026 · slot 05:19 → 06:22 IST · 1h 02m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 5 documents |

## Progress

| Check-instances passing | **9662** of 10456 (92.4%) on 240 documents |
| Check-instances still failing | **794** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - gverify-lo engines: 1 engine over the 45 row(s) that are not this tree's document vs 199 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (57 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (253 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.57%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **240** re-measured on this engine - **0** of the 240 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **4** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:47 | **reverted** | 1/None | REFUTED on the pixel leg, measured on the full corpus. Google leg: eq-matrix-05 2 pages -> 1 (source 1), measured through Drive on the same source PDF (engine 400e9f32acb53a06), 30/42 checks pass. LibreOffice page counts: unchanged on all four refused documents and on the whole corpus (0 of 244 page |
| 06:16 | **reverted** | 1/244 | ATTEMPT 141 (18DEC relay): THE FLOORED FRAGMENT ONLY - the auto construct written only where the exact one blows up. New flag p2w.autoFloorOnly=1 (DocxWriter.spacing(): when before+line < 1.15 em, i.e |
| 06:22 | **reverted** | 0/244 | ATTEMPT 142 (18DEC relay): THE BOTTOM PAPER-EDGE CLAMP, the arm a read-only sub-agent ranked first. CHANGE: in anchorShape (DocxWriter.java, beside the landed x-clamp) clamp offYpt into [0, pageHeight |
| 06:29 | **reverted** | 0/244 | ATTEMPT 143 (18DEC fixer): THE CELLGAP ARM MUST ALSO FIRE ON A PAGE THAT IS ALREADY OVER THE SHEET. DocxWriter.java:2545 gated shaveTableGaps twice against a page that fits: cellPinnedTw >= FOOTER_SHAVE_MIN_TW (1500) and written+extra <= budget. -Dp2w.debugBudget=1 on 041122: page 7 written=16922 ex |

## Why nothing moved, in this run's own words

> STAGE A, and the four refusals were measured live on this run's own build before anything was
> attempted: platform `upload` -> `GOOGLEDRIVE_UPLOAD_FILE` -> `GOOGLEDRIVE_COPY_FILE_ADVANCED` as a
> Google Doc -> export -> page count, through `gpage-local.py`. They came back **12 / 12 / 12 / 2** on
> the `.docx` the tree's engine emitted (`corpus-convert.py --status`: 244 cached, engine
> `d68eac4fcd2fedff` = the tree). The stored verdicts are current, not stale.
>
> ## The arm that was built, measured on both renderers, and reverted
>
> Attempt 143. `DocxWriter.java:2545` gated `shaveTableGaps` twice against a page that FITS:
> `cellPinnedTw >= FOOTER_SHAVE_MIN_TW` (1500) and `written + extra <= budget`. On `041122` source
> page 7 the ledger reads `written=16922 extra=0 pinned=1335 budget=16841` and page 8 reads
> `written=16646 extra=237 pinned=1013` — both already over their own sheet and refused by both
> guards. The change was the principled form of the same relaxation the previous run tried: a page the
> model already places past the paper pays its own pinned table growth whatever its size, because the
> floor's evidence (325_demat_holdings_statement, 888 twips, a page Google renders correctly) is all
> from pages that fit.
>
> It fires and it pays in full: `CELLGAP grow=1335 paid=1335 written=15587` and
> `grow=1013 paid=1013 written=15633`. Four Drive renders after it: **12 / 12 / 12 / 2 — unchanged.**
> The layout moved the right way (Google page 7 ink bottom 686.6 -> 661.1 pt, page 9 733.1 -> 726.0)
> and the count did not. Reverted, and the previous run's own record is why it had to be: its arm 2b is
> this same relaxation, and it measured **LibreOffice 9/9/10/1/1 -> 10/10/10/1/1, two new LO refusals.**
> Paying pinned growth out of cell gaps changes where the tables break, and the sheet it costs lands in
> the renderer that was correct.
>
> ## What was refuted by measurement, so the next run does not rebuild it
>
> * **The duplicate cell is real and is not the cause.** Seven cells in `041122` hold the same text as
>   the cell to their left, modulo spaces, inside a **456-twip (22.8 pt) tail column** — row 1 is 224
>   characters against 224, row 22 (the Verification block) 1 329 against 1 329. Under
>   `w:lineRule="exact"` the narrow copy costs 0.05 pt a line; under Google's reader it costs a line
>   box a glyph. The probe that emptied all seven moved Google's page 7 from **686.6 to 770.9 pt** —
>   84 pt of real cost — and the document still rendered **12 pages** (page 8 shrank 489.6 -> 68.2).
>   A fidelity defect worth its own fix; not a page-count lever.
> * **The table is not too tall as written.** A row-height clamp that stops a row at the sheet's own
>   bottom fired on nothing: `041122` page 7's table declares `Σ trHeight = 16303 tw = 815 pt` of a
>   841.9 pt sheet.
> * **The deficit is per row and the model cannot see it.** Rows 0..21 of that table declare **542 pt**
>   and Google lays them at **751 pt** — **209 pt** the ledger does not contain. That is why the shave
>   arms keep failing by dose (66.8 pt given back against 209 pt owed) and why the page's `extra` reads
>   0: a charge added on top of `written` cannot find a deficit `written` does not contain.
>
> ## Where the four stand
>
> * `041122` / `Fillable` are one document twice (identical section geometry, identical surplus-page
>   census to the byte). Source pages 7, 8 and 9 each split; the overflow is 209 pt of unmodelled row
>   height on page 7 and a smaller overrun on 8 and 9.
> * `eq-matrix-05` is not this mechanism: 36 `wp:anchor` drawings on three zero-height carriers, and
>   LibreOffice renders the same bytes as **1 page with last ink 496.60 against the source's 496.81**.
>   Google page 2 carries **17 images, 53 characters, 0 words**.
> * `Prakashan` ends the same way — page 12 is **0 words, 1 drawing, 22 images**, a colophon that is
>   nothing but anchored shapes alone on a sheet. The two shape-only endings are one mechanism and the
>   smallest of the three to attack.
>
> The next arm is the row height itself: count Google's laid extent against the declared `trHeight` row
> by row on `041122` page 7. 209 pt over 22 rows on a 17.3 pt pitch is a per-row line-box term, and it
> is the same deficit `script-devanagari-heavy-08` carries.
>
>
> ## Four Drive probes on section 7, and one hypothesis of mine refuted
>
> | probe | what changed | Google page 7 ink bottom | page 8 |
> |:--|:--|--:|--:|
> | HEAD | - | 686.6 | 489.6 pt, 21 blocks |
> | 4 | row heights x 0.95 | 677.5 | 489.6 pt, 21 blocks |
> | 2 | the 7 duplicate cells emptied | **773.9** | 68.4 pt, 4 blocks |
> | 5 | duplicates emptied **and** rows x 0.945 | 755.9 | 68.4 pt, 4 blocks |
>
> The duplicate cells are the dominant term: 84 pt of page 7 and 421 pt of content off page 8. The row
> heights are not - 5.5 % off every row moves page 7 by 18 pt and changes no page count. After both,
> **86 pt of room remain on page 7 and the row that spills needs 41.4 pt**, and it spills anyway.
>
> I first reported that row as carrying a page-relative anchored box that Google bills to its host - a
> real mechanism this engine documents at `DocxWriter.java:8471`. **It is refuted for this row: the row
> contains zero `<w:drawing>` elements.** The page number `7` in it is plain text. I corrected the
> finding rather than leave the claim standing.
>
> What is measured and general is elsewhere: the engine routes anchored boxes out of `columnPage` cells
> into the page's carrier (`ctx.inColumn`, `anchorShape:8488`) and does **not** do so for a
> **ruled-table** cell - and `041122` section 7 is a ruled table. That asymmetry is untested. The three
> shape-only sheets (`041122` p12: 0 words / 15 images, `Prakashan` p12: 0 words / 22 images,
> `eq-matrix-05` p2: 17 images / 53 characters) are exactly the shape the `401_trifold` measurement says
> the carrier route clears.
>
> The engine also already carries a `clampWrapInset` guard written for this very document and row
> ("row 1 is declared 1702 tw (85.1 pt) and laid 280.2 pt"), and the document still refuses - so that
> guard is present and insufficient, not missing. That is where the next run starts.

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

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pA-01` | read-only census of the three 12-page forms: which u | 06:18 | - | - |
| `00_pB-01` | prove the measurement path: single-doc Google page c | 06:18 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 05:19 → 06:22 · 1h 02m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 42 |
| Longest silence | **19.6 min** — from 05:50:12, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **28 min of 32 = 87%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `###` |
| fix - diagnose and change the engine | **3 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **19 min** | `################` |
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

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
