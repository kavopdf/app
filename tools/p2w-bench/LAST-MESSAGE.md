# P2W Fixer - Run Report

**27 Dec 2026 · slot 17:03 → running IST · 52 min**

> **2 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.


## Stage, and the arm this run carried

**STAGE B — the frozen snapshot.** Google refused **0** of 244 and LibreOffice refused **0** of 244 on
the page count, so Stage A is clear. `snapshot.py` still names **3** frozen rows open:
`defect-group-big:column`, `defect-group-big:field`, `defect-group-big:font`; `classpick.py` answers
`PENDING FIRST`, so Stage C stays shut.

**The row this run took: `defect-group-big:column`, attempt 9 of 10 — KEPT. Patches in hand 1,
landed 1, rows closed 0.**

`tools/p2w-bench/verify_google.py`, check-60 line splitter `page_lines_tf(page, src)`: a SOURCE line
now splits at `max(GUTTER=2.0, 0.5 * span size)` instead of a fixed 2.0 pt (render side unchanged).
The 2.0 pt rule was measured on the RENDER (62 exports: 5,603 of 5,843 gaps under 0.5 pt); the
source is a different producer — eq-display-02 page 1 draws "The following relations" as 13 spans
with 3.61-3.62 pt gaps at 10.91 pt (0.332 em), so the fixed rule split every word into its own box.
`src=True` is threaded from `columns(src[i], True)`, `page_lines_t(src[i], True)`,
`page_lines(src[i], True)` and `page_lines_tf(page_s, True)`.

* **All 244 Google and LibreOffice records re-measured on the new check code** (gcheck, release
  `p2w-colsplit-27dec`, the tree's own `dc5072e4a11656a6` docx — asset `docxml` verified against the
  store on 3 of 3 probed documents — suffix `colsplit27`, 244 of 244 scored, 0 refused):
  **eq-display-02 35/42 -> 36/42** and **table-of-contents-dot-leaders 45/47 -> 46/47** both GAIN
  `60_text_column_right_edge`; **0 documents lost a check**, 0 newly failing (244 of 244 compared by
  check NAME). LibreOffice: the same two gained, 0 lost.
* `60_text_column_right_edge` failures in Google: **41 -> 39** of 244.
* Google clean **28 of 244**, LibreOffice clean **75 of 244**, refused 0 / 0.
* `regress.py --check` PASS (full corpus); txt gate PASS (244 documents, 0 worse).
* Committed `1e14d7f06` and `5e1abeabf` (attempt record), pushed.

**The two sub-agents, and what each found.** Both read-only.

* `coluB-03` — *falsify the check-60 gutter split*: source gap census (714 gaps in 24 documents
  merge; none is a column gutter, none splits inside a word), `mut_column_narrow` still fires (60
  PROVEN); it also found the risk this run then measured away — the source-against-itself control
  fails 60 on 11 of 24 merged-gap documents (2 of them currently pass 60 in Google) through the
  text key and the page line count; the full 244-document Google re-measure shows **0 lost**.
* `fielB-01` — *is there any untried lever in `defect-group-big:field`*: **no lever**.
  `51_field_values` fails 3 of 244, the class is `w:lineRule="exact"` (Google ignores it) and the
  1-pt `w:sz` split, and every construct is already measured and refused. Attempt-limit work.

**What remains.** 3 frozen rows open: `column` (9 of 10 — one attempt left, the untried ±10 pt
y-window drop in `_subst_explains` pairing, `coluB-01`), `field` (3 of 10, no lever), `font`
(5 of 10, no lever). Stage C stays behind them. Self-check prints one disagreement, not caused by
this change: the .txt store's age (8.6 h, nothing re-measures it on a schedule).

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | dc5072e4a11656a6 |
| Age of that measurement | 8 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **50** documents - one class fix finishes each outright |
| 2 checks from clean | 52 documents |
| 3 or more | 114 documents |

## Progress

| Check-instances passing | **9843** of 10639 (92.5%) on 244 documents |
| Check-instances still failing | **796** |
| Kept attempts vs documents clean | **46** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 8.6 h ago vs nothing re-measures it on a schedule |
| Queued for re-measure | gate watermark: 3 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **2** — 1 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.04%** — mean 6.71 → 14.91 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `defect-group-big:column` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 17:49 | **kept** | 2/244 | ATTEMPT 9/10 (27 Dec) - THE SOURCE-SIDE GUTTER SPLIT: verify_google.py page_lines_tf(page, src) splits a SOURCE line at max(GUTTER=2.0, 0.5*span size) instead of a fixed 2.0 pt (render side unchanged). The source draws eq-* word-per-span (eq-display-02 page 1: 13 spans, 3.61-3.62 pt gaps at 10.91 pt |

## Why nothing moved, in this run's own words

> The clean count did not move because the arm was check-side and its two gains are not one-check-from-clean documents: eq-display-02 still fails six checks and table-of-contents-dot-leaders still fails 18_displacement. The clean count only moves when a document's LAST failing check clears, and the largest remaining class (18_displacement, 208 of 244) is not this row's work.
>
> The row did move: 60_text_column_right_edge failures fell 41 -> 39 of 244, with 0 documents losing a check across the full 244-document Google and LibreOffice re-measure.
>
> Stage B is still shut because the frozen snapshot names 3 rows: column (now 9 of 10 attempts), field (3 of 10), font (5 of 10). Both sub-agent audits this run say field and font have no untried lever left, so those two are attempt-limit work, and column has one attempt left (the untried +-10 pt y-window drop in _subst_explains pairing, coluB-01).

### The run before this one said

>
>
> Both frozen-row attempts this run were reverted after measurement, and the row they belonged to
> (defect-group-big:table) is now SKIPPED at its 10-attempt limit. The reason nothing became clean
> is structural, not a mistake in the arm.
>
> Attempt 9 assumed the ruled 4x10 slab table on 326_itr_computation was being dropped by the
> keepTables containment loop. It was not: TableDump shows the ruled table is never built for that
> region, and the change moved five unrelated Indic documents and left 63_table_rows at 6 of 244.
>
> Attempt 10 used the sub-agent's trace and hit the real line (PdfToWord.java:9087, the word-cut
> guard). The adjacency-gated join does exactly what it promises: the docx table goes 4x7 -> 4x10,
> the three straddling rows are joined correctly, and 63_table_rows passes. But the three ruled rows
> it restores push the sheet down, so Google drops 43_within_10pt_x and 47_margins: 45/47 -> 44/47.
> The check that counts rows and the checks that measure position pull in opposite directions on
> this document, and "no document gets worse" decides between them.
>
> What that leaves: 63_table_rows still fails on 5 of 244; the three remaining frozen rows (column
> 8/10, field 3/10, font 4/10) have no untried lever on record; and Stage C stays shut behind them.
> The one pipeline defect this run did find - the gate reading a stale partial pod build as
> evidence - is fixed and tested.
>
>
>
>
>
>
> Accounts share 4% of their significant words - a different account (the cut is 50%).

Accounts share 17% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-27 09:20** - 8.6 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `coluB-03` | falsify the check-60 source-side gutter split: can i | 17:53 | - | - |
| `fielB-01` | is there any untried lever left in defect-group-big: | 17:54 | 17:54 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 17:03 → running · 52 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 32 |
| Longest silence | **44.3 min** — from 17:04:51, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **46 min of 50 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `##` |
| fix - diagnose and change the engine | **44 min** | `###################` |
| record - attempt, handoff, class rows | **3 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 132. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 132 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*