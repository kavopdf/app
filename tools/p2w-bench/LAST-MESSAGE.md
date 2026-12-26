# P2W Fixer - Run Report

**27 Dec 2026 · slot 00:02 → 00:26 IST · 23 min**



> **STAGE B, one attempt spent on `defect-group-big:encoding` (4 -> 5 of 10) and it landed nothing: widening t08's reader to see a row line's cells makes 3 documents newly fail t08_line_order (244 scored | 0 newly clean, 3 newly failing, 241 unchanged), so the population drop attempt 4 was refused on is not a reader bug. Google clean 28, LibreOffice clean 75, .txt 242 of 244, refused 0 of 244 on both gates, snapshot 7 open.**

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 658d89848a3cca19 |
| Age of that measurement | 412 min |
| STALE | newest measurement is 411 min old (limit 180) |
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
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 00:18 | **reverted** | None/None | ATTEMPT 5/10 (26 Dec 18:4x UTC slot) - THE t08 READER CANNOT SEE A ROW LINE'S CELLS, AND WIDENING IT REFUTES ITSELF. Change: tools/p2w-bench/verify_txt.py only - the t08 txt_seq is built by a new _t08_txt_seq(lines, src_by_text) that splits a multi-cell row line into one piece per cell (the split _t |

## Why nothing moved, in this run's own words

> **STAGE B. Google refused 0 of 244 and LibreOffice refused 0 of 244, and the gate is the frozen
> snapshot: 68 frozen, 7 still open (`defect-group-big:column`, `encoding`, `field`, `font`, `table`,
> `defect-group:image`, `defect-group-big:stamp`). Nothing new may start until those close.**
>
> **This run spent one attempt on `defect-group-big:encoding` (4 -> 5 of 10), and it landed nothing.
> It did, however, close the question attempt 4 left open.**
>
> Attempt 4 (26 Dec, 16:53 UTC) dropped TxtWriter's re-told table rows: `Prakashan_Print_Fidelity_Handbook`
> `t12_word_invention` 89 -> 0, and the .txt gate refused it on t08's partner population 268 -> 263.
> The natural reading was that the population rule measures .txt formatting: the 5 lost partners
> (`DATE OF ISSUE`, `TIME, IST`, `11:42`, `REVIEW DUE`, `26 November 2027`) are still in the .txt as
> the right-hand cell of a kept grid row, and t02 already reads them there (pairs 699 -> 706). t08
> reads whole lines only.
>
> So this attempt widened the t08 reader — one file, `verify_txt.py`, a new `_t08_txt_seq` that reads a
> multi-cell row line as its cells only when every cell that resolves to one source line sits on one
> source baseline (0.25 * size, half the writer's own `ROW_TOL = 0.5`). Everything else in t08 is
> untouched. `restamp_txt.py --run` over the whole corpus: **244 scored | 0 newly clean, 3 newly
> failing, 241 unchanged.**
>
> | document | HEAD partners / in_order | patched | verdict |
> |---|---|---|---|
> | 315_gazette_notification | 26 / 26 | 34 / 33 | pass -> FAIL |
> | magazine-2col-pullquote-spanning | 38 / 38 | 40 / 39 | pass -> FAIL |
> | report-2col-table-spanning-both-columns | 34 / 34 | 74 / 72 | pass -> FAIL |
>
> 6 documents improve (abstain -> judged) and 2 lose a partner. The three inversions are **real**:
> `315_gazette_notification` bucket 50 carries `months", the words "one month" shall be` at position 1
> where the source draws it at position 9. The reader was not wrong; t08 was blind to a real fault on
> those three documents, and widening it would take .txt clean 242 -> 239. **Reverted.**
>
> **What that settles:** the population drop attempt 4 was refused on is not a reader bug that can be
> fixed. The Prakashan t12 fix needs those three documents' .txt line order fixed first — a different
> row. Do not rebuild either the naive or the baseline-gated t08 cell reader.
>
> **Two subagents, both answered:** (1) the t08 population rule audit — false refusal in principle, and
> it proposed the pieces reader (refuted by the corpus measurement above); (2) a narrowing of that
> reader on the source baseline — also refuted: on the real corpus the same 3 documents still fail.
>
> **State left:** engine 658d89848a3cca19, no engine or writer change from this slot; Google clean 28 of
> 244, LibreOffice clean 75 of 244, both refused 0; .txt 242 of 244; snapshot 7 open; `regress.py
> --check` PASS; `selfcheck.py --save` clean.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-26 23:43** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-03` | is the t08 partner-population rule a false refusal a | 00:22 | 00:22 | not recorded |
| `defeB-04` | design a narrow t08 rule that sees a row line's cell | 00:22 | 00:23 | 1 min |

## Timing

| | |
|:--|:--|
| Slot window | 00:02 → 00:26 · 23 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 36 |
| Longest silence | **11.4 min** — from 00:07:14, after `Stage B: reading the encoding row's .txt retelling conflict; deploying` |
| Silences over 2 min | 3 |
| Time with no tool call | **18 min of 23 = 76%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `#########` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `#############` |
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

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
