# P2W Fixer - Run Report

**17 Dec 2026 · slot 06:53 → running IST · 1h 28m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |

## The two numbers that decide the stage, and the two clean counts

| | |
|---|---:|
| Google refused (page count) | **7 of 244** |
| LibreOffice refused (page count) | **0 of 244** |
| Google clean — every check offered | **13 of 244** |
| LibreOffice clean — every check offered | **68 of the 243 compared** |
| Pending rows | 151 (Stage B waits for Stage A) |

Google is primary and LibreOffice is the second gate; the LibreOffice number is never the answer on
its own. **STAGE A**: while either refusal count is above zero the only legal row is `[page-count]`,
and that is the row this run took.

## The measurement this run made, and what it killed

Controlled, both builds on the same three documents, each through Drive, each exported the same way:

| document | source sheets | HEAD (`lineRule=exact`) | patch (`auto` + `autoScope=single`) | |
|:--|--:|--:|--:|:--|
| `eq-matrix-05` | 1 | 2 | **1** | CLEARED |
| `script-devanagari-heavy-08` | 1 | 2 | **1** | CLEARED |
| `bank-statement-horizontal-rules-only` | 1 | **1** | 2 | **NEW GOOGLE REFUSAL** |

The other five measured were unchanged at their source page count: `325_demat_holdings_statement`,
`326_itr_computation`, `333_datasheet_spec_tables`, `381_incident_report_timeline`,
`403_crossword_puzzle`.

`bank-statement-horizontal-rules-only` passes every check today (`status: ok`, 0 failures). An arm
that clears two refusals and adds one is not a fix while Google is primary — 7 would become 6, not 5.
It is reverted; the engine is back on `cc26032089ec6e51` and `regress.py --check` prints PASS.

**The blocker the previous run named was wrong, and that is the second finding.** It recorded that the
Google leg "needs 244 Drive exports — 244 tool calls this run cannot make". It needs **161**, because
a stored verdict is invalid only when the document's `word/document.xml` moves
(`regress.py:_verdict_on_this_build`), and 161 is affordable: three calls a document — `upload` →
`GOOGLEDRIVE_CREATE_FILE` with `mimeType=application/vnd.google-apps.document` (converts server-side)
→ export to PDF — with the last two batched in one program. Measured this run: **8 documents
converted and exported in one `run_program`, 17 bridge calls, about 35 seconds.** The patch's own
footprint is 161 of 244 documents, also measured, by hashing `word/document.xml` before and after.

## Patches in hand, and which one landed

| patch | in hand | landed | why |
|:--|:--|:--|:--|
| `lineRule` default `auto` + `autoScope` default `single` (attempt 105, re-measured here as 108) | built, converted, measured on 8 documents on both legs | **no — reverted** | clears 2, adds 1 Google refusal |
| the finding and the attempt record | yes | **yes, `19db9a3f6`** | the measurement is the deliverable |

## Rows closed

**0 closed; 2 attempts recorded (108, 109).** `00_page_count` reads attempt 109/5 and stays open — a page-count
row is held open while a refusal stands. The attempt carries its measured number: 2 cleared, 1 added,
footprint 161 of 244; and 109 is the carrier-join probe (Prakashan 12 -> 11, the other two unchanged).

## What remains

1. **Do not re-land the global switch** — measured on both legs, refuted.
2. The live path is the engine's **per-page** arm at `DocxWriter.java:2517`, whose trigger is
   `googleExtraTwSeen`. It does not fire on the seven because the model is short on all seven
   (419 pt of claimed room on `eq-matrix-05` where Google overflows by 116 pt). Fix the charge —
   `googleLineExcessTw`, where the construct charges 1.15 em against Google's 1.18 em — not the
   default. The global switch is also the *unguarded* path: it turns off `!autoFlowLines()` at
   `:2471`, `:2517` and `:2825`, which is every guard the per-page rewrite is built on.
3. `041122` / `Account_Opening_Form_Fillable_filled` / `Prakashan_Print_Fidelity_Handbook` — one
   mechanism: a trailing anchored-shape carrier paragraph appended after the page's last block
   (`flushShapes`, `DocxWriter.java:3593`, def `:5174`). 76 documents end with such a paragraph, so
   the rule must be scoped to the page that has no room, not applied corpus-wide.
4. `330_cad_drawing_sheet` and `itr-computation-with-slab-table` — 2 pages under every arm tried.
5. **Attempt 109 (probe, measured):** joining the trailing shape-carrier paragraph into the
   paragraph before it is lossless (same 22,629 / 50,368 / 50,454 characters, same anchors, one
   paragraph fewer) and takes `Prakashan_Print_Fidelity_Handbook` **12 -> 11** sheets — one sheet is
   the carrier. It does **not** move `041122` or `Fillable` (12 -> 12), whose surplus pages carry 143
   and 125 words of real content: **the three multi-sheet forms are not one mechanism.** 76 of 244
   documents end with such a carrier paragraph, so the engine rule must be scoped to the page with no
   room, and on `Prakashan` the page has none while the model says it has.



## Progress

| Check-instances passing | **9536** of 10315 (92.4%) on 237 documents |
| Check-instances still failing | **779** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify-lo engines: 1 engine over the 21 row(s) that are not this tree's document vs 223 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (35 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (231 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 5 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 08:16 | **reverted** | None/None | AUTO CONSTRUCT SCOPED TO ONE-SHEET SOURCES (attempt 105 repeated with BOTH legs measured this run through Drive, controlled HEAD-vs-AUTO on the same three documents): eq-matrix-05 2->1 CLEARED, script |
| 08:21 | **reverted** | None/None | CARRIER-PARAGRAPH JOIN PROBE (pure .docx edit on HEAD bytes, no engine change): the last top-level paragraph of the document - the shape carrier flushShapes appends after the page's last block - had i |

## Why nothing moved, in this run's own words

> # Why nothing moved, 17 Dec fixer
>
> Nothing moved because the one arm that clears refusals on this engine was measured on BOTH legs this
> run and it does not survive the second one.
>
> The previous run's own record said attempt 105 (default `p2w.lineRule=auto` + `p2w.autoScope=single`)
> was worth 7 refused -> 5, and that it was blocked by a measurement it could not afford. It could
> afford it: a stored Google verdict is invalid only when the document's `word/document.xml` moves
> (`regress.py:_verdict_on_this_build`), so the leg is 161 documents, not 244, and one document is
> three calls with the last two batched in one `run_program` - 8 documents converted and exported in
> 35 seconds, measured this run.
>
> So the measurement was made, controlled: the same three documents, built twice (HEAD `exact`, and
> the patch), each through Drive, each exported the same way.
>
>     eq-matrix-05                        HEAD 2 pages -> auto 1 page    CLEARED
>     script-devanagari-heavy-08          HEAD 2 pages -> auto 1 page    CLEARED
>     bank-statement-horizontal-rules-only HEAD 1 page -> auto 2 pages   NEW REFUSAL
>
> `bank-statement-horizontal-rules-only` passes every check today. Google is primary, so 2 cleared and
> 1 added is net 7 -> 6, and it is not a fix. That is the whole answer to "why nothing moved": the arm
> was not blocked, it was wrong, and the number that showed it was two Drive exports away.
>
> The mechanism is in the code and it is the reason no default can rescue it: the global switch makes
> `autoFlowLines()` true, which turns off every guard the per-page rewrite is built on
> (`!autoFlowLines()` at `DocxWriter.java:2471`, `:2517`, `:2825`), and it charges 1.15 em
> (`AUTO_LINE_EM`) where Google lays 1.18 em (`GOOGLE_LINE_EM`) - 0.03 em per line, uncharged, on
> pages whose `before'` was computed to cancel a 1.15 em box. The engine's own scoped arm
> (`ctx.autoPage` / `googleLineExcessTw`, landed 6fc88ecea, 121 of 244 carrying it with share5 moved
> on 0 of 243) is the right shape. Its trigger is short on the seven, and that is the defect to fix -
> not the default.

### The run before this one said

> # Why nothing moved, 17 Dec fixer
>
> Nothing moved because the one arm that clears refusals on this engine was measured on BOTH legs this
> run and it does not survive the second one.
>
> The previous run's own record said attempt 105 (default `p2w.lineRule=auto` + `p2w.autoScope=single`)
> was worth 7 refused -> 5, and that it was blocked by a measurement it could not afford. It could
> afford it: a stored Google verdict is invalid only when the document's `word/document.xml` moves
> (`regress.py:_verdict_on_this_build`), so the leg is 161 documents, not 244, and one document is
> three calls with the last two batched in one `run_program` - 8 documents converted and exported in
> 35 seconds, measured this run.
>
> So the measurement was made, controlled: the same three documents, built twice (HEAD `exact`, and
> the patch), each through Drive, each exported the same way.
>
> eq-matrix-05                        HEAD 2 pages -> auto 1 page    CLEARED
> script-devanagari-heavy-08          HEAD 2 pages -> auto 1 page    CLEARED
> bank-statement-horizontal-rules-only HEAD 1 page -> auto 2 pages   NEW REFUSAL
>
> `bank-statement-horizontal-rules-only` passes every check today. Google is primary, so 2 cleared and
> 1 added is net 7 -> 6, and it is not a fix. That is the whole answer to "why nothing moved": the arm
> was not blocked, it was wrong, and the number that showed it was two Drive exports away.
>
> The mechanism is in the code and it is the reason no default can rescue it: the global switch makes
> `autoFlowLines()` true, which turns off every guard the per-page rewrite is built on
> (`!autoFlowLines()` at `DocxWriter.java:2471`, `:2517`, `:2825`), and it charges 1.15 em
> (`AUTO_LINE_EM`) where Google lays 1.18 em (`GOOGLE_LINE_EM`) - 0.03 em per line, uncharged, on
> pages whose `before'` was computed to cancel a 1.15 em box. The engine's own scoped arm
> (`ctx.autoPage` / `googleLineExcessTw`, landed 6fc88ecea, 121 of 244 carrying it with share5 moved
> on 0 of 243) is the right shape. Its trigger is short on the seven, and that is the defect to fix -
> not the default.
>
>
>
>
> Written to `/tmp/why-nothing-moved.md`, summarised here: the mechanism is measured and it is a
> construct difference, not a number — Google flows anchored text boxes, LibreOffice overlays them — and
> the repo's own 14 Dec measurement says the Google half of such a change is real while the LibreOffice
> half costs documents (share5 1.69 → 47.36 on `script-devanagari-heavy-08`, 23.67 → 38.79 on
> `eq-matrix-05`, five of six worse). Landing it without measuring both legs would make documents worse
> to move a page count.
>
> Accounts share 12% of their significant words - a different account (the cut is 50%).

Accounts share 80% of their significant words - **the same blocker, named twice** (the cut is 50%).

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

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pexplore-01` | which code path appends a shape-carrier paragraph af | 08:18 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 06:53 → running · 1h 28m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 38 |
| Longest silence | **50.6 min** — from 07:27:44, after `heartbeat from a run that does not hold fixer: writing the report: att` |
| Silences over 2 min | 4 |
| Time with no tool call | **85 min of 87 = 97%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `####` |
| fix - diagnose and change the engine | **27 min** | `#################` |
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
