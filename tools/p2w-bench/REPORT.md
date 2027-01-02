# Fixer report - 2027-01-02 17:55

```
# P2W Fixer - Run Report

**02 Jan 2027 · slot 17:55 → running IST · 32 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **49** |
| **Clean - every check offered, derived by truthnow.py** | **49** of 244 |
| Engine the count describes | 2b499e4bd64c16df |
| Age of that measurement | 178 min |
| Clean across **all** engines | **49** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **81** on the engine in the tree, **81** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **43** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9926** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **713** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **49** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **49** of those 49 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 18_drule-audit-0, 18_dsource-side- - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (145 h ago) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.38%** — mean 6.71 → 14.26 |
| Regressions | **147** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **49** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:13 | **reverted** | 0/11 | attempt 141 (2 Jan): THE SPACER-AUTO ANCHOR CAP WIDENED 2 -> 23 (DocxWriter.SPACER_AUTO_MAX_ANCHORS, :456). The landed arm (attempt 136) reaches only 1 of the 43 solo-18 documents because its scope is anchored-shape count <= 2; the cap was set from attempt 112's losers, whose lowest anchor count is  |
| 18:19 | **reverted** | 0/1 | attempt 142 (2 Jan): THE SPACER-AUTO GAP FLOOR LOWERED 200 -> 164 TW (DocxWriter.SPACER_AUTO_MIN_GAP_TW, :466). The floor was set by attempt 135 above its worst measured loser (report-2col-table-spanning-both-columns, gap 163 tw, 19 -> 38 runs out); the two solo-18 documents just above it and inside |

## Why nothing moved, in this run's own words

> Stage C, class `18_displacement`. Google 49 of 244 clean, LibreOffice 81 of 244, page-count refusals 0 on both, snapshot CLEAR, .txt at its goal (243 of 244). Two attempts this run, attempts 141 and 142, and both were REFUTED by measurement. Nothing landed; the engine is back at HEAD (`2b499e4bd64c16df`), 244 of 244 reconverted, `regress.py --check` PASS.
>
> **What this run tested, and why.** The spacer-auto arm landed at attempt 136 reaches only 1 of the 43 solo-18 documents, because its scope is `anchored-shape count <= 2` AND `spacer gap > 200 tw` (`DocxWriter.java:456`, `:466`). Both numbers were set from a measured loser. I measured what happens when each is moved, one widening per attempt.
>
> **Attempt 141 — the anchor cap, 2 → 23.** 23 is the largest value strictly below the lowest anchor count of attempt 112's losers (374_org_chart, 24). Built engine `3171704ec8300d4c`, 244 converted, 11 of 244 word/document.xml moved (4 solo-18). All 11 measured in Google AND LibreOffice (release `p2w-att142-anchorcap-02jan`, suffix `att142anchor`, 11/11 scored, 0 refused): 0 gained a check, 0 became clean, and **2 LOST `59_shape_anchor`** — `boq-tender-bill-of-quantities` (3 anchors) 45/47 → 44/47 and `two-tables-stacked-with-no-gap` (8 anchors) 46/47 → 45/47. LibreOffice unchanged on all 11. **The cap is not the conservative end of a gradient: the first anchor count above 2 already loses.** Attempt 112's boundary at `<= 2` is exact and no anchor-count widening exists.
>
> **Attempt 142 — the gap floor, 200 → 164 tw.** The floor sits above attempt 135's worst loser (report-2col-table-spanning-both-columns, gap 163 tw). Only two solo-18 documents lie between 163 and 200 inside the anchor cap: 302_radiology_report (197) and 316_contract_with_schedules (167). Built engine `66983eb831338063`, 244 converted, **1 moved** (302 only). Measured (release `p2w-att142-gapfloor-02jan`, suffix `att142gap`): 302 41/42 → 41/42, LibreOffice 42/42 unchanged, **n_out 30 → 30** against a budget of 2 — but med_dy 12.6 → 7.7, worst_dy 21.0 → 16.1, worst_over_tolerance 9.22 → 7.06. The arm lifts the right way; one 9.85 pt spacer's 4.9 pt lift cannot close a 30-run page.
>
> **Two sub-agents, both read-only, one positive finding.** The `18_displacement` rule audit: the count clause `n_out > max(2, ceil(0.05 n))` fires in all 43 solo-18 documents; **no document is convicted by the tail clause alone or by every_run_out alone**. One document is a count-clause false positive by the reader's standard — **`report-2col-table-spanning-both-columns`**: 90 runs, budget 5, n_out 19, worst displacement 5.09 pt on the 20 pt title (tolerance capped 4.5), largest excess over tolerance anywhere 2.05 pt, 14 of the 19 out runs exceed their tolerance by less than 1 pt, med_dy 1.7 pt (below the check's own 2 pt calibration knee). The check was NOT changed: 0.35 em is the calibrated rule and loosening it to pass one document is silencing a detector. Recorded in FINDINGS for whoever owns the calibration. The source-side separation agent: no source-side feature separates the 43 from the 49 clean — the only perfect separators (n_out, frac_out, n_bad_pages) are definitional, and the best genuine one is `runs_matched` (median 84 vs 24, threshold >= 34 gives 39/43 solo-18 and 40/49 clean, 9 clean false positives). The class is one continuum of tabular documents whose severity only the render reveals.
>
> **Where the class stands.** 43 documents fail nothing but `18_displacement` and 186 fail it. Both scope boundaries of the one arm that has landed in this class are now measured rather than assumed: no anchor-cap widening and no gap-floor lowering exists. Written up in `FINDINGS/02JAN-ATT141-142-SPACER-AUTO-SCOPE-BOUNDARIES-ARE-EXACT-02JAN-fixer.md`.

### The run before this one said

> Stage C, class `18_displacement` (Google 49 of 244 clean, LibreOffice 81 of 244, refused 0/0 on both,
> snapshot CLEAR, .txt 243 of 244). One attempt this run, attempt 140, and it was REFUTED; nothing landed.
>
> **The attempt.** Google's importer drops the text of a `wps:txbx` anchored text box. The hoist that
> answers it (`hoistTxbx`) is scoped `rotDeg == 0f && vert == null` (`DocxWriter.java:10049`) and the stamp
> path sets `ctx.inHoist = true` around its own anchor write (`DocxWriter.java:9792`), so every box whose
> text is drawn at an angle keeps its text in a box Google cannot read. Measured from the tree's
> `word/document.xml` first: 25 of 244 documents carry at least one ROTATED `wps:wsp` with non-empty text
> (60_page_border 45 chars, 05_round_company_seal 60, 305 44, 318 28, 352 25, 371 25, 312 24, 401 116,
> 09 17, 11 44, 43 32, 15 20, ...) and all 25 fail `04_chars_missing`. Five of them (09, 43, 11, 60, 05)
> fail nothing else a dropped box could explain.
>
> Change: `hoistRotOn()` (`-Dp2w.hoistRot=1`, default off) added, and both gates made conditional on it.
> Built (7 s), converted the five cheapest with the flag on.
>
> **What it measured.** 09, 43 and 11 came out BYTE-IDENTICAL to HEAD — `-Dp2w.hoistDbg=1` shows the hoist
> does fire (`HOIST x=228.96 y=483.84 sz=17.0 [FY 2024-25AUDITED]` on 09) and then the page-fit rule
> rewrites the page with `ctx.hoistOff`: `-Dp2w.debugFlow=1` on 09 reads `writtenTw=16232 googleExtra=4098`
> against a `16836` budget, 20330 > 16836, so one hoisted 17 pt line is refused. 60 and 05 move (60 grew
> 94268 → 104204 bytes) and keep all 47 / 63 `w:txbxContent`.
>
> **Why it failed — two deliberate walls, not a bug.** (1) the stamp guard, added 28 Dec because without
> `ctx.inHoist = true` the 07 Dec port made five stamp documents worse; (2) the page-fit rule, added
> 28 Dec because the hoist without it put five page-count-clean documents onto a second sheet in Google.
> No Google render was taken: the arm changes nothing on the three documents it was aimed at, and a render
> of bytes identical to HEAD measures HEAD. Reverted; 244/244 at engine `2b499e4bd64c16df`, `regress.py
> --check` PASS.
>
> **Two sub-agents, both negative.** `18_drowpitch-01` censused the declared table row pitch against the
> source pitch over the 43 solo-18 documents (562 measurable row-gaps, 70 tables): 283 right, **126 short
> by exactly 0.50 pt (10 twips) in 20 of the 43**, 85 other short, 68 long; the shortfall is exactly 10
> twips at source pitches 18.40, 15.00 and 18.00. The engine's own encoding is a staircase —
> `trHeight` alternates P−8 / P+12 with the cell's `w:before` at +8 / −12 — and on 18.40 pt it writes
> either 360/380 (declared 368) or 350/370 (declared 358). No independent docx predicate separates them
> (border, hRule, cell count, font size, row index all sit at the 0.4–0.5 base rate); the only thing that
> names the short rows is `w:trHeight` itself, i.e. the wrong quantity. LibreOffice fails 18_displacement
> on 32 of the 43, 26 of them on nothing else — the LO side of the same fault.
> `18_drungcause-01` then asked whether the engine's 10-twip rung explains the page-wide offset C that
> fails the class: it does not — C is 1.7–27.1 pt (median 13.0) and the rung accounts for 0 of it on the
> 21 documents whose built .docx it could match by hash. Its own signature test was too narrow (it looked
> for two trHeights 10 twips apart in one table; the staircase alternates 350/370) and the current build
> does carry 77×350 and 38×370 in 19 of the 43, so its "zero runged rows" is the weaker half of the pair.
> Note for the next run: sub-agent A read `tools/engine-verify/--help/*.docx`, of which only 21 of the 43
> match the tree's build by `docxml` sha256 — the census wants re-running on `/scratch/work/p2w/out`.
>
> **Where the class stands.** The 43 solo-18 documents each carry a constant page-wide offset of 4–33 pt
> whose boundary is one table row; every lever on that shape has now been refuted (row height, staircase
> rung, spacer exact line, face box, cell box, the turned text-box hoist). The one lever with a measured
> LibreOffice effect — the 0.50 pt declared-pitch shortfall — is a Google-bucket trade already refused by
> attempt 123 for script-tamil-01's `25_invisible_text`.
>
>
>
>
> **The attempt was real and it moved 30 documents — in the right direction in LibreOffice and the
> wrong direction on one document in Google.**
>
> Attempt 123 (this run's 139), class `18_displacement`. Two lines in `DocxWriter.java`
> (`rungRepairs()` at :132 and its call site at :11516). The engine lowers a pitch-bound row's
> `w:trHeight` by a 10-twip rung so that Google's 15-twip staircase lands the row on the page's
> pitch, and it asked `rungRepairs()` — the only test of whether the rung actually lands on the
> pitch — **only on a uniform grid**. On a mixed-height table the rung was taken unconditionally.
> The change asks `rungRepairs()` of every table and requires the runged bucket to be the nearer of
> the two to the pitch.
>
> Sub-agent `LO18-01` is why that is worth doing: LibreOffice honours the declaration, and the
> declared row pitch `trHeight/20 + (before[k+1]-before[k])/20` is **17.90 pt against a source 18.40**
> on electricity-bill table 1, marksheet-university-consolidated table 1 and salary-slip-corporate
> table 1 — 0.50 pt per row, accumulating (electricity-bill dy −1.71 → −3.71 over four rows).
>
> Measured, all 30 moved documents scored in Google and all 38 stale LibreOffice records re-measured:
>
> * LibreOffice: two documents improved and none got worse — insurance-policy-schedule 46/47 →
> **47/47** (18_displacement cleared) and gst-invoice-with-qr-code 43/47 → 44/47 (23_line_pitch
> cleared).
> * Google: **0 improved, 1 worse** — script-tamil-01 40/47 → 39/47, gained `25_invisible_text`.
>
> `regress.py --check` refuses on that one regression and there is no override, so the engine is
> reverted, the corpus reconverted 244/244 at `2b499e4bd64c16df`, the store restored, the gate PASS.
> Attempt recorded `reverted`, moved 30. The blocker is one document's `25_invisible_text`, and no
> predicate tried here separates it.
>
> Also measured, negative: extending attempt 138's row-0 cell `w:before` cut from the FIRST table to
> ANY table admits **exactly the same 4 documents** — no new document, so it was not built.
> And the 8 store records queued for re-measure (the hand-note / scan-form family) were re-measured
> in Google on the tree engine: 8 of 8 still pass every check offered (41/41), so the store is
> 244 of 244 current.
>
>
>
>
> Stage C, class `18_displacement` (Google 48 of 244 clean, LibreOffice 81 of 244, refused 0/0,
> snapshot CLEAR, .txt at 243 of 244). One attempt this run, attempt 137, and it was REFUTED.
>
> Attempt 133 measured the FOOTERGAP shave at 3,280.7 pt across the 44 solo-18 documents and proposed
> gating it. This run built that gate: the scoped rewrite re-lays the page with autoCellBoxes(), so
> the shave of `cellGrowTw` out of the footer's `w:before` looked like a second charge of the same
> growth, and 341_shipping_manifest's live render agreed (autoTw 11,755 tw = the unshaved footer at
> 11,886 tw less the baseline offset). Gated on the rewritten page's own overrun, built, corpus
> converted 244/244, 33 word/document.xml moved, and all 33 measured in Google AND LibreOffice.
>
> 0 documents better, 31 unchanged, 2 newly PAGE-COUNT REFUSED (07_stamp_over_table 1 -> 2 pages,
> 360_restaurant_menu 1 -> 2 pages). Reverted, engine back at 8eaed717a7692fbb.
>
> Two sub-agents answered the question the refutation opened. `18_dautotwundercount-01` rendered the
> tree's own .docx in Google twice per document and named the term: `spacingTw()` charges a table by
> w:trHeight and skips every w:before/w:line inside a w:tbl, so autoTw under-counts the row growth
> Google lays (+716 tw on 07, +2,116 on 360, +398 on 341, +333 on 320, -74 on 390) and 341 also
> spills to 2 pages without the shave (604.88 pt on a 595.28 pt sheet). The shave is therefore NOT a
> double-count: it is paying a real overflow the model does not carry.
> `18_dfshavedose-01` dosed the .docx directly: the dose is 1:1 in Google's flow, 341's minimum shave
> is 190 < D <= 250 tw (about 221 tw) against the 3,450 the engine takes - 6.4% - and 320 and
> mobile-bill need 0. The dose is not docx-computable: the docx sum answers "0 tw needed" on 27 of
> the 29 shaved documents and is refuted by the render on 341.
>
> So the class is still 44 documents, and the family that looked like the largest term left in it
> (3,280.7 pt, 5x the exact-line family) is closed to any change that does not know the render
> measurement. Nothing landed this run.
>
> Accounts share 11% of their significant words - a different account (the cut is 50%).
>
> Accounts share 23% of their significant words - a different account (the cut is 50%).

Accounts share 16% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2027-01-02 14:21** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_drule-audit-01` | is any of the 43 solo-18 documents convicted by 18_d | 18:23 | - | - |
| `18_dsource-side-01` | does any SOURCE-side feature separate the 43 solo-18 | 18:23 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 17:55 → running · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 61 |
| Longest silence | **8.1 min** — from 18:04:45, after `Stage C: censusing the spacer-auto scope on the 43 solo-18 docs` |
| Silences over 2 min | 4 |
| Time with no tool call | **19 min of 28 = 69%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **11 min** | `#########` |
| fix - diagnose and change the engine | **13 min** | `##########` |
| record - attempt, handoff, class rows | **3 min** | `###` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 104 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. 18_displacement: the LibreOffice leg is now measured and the rung is its carrier. A rung change that keeps script-tamil-01's 25_invisible_text is the open question - do NOT re-take attempt 123 unchanged. Do NOT extend attempt 138 to other tables (measured: same 4 documents). The 43 solo-18 Google documents have a measured compensation ceiling of 2 of 44 (73_marksheet landed, 303_discharge_summary left).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
