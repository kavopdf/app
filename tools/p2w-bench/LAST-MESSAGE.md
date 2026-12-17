# P2W Fixer - Run Report

**18 Dec 2026 · slot 23:59 → 01:34 IST · 1h 34m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 1 documents |

## What was done, in numbers

* **The five re-measured through the documented Drive route**, all five, and every count reproduced
  the store exactly: 041122 12, Fillable 12, Prakashan 12, eq-matrix-05 2, itr 2. Committed `7b15aae2d`.
* **An instrument refuted.** A sub-agent measured the same five on the same engine through
  `GOOGLEDRIVE_UPLOAD_FROM_URL` and got 14 / 14 / 19. The documented route gives 12 / 12 / 12. The URL
  import converts the .docx differently; it must never be the measuring instrument.
* **One arm measured and NOT landed.** `-Dp2w.autoreserve=400 -> 1200` (the rewritten-page reserve,
  `DocxWriter.java:3132-3145`) takes `itr-computation-with-slab-table` from **2 pages to 1 in Google**,
  last text at 828.1 of 842. But the same flag changes the `word/document.xml` of **47 of 244**
  documents, and only 5 of those 47 are refusals - so it can move a document that is not refused, and
  42 documents would need a Google measurement before it could land. The code comment at
  `DocxWriter.java:3141` claiming "every document it touches is already page_count_refused" is FALSE
  as measured. The 47-document Google measurement is the next run's job, and the arm itself is proven.
* **One arm refuted with numbers** (sub-agent, this run): letting the cell-gap shave fire when the flow
  fits but Google's extra does not changes exactly **1 of 244** documents and pays **0** on the row it
  was written for (`CELLGAP grow=1657 paid=0`). Dead arm, recorded so nobody rebuilds it.
* **What the surplus actually is**: the three forms and the handbook each end on a Google page with
  **0 words**; `041122`'s docx holds **2653 anchored text boxes** and Google's page 11 carries 665
  images. That is a construct Google lays in flow and LibreOffice honours the anchor of - a different,
  larger arm than the reserve.


## Progress

| Check-instances passing | **9618** of 10409 (92.4%) on 239 documents |
| Check-instances still failing | **791** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify-lo engines: 1 engine over the 41 row(s) that are not this tree's document vs 203 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (52 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (248 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 6 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.72%** — mean 6.71 → 13.95 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **239** re-measured on this engine - **0** of the 239 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **5** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 00:42 | **reverted** | None/None |  |
| 00:42 | **reverted** | None/None |  |
| 00:42 | **reverted** | None/None |  |
| 00:42 | **reverted** | None/None |  |
| 00:42 | **reverted** | None/None |  |
| 01:31 | **reverted** | None/None | p2w.autoreserve 400 -> 1200 on the rewritten-page reserve: MEASURED through Drive, itr Google 2 pages -> 1 (source 1), last text y 828.1 of 842. But the same flag changes 47 of 244 documents' word/doc |

## Why nothing moved, in this run's own words

Stage A is the only work while Google refuses anything, and all five refusals are page-count rows.

Two of them (`itr-computation-with-slab-table`, `eq-matrix-05`) are single-sheet hairline overruns.
For `itr` the arm is proven and measured: `-Dp2w.autoreserve=1200` renders it **1 page in Google**
where HEAD renders 2. It did not land because the same flag changes **47 of 244** documents and only
5 of those are refusals - the arm's own code comment says no passing document can be moved, and the
measurement says 42 of them can. Landing it needs 47 Google measurements, not a re-derivation.

The other three (`041122`, `Account_Opening_Form_Fillable_filled`, `Prakashan`) are not a reserve
problem. Their docx writes **2653 anchored `wps:txbx` text boxes**; LibreOffice honours the anchor and
renders 9 pages, Google lays them in flow and renders 12, with 665 images on one page and a final page
carrying **no words at all**. That is a construct arm, not a gap arm, and it is the one the next run
should take.


## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 01:32** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pagegoogle-render-census-01` | Which documents does Google refuse, and where exactl | 00:44 | - | - |
| `lineindependent-replication-01` | Does -Dp2w.lineRule=auto really take eq-matrix-05 fr | 00:49 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 23:59 → 01:34 · 1h 34m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 90 |
| Longest silence | **49.0 min** — from 00:42:18, after `pending.py: reading the pending gate` |
| Silences over 2 min | 7 |
| Time with no tool call | **80 min of 94 = 85%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **9 min** | `##` |
| build - compiling the engine | **21 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 00m** | `###############` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `heartbeat from a run that does not hold fixer: gverify: stage classify - regenerating capability table`
- `fixer released`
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
