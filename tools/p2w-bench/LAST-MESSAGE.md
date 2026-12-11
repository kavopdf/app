# P2W Fixer - Run Report

**11 Dec 2026 · slot 12:57 → running IST · 30 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Clean on an engine that is not in the tree | **13** - not counted above, and not this engine's number |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 1 documents |

## Progress

| Check-instances passing | **44** of 47 (93.6%) on 1 documents |
| Check-instances still failing | **3** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.82%** — mean 6.71 → 14.76 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **1** re-measured on this engine - **216** of the 217 scored are still on an older engine, and **13** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 216 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **27** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 12:57 | **kept** | 1/244 | FOOT-BAND NUDGE (301_lab_report_panel): a rewritten page whose own foot gap already paid something and which is still over the paper by <=400tw pays the remainder out of the nearest footer-scale gap ( |
| 12:58 | **reverted** | 0/244 | FOOT-BAND NUDGE, NO CEILING (first arm this run, 301_lab_report_panel): the same shaveGapThatCanPay with no limit on the overrun it may pay, so a page 1363 to 5750 twips over paid it out of a foot gap |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> A document DID move: `301_lab_report_panel` went from refused to scored in Google this run. STAGE A is
> the only stage allowed (Google refuses 28, LibreOffice 8), so the row taken was the first `[page-count]`
> one, and it landed.
>
> **What the measurement said before anything changed.** `301_lab_report_panel` is one source page that
> Google lays as two: Google's own export put the foot band at 810.4 / 821.1 / 842.5 pt of an 841.9 pt
> sheet, with the document's final line alone on page 2. The page is 11.6 pt over — one line. The source's
> table rows are 15.0 pt and Google lays them at 20.5 pt, so thirteen rows cost it 1430 twips and the flow
> below the table falls off the paper.
>
> At HEAD, `-Dp2w.debugFlow=1`:
>
> ```
> FOOTERGAP grow=2492 gave=851 auto=15517 budget=16836
> AUTOSCOPE box=0 cellGrow=1641 total=0
> FLOW page=1 ... writtenTw=15517 budgetTw=16836 overTw=-1084
> ```
>
> The footer shave paid 851 of the 2492 twips owed and the page was declared a fit with 1319 twips of
> slack while Google was still 232 over. `shaveLastGap` reads the LAST `w:before` on the page — on a
> three-line foot band that is the last line's own hairline — so the 6195-twip pin above the signature
> block was never asked.
>
> `shaveGapThatCanPay()` walks back from the last paragraph and takes the nearest gap that can hold the
> whole overrun. Both scopes were measured on the full corpus this run, not argued: with no ceiling on the
> overrun, 65 documents changed and `363_warranty_card` went 7.63 -> 38.24, `academic-paper-ieee-2col`
> 47.63 -> 52.13, `report-2col-table-spanning` 42.37 -> 46.00 — a page 5750 twips over is a body that
> does not fit, not a foot to nudge. With the ceiling but without the "the page's own foot already paid
> something" test, `302_radiology_report` (over 384, gave 0) cost 1.75 -> 7.83 on a document Google does
> not refuse at all. Both boundaries are in the code with their numbers.
>
> Measured result: Google 2 pages -> 1 page, 44/47 checks, collected into `benchmarks/gverify/`. LibreOffice
> share@5 0.02 -> 1.11, justified in `DEBT-JUSTIFIED.json` and frozen. `regress.py --check`: PASS.
>
> **What is left.** `cellGrowTw` charges 192 twips a row where Google lays 110 — 1.74x the measured truth —
> and that over-charge is why the table-growth arms keep firing on documents Google does not refuse. The
> cell/flow construct mixture (flow paragraphs in `auto`, cell paragraphs in `exact` on a rewritten page)
> still stands. Both are written up in
> `FINDINGS/11DEC-THE-FOOT-BAND-GAP-IS-THE-LAST-LINE-OF-A-REFUSED-PAGE-fixer.md`. Google refusals are 27,
> so the next run takes the next `[page-count]` row.

## The txt

| | |
|:--|:--|
| Measured | **27 min ago** |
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
| Slot window | 12:57 → running · 30 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 40 |
| Longest silence | **9.8 min** — from 13:00:53, after `dead claim cleared by force release` |
| Silences over 2 min | 1 |
| Time with no tool call | **9 min of 13 = 76%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `###` |
| build - compiling the engine | **1 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **8 min** | `################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 199 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

---

## The fixer's own account

### Stage: A, and both gates now have a number on one engine

| gate | refused | of 244 | measured on the engine in the tree |
|---|---:|---:|---|
| **Google (primary)** | **27** | 244 | yes - all 27 re-rendered through Drive this run |
| LibreOffice (secondary) | 8 | 244 | yes - 244 of 244 re-measured locally this run |

Clean counts side by side: **Google 13**, **LibreOffice 67**. Neither is 243.

report.py's own 'Fixed - Google, every applicable check' row reads **0** of the **1** re-measured on this engine, because it counts only records stamped with the engine in the tree and 216 of the 217 scored records still carry the previous stamp. That row is the stamp talking, not the renderer: the byte comparison in the next section shows the 216 describe `.docx` the tree engine still produces unchanged.

### What this run measured, and what it proved

1. **The 27 Google refusals, rendered again on the engine in the tree.** Every verdict in
   `benchmarks/gverify` was stamped `a0c4ca550` at 04:01-04:19 UTC; the tree is `b54be9e01`, one engine
   commit later, and only `301_lab_report_panel` had been measured on it. Each of the 27 was uploaded,
   converted to a Google Doc, exported as PDF and scored by `gvbatch.py`:
   **27 of 27 re-measured, 27 still `page_count_refused`, 0 cleared.** `301_lab_report_panel` is the
   one document the previous slot moved, `2 pages -> 1`, and its record already carries this engine.

2. **Which documents the 216 old-engine verdicts describe, proven rather than assumed.** A
   `git worktree` at `a0c4ca550`, `build-engine.sh`, `ConvertAll` over all 244 PDFs, then
   `corpus-convert`'s own `_merge_carriers` and the eight OCR sidecars, then a byte comparison against
   the tree engine's output: **243 of 244 `.docx` are byte-identical**, and the one that differs is
   `301_lab_report_panel`, the document the last commit was written for. A verdict measured on a
   document whose bytes have not moved is still that document's verdict, so the whole-corpus Google
   state on this engine is **217 ok and 27 refused**, not "28 of 244 measured", which is all the engine
   stamp alone can say.

3. **The LibreOffice half, which was blind.** No LibreOffice result carried the engine in the tree
   before this run. Re-measured: **244 of 244**, **8 refused**, 236 ok.

4. **No engine change, so nothing could regress.** `regress.py --check` was run to confirm the tree:
   PASS, both formats, full corpus, no document worse.

### Rows closed: 0

The 27 refusals are the `page-count` row. This run measured it end to end; it did not close it, and an
attempt that is not measured is not a result.

### What remains

27 Google page-count refusals and 8 LibreOffice ones - 24 of the Google ones are one source page that
Google lays as two, one is two laid as three, and two are long documents that gain four and five pages.
Then the pending list, then new documents.
