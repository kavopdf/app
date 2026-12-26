# 26 DEC fixer run — Stage B

**26 Dec 2026 · slot 15:23 → running IST**

**Stage: B.** Google refused (page count) **0 of 244**, LibreOffice refused (page count) **0 of 244** — both zero, so the gate is the frozen snapshot: 68 frozen, **10 still open at the start, 9 now**.

**One frozen row closed — at its attempt limit, not by a landing. No patch in hand, none landed.**

1. **`defect-group:colour` attempt 6/6 — reverted, and the row is SKIPPED at its limit.** The arm: `DocxWriter.anchorBox()` routes an anchored box to `flowFromBox()` **only when the writer's own page budget still has room for the hoisted line** (`ctx.budgetTw - ctx.flowTw >= line + 200 tw`), plus a recursion guard — the guard that attempts 1–3 (the ungated flowbox) implied and never had. Built (8 s), corpus 244/244 (234 s, engine `fc17700fd42d6e34`), **24 of 244 `word/document.xml` moved**. Google, first 12 of the 24 (release `p2w-slackflow-26dec`, `gcheck --suffix sf26a`, 9 scored of 12): **6 documents gained checks** (`20_numbered_list_separate_column_txtpos` 36/42 → **42/42 CLEAN**, `323` 36 → 42, `311` 42 → 44, `331` 33 → 35, `65` 34 → 36, `66` 35 → 36), **0 lost** — and **3 became page-count refused**: `322_mutual_fund_factsheet`, `330_cad_drawing_sheet`, `400_comic_page_speech_bubbles` (2 pages for 1). Google refusals 0 → 3, so it cannot land whatever it clears. **What it proves:** the refusal is not the writer's remaining budget — the guard passed on all three and Google still laid the line onto a second page; the overflow is in Google's own line box. Reverted: source and store to HEAD, engine `86cd59adce42ed88`, corpus reconverted 244/244, `regress.py --check` PASS, txt gate PASS.
2. **Snapshot 10 → 9 open.** `skip.py --attempt defect-group:colour` took the row to 6/6 → SKIPPED; `snapshot.py` now reads 68 frozen, **9 still open**. `classpick.py` still refuses PENDING FIRST (the gate is the snapshot).
3. **Two sub-agents, both read-only, both landed as findings.** `frozen-row closability audit` — the 9 open rows: none at a measurement-closure; `encoding`, `image`, `stamp` own no Google check at all (vacuous); cheapest is `defect-group-big:field` (own check `51_field_values` fails **3 of 244**, 7 attempts left). `field row next lever read` — **no lever**: the three values are present and displaced (601 and checkbox by the page-pitch construct, Account by the 1-pt `w:sz` floor), and both levers were already measured and refused.
4. **Charter refreshed** (`charter.py --write` — the brief's "today 28 clean of 244" line was stale and report.py's self-check named it). Self-check now: **every field agrees with its second source**.

**What remains:** the 9 frozen rows — chars-missing 6/10 (own check `04_chars_missing`, 61 of 244), column 3/10 (56), encoding 2/10 (vacuous), field 3/10 (3), font 3/10 (10), table 5/10 (15), image 2/6 (vacuous), margin 6/10 (43), stamp 1/10 (vacuous). No row's own check is at 0 of 244.

**Limitation this run:** no document became clean (Google 28 of 244, LibreOffice 75 of 244, both unchanged), and the colour row's 33 remaining `13_text_colours` failures are all the same mechanism — Google does not export anchored text-box text — whose only lever family (flowbox) this run's last attempt closed out.

---

# Fixer report - 2026-12-26 15:23

```
# P2W Fixer - Run Report

**26 Dec 2026 · slot 15:23 → running IST · 35 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **0** of 244 |
| Engine the count describes | 86cd59adce42ed88 |
| Age of that measurement | 101 min |
| STALE | 28 row(s) carry a different engine |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9819** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **820** |
| Kept attempts vs documents clean | **42** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 0 were scored on the check code in the tree (sha1:a0450d9e7); the other -28 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gate watermark: 9 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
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
| 15:40 | **reverted** | None/None | ATTEMPT 6/6 (26 Dec 15:19 IST slot) - THE PAGE-SLACK-GATED FLOW BOX. Attempt 3 routed every anchored box to flow text by default and Google refused 5 documents for page count; the discriminator named the cause: a hoisted line occupies flow height on a page that has none left. Change: DocxWriter.anch |

## Why nothing moved, in this run's own words

> Why nothing moved this run.
>
> Stage B. Google refused (page count) 0 of 244 and LibreOffice refused 0 of 244, so the gate is the
> frozen snapshot: 68 frozen, 10 still open at the start of the run and 9 at the end.
>
> One frozen row was worked and it is closed: defect-group:colour, attempt 6 of 6, SKIPPED at its
> limit. That is the whole of this run's Stage B movement - a row closed by its limit, not by a
> landing, and no document became clean (Google clean 28 of 244, LibreOffice 75 of 244, both
> unchanged).
>
> What the attempt was. Attempts 1-3 on this row routed every anchored text box to flow text, because
> Google's importer does not export the text of an anchored wps:wsp box at all; as a default it was
> refused - 12 LibreOffice documents worse, then five Google page-count refusals, on the reasoning
> that a hoisted line occupies flow height on a page that has none left. Attempt 6 kept the call swap
> and added the guard that reasoning implies: hoist only when the writer's own page budget still has
> room for the line the hoist adds (ctx.budgetTw - ctx.flowTw >= line + 200 tw), plus a recursion
> guard between anchorBox and flowFromBox.
>
> Measured: built (8 s), corpus converted 244 of 244 (3.9 min, engine fc17700fd42d6e34), 24 of 244
> word/document.xml moved. Google, first 12 of the 24 (9 scored of 12): SIX documents gained checks
> (20_numbered_list_separate_column_txtpos 36/42 -> 42/42 clean, 323 36 -> 42, 311 42 -> 44, 331
> 33 -> 35, 65 34 -> 36, 66 35 -> 36), no document lost one - and THREE became page-count refused:
> 322_mutual_fund_factsheet, 330_cad_drawing_sheet, 400_comic_page_speech_bubbles, the same three the
> ungated arm refused.
>
> What that proves: the refusal is not the writer's remaining budget. The guard passed on all three at
> the moment the box was hoisted and Google still laid the line onto a second page - the overflow is
> in Google's own line box, the same shape as the 17 Dec finding. A further attempt on this family
> would have to gate on Google's laid height, and the row had one attempt left.
>
> Reverted: source and store to HEAD, engine rebuilt 86cd59adce42ed88, corpus reconverted 244/244.
>
> What remains: nine frozen rows - chars-missing 6/10 (own check 04_chars_missing, 61 of 244),
> column 3/10 (56), encoding 2/10 (vacuous), field 3/10 (51_field_values, 3 of 244), font 3/10 (10),
> table 5/10 (15), image 2/6 (vacuous), margin 6/10 (43), stamp 1/10 (vacuous). No row is at a
> measurement-closure: no row's own check is at 0 of 244. Cheapest next is defect-group-big:field (3
> of 244 failing, 7 attempts left), and a read this run found no lever there either - the values are
> present and displaced, not lost.

### The run before this one said

> Why nothing moved this run.
>
> Stage B, Google refused 0 of 244 and LibreOffice refused 0 of 244, so the gate is the frozen
> snapshot: 68 frozen, 11 still open at the start of the run. One frozen row was worked and it is
> closed: defect-group:audit, attempt 6/6, skipped at its limit. Snapshot now 10 open.
>
> What that attempt was. pending.py prints an "attempts: N of M" line for every row that carries a
> ledger record - the number a fixer decides an attempt budget from - and it read ONE ledger key
> (pending.py:2137, _skip_state().get(id)["attempts"]). The same file already defines
> _attempts_for() (pending.py:135), which sums the sibling keys through skip.py's own attempts_for();
> it was wired into the ordering at :278 and never into the printed line. A findings group is re-keyed
> when its size tier changes, so defect-group-big:margin holds 5 and defect-group:margin holds 1.
> pending.py printed "attempts: 5 of 10" while skip.py --status printed 6/10. After the change the
> diff of the whole pending.py output before vs after is exactly one line (margin 5 -> 6 of 10), 141
> pending rows unchanged, pending.py --json 141 rows, snapshot 11 open unchanged, regress.py --check
> PASS. No engine change, so no document could move; the row closed at its 6/6 limit.
>
> Why no document was moved. The ten rows still open are these, with the attempt budget left:
>
> defect-group-big:chars-missing  6/10   the in-place wps:txbx hoist flush is the only untried arm
> (attempts 4, 5, 6 spent on it); its last agent read proved
> no single guard makes it landable - the one Google refusal
> and the seven check losses are disjoint mechanisms.
> defect-group-big:column         3/10   no untried lever named; attempt 3 (TXT-P2-RAISED) was inert
> on all 244.
> defect-group-big:encoding       2/10   attempt 2 landed today (.txt 240 -> 241); the next arm is a
> content-order census in the measurer, not the engine.
> defect-group-big:field          3/10   its remaining 51_field_values failures are displacement, and
> the group owns no Google check; the finding says let the
> limit close it.
> defect-group-big:font           3/10   the 22 Dec patch is refuted at both doses; no lever named.
> defect-group-big:table          5/10   every named engine lever is refuted (18 tabulated); the one
> thing left is a measurement-side band test, not this row's.
> defect-group:colour             4/6    its lever (per-baseline colour-mark pick) was measured on
> 26 Dec to clear 13_text_colours in both renderers and was
> refused by the p2w debt ratchet (share@5 56.12 -> 59.95).
> defect-group:image              2/6    group owns no Google check; no lever named.
> defect-group-big:margin         6/10   the sz<8 border-inset lever is closed in all three forms;
> attempt 5 was inert on all 77 documents it moved.
> defect-group-big:stamp          1/10   its one attempt landed (STAMP_ROT default ON in HEAD) but
> 35_rotation still fails on 2 of 244 (03 vertical 90 deg,
> 04 upside down). Measured this run: the built .docx carries
> NO rotation anchor for either (docx_rot_anchors = []), and
> the engine deliberately excludes quarter and half turns
> from the rotBox path (DocxWriter.java:8463, the 22 Dec
> guard) because turning the box lost LibreOffice checks
> (03 38->36/44, 04 39->38/42). Re-enabling it is the same
> trade that was already measured and refused; a landable arm
> would have to fix the LO placement too.
>
> Two agent reads landed (frozA-01, tallB-01): no frozen row's own Google check is at 0 of 244, four
> of the eleven are vacuous (no Google check carries the key), and pending.py:2137 is the only live
> single-key tally read (snapshot.py, classpick.py, report.py, round.py are not affected).
>
> What the next run should do: the ten rows above. audit is closed; the cheapest remaining attempt is
> defect-group:colour (2 left) - re-run the per-baseline colour-mark pick now that form16-part-b's
> share@5 regression is fixed (26 Dec 05:26) and see whether the ratchet still refuses it on
> text-held-twice-shadow-text's own +3.83 (gate.py calls that within noise, floor 6.8).
>
>
> Why nothing moved this run.
>
> Stage B, Google refused 0 of 244 and LibreOffice refused 0 of 244, so the gate is the frozen
> snapshot: 68 frozen, 11 still open at the start of the run. One frozen row was worked and it is
> closed: defect-group:audit, attempt 6/6, skipped at its limit. Snapshot now 10 open.
>
> What that attempt was. pending.py prints an "attempts: N of M" line for every row that carries a
> ledger record - the number a fixer decides an attempt budget from - and it read ONE ledger key
> (pending.py:2137, _skip_state().get(id)["attempts"]). The same file already defines
> _attempts_for() (pending.py:135), which sums the sibling keys through skip.py's own attempts_for();
> it was wired into the ordering at :278 and never into the printed line. A findings group is re-keyed
> when its size tier changes, so defect-group-big:margin holds 5 and defect-group:margin holds 1.
> pending.py printed "attempts: 5 of 10" while skip.py --status printed 6/10. After the change the
> diff of the whole pending.py output before vs after is exactly one line (margin 5 -> 6 of 10), 141
> pending rows unchanged, pending.py --json 141 rows, snapshot 11 open unchanged, regress.py --check
> PASS. No engine change, so no document could move; the row closed at its 6/6 limit.
>
> Why no document was moved. The ten rows still open are these, with the attempt budget left:
>
> defect-group-big:chars-missing  6/10   the in-place wps:txbx hoist flush is the only untried arm
> (attempts 4, 5, 6 spent on it); its last agent read proved
> no single guard makes it landable - the one Google refusal
> and the seven check losses are disjoint mechanisms.
> defect-group-big:column         3/10   no untried lever named; attempt 3 (TXT-P2-RAISED) was inert
> on all 244.
> defect-group-big:encoding       2/10   attempt 2 landed today (.txt 240 -> 241); the next arm is a
> content-order census in the measurer, not the engine.
> defect-group-big:field          3/10   its remaining 51_field_values failures are displacement, and
> the group owns no Google check; the finding says let the
> limit close it.
> defect-group-big:font           3/10   the 22 Dec patch is refuted at both doses; no lever named.
> defect-group-big:table          5/10   every named engine lever is refuted (18 tabulated); the one
> thing left is a measurement-side band test, not this row's.
> defect-group:colour             4/6    its lever (per-baseline colour-mark pick) was measured on
> 26 Dec to clear 13_text_colours in both renderers and was
> refused by the p2w debt ratchet (share@5 56.12 -> 59.95).
> defect-group:image              2/6    group owns no Google check; no lever named.
> defect-group-big:margin         6/10   the sz<8 border-inset lever is closed in all three forms;
> attempt 5 was inert on all 77 documents it moved.
> defect-group-big:stamp          1/10   its one attempt landed (STAMP_ROT default ON in HEAD) but
> 35_rotation still fails on 2 of 244 (03 vertical 90 deg,
> 04 upside down). Measured this run: the built .docx carries
> NO rotation anchor for either (docx_rot_anchors = []), and
> the engine deliberately excludes quarter and half turns
> from the rotBox path (DocxWriter.java:8463, the 22 Dec
> guard) because turning the box lost LibreOffice checks
> (03 38->36/44, 04 39->38/42). Re-enabling it is the same
> trade that was already measured and refused; a landable arm
> would have to fix the LO placement too.
>
> Two agent reads landed (frozA-01, tallB-01): no frozen row's own Google check is at 0 of 244, four
> of the eleven are vacuous (no Google check carries the key), and pending.py:2137 is the only live
> single-key tally read (snapshot.py, classpick.py, report.py, round.py are not affected).
>
> What the next run should do: the ten rows above. audit is closed; the cheapest remaining attempt is
> defect-group:colour (2 left) - re-run the per-baseline colour-mark pick now that form16-part-b's
> share@5 regression is fixed (26 Dec 05:26) and see whether the ratchet still refuses it on
> text-held-twice-shadow-text's own +3.83 (gate.py calls that within noise, floor 6.8).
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
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).
>
> Accounts share 68% of their significant words - **the same blocker, named twice** (the cut is 50%).

Accounts share 23% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-26 14:55** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **241** (98.8%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `frozen-row closability audit` | Explore | 15:56 | - | not recorded |
| `field row next lever read` | Explore | 15:56 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 15:23 → running · 35 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 20 |
| Longest silence | **15.5 min** — from 15:40:02, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **27 min of 32 = 87%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **27 min** | `###################` |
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

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
