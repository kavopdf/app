# 18 Dec 2026 — fixer report

**slot 07:58 -> running IST · 32 min**

## Which stage, and the two counts that decide it

**STAGE A.** Google refused **4 of 244**; LibreOffice refused **0 of 244**. Under OWNERSHIP §4 the only
row that may be taken while either count is above zero is `[page-count]`, and that is the only row this run
took.

| | Google Docs (PRIMARY) | LibreOffice (SECONDARY) |
|:--|--:|--:|
| refused (page count) | **4 of 244** | **0 of 244** |
| pass every check offered | **13 of 244** | **68 of 243 compared** |
| measured on the engine in the tree | 244 of 244 (`d68eac4fcd2fedff`) | 244 of 244 |

The four Google refusals, unchanged from claim:

| document | source pages | Google renders |
|:--|--:|--:|
| `041122-Account_Opening_Form` | 9 | 12 |
| `Account_Opening_Form_Fillable_filled` | 9 | 12 |
| `Prakashan_Print_Fidelity_Handbook` | 10 | 12 |
| `eq-matrix-05` | 1 | 2 |

Pending list: **150 rows**, 0 of them needing a decision. Untouched — Stage A blocks it.

## Patches in hand, and which one landed

**Three patches were built and measured. All three were refuted on the Google leg. No engine change
landed.**

| build | what changed | `041122` | `Fillable` | `Prakashan` | `eq-matrix-05` |
|:--|:--|--:|--:|--:|--:|
| **HEAD** | — | **12** | **12** | **12** | **2** |
| 147 | charge the anchored text-box wrapper at the size of the text it carries (ledger extra 4 560 → 12 445) | 14 | 14 | 19 | 2 |
| 148 | charge corrected to the measured Google box, 1.158 em, 4 pt floor removed (extra 4 560 → 4 483) | 14 | 14 | 19 | 2 |
| 149 | the auto rewrite switched off entirely (`-Dp2w.noauto`) | 19 | 19 | 19 | 2 |

Source page counts 9 / 9 / 10 / 1. All four numbers are the same four documents, the same route
(upload → copy as a Google Doc → export PDF → delete), the same run. **HEAD is the best of the four and
both directions away from it are worse.**

* **The charge is not the lever, in either direction.** Raising it and lowering it by the same measured
  amount give the identical 14/14/19/2, because what moves is *which* pages take the auto rewrite, and
  every set other than HEAD's is worse. `eq-matrix-05`'s `word/document.xml` is byte-identical between HEAD
  and 148 (`f8180b4ed88dd850`), so the charge does not touch its 2 pages at all.
* **The rewrite is load-bearing.** Turning it off costs every multi-sheet form seven sheets, 12 → 19.

**What landed:** the measurement and its instrument, not a fix —
`FINDINGS/18DEC-GOOGLES-LINE-BOX-IS-1-158-EM-MEASURED-AND-THE-REWRITE-IS-TALLER-THAN-EXACT-18DEC-fixer.md`
and `tools/p2w-bench/pgfloor.py`, commits `7f2cd78a8` and this one, pushed. `regress.py --check` PASS on
the full corpus; `google-safe` PASS; the debt table unchanged.

## Rows closed

**Zero.** `00_page_count` stands at 149 attempts; the four refusals stand. A row closes only by an attempt
that lands or by attempts that prove it cannot — this run produced three measured attempts, not a closure.

## What the run established, in numbers

The class has reasoned about Google's line charge for weeks without measuring it. It is measured now:

* **Google's line box is 1.158 em of the RUN SIZE, with no floor.** Three purpose-built probes through
  Drive: a 1 pt run advances **2.587 pt**, a 10.5 pt run advances **12.163 pt**, and `w:before` adds to it
  exactly (7.95 + 2.535 = 10.485 against 10.535 measured).
* The engine's `googleLineExcessTw` is 1.18 em with a hard **4 pt floor**, so it over-charges 1 pt text by
  **55 %** (79 tw against Google's 51) and under-charges 10.5 pt body text by **3 %** (235 against 242).
  **The charge model is not the 2.5× undercount the findings blame.**
* The 2.5× is uncharged paragraphs: `eq-matrix-05` emits 57 top-level paragraphs, **35 of them box
  wrappers charged nothing**, and 20 charge events totalling 4 560 tw are the whole of its ledger `extra`
  against **1 063 pt** of text Google actually lays.
* **Why 147 attempts have failed, and it is not the charge:** raising the charge pushes a page into the
  auto construct, and on these documents the auto construct is **taller** than the exact one. The engine
  prints it itself: `AUTOPAGE exact=16778 google=20649 budget=16836 auto=26760`. The rewrite inflates a
  page instead of compressing it, so a page one sheet over becomes three. Any arm whose only effect is to
  raise `googleExtraTw` is a net loss until the construct it triggers is shorter.
* **The fit test is not a usable scope.** `-Dp2w.debugBudget=1` over all 244 documents (606 pages): **227
  pages in 187 of 244 documents** are over `written + extra + pinned`, against 4 refusals. "Act on the pages
  the model says are over" is 77 % of the corpus — the blast radius that cost the `autoBox` arm 182
  documents.
* **`spacingTw`'s table assumption holds.** All **2 444** rows in the **311** corpus tables carry a
  `w:trHeight`, so skipping cell spacing in favour of the row height is not a defect. Checked because the
  alternative would have been a large general one.

## What remains

Stage A, all four refusals, and the shape of the work is now pinned down rather than guessed: a page that
Google overflows must be written with **fewer or shorter line boxes**, not with a different charge and not
with the current auto construct. The named untried arm that fits that description is the same-baseline
fragment merge (`16DEC-SAME-BASELINE-FRAGMENT-MERGE-SPEC-agent.md`), and this run's measurement says why
the charge-based arms around it cannot substitute for it. `eq-matrix-05`'s page 1 draws 40 line bottoms at
a **13.4 pt median gap** on a 841.89 pt sheet, and Google lays each of them as its own box, so the page
carries 78 lines where the sheet holds 62.

## How long the run took

Claimed **07:58 IST**; report written while the slot is still open, **32 min** in. Slot released after this report.
---

# The tool-owned body, verbatim (`python3 tools/p2w-bench/report.py`)

**18 Dec 2026 · slot 07:58 → running IST · 32 min**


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
| **Self-check** | **5 disagreement(s)** - gverify-lo engines: 1 engine over the 45 row(s) that are not this tree's document vs 199 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (59 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (255 h ago) vs the gate is answering with a snapshot older than two days |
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
| 08:17 | **reverted** | 0/244 | ATTEMPT 147 (18DEC fixer): THE ANCHORED TEXT-BOX WRAPPER IS CHARGED A LINE BOX AT THE SIZE OF THE TEXT IT CARRIES. anchorShape (DocxWriter.java:8486) emits one wrapper paragraph per anchored box with |
| 08:22 | **reverted** | 0/244 | ATTEMPT 148 (18DEC fixer): THE CHARGE CORRECTED TO THE MEASURED GOOGLE BOX, IN THE OPPOSITE DIRECTION TO 147. Change: GOOGLE_LINE_EM 1.18 -> 1.158 and the hard 4 pt floor removed from googleLineExcess |
| 08:26 | **reverted** | 0/244 | ATTEMPT 149 (18DEC fixer): THE AUTO REWRITE SWITCHED OFF, to test whether the construct itself costs the sheets. Change: the single assignment ctx.autoPage = true at DocxWriter.java:2607 is gated behi |

## Why nothing moved, in this run's own words

> The four Google page-count refusals were not cleared because the only construct the engine has
> for a page it believes is over budget makes the page TALLER, not shorter.
>
> Attempt 147 charged the 35 anchored text-box wrapper paragraphs of eq-matrix-05 at the size of the
> text they carry (243 tw each at 10.5 pt) instead of charging them nothing, which is what the engine
> did. The charge is correct: Google's own export of the same bytes lays 1063 pt of text where the
> model billed 650 pt. But raising the charge pushes the page into the auto construct, and the engine
> prints its own verdict on that construct: AUTOPAGE exact=16778 google=20649 auto=26760. Auto is
> 6,000-9,000 twips ABOVE what Google lays, not below it. So the rewrite inflates the sheet it was
> meant to compress: 041122 12 -> 14, Fillable 12 -> 14, Prakashan 12 -> 19, eq-matrix-05 2 -> 2.
>
> That is the mechanism behind the 182-document cost of the autoBox arm, and it is why the
> 17DEC-THE-UNCHARGED-TAIL three-change plan cannot work as written: change 1 raises the charge and
> changes 2 and 3 make more pages take the construct that raises them.
>
> The class needs a construct that lays FEWER or SHORTER line boxes in Google, not a different charge.
> eq-matrix-05 page 1 draws 40 line bottoms at a 13.4 pt median gap on an 841.89 pt sheet and Google
> lays each as its own box, so the page carries 78 lines where the sheet holds 62.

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
| `00_pA-02` | ledger of every page-count arm tried and refuted, fr | 08:19 | - | - |
| `00_pB-02` | independent verification that the four source page c | 08:19 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 07:58 → running · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 113 |
| Longest silence | **10.9 min** — from 07:58:41, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **25 min of 32 = 78%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `#####` |
| fix - diagnose and change the engine | **12 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `########` |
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 150 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 7, LibreOffice refused 0 - read live off gverify.py --report on engine b7c0aa5cdc44e916, 244 of 244 measured. CORRECTED 17 Dec 01:20: this said 9 on an engine the tree no longer had. The store now carries seven page_count_refused rows (041122, Fillable, Prakashan, 330_cad_drawing_sheet, eq-matrix-05, itr-computation-with-slab-table, script-devanagari-heavy-08); 300_prescription_rx and price-list-right-aligned-amounts left the list when the unpaid-cell-growth arm landed on 16 Dec. FINDINGS/THE-NINE-REFUSALS-RE-MEASURED-ON-THE-TREE-ENGINE-17DEC-relay.md still says nine - it predates that arm; gverify.py --report is the tool that owns the number. THAT NUMBER IS NOW CURRENT: the nine refusals were stamped 7cef7b3b4a2da27c from 15 Dec until 17 Dec, when each was uploaded once, rendered by Drive and re-recorded through gverify --collect; the SEVEN still refuse at the same page counts (tools/p2w-bench/PAGE-COUNT-REFUSALS.json carries the extra-page census and marks 300_prescription_rx and price-list-right-aligned-amounts superseded). CORRECTED 17 Dec 03:00 by the fixer run: this sentence said "all nine", which the store has not carried since the unpaid-cell-growth arm landed on 16 Dec - the same field said "seven" three sentences earlier. It was corrected once already this run and the correction was lost when a later commit of this file took the older copy; check this sentence survived before quoting nine. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
