# P2W Fixer - Run Report

**12 Dec 2026 · slot 03:57 → running IST · 27 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 38 documents |
| 3 or more | 138 documents |

## Progress

| Check-instances passing | **8827** of 9618 (91.8%) on 221 documents |
| Check-instances still failing | **791** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-117.36%** — mean 6.71 → 14.59 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **221** re-measured on this engine - **0** of the 221 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **23** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:300_prescription_rx` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:07 | **reverted** | None/None | trHeight hRule=exact is a HARD CLIP in LibreOffice below the content floor: at the 6.55pt the engine writes for 10.5pt type the row loses the comma and the full stop (text layer 24 tokens, descender i |
| 04:07 | **reverted** | None/None | The arm 'stop crediting the CELLGAP shave to the Google test' is refuted on a live Drive render before any build: a cell's w:before is charged IN FULL by both renderers (0 vs 300 twips -> laid pitch 1 |
| 04:23 | **lead** | None/None | Built the one-sheet scope of the auto line box (ONE_SHEET_AUTO set from result.pages.size()==1; autoFlowLines/autoCellBoxes OR it in). Scope verified on the bytes: 041122 (9 source pages) carries 349 |

## Why nothing moved, in this run's own words

> The stage is STAGE A and it did not end: Google refused 23, LibreOffice refused 7, read from
> `pagecount.py` at the start and again at the end of the run. Both are above zero, so `[page-count]`
> was the only row kind this run could take, and it took three of them.
>
> Nothing moved because the one construct that clears Google refusals on this class is now measured on
> both legs, and it pays in the renderer that is not primary. `-Dp2w.lineRule=auto` was measured on all
> 23 refusals through Drive by the 02:55 run: 10 cleared, 9 unchanged, 3 worse, and the 3 worse are the
> only multi-sheet documents in the set. This run built the scope that split implies - the construct
> applies when the SOURCE has one page, `result.pages.size() == 1`, the predicate `footPart` already
> uses - converted all 244, and measured the LibreOffice leg on all 23: 22 documents keep their page
> count and `300_prescription_rx` goes from 1 page to 2. So the trade is Google 23 -> 13 and LibreOffice
> 7 -> 8. That is a document made worse, `regress.py --check` refuses it, and it is on a branch instead
> of on main. The reason nothing moved is arithmetic and it is written down, not a blocked tool, not a
> missing permission, and not a clock.
>
> What the run bought instead is three measurements that close three levers, each with a number:
>
> 1. `w:trHeight hRule="exact"` is a hard CLIP in LibreOffice below the content floor - at the 6.55 pt
>    the engine writes for 10.5 pt type the row loses its comma and full stop. The 02:55 brief had put
>    that lever at the top of the queue and named the LibreOffice probe as its own precondition. The
>    probe is committed as `tools/p2w-bench/probe-trheight.py`: one command, no corpus, no Drive.
> 2. A cell's `w:before` is charged in full by BOTH renderers (0 vs 300 twips moved the laid row pitch
>    exactly 15.00 pt in each). The 01:58 finding said the CELLGAP arm "paid where Google cannot follow
>    it"; it did not, and the change that rested on that claim would have fired the page rewrite on
>    pages that fit.
> 3. The one-sheet scope above, with the 23-document table that refuses it.
>
> And one pipeline fix that is landed: a `git pull --rebase` mid-run replaced `ROUND.json` with the
> previous run's released copy, so the re-claim stamped `time.time()` and moved this run's own start
> forward 11 minutes - `runclock.py` read "elapsed 2 min" for a run 14 minutes old. `round.py` now keeps
> the stamp the sandbox already holds, `test_claim_remote.py` case 7 fails on the old line and passes on
> the new one, and the six cases that guard the opposite direction still agree.
>
> What is left on the class is `300_prescription_rx`'s own overflow. Its cells carry a hairline
> `w:line="10" lineRule="exact"` box, LibreOffice honours `exact` and squeezes the row, and the page is
> one page only because of that squeeze. The auto box reveals the real overflow. A document whose
> LibreOffice page is right for the wrong reason is the next arm, and it is a document's defect, not a
> construct's.

### The run before this one said

> No document became clean, and no refusal count moved in the store, because the only change that would
> have moved it - the auto line box on all 23 refusals - makes three documents 2 to 6 pages longer, and
> "no document gets worse" outranks a refusal count. That is the whole reason: not a blocked tool, not a
> missing permission, not a clock.
>
> What the run bought instead is the negative result that has been costing every previous run its slot,
> plus one positive measurement. The construct the 11 Dec relay reported as proven on three documents
> does clear 10 of 23; it does not survive the three multi-sheet documents; its failure is not the face
> ratio, and it is not one gap at the foot of a page. It must be scoped to one sheet. And the three
> refusals that break early are one class - table row inflation - whose lever is `w:trHeight`, which
> Google honours and the engine does not write. That is a decision taken on 43 Google renders instead of
> on three, and it is committed, so the next run starts from the lever rather than from the same
> three-document probe.
>
>
>
>
>

Accounts share 20% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **7 min ago** |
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
| Slot window | 03:57 → running · 27 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 40 |
| Longest silence | **15.6 min** — from 04:08:09, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **24 min of 27 = 90%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| fix - diagnose and change the engine | **24 min** | `####################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 250 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*


## STAGE A - the two numbers that decide it

    Google refused      : 23   (pagecount.py, at the start and again at the end)
    LibreOffice refused : 7
    STAGE A ends when both of the first two numbers are 0.

| renderer | pass every check offered | of scored | refused |
|:--|--:|--:|--:|
| **Google Docs (primary)** | **13** | 221 | **23** |
| LibreOffice (secondary) | 66 | 221 | 7 |

Neither refusal count moved and no document became clean. The work is below.

## Patches in hand

| patch | what it does | landed? |
|:--|:--|:--|
| one-sheet scope of the auto line box (`DocxWriter.java`, 27 lines) | applies the construct that clears 10 of 23 Google refusals, scoped by the SOURCE's sheet count (`result.pages.size() == 1`, the predicate `footPart` already uses) | **NO.** Built, 244 converted (`engine e0e29243b748c5ee`), both legs measured. Google 10 of 23 cleared; LibreOffice 22 of 23 page counts identical and `300_prescription_rx` 1 -> 2. Trade is Google 23 -> 13 and LO 7 -> 8, so `regress.py --check` refuses it. On `fixer/one-sheet-auto-12dec` and `PATCHES/12DEC-ONE-SHEET-AUTO-CLEARS-10-GOOGLE-REFUSALS-COSTS-300-IN-LO.patch` (47 lines, applies clean) |
| `round.py`: a rebase mid-run must not reset the run's own claim window | keeps the claim stamp this sandbox already holds instead of re-stamping `time.time()` | **YES - `d1998de33`, on main.** `test_claim_remote.py` case 7 fails on the old line (stamp 1797028802 for a marker at 1797028202) and passes on the new one; the six cases guarding the opposite direction still agree |

## Rows closed: 0. Attempts: 3, each with a number

| row | attempt | outcome | what the measurement said |
|:--|--:|:--|:--|
| `page-count:341_shipping_manifest` | 1 of 5 | reverted | `w:trHeight hRule="exact"` is a **hard clip** in LibreOffice below the content floor: at the 6.55 pt the engine writes for 10.5 pt type the row loses the comma and the full stop (text layer 24 tokens instead of 12, descender ink 18 -> 6). `atLeast` at the same 6.55 pt grows to 14.20 pt and loses nothing. The row arm the 02:55 brief put at the top of the queue is dead. |
| `page-count:payslip-label-left-amount-right` | 2 of 5 | reverted | A cell's `w:before` is charged **in full** by both renderers: 0 vs 300 twips moves the laid row pitch 12.47 -> 27.47 pt in Google and 14.20 -> 29.20 pt in LibreOffice, exactly 15.00 pt in each. The CELLGAP arm's credit is legitimate and "stop crediting it" is refuted before a build. |
| `page-count:300_prescription_rx` | 4 of 5 | lead | The one-sheet arm above: 10 Google wins, one LibreOffice loss, patch preserved on a branch. |

## Findings written this run, all on main

* `FINDINGS/LO-TRHEIGHT-EXACT-IS-A-HARD-CLIP-AND-KILLS-THE-ROW-ARM-12DEC-fixer.md`, with the probe
  committed as `tools/p2w-bench/probe-trheight.py` - seven variants, `soffice`, ~20 s, no corpus, no
  Drive, one command.
* `FINDINGS/GOOGLE-HONOURS-A-CELLS-W-BEFORE-IN-FULL-AND-THE-CELLGAP-CREDIT-IS-LEGITIMATE-12DEC-fixer.md`
  - one live Drive render, two renderers, the same 15.00 pt.
* `FINDINGS/ONE-SHEET-AUTO-CLEARS-10-GOOGLE-REFUSALS-AND-COSTS-300-IN-LO-12DEC-fixer.md` - the
  23-document LibreOffice table, HEAD against the arm.
* `FINDINGS/A-REBASE-MID-RUN-RESETS-THE-RUNS-OWN-WINDOW-12DEC-fixer.md` - the pipeline bug, with the
  test that fails on the old line and passes on the new one.

`FIXER-BRIEF.md`'s top note told the next run to build the row arm. It now carries a STOP above that
paragraph with the measurement that kills it, and the CELLGAP correction beside it: the old text was a
defect and it is fixed in the same run, as `OWNERSHIP.md` section 6 requires.

## What remains

23 Google refusals, 7 LibreOffice refusals, 4 refused by both, 19 Google-only. Every lever measured on
them is now accounted for: the cell line box (Google ignores it), the cell space-before (both charge it
in full), the row height (`exact` clips LibreOffice), the table width, the anchored shapes (36 removed,
no movement) and the flow line box (already landed, fires on 5 of 6, does not clear them). The one
emitter both halves of the page-fit model charge nothing for is `flowParagraph`
(`DocxWriter.java:6353`), which writes no `w:spacing` - and on the six refusals counted this run it is
never called (0 of 88, 49, 305, 173, 95 and 250 paragraphs carry no `w:spacing`), so it is not their
cause either.

The next arm is `300_prescription_rx`'s own overflow: its cells carry a hairline `w:line="10"
lineRule="exact"` box, LibreOffice honours `exact` and squeezes the row, and the page is one page only
because of that squeeze.
