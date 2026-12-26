# 26 DEC fixer run — Stage B

**26 Dec 2026 · slot 07:58 → running IST · 1h 18m**

**Stage: B.** Google refused (page count) **0 of 244**, LibreOffice refused (page count) **0 of 244** -
both zero, so the gate is the frozen snapshot: 68 frozen, **11 still open**. No row closed this run.

**What this run did, in three lines**

1. `defect-group-big:chars-missing` attempt 6/10 — the hoisted line keeps the box's own run
   properties (`hoistRuns()`): `53_embedded_faces` and `34b_span_colour_match` losses go to 0,
   Google clean 28 -> 29 on the arm, but Prakashan still refuses (11 pages for 10) and seven
   documents lose `26_text_overlap` / `23_line_pitch`. Reverted.
2. A second fixer run had claimed the slot and recorded attempt 5 five minutes before this run's
   record; this run's arm was that attempt's variant B, measured independently (3 refusals: 330,
   331, magazine - the same set). The duplicate attempt record was dropped, not merged.
3. Stage D: two runs held the slot at once because `CLAIM_NO_BEAT_GRACE_MIN` was 15 minutes against
   a 25-minute beacon contract. Set to 25. Committed and pushed.

The two sub-agents' findings (`FINDINGS/26DEC-hoist-inplace-losses-agent.md`,
`FINDINGS/26DEC-hoist-inplace-refusal-discriminator-agent.md`) name the next arm on this row: a
page-slack guard (Prakashan ends +975 tw over its sheet on page 10, next worst of the other 31 is
+6 tw) and a collision guard at the in-place flush.

---

# P2W Fixer - Run Report

**26 Dec 2026 · slot 07:58 → running IST · 1h 18m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 108b18688a15b3fc |
| Age of that measurement | 430 min |
| STALE | newest measurement is 430 min old (limit 180) |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9818** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **821** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries hoist in-place f, the eleven open  - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 202 restamped row(s): 202 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-23T20:42:18 (55 h ago); gate watermark: 11 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.70%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:37 | **reverted** | None/None | ATTEMPT 5/10 (26 Dec, fixer 08:0x IST slot) - THE IN-PLACE HOIST FLUSH CLEARS FOUR OF THE FIVE REFUSALS AND ADDS ONE. Built on attempt 4's base (07 Dec port + Ctx.inStamp): (1) flushHoist inside the block loop before emitBlock when hoistTopY(ctx) < blockTop(block) and hoistTopY >= flowTopPt (new hoi |
| 09:13 | **reverted** | 15/32 | ATTEMPT 6/10 (26 Dec, 08:23 IST slot) - THE HOISTED RUN KEEPS THE BOX'S OWN RUN PROPERTIES (rPr). Attempt 5 variant A (07 Dec ported hoist + Ctx.inStamp + in-place flush with hoistTopY/flowTopPt/blockTop + '&& !ctx.inHoist' on the four gap-cap anchor branches) plus a new hoistRuns(inner, size, b): t |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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

## The txt

| | |
|:--|:--|
| Measured | **2026-12-26 04:31** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `hoist in-place flush: is it the right next change and where` |  | - | - | not recorded |
| `the eleven open frozen rows: next untried arm and cheapest c` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 07:58 → running · 1h 18m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 22 |
| Longest silence | **32.0 min** — from 08:41:16, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **72 min of 76 = 95%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `##` |
| fix - diagnose and change the engine | **6 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **59 min** | `##################` |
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

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
