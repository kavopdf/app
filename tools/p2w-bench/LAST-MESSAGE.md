# P2W Fixer - Run Report

**27 Dec 2026 · slot 00:56 → running IST · 36 min**

> **STAGE B, two attempts on `defect-group-big:encoding` (5 -> 7 of 10) and the second LANDED: the baseline-shared cell distinction in `TxtWriter.java` fixes Prakashan `t12_word_invention` 89 -> 0 with rows 381/471 intact and t08 population 268 -> 275 - txt gate PASS, regress PASS. Stage D: the release guard compared STATE-TXT.json's .txt fingerprint to a commit hash and could never see a kept .txt change - fixed. Google clean 28, LibreOffice clean 75, .txt 242 of 244, refused 0 of 244 on both gates, snapshot 7 open.**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 658d89848a3cca19 |
| Age of that measurement | 477 min |
| STALE | newest measurement is 477 min old (limit 180) |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 123 documents |

## Progress

| Check-instances passing | **9820** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **819** |
| Kept attempts vs documents clean | **44** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gate watermark: 7 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-121.97%** — mean 6.71 → 14.90 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 01:15 | **reverted** | None/None | ATTEMPT 6/10 (27 Dec 00:56 IST slot) - THE DUPLICATE-CELL DROP, the other half of attempt 4's pair (attempt 4 dropped the LATER table's rows; this drops the EARLIER table's duplicate cells and keeps the later table's standalone lines). Change: TxtWriter.java only, reToldCells(pageBlocks) + boxesOver |
| 01:28 | **kept** | None/None | ATTEMPT 7/10 (27 Dec 00:56 IST slot) - THE BASELINE-SHARED CELL DISTINCTION: a cell the page draws on the same baseline as another non-empty cell of its row stays in its row (its retelling line is dropped from the later table), a cell drawn on its own baseline is dropped from the earlier table and t |

## Why nothing moved, in this run's own words

> **STAGE B. Google refused 0 of 244 and LibreOffice refused 0 of 244, and the gate is the frozen
> snapshot: 68 frozen, 7 still open (`defect-group-big:column`, `encoding`, `field`, `font`, `table`,
> `defect-group:image`, `defect-group-big:stamp`). Nothing new may start until those close.**
>
> **This run spent TWO attempts on `defect-group-big:encoding` (5 → 7 of 10) and the second one
> LANDED.**
>
> Attempt 6 (01:15 IST) was the other half of attempt 4's pair: attempt 4 dropped the LATER table's
> rows on `Prakashan_Print_Fidelity_Handbook` page 10 (t12 89 → 0, t08 partner population 268 → 263,
> refused); attempt 6 dropped the EARLIER table's duplicate CELLS and kept the later table's
> standalone lines. Measured: t12 89 → 0, t08 population **268 → 275** (grew, so attempt 4's refusal
> is not repeated), t02 699 → 706, `regress.py --check` PASS — and the txt gate refused on **rows**:
> 381/471 intact → 377/471, four rows the page draws on one baseline (`DOCUMENT TITLE DATE OF ISSUE`
> and three more) were broken. REVERTED.
>
> Attempt 7 (01:28 IST) is the third reading, and it is the gate's own distinction: a cell the page
> draws on the SAME baseline as another, non-empty cell of its row is part of a row and must be
> written as that row (keep the cell, drop the retelling line); a cell drawn on its own baseline is a
> separate reading (drop the cell, keep the later table's standalone line). `TxtWriter.java` only —
> `ReTold` + `reToldCells` + `rowSharesBaseline` (|dy| < 0.15 pt; the shared pairs measure 0.0 pt,
> the unshared 0.3 pt — the gate keys rows on `round(baseline, 1)`) + `appendTable(..., drop,
> dropLines)`. Measured: engine txt `05cd904280b00261` → `83eae0ab75e3ebc8` (docx `658d89848a3cca19`
> unchanged, scope.txt), corpus 244/244 re-converted, `restamp_txt --run --apply` 244 scored |
> **1 check newly clean, 0 newly failing** | .txt clean 242 → 242 (Prakashan `t12_word_invention`
> FAIL → PASS; its `t01_word_accuracy` 98.6 is a different fault and still fails), `regress.py
> --check` PASS, **txt gate GATE: PASS** (244 compared; no document worse on rows, t02, t13, t08 or
> pushed cells; rows 381/471 intact, t08 population 268 → 275). **KEPT, committed, pushed.**
>
> `.txt` clean stays 242 of 244 because Prakashan still fails `t01_word_accuracy` — the check fixed
> is t12, not the document.
>
> **Two subagents, both answered:**
> 1. `encodingA` — is the txt gate's `rows` metric a false refusal, and is any .txt able to satisfy
>    rows + t08 population + t12 at once? It read `gate_metrics.py` and the page probe: `rows` is NOT
>    false (the page really draws both labels on one baseline; the metric merges exactly the four
>    pairs whose baselines round equal), and it derived the third arm this run then built and landed.
>    It also argued the clean fix is the model (block 8) plus the gate's t08 population clause — not
>    this row's to change.
> 2. `stampB` — is there a rotation arm that clears `35_rotation` inside the share@5 debt ratchet?
>    No. The ratchet is a hard `c > before + 1e-9` test with no noise floor (the 6.8 lives in
>    `benchmarks/gate.py`, not in the commit gate); attempt 2's rot-only arm cannot be confined to
>    the text because one `a:xfrm` per `spPr`, and the only measured mechanism that keeps share@5 at
>    HEAD is attempt 3's split anchor, refused by the construct ratchet. **No fifth arm** — the row
>    is waiting on an owner ruling, not on a lever.
>
> **Stage D (pipeline, same slot):** `round.py --release-fixer` refused the landed `.txt` change with
> "the engine changed this run (45f4cc867 -> 870690bea) and no attempt was kept" — the release guard
> compared `STATE-TXT.json["engine"]`, which is the `.txt` FINGERPRINT
> (`regress.engine_fingerprint("txt")`), to a commit hash, so no kept `.txt` attempt could ever
> satisfy it (RUN-HISTORY: the last twelve released runs all read "released the slot itself
> (forced)"). Fixed in `round.py`: the STATE-TXT branch now compares the tree's own `.txt`
> fingerprint. The refusal is gone; the release gate now reaches its correct next refusal
> (7 frozen rows still owed). Finding: `FINDINGS/27DEC-THE-RELEASE-GUARD-COULD-NOT-SEE-A-KEPT-TXT-CHANGE-...`.
>
> **State left:** engine docx `658d89848a3cca19`, txt `83eae0ab75e3ebc8`; Google clean 28 of 244,
> LibreOffice clean 75 of 244, both refused 0; .txt 242 of 244; snapshot 7 open; `regress.py --check`
> PASS; `selfcheck.py --save` clean (exit 0).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-27 01:27** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `encodingA: is the txt gate's rows metric a false refusal on ` |  | - | - | not recorded |
| `stampB: is there a rotation arm that clears 35_rotation insi` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 00:56 → running · 36 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 95 |
| Longest silence | **7.7 min** — from 01:14:56, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **13 min of 35 = 38%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `#####` |
| build - compiling the engine | **19 min** | `############` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `#####` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 139. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 139 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
