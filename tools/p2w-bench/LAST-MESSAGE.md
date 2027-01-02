# P2W Fixer — 02 Jan 2027 — Stage C, attempt 138 LANDED

**02 Jan 2027 · slot 13:00 → running IST · 1h 05m**

**`73_marksheet_subject_marks_grade` is CLEAN — 42/42 in Google and 42/42 in LibreOffice.**
Google clean **48 → 49 of 244**, LibreOffice **81 of 244**, page-count refused **0 / 0**.

**Where this run is.** Stage C. Stage A clear (refused google 0 of 244, libreoffice 0 of 244);
Stage B clear (`snapshot.py`: the frozen snapshot is CLEAR — 68 frozen, 0 still open, 105
deferred); Stage D `selfcheck.py` 223 tools, 0 broken, `--save` exit 0.

**The patch, and it landed.** Class `18_displacement`, attempt 138 — the row-0 cell `w:before` cut,
`DocxWriter.java` only. 73_marksheet's six header cells carried `w:before="200"` (10.00 pt); Google
charges a cell's line box at the face's own 1.15 em whatever `w:lineRule="exact"` declares (9 pt
Times New Roman = 10.35 pt), so the row was laid 20.35 pt against a 20.25 pt `w:trHeight` floor and
the six header baselines sat 4.348 pt low — the only out-runs left in the document (n_out 6, budget
4). The cut: `cellBeforeTw -= 80 tw` (4.000 pt) on row 0 of the first table, docx-visible scope =
every row-0 cell `w:before >= 200` tw AND `w:before + round(1.15*sz*20) - w:trHeight` in (0, 18] tw
— 3 of 244 documents. The 18-tw bound is a measurement: without it 6 documents moved and
LibreOffice went the wrong way on the three with a larger excess (79_inr_indian_digit_grouping_table
24 tw share5 2.12 → 5.29, legal-lineno-table-04 112 tw 1.58 → 2.09,
600_reviewed_invoice_with_annotations 173 tw 38.53 → 39.11); those three were reverted.

**Measured, both renderers, all 3 moved documents** (release `p2w-att138-rowzero-02jan`, suffix
`att138rz`, `gcheck.py --jobs 3`, 3 of 3 scored):

| document | Google before | Google after | LibreOffice after |
|---|---|---|---|
| 73_marksheet_subject_marks_grade | 41/42, 18_displacement, n_out 6 | **42/42 CLEAN** | 42/42 |
| 36_embedded_subset_font | 40/42 (18_displacement, 59_shape_anchor) | 40/42, same two | 42/42 |
| 42_table_coloured_header_alternating_rows | 40/42 (18_displacement, 59_shape_anchor) | 40/42, same two | 42/42 |

3 of 244 `word/document.xml` moved, **0 checks lost, no document worse**. Full-corpus table
re-measured 243 of 243 on the engine in the tree, `rank.py` published, `regress.py --stamp --only
docx`, `regress.py --check` **PASS**, `regress-txt-gate.sh` **PASS** (2 improved, 0 worse), debt
ratchet: no document joined or deepened the debt. Commit `66af696a8`, engine 2b499e4bd64c16df.
Attempt 138 recorded `kept`, moved 3. Rows closed: 1 document.

**Two sub-agents.** `18_dcompen-02` — the compensation ceiling over the 44 solo-18 documents is
**2 of 44** (303_discharge_summary, 73_marksheet) if every measured Google vertical law were
compensated exactly; L1 alone 0, L2 alone 1, L3 alone 0, L4 alone 0; L4 (the `w:trHeight` bucket)
is the largest term, 359.8 pt of 977.5, and clears nothing. `18_d413-01` — 413/414/415 are already
clean at HEAD (the 21 Dec overshoot CSV is stale); their hairline exact line box was the mechanism
and the engine already writes the Arial auto box, and widening that predicate touches 68 of 244
with 21-28 worse in LibreOffice — do not widen it.

**What remains.** 195 documents fail at least one Google check; 43 of them fail only
`18_displacement`, the nearest being `417_rotate180_and_mirrored` (n_out 8, budget 2). Pipeline:
`report.py` flagged the charter stale (FIXER-BRIEF said 48 clean) — `charter.py --write` refreshed
it to 49.
## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **49** |
| **Clean - every check offered, derived by truthnow.py** | **49** of 244 |
| Engine the count describes | 2b499e4bd64c16df |
| Age of that measurement | 10 min |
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
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 18_d413-01-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (141 h ago) |
| Document-moves this run | **3** — 1 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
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
| 13:58 | **kept** | 3/None | attempt 138: the row-0 cell w:before cut (>=200 tw and the row content within 18 tw of its w:trHeight floor) - 73_marksheet 41/42 -> 42/42 in Google and 42/42 in LibreOffice; 3 of 244 docx moved, 0 checks lost, no document worse; Google clean 48 -> 49, LO 81, refused 0/0 |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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

## The txt

| | |
|:--|:--|
| Measured | **2027-01-02 10:18** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dcompen-02-01` | what is the compensation ceiling over the 44 solo-18 | 14:03 | 14:03 | not recorded |
| `18_d413-01-01` | what displaces both lines of 413/414/415 by 15.8-21. | 14:03 | 14:03 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 13:00 → running · 1h 05m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 57 |
| Longest silence | **29.6 min** — from 13:06:37, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **54 min of 63 = 85%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `###` |
| build - compiling the engine | **2 min** | `#` |
| fix - diagnose and change the engine | **20 min** | `#######` |
| measure or build - a conversion, screen or compile writes no beacon | **29 min** | `###########` |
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. Stage C, class 18_displacement. Google 49 / LibreOffice 81 of 244, refused 0/0, snapshot CLEAR, .txt at goal 243/244. ATTEMPT 138 LANDED (commit 66af696a8, engine 2b499e4bd64c16df): the row-0 cell w:before cut - every cell of the first table's first row has w:before >= 200 tw AND w:before + round(1.15*sz*20) - w:trHeight in (0, 18] tw -> cellBeforeTw -= 80 tw. 3 of 244 docx moved (36_embedded_subset_font, 42_table_coloured_header_alternating_rows, 73_marksheet_subject_marks_grade); 73_marksheet went 41/42 -> 42/42 in Google AND 42/42 in LibreOffice. Google clean 48 -> 49. THE 18-TW EXCESS BOUND IS A MEASUREMENT: without it 6 documents moved and LibreOffice went the wrong way on the three with a larger excess (79_inr_indian_digit_grouping_table 24 tw share5 2.12->5.29, legal-lineno-table-04 112 tw 1.58->2.09, 600_reviewed_invoice_with_annotations 173 tw 38.53->39.11) - those three were reverted. TWO SUB-AGENT FINDINGS: FINDINGS/18_dcompen-02-COMPENSATION-CEILING-2OF44-02JAN-agent.md - the compensation ceiling over the 44 solo-18 documents is 2 of 44 (303_discharge_summary, 73_marksheet) with L1 alone 0, L2 alone 1, L3 alone 0, L4 alone 0; L4 (w:trHeight bucket) is the largest term (359.8 pt of 977.5) and clears nothing. FINDINGS/18_d413-01-THE-TWO-LINE-DISPLACEMENT-OF-413-414-415-02JAN-agent.md - 413/414/415 are ALREADY CLEAN at HEAD (the 21 Dec overshoot CSV is stale); their hairline exact line box was the mechanism and the engine already writes the Arial auto box, and widening that predicate touches 68 of 244 with 21-28 worse in LibreOffice - do NOT widen it. NEXT: the class's nearest remaining document is 417_rotate180_and_mirrored (n_out 8, budget 2); the compensation family can clear at most one more (303_discharge_summary). What has worked twice (attempts 136 and 138) is a docx-visible predicate admitting a handful of documents plus a dose measured in a real Google render. Do NOT redo: the row-staircase arm (0 of 44 per row), the exact-line family ceiling (1 of 44), the FOOTERGAP shave gate (2 refusals), or widening the Arial auto box.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
