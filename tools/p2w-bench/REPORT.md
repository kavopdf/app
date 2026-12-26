# Fixer report - 2026-12-26 09:57

```
# P2W Fixer - Run Report

**26 Dec 2026 · slot 09:57 → running IST · 1h 30m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 42ec78fe9ea2afef |
| Age of that measurement | 3 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9818** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **821** |
| Kept attempts vs documents clean | **25** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gate watermark: 11 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 10:55 | **kept** | None/None | REPAIR (26 Dec, fixer slot 05:0x-06:0x IST) - THE 25 DEC FOOTERGAP LANDING (74430aba9) MADE form16-part-b WORSE ON THE INK METRIC AND NO GATE SAW IT, BECAUSE THE p2w TABLE WAS STAMPED, NOT MEASURED. Measured: gate.py on the tree engine, 243 of 243 scored; the committed RANKING.csv was the 25 Dec 11: |

## Why nothing moved, in this run's own words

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

### The run before this one said

>
>
>
>
>
>
>
>
>
>
>
>
> Why nothing moved this run.
>
> Stage B, 12 frozen rows open at the start. I took the row nearest its limit, defect-group-big:header-footer (9/10), and spent its last attempt on the one site no earlier attempt had touched: the 0.90 band floor that attempt 7 had landed on the FOOTERGAP shave was never carried to the shave sites BELOW it (AUTOSCOPE-PAY's shaveLastGap, the owed-gap shaveGapThatCanPay, shaveToFit). Measured with -Dp2w.debugFlow on form16-part-b: the cap took 1177 tw on page 1 and the sites below took 698 more; page 2 took 177 then 2266. Carrying the floor to those sites does exactly what it says - it clears 44_header_footer on 4 of the 4 multi-page documents it touched, with no page-count change on any of them - and it breaks the two nine-page Account_Opening_Form documents (12 and 13 pages for 9) and itr-computation-with-slab-table (2 for 1). Narrowing the cap to the two sites that take the foot row's own gap removed the itr refusal and one lost check but the two forms still refused. The pinned-ratio discriminator attempt 7 used is true on the gainers and the refusers alike, so no scope this run found separates them: the shave that pushes the foot out of the band is the same shave that keeps those forms on nine pages.
>
> That is a measured answer, not a guess, and it is the last attempt the row's kind earns: the row is now SKIPPED at 10/10 and the snapshot reads 11 open instead of 12.
>
> What would have to be true for the next run to move a document: one frozen row needs a change that clears its own check on every document that fails it without losing a check anywhere else. The two agent reads this run name the candidate: defect-group-big:chars-missing (3/10), where the scoped wps:txbx text hoist is the one lever nobody has measured in Google on the documents it would reach. The 07 Dec port is committed as a patch and still applies cleanly at HEAD; the untried narrowings are the hoistable stamp flag and the single-line/no-fill box. Take the Google verdict on the same documents before regress.py --check, so the LO-proxy allowance can fire.
>
>
> Why nothing moved this run.
>
> Stage B, 12 frozen rows open at the start. I took the row nearest its limit, defect-group-big:header-footer (9/10), and spent its last attempt on the one site no earlier attempt had touched: the 0.90 band floor that attempt 7 had landed on the FOOTERGAP shave was never carried to the shave sites BELOW it (AUTOSCOPE-PAY's shaveLastGap, the owed-gap shaveGapThatCanPay, shaveToFit). Measured with -Dp2w.debugFlow on form16-part-b: the cap took 1177 tw on page 1 and the sites below took 698 more; page 2 took 177 then 2266. Carrying the floor to those sites does exactly what it says - it clears 44_header_footer on 4 of the 4 multi-page documents it touched, with no page-count change on any of them - and it breaks the two nine-page Account_Opening_Form documents (12 and 13 pages for 9) and itr-computation-with-slab-table (2 for 1). Narrowing the cap to the two sites that take the foot row's own gap removed the itr refusal and one lost check but the two forms still refused. The pinned-ratio discriminator attempt 7 used is true on the gainers and the refusers alike, so no scope this run found separates them: the shave that pushes the foot out of the band is the same shave that keeps those forms on nine pages.
>
> That is a measured answer, not a guess, and it is the last attempt the row's kind earns: the row is now SKIPPED at 10/10 and the snapshot reads 11 open instead of 12.
>
> What would have to be true for the next run to move a document: one frozen row needs a change that clears its own check on every document that fails it without losing a check anywhere else. The two agent reads this run name the candidate: defect-group-big:chars-missing (3/10), where the scoped wps:txbx text hoist is the one lever nobody has measured in Google on the documents it would reach. The 07 Dec port is committed as a patch and still applies cleanly at HEAD; the untried narrowings are the hoistable stamp flag and the single-line/no-fill box. Take the Google verdict on the same documents before regress.py --check, so the LO-proxy allowance can fire.
>
>
>
>
>
>
> Why nothing moved this run.
>
> I took the smallest own-check set among the twelve frozen rows - the field row, whose check
> `51_field_values` fails on the fewest documents - and asked the one question that decides whether
> that row can close by measurement: is a field value actually missing from the render? It is not.
> The value is in the Google export on every failing document; it is simply not inside the source
> rectangle any more, because the whole page flows differently there. On one document the paragraph
> is written as a pitch in `w:before` plus a sub-point "hairline" in `w:line` with `lineRule=exact`,
> and Google will not lay a sub-point exact line as the tiny value the writer asks for - so the
> pitch grows and every line, the field values among them, drifts down the page. On the other two
> documents it is the one-point font size defect of that pair, which has already been built and
> measured twice on the font row and refused in both renderers at both doses.
>
> So the field row has no field lever: its own check is downstream of a displacement construct that
> is already refuted in every form I or the two agents could find in the record. I did not spend an
> attempt pretending otherwise, and I did not record the measurement as an attempt - a measurement
> is not an attempt.
>
> What I would do differently: nothing on this row. The next run should not open the field group
> looking for a value to put back.
>
> What would have to be true for the next run to move a document: one of the twelve frozen rows
> needs a change that clears its own check on every document that fails it without losing a check
> anywhere else - and for the field row that means a fix to the hairline construct that does not
> cost the documents the auto-box and line-box arms already cost, or the row runs out its attempts
> and closes by its limit.
>
>
>
>
> Accounts share 5% of their significant words - a different account (the cut is 50%).
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).
>
> Accounts share 61% of their significant words - **the same blocker, named twice** (the cut is 50%).

Accounts share 19% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-26 11:18** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 09:57 → running · 1h 30m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 157 |
| Longest silence | **12.4 min** — from 10:57:07, after `re-measuring the Google leg on the new engine (gverify --plan 0 --rest` |
| Silences over 2 min | 5 |
| Time with no tool call | **34 min of 72 = 48%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 02m** | `###################` |
| other - not attributed to a tool | **5 min** | `##` |

The unattributed row is 17 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 119 min, found dead, no beat`
- `Stage B: verifying the 25 Dec FOOTERGAP landing against the p2w table - form16-part-b share@5 reads 33.86 on t`
- `score-slice: slice 1 starting, 243 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 144. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 144 item(s) you can close - run pending.py and take them in its order before the class below. defect-group-big:chars-missing (3/10): build the scoped wps:txbx text hoist from FINDINGS/TXBX-HOIST-PORTED-07DEC-fixer.patch with the hoistable stamp flag; take the Google verdict on the same documents (gcheck) before regress.py --check so the LO-proxy allowance at regress.py:1734-1743 can fire

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
