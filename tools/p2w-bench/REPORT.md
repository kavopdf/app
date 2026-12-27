# Fixer report - 2026-12-27 18:18

```
# P2W Fixer - Run Report

**27 Dec 2026 · slot 18:18 → running IST · 43 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | dc5072e4a11656a6 |
| Age of that measurement | 74 min |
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
| **Self-check** | **2 disagreement(s)** - .txt age: measured 9.7 h ago vs nothing re-measures it on a schedule; subagents: 2 deployed vs no FINDINGS filename carries fontA-02 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | gate watermark: 2 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.04%** — mean 6.71 → 14.91 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:40 | **reverted** | None/None | ATTEMPT 10/10 (27 Dec) - THE +/-10 PT Y-WINDOW DROP IN _subst_explains PAIRING IS INERT ON ALL 39. Applied: cand = smap.get(k) or [] (the window filter deleted; the nearest same-text source line at any baseline distance pairs). No engine change; the tree .docx dc5072e4a11656a6 from release p2w-colsp |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> The clean count did not move because the arm was check-side and its two gains are not one-check-from-clean documents: eq-display-02 still fails six checks and table-of-contents-dot-leaders still fails 18_displacement. The clean count only moves when a document's LAST failing check clears, and the largest remaining class (18_displacement, 208 of 244) is not this row's work.
>
> The row did move: 60_text_column_right_edge failures fell 41 -> 39 of 244, with 0 documents losing a check across the full 244-document Google and LibreOffice re-measure.
>
> Stage B is still shut because the frozen snapshot names 3 rows: column (now 9 of 10 attempts), field (3 of 10), font (5 of 10). Both sub-agent audits this run say field and font have no untried lever left, so those two are attempt-limit work, and column has one attempt left (the untried +-10 pt y-window drop in _subst_explains pairing, coluB-01).
>
>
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
>
> Accounts share 17% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-27 09:20** - 9.7 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `fontA-02` | is any untried docx construct making Google carry an | 18:59 | 19:00 | 1 min |
| `fielA-01` | is there an untried engine arm for 51_field_values o | 18:59 | 19:00 | 1 min |

## Timing

| | |
|:--|:--|
| Slot window | 18:18 → running · 43 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 32 |
| Longest silence | **20.8 min** — from 18:19:52, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **37 min of 42 = 88%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **37 min** | `###################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 131. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 131 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
