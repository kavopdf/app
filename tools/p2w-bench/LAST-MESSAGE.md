# P2W Fixer - Run Report

**17 Dec 2026 · slot 12:01 → running IST · 39 min**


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
| **Self-check** | **4 disagreement(s)** - gverify-lo engines: 1 engine over the 41 row(s) that are not this tree's document vs 203 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (39 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (236 h ago) vs the gate is answering with a snapshot older than two days |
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
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 12:15 | **reverted** | 2/7 | ATTEMPT 119 (the body-line Google charge). READ: Ctx.googleExtraTw is documented as the sum of googleLineExcessTw over the page's FLOW LINES (DocxWriter.java:1907) and is summed at two sites only - the tabbed-field paragraph (6010) and the ticked-checkbox paragraph (6974); fitPage (1675), which ever |
| 12:38 | **reverted** | None/None |  |

## Why nothing moved, in this run's own words

Nothing moved because the one arm that would have moved it — the body-line Google charge, scoped to
one-sheet sources — clears two refusals and, at the same time, rewrites three pages that Google was
not spilling. The model cannot tell those pages apart: all five read `written + extra > budget`, and
the writer has no term that says which page Google actually spills. The gate's rule is absolute, so
the arm is recorded, not landed. The full measurement is in
`FINDINGS/17DEC-THE-LINE-CHARGE-CLEARS-TWO-REFUSALS-AND-COSTS-THREE-DOCUMENTS-ONE-CHECK-fixer.md`.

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
| Slot window | 12:01 → running · 39 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 19 |
| Longest silence | **21.2 min** — from 12:17:36, after `corpus-slice: 60 of 228 converted` |
| Silences over 2 min | 2 |
| Time with no tool call | **35 min of 38 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `####` |
| build - compiling the engine | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **29 min** | `#################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 3 min, last heartbeat`
- `writing the report`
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

## Stage, and the two numbers that decide it

**STAGE A.** Both refusal counts, copied from the tool, after the run's own work:

    python3 tools/p2w-bench/gverify.py --report
      244 verified | 13 pass every check offered | 224 fail at least one | 7 refused (page count)
      refused (page count), both gates: google 7 of 244, libreoffice 0 of 244

    Google refused      7 of 244      <- the number that matters
    LibreOffice refused 0 of 244

So the only legal row is `[page-count]`, and that is the only row this run took.

## Clean counts, side by side

| renderer | pass every check offered | fail at least one | refused (page count) |
|:--|--:|--:|--:|
| **Google (primary)** | **13 of 244** | 224 | 7 |
| LibreOffice (secondary) | 76 of 244 | 168 | 0 |

## What this run did

**The seven are facts about today's bytes.** Every one was re-rendered through Drive on the bytes
the tree builds — all seven still refuse (12/9, 12/9, 12/10, 2/1, 2/1, 2/1, 2/1), and the two
controls attempt 105 broke, `300_prescription_rx` and `bank-statement-horizontal-rules-only`, are
clean at 1 page.

**Attempt 119, four arms, all built, converted and measured on both renderers.** The defect I read
out of the code: `Ctx.googleExtraTw` is documented as the sum of the Google line excess over the
page's *flow lines*, and was summed at two sites only — the tabbed-field paragraph and the ticked
checkbox paragraph. `fitPage`, which every ordinary body line goes through, charged nothing.

| arm | what it did | Google result | verdict |
|:--|:--|:--|:--|
| A | abandon rule disabled | `eq-matrix-05` still 2 pages, p2 ink 205.5 → **386.0** | refuted — the rule was right |
| B | body-line charge, unscoped | `script-devanagari-heavy-08` 2→**1**; `041122` 12→**14**; `Prakashan` 12→**19** | refuted |
| C | charge scoped to one-sheet sources | **Google refused 7 → 5 of 243**; `eq-matrix-05` 2→1 and `script-devanagari-heavy-08` 2→1 cleared; 24 of 244 documents changed and **all 24 still render at their source page count** | **gate refused it** |
| D | charge against the declared line; charge moved out of table cells | identical `extra` on all five to the digit | refuted as a discriminator |

**Patches in hand: none landed.** Arm C is the one that would have landed — it clears 2 of the 7
refusals with no document made refused and no LibreOffice page moved — and `regress.py --check`
refused it on the hard rule:

    docx: 3 document(s) fail MORE of Google's 42 checks than the committed results:
      76_devanagari_table      3 -> 4 failing
      script-mixed-indian-07   5 -> 6 failing
      script-telugu-03         6 -> 7 failing
    REFUSED. There is no override.

No dose and no scope separates those three from the two that clear: all five read
`written + extra > budget` (18225, 17811, 19363, 21224, 17164 against 16836) and the writer has no
term that says which pages Google actually spills. The engine, the corpus and the 24 verdict records
were all reverted to HEAD; the tree is byte-identical to the commit before this run
(0 of 244 `word/document.xml` differ) and `regress.py --check` PASSes.

## Rows closed, attempts, and what remains

* **Rows closed: 0.** `00_page_count` is held open — a page-count row is the only work while a
  refusal stands, so it cannot close by being worked.
* **Attempts: 1 recorded (attempt 119 of the row), four arms inside it, on `00_page_count`.**
* **Landed: one finding** —
  `tools/p2w-bench/FINDINGS/17DEC-THE-LINE-CHARGE-CLEARS-TWO-REFUSALS-AND-COSTS-THREE-DOCUMENTS-ONE-CHECK-fixer.md`
  — and the attempt record in `ATTEMPTS.json`. Commit `f13417f5c`, pushed.
* **Remains:** the same 7 Google refusals, in two families. `041122`, `Fillable_filled`, `Prakashan`
  and `eq-matrix` are anchored **text boxes** that Google flows (189, 192, 349, 35 of them) — the
  charge was measured to make the model honest and clear nothing, so that family needs the box
  written as the paragraph Google lays. `330` and `itr` are table-row overruns; `script-devanagari-heavy-08`
  was cleared by arm C and is one construct away from landing.
* **The shape of the next attempt**, from this run's own numbers: charge the **face's** box from the
  relay's measured per-face table (NotoSerifDevanagari 1.555 em against this engine's single
  constant `GOOGLE_LINE_EM = 1.18`), and make the trigger read `ctx.pageInkBottomPt`, which the
  writer already measures and never uses in this test.



## Slot window

Claimed 06:31 UTC, reported 07:28 UTC — **57 minutes**, one slot, no second claim. One dead claim
(10:57, ran 3 minutes) was recovered and archived at the start. 118 attempts stood on this row when
the run began; this is the 119th, and it lowered no refusal count — it measured why the cheapest arm
that would have does not.
