# P2W Fixer - Run Report

**16 Dec 2026 · slot 08:03 → 08:57 IST · 54 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 128 documents |

## Progress

| Check-instances passing | **9452** of 10226 (92.4%) on 235 documents |
| Check-instances still failing | **774** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - .txt age: measured 11.6 h ago vs nothing re-measures it on a schedule; gate snapshot: taken 2026-12-07 17:06 (208 h ago) vs the gate is answering with a snapshot older than two days; subagents: 4 deployed vs no FINDINGS filename carries Untried page-cou, Audit of the lin - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.34%** — mean 6.71 → 13.92 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **235** re-measured on this engine - **0** of the 235 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **9** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:40 | **reverted** | None/None | pitchinline=1 (pitch folded into w:line, before=0): Google 2 -> 1 MEASURED via gpage-local.py (tag pi16dec_price-list-right-aligned-amounts). LO page count 1 -> 1. Not landed: the LO pixel cost of the |
| 08:40 | **reverted** | None/None | pitchinline=1: Google 2 -> 1 MEASURED via gpage-local.py (tag pi16dec_script-devanagari-heavy-08). LO page count 1 -> 1. Not landed for the same unmeasured LO pixel cost. |
| 08:47 | **reverted** | 0/9 | line-box re-parameterisation (-Dp2w.lineBox=1): clears script-devanagari-heavy-08 2->1 and price-list-right-aligned-amounts 2->1 in Google, HEAD control measured in the same session; itr unchanged; pi |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **11.6 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Untr-01` | Untried page-count arms vs the nine refusals | 08:58 | - | - |
| `Audi-01` | Audit of the line-box re-parameterisation | 08:58 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 08:03 → 08:57 · 54 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 278 |
| Longest silence | **11.4 min** — from 08:03:30, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **26 min of 54 = 49%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `####` |
| build - compiling the engine | **13 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **26 min** | `###########` |
| other - not attributed to a tool | **4 min** | `##` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `diagnosed 041122: engine pitch 240tw vs source 10.8pt; measuring arm`
- `fixer released (forced)`
- `00_page_count -> reverted`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 213 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 9, LibreOffice refused 0 - read live off gverify.py --report on engine 7cef7b3b4a2da27c, 244 of 244 measured. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## This slot, in the owner's terms

**Stage A.** Google refused **9** of 244, LibreOffice refused **0** of 244 - `[page-count]` was the
only row taken. Clean side by side: **Google 13 of 244 pass every check offered; LibreOffice 68 of
243 pairs.** Pending 211. Both refusal counts copied from `gverify.py --report`.

### The patch that landed: the gate was excusing 235 documents on a list from a different change

`regress.py --check` returned **PASS** on a build that changed **all 244** documents, saying
`docx bytes : 234 of 243 .docx unchanged in this build`. Hashing every `.docx` against HEAD:
**244 of 244 differ.** The cause is `benchmarks/DOCX-CHANGED.json` - committed by `88337c44c`
(15 Dec, the in-cell wrap arm). Its stamp guard compares the file's `engine 7cef7b3b4a2da27c` with
`engine_fingerprint("docx")`, which hashes the `.java` only, so a build that changes a **build flag**
passes the guard and a list describing a different change excuses 235 documents from the table
clauses. Fixed and pushed as `17a59bc17`: the list is trusted only when the working tree **modifies**
it; anything else returns `None` and every table clause runs, as before the rule existed. The gate now
prints `docx bytes : no usable changed-list (DOCX-CHANGED.json is committed and unmodified...)`.

Any PASS in the last day carrying `docx bytes : ... unchanged in this build` was reached with 235
documents excluded on that stale list, and is not evidence. This run does not rewrite those; it stops
the next one.

### Attempts, with the numbers

| arm | measured | result |
|---|---|---|
| `-Dp2w.pitchinline=1`, 6 single-page refusals | Google pages (Drive) | **2 cleared**: `price-list-right-aligned-amounts` 2->1, `script-devanagari-heavy-08` 2->1; `300`, `330`, `eq-matrix-05`, `itr` stay 2 |
| `-Dp2w.pitchinline=1`, whole corpus | LO pixel leg + both gates (sub-agent) | **REFUSED. 101 of 243 worse**, exactly the ledger's number; worst `411_nested_xobject_transforms` 0.00 -> 98.33, `413_tagged_pdf_actualtext` 0.38 -> 90.58, `414_transparency_softmask` 0.00 -> 67.61. It also turns `041122` and `Fillable_filled` into LibreOffice page-count refusals (9 -> 10), and the two refusals it clears pay 2.08 -> 8.86 and 1.69 -> 50.55. **Dead, document-wide and as a default.** |
| `-Dp2w.keepauto=0` on `041122` | Google pages | **12 -> 19. Refuted.** |
| where the pitch comes from (sub-agent) | code + engine model | `DocxWriter.java:348` `int lineOut = 240` in `spacing()`, reached because line 6853 passes `autoFlowLines() || ctx.autoPage`. `041122` page 5: 77 boxes at 240 tw where the source draws **180 tw (9.00 pt)** - 66 of 77 baseline gaps are exactly 9.00 pt - so **+231 pt of pure inflation**, and the rewrite's own height is **p1 1.73x, p2 1.59x, p4 1.62x, p5 2.00x, p6 1.99x** the page it replaced. The per-line pitch IS available at that call site (`float pitch = b.y - ctx.lastBaseline`, line 6605); the rewrite throws it away. |
| `-Dp2w.pitchfromsource=1` (sub-agent, new property) | LO page count + emitted XML | `041122` p5 `auto=33437 -> 16728` (= the exact page), the `SHAVE over=17001` disappears, the emitted box is 180 tw in place of the 240 box, and **LO page counts 9 -> 9 and 10 -> 10** - unlike `pitchinline`, which broke both. **185 of 244 `.docx` change and it is NOT landed**: `score-slice.py` (~43 min) and `regress.py --check` were not run. Patch kept at `FINDINGS/16DEC-PITCHFROMSOURCE-BEHIND-A-PROPERTY-NOT-LANDED-agent.patch`. |

### Rows

Attempts recorded with `skip.py --attempt` on `page-count:price-list-right-aligned-amounts` (10/5) and
`page-count:script-devanagari-heavy-08` (8/5). Both were **SKIPPED while 9 refusals stood**, which
contradicts HARD RULE 0, so both were reset to open before recording. **0 rows closed** - no refusal
count moved in a committed build. 1 patch in hand, landed (the gate fix).

### Remains

Google 9 refused, LibreOffice 0, 13 clean of 244. The arm to finish is `-Dp2w.pitchfromsource=1`: its
patch is in `FINDINGS/`, it moves 185 of 244 `.docx`, it leaves the LibreOffice page counts at 9 and
10, and it removes 231 pt of inflation on `041122` page 5. It needs `score-slice.py` to DONE (~43 min)
and then `regress.py --check` on the full corpus - nothing else about it is open. One Google upload of
that arm on `041122` would also settle the page count, which is the number that decides the class.

Run took about 1 h 30 m (08:03 -> ~09:35 IST). The clock above is the known run-window reset
(`FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`): the merge took origin's
`ROUND.json`, whose `fixer_started` is a later claim than this run's.
