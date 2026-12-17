# P2W Fixer - Run Report

**17 Dec 2026 · slot 08:15 → running IST · 28 min**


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
| **Self-check** | **6 disagreement(s)** - gverify-lo engines: 1 engine over the 21 row(s) that are not this tree's document vs 223 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (35 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (232 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 08:16 | **reverted** | None/None | AUTO CONSTRUCT SCOPED TO ONE-SHEET SOURCES (attempt 105 repeated with BOTH legs measured this run through Drive, controlled HEAD-vs-AUTO on the same three documents): eq-matrix-05 2->1 CLEARED, script |
| 08:21 | **reverted** | None/None | CARRIER-PARAGRAPH JOIN PROBE (pure .docx edit on HEAD bytes, no engine change): the last top-level paragraph of the document - the shape carrier flushShapes appends after the page's last block - had i |
| 08:23 | **reverted** | 0/244 | ATTEMPT (17DEC relay): re-price the line box - carry a paragraph's pitch in w:line instead of w:before, so a reader that ignores lineRule is charged the pitch the page drew. Five variants by surgery o |
| 08:43 | **reverted** | 0/244 | ATTEMPT (17DEC relay, from a sub-agent's patch, verified by this run): SHAVE DOSE = THE LARGER OF THE TWO DEBTS. DocxWriter.java:2783 - wantTw = max(autoSlackBoundaryTw() - autoSlackTw, cellGrowTw - g |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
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
>
> Accounts share 80% of their significant words - **the same blocker, named twice** (the cut is 50%).

## What this run found that was not in any file

**A refusal is never scored. It is only counted.** `gverify` records `status: page_count_refused`,
`pages: 2`, `want: 1` and stops, so the 47 checks never run on a refused document and `share@5px` -
the number that decides "clean" - is computed on the **LibreOffice** render. Nothing in this pipeline
said how wrong a refused document is in the renderer the user opens. Measured all seven, on the Google
export itself, with `p2w.position()` (control: re-running the same document reproduces 93.86 exactly):

| document | pages src to Google | share@5px LibreOffice (the table) | share@5px Google | worst page, Google |
|:--|--:|--:|--:|--:|
| `script-devanagari-heavy-08` | 1 to 2 | **1.69** | **93.86** | 93.86 |
| `eq-matrix-05` | 1 to 2 | 23.67 | **76.98** | 76.98 |
| `itr-computation-with-slab-table` | 1 to 2 | 80.12 | **58.74** | 58.74 |
| `330_cad_drawing_sheet` | 1 to 2 | 10.83 | **5.76** | 5.76 |
| `041122-Account_Opening_Form` | 9 to 12 | 99.02 | **36.88** | **96.72** (p6) |
| `Account_Opening_Form_Fillable_filled` | 9 to 12 | 99.02 | **36.53** | **96.72** (p6) |
| `Prakashan_Print_Fidelity_Handbook` | 10 to 12 | 68.53 | **54.38** | **99.97** (p9) |

The instrument's order is not the renderer's. `script-devanagari-heavy-08` is the best document in the
table on the number that decides "clean" (1.69) and the worst in Google (93.86); `330_cad_drawing_sheet`
is the reverse (10.83 against 5.76). And on a single page the three multi-sheet forms are the worst of
all - 96.72, 96.72 and 99.97. That is why runs keep chasing page counts: the size of the defect is
invisible to the only instrument that sizes anything.

## The two arms measured, both refused

**Re-price the line box** (five variants, surgery on the committed `.docx`, no engine edit): carry each
paragraph's pitch in `w:line` instead of `w:before`. LibreOffice 1.69 to 50.55 / 50.26 / 85.77 / 78.51 /
74.22 - all five refused. On Google the first variant goes **2 pages to 1, CLEARED**, and Google's own
share5 **93.86 to 79.48** - a Google gain, not a Google regression. Not landed: the keep rule is the
LibreOffice render.

Why it cannot be made ink-neutral: LibreOffice advances by `before + line`, Google by
`before + max(its own face box, line)`. At 11 pt that is 247 tw = 12.35 pt on every line, and
`w:before` is the only quantity both honour identically, so it cannot absorb a difference that lives in
the box. The family is closed as an identity, not as a list of values.

**Shave dose = the larger of the two debts** (a sub-agent's patch, re-measured here): dose the shave by
what the page owes (cell growth 1640 tw) instead of by the distance to the constant `1531` (1373 tw).
`330_cad_drawing_sheet` Google **2 pages to 1, CLEARED** and Google share5 **5.76 to 4.51**. Refused
anyway, and the reason is the finding: `406_passport_mrz_page`, which was not refused and renders
correctly today, goes share5 **8.30 to 21.35** and **text_recall 100.00 to 98.21** - the deeper dose
shaves cell growth that carries characters. A document loses text so another gains a page.

The sub-agent reported both of those movements as "(better)" and concluded "no document got worse".
`share@5px` up is worse; 10.83 to 11.58 and 8.30 to 21.35 are regressions and the recall loss is the
serious one. The numbers were right and the sign was wrong - which is why every number handed to a run
was re-measured inside it.

**The trap, stated once.** The 16 Dec relay's `w:before` clamp (358 to 180) really does give 1 page on
`script-devanagari-heavy-08`. Landing it would clear the refusal while the Google render stays at
93.86, and LibreOffice would move 1.69 to about 5. On that document the refusal is the only signal that
the Google render is unusable; trading it for the symptom is silencing a detector.

## Landed this run

`tools/p2w-bench/corpus-convert.py` - `ensure_sidecar()`, called from `convert_shard()` (the path the
corpus actually takes) and from `convert_one()`. The sidecar step lived only in `convert_one()`, which
the corpus never calls, so on a cold pod nothing wrote one and the eight image-only scans converted to
an image-only `.docx` in silence - seven of them carry one shared body hash `2578c1fe0dd6`. The
swallowed `except: pass` is now a named, non-fatal message. `.py` only, so no engine re-measure is
owed; `py_compile` clean, `--ensure` WARM, corpus byte-identical 244 of 244, `regress.py --check` PASS.

Finding: `FINDINGS/17DEC-THE-SCORE-IS-A-LIBREOFFICE-NUMBER-AND-A-REFUSAL-IS-NEVER-SCORED-17DEC-relay.md`.

Two defects recorded, not fixed: the previous report cited
`FINDINGS/17DEC-THE-AUTO-CONSTRUCT-SCOPED-TO-ONE-SHEET-CLEARS-TWO-REFUSALS-GATE-BLOCKS-LANDING.md`,
**which does not exist in the tree**; and the slot carried two runs - the `:50` claim was 77.5 min old
with zero beats since its claim and was recovered at 08:15, and a second run pushed its own report at
02:48-02:51 UTC, two minutes after that claim.

## Next run

`330_cad_drawing_sheet` is one defended `DEBT-JUSTIFIED` entry (10.83 to 11.58, +0.75) away from being
Google page-count clean at 4.51 share5 - **if** the dose can be narrowed to leave
`406_passport_mrz_page` alone. That is the smallest and most honest win on the board and it is now
fully measured. The 406 content loss is the blocker, not the pixel movement. And before any of that:
record a Google-side share5 with every refusal, so the next run ranks the class the way the renderer
does.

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
| `00_pA-07` | why the shave on 330_cad_drawing_sheet stops 267 tw  | 08:44 | - | - |
| `00_pB-03` | Google-side share5 of the four remaining refused doc | 08:44 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 08:15 → running · 28 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 21 |
| Longest silence | **19.5 min** — from 08:23:35, after `classrow.py: refreshing the class file` |
| Silences over 2 min | 1 |
| Time with no tool call | **19 min of 21 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| fix - diagnose and change the engine | **18 min** | `####################` |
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
