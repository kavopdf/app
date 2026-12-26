# 26 DEC fixer run — Stage B

**26 Dec 2026 · slot 11:59 → running IST**

**Stage: B.** Google refused (page count) **0 of 244**, LibreOffice refused (page count) **0 of 244** — both zero, so the gate is the frozen snapshot: 68 frozen, **11 still open**. Two frozen rows were worked this run, both with a measured attempt that LANDED.

**What this run did**

1. **`defect-group-big:encoding` attempt 2/10 — LANDED. `.txt` clean 240 → 241 of 244.**
   `verify_txt.glyph_truth` gained rule (4): a glyph an `/ActualText` substitution swallowed is inserted from a content-order walk of the page's declarations over the trace's glyph ordinals (`_content_ops`, `_actualtext_groups`, `_trace_code_text` in `tools/p2w-bench/verify_txt.py`). `script-telugu-03` census 1028 → 1029, word `పిల్ల` → `పిల్లల`, `t12_word_invention` FAIL → PASS, `t07` 869 → 870 still pass, 10 of 12 checks identical. `restamp_txt.py --run` over all 244: **1 newly clean, 0 newly failing, 243 unchanged**. `regress.py --check` PASS, txt-gate PASS.
2. **`defect-group:audit` attempt 4/6 — LANDED.** `skip.py --attempt --kept` wrote the outcome to `history[]` and not to `outcomes`, which `pending.py:1601` gates the ratchet row on (and `attempt.py:966` reads for "moving"). 15 rows had the two fields disagreeing; the line is added and the 15 backfilled. `pending.py` 142 → 142, snapshot 11 open → 11 open (0 of the 15 have a document failing their class key).
3. **`defect-group:audit` attempt 5/6 — LANDED.** A recovered dead claim (09:57) was archived but its `RUN.json` record was left open, so this run inherited the dead run's clock and attempt count (the report said the slot started 09:57 and counted 3 attempts). `round.py` now writes the closed record back on recovery, and this run's `RUN.json` is corrected to its true claim (11:59, 2 attempts).

**Subagents: 2 deployed.** A — chars-missing: no single guard makes attempt 6's in-place hoist landable (the refusal is a page-flow residual, the 7 losses are placement geometry, disjoint); named the page-slack gate anyway. B — encoding: the census rewrite the 24 Dec finding asked for moves 7 of 8 marked-up censuses for no gain; the insertion rule is the fix — it was built, measured and landed as attempt 2.

**Rows closed this run: 0** (both worked rows are mid-limit: encoding 2/10, audit 5/6). **Refusal counts unchanged at 0 / 0.** Google clean **28 of 244**, LibreOffice clean **75 of 244**, `.txt` clean **241 of 244**.

---

# P2W Fixer - Run Report

**26 Dec 2026 · slot 11:59 → 12:28 IST · 28 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 42ec78fe9ea2afef |
| Age of that measurement | 64 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9818** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **821** |
| Kept attempts vs documents clean | **41** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries charA-01, encoB-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | gate watermark: 11 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.58%** — mean 6.71 → 14.94 |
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
| 12:18 | **kept** | None/None | ATTEMPT 2/10 (26 Dec, 12:0x IST slot) - THE /ActualText GLYPH THE SUBSTITUTION SWALLOWED IS INSERTED FROM A CONTENT-ORDER WALK (rule 4 in verify_txt.glyph_truth), AND IT LANDS: .txt clean 240 -> 241, script-telugu-03 t12_word_invention FAIL -> PASS, 0 newly failing, regress.py --check PASS, txt-gate |
| 12:21 | **kept** | None/None | ATTEMPT 4/6 (26 Dec, 12:2x IST slot) - skip.py --attempt --kept WROTE THE OUTCOME TO THE HISTORY AND NOT TO outcomes, AND pending.py:1601 GATES THE RATCHET ROW ON outcomes. Measured on the ledger: 15 rows carry a kept attempt in history[].outcome and no 'kept' in outcomes (INSTRUMENT_docx_gate_blind |
| 12:24 | **kept** | None/None | ATTEMPT 5/6 (26 Dec, 12:3x IST slot) - A RECOVERED DEAD CLAIM LEFT ITS RUN.json RECORD OPEN, SO THE NEW RUN INHERITED THE DEAD RUN'S CLOCK AND ATTEMPTS. Measured at this run's own claim: round.py recovered the dead 09:57 claim and archived it to RUN-HISTORY.json (71.9 min, ended_source last heartbea |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
> Why nothing moved this run.
>
> Stage B, 11 frozen rows open at the start and 11 at the end. I did not spend a frozen-row attempt:
> the run went to a defect the gate could not see.
>
> Re-measured the whole p2w table on the tree engine (score-slice, 243 of 243 scored). The committed
> table was the 25 Dec 11:54 table, engine 7e51a9136+29942e2546. The 25 Dec 15:33 FOOTERGAP landing
> (74430aba9) changed DocxWriter.java and was STAMPED, not measured - so regress.py --check passed for
> two days while the truth was that form16-part-b had gone from share@5 3.74 to 33.86 (page 2 max_pt
> 4.32 -> 11.04). rank.py then said REGRESSION: 1 document(s) worse than baseline, and the gate
> refused.
>
> The mechanism, -Dp2w.debugFlow on form16-part-b: the shave cap lands on page 2 as 177 tw of a
> 2400-tw charge and leaves autoTw 17106 against a 16836 budget - a page the writer itself says does
> not fit. The shave exists to bring the page back inside the budget; a cap that stops short of that
> is not a cap, it is a new overflow.
>
> Narrowed instead of reverted: if (autoTw - shaveBudgetTw > pageBudgetTw) shaveBudgetTw =
> min(cellGrowTw, max(shaveBudgetTw, overrunTw)). Engine 42ec78fe9ea2afef, corpus 244/244, 2 of 244
> docx moved (form16-part-b, mutual-fund-statement). Google: form16-part-b 44/47 unchanged,
> mutual-fund-statement 42/47 unchanged; balance-sheet-and-profit-loss is byte-identical to HEAD so
> the 44_header_footer check the landing gained is kept. p2w: form16-part-b back to 3.74,
> mutual-fund-statement 19.50 = committed. regress.py --check PASS, refused 0/0.
>
> Then the measurement was carried to the engine it describes: LO leg re-measured for all 244
> (gverify --lo-stale 242 -> 0 stale) and the Google leg re-measured for all 244 through a release
> (p2w-restamp-26dec, 244 assets, 7 chunks of gcheck). Before that the report read "0 measured on this
> engine + 28 carried"; now it reads 28 measured on this engine + 0 carried, and truthnow.py agrees
> with gverify.py --report.
>
> What would have to be true for the next run to move a document: the same as before this run - one
> frozen row needs a change that clears its own check on every document that fails it without losing a
> check anywhere else. The frozen rows still owed are the 11 the snapshot names. What this run adds is
> that a landing is not finished when its gverify checks are green: the p2w table is a separate
> measurement and it has to be taken on the engine that wrote the bytes, or a 30-point regression sits
> in the tree under a PASS.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-26 12:17** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **241** (98.8%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `charA-01` | is there one guard (page-slack gate and/or placement | 12:26 | 12:26 | not recorded |
| `encoB-01` | is the /ActualText census rewrite one change to veri | 12:26 | 12:26 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 11:59 → 12:28 · 28 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 48 |
| Longest silence | **9.9 min** — from 12:08:23, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **12 min of 28 = 44%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **18 min** | `###############` |
| measure or build - a conversion, screen or compile writes no beacon | **8 min** | `#######` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 142. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 142 item(s) you can close - run pending.py and take them in its order before the class below. defect-group-big:chars-missing (3/10): build the scoped wps:txbx text hoist from FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch with the hoistable stamp flag; take the Google verdict on the same documents (gcheck) before regress.py --check so the LO-proxy allowance at regress.py:1734-1743 can fire

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
