# P2W Fixer - Run Report

**27 Dec 2026 · slot 11:57 → running IST · 51 min**


## Stage, and the two refusal counts that decide it

**STAGE B — the frozen snapshot.** Google refused **0** of 244 and LibreOffice refused **0** of 244 on
the page count (`gverify.py --report`), so no `[page-count]` row is the work and Stage A is closed.
`snapshot.py` reads **68 frozen, 4 still open** (`defect-group-big:column`, `field`, `font`, `table`);
`classpick.py` still answers `refused: PENDING FIRST: 4 frozen row(s) still open`. Nothing new may
start until those four close. The live pending list is not the work order.

**Google is the primary number, LibreOffice is the second gate.** No document became clean this run.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | dc5072e4a11656a6 |
| Age of that measurement | 14 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **50** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 115 documents |

## What this run did — `defect-group-big:column` attempt 8/10, KEPT

`60_text_column_right_edge` failures in Google **42 → 41** of 244: one document gained the check,
**0 lost**. Engine unchanged (dc5072e4a11656a6) — a check-side change, no `.docx` byte moved.

*The false positive, on a named line.* `balance-sheet-two-columns-of-figures` was charged `over` on
its left figures column by the centred header `(  in crore unless otherwise stated)`, which belongs
to no source column. The source's twin carries a U+0000 (`(\u0000 in crore …`), so the check-60
line-text key `_key` missed, the nearest-left-edge fallback filed the line into the figures column,
and the check charged the column for it. The render centres that header on 297.64 pt and the source
on 297.63 — the column did not move.

*The change* — `tools/p2w-bench/verify_google.py`, `_key` inside the check-60 block only: characters
of Unicode category Cc/Cf become a space after the six zero-width characters already stripped. Every
guard condition is untouched (`len(gcol) >= 3`, `sub >= 0.8*len(gcol)`, `len(pairs) >= 3`, the
per-face median and two-pair agreement test, `med < SUBST_RATIO`, `|r0 - med| <= SUBST_SPREAD`, the
predicted edge, `RIGHT_OVERRUN`/`RIGHT_UNDERRUN`/`SLACK_CAP`, the `far` net).

| document | Google before → after | gained |
|---|---:|---|
| balance-sheet-two-columns-of-figures | 40/42 → **41/42** | 60_text_column_right_edge |

Control: HEAD's check code re-scored over the same Google exports reproduces the committed verdicts
exactly (balance-sheet 40/42 failing 18, 60; 301_lab_report_panel 46/47; 326_itr_computation 45/47).
After: all **244** Google records re-measured on the new check code (`gcheck`, release
`p2w-restamp7-27dec`, suffix `keynp27a`, 244 of 244 scored, 0 refused) and compared by check NAME to
the committed store — **1 gained, 0 lost, 0 newly failing**; LibreOffice balance-sheet 40/42 →
41/42, 0 lost. Google clean **28** of 244, LibreOffice clean **75** of 244, refused 0/0.
`regress.py --check` PASS, txt gate PASS. **244 of 244 Google records now carry the tree's
checks_stamp (sha1:772f4b9e2), 0 stale by check.**

*Census of the 41 that remain* (P2W_DBG60 on the cached exports): **22 over leg** (render column
wider than source — sampled lines are glued source lines, e.g. `…raised from 20 to 25.Approved`),
**19 under leg** refusing inside `_subst_explains` at `gcol < 3` (04_stamp_180deg_upside_down,
gcol=2, declared arial/timesnewroman — no substituted face), `hit-fallback: 0 (kg_n=0)` (8 documents),
`med >= SUBST_RATIO`, `len(grp) < 2`, `pairs < 3`. No untried lever on record for either leg.

## Patches in hand and rows closed

* Committed and pushed: `241936e87` (the check change + the 244 re-measured records + the finding),
  the census commit, the attempt record. Nothing left uncommitted.
* Frozen rows closed this run: **0** — the snapshot still reads 4 open. `defect-group-big:column`
  is now **8 of 10** attempts (was 7); `field` 3/10, `font` 4/10, `table` 8/10 unchanged.
* Attempts this run: **1** (the column attempt above). No second attempt was possible: the two
  sub-agent audits this run found no untried defensible check-side lever left on any of the four
  frozen rows — table's only remaining lever is an engine row-set change (three 63_table_rows
  documents), font and field have no lever on record since 26 Dec.

## What remains

Stage B: four frozen rows. `column` 2 attempts left with its remaining buckets measured this run
(22 over leg, 19 under leg) and no lever; `table` 2 left — the one measured untried lever is the
engine's table row set (326_itr_computation, 314_tender_rfp_boq, itr-computation-with-slab-table
each emit fewer table rows than the page's rules enclose); `font` 6 left, no lever on record;
`field` 7 left, no lever on record. Stage C stays gated until those four are decided.

## Progress

| Check-instances passing | **9841** of 10639 (92.5%) on 244 documents |
| Check-instances still failing | **798** |
| Kept attempts vs documents clean | **46** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:772f4b9e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gate watermark: 4 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.03%** — mean 6.71 → 14.91 |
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
| 12:37 | **kept** | None/None | ATTEMPT 8/10 (27 Dec) - THE LINE-TEXT KEY IGNORES NON-PRINTING GLYPHS: verify_google.py check-60 _key now maps Cc/Cf to a space after the six zero-width characters it already stripped. False positive proven on a named line: balance-sheet-two-columns-of-figures was charged over by the centred header  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>

## The txt

| | |
|:--|:--|
| Measured | **2026-12-27 09:20** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-07` | next untried arm after attempt 7 and whether any eng | 12:45 | 12:45 | not recorded |
| `defeB-07` | is any remaining table-check failure a provable chec | 12:45 | 12:45 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 11:57 → running · 51 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 25 |
| Longest silence | **33.7 min** — from 12:03:38, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **45 min of 49 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **10 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **39 min** | `#################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 133. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 133 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
