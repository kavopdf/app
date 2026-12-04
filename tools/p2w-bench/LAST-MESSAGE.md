# P2W Fixer - Run Report

**04 Dec 2026 · slot 08:46 → running IST · 3 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **60** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **33** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9629** of 10285 (93.6%) on 236 documents |
| Check-instances still failing | **656** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **7** of those 60 were scored on the full 47-check set; the other 53 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 3 vs ATTEMPTS.json history 2 |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **60** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (3 still open), not a new class |
| Findings vs landing | **87** finding(s) on this class and **0** documents moved - writing is cheaper than landing, and nothing else says so |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:45 | **reverted** | 0/None | Arm C (cell-fill disabled) rendered in Google on the three documents that decide it: 362_price_list_dense 42/42 -> 41/42 and 16_right_aligned_amounts_txtpos 42/42 -> 41/42 (both 18_displacement), 74_b |
| 08:46 | **lead** | 0/None | Arm B (bounded rung: trHeight 370->365 on the last four tall rows of table-with-no-header-row) reproduced from scratch on HEAD engine 6c932780c45671c4: control 46/47 n_out 28 med +0.7 worst 4.0; arm B |
| 08:48 | **lead** | 0/None | Blast-radius census of the bounded-rung rule over the converted corpus (243 documents, static XML, no Google): 39 tables in 20 documents would fire it, every one the same 350/370 pair. The three docum |

## Why nothing moved, in this run's own words

> Two attempts, both decided by a Google render, no engine change kept. The queue's top item was
> killed and the queue's second item was confirmed.
>
> ATTEMPT 1 — Arm C, the top of pending.py for two days, is refuted in Google.
>
> Arm C disables the cell-fill block in DocxWriter.java (`if (vspan <= 1 && ...)` at line 7011 ->
> `if (false && vspan <= 1 && ...)`). Two findings told the next run to land it on the strength of a
> LibreOffice table: debt against the 15 Nov baseline 84 -> 31, "clean, 0 worse measured", 23 documents
> driven to share5 0.00. It had never been Google-rendered on a one-check document.
>
> probe-docx.sh rendered it on the three documents that decide it, engine c03d4fd8f72edd54 against
> HEAD e2e92d44fae74de4:
>
>     362_price_list_dense                  42/42 PASS  ->  41/42 FAIL 18_displacement
>     16_right_aligned_amounts_txtpos       42/42 PASS  ->  41/42 FAIL 18_displacement
>     74_balance_sheet_indented_subitems    41/42 FAIL  ->  42/42 PASS
>
> Net minus one clean document, against a proxy table claiming plus twenty-three. Two documents that
> are clean today stop being clean. Non-negotiable 3 refuses that, so the tree was reverted and
> rebuilt to HEAD, and both findings were marked resolved rather than left telling the next run to
> land it. A control probe of 362 on the reverted engine returned 42/42 again on a different content
> hash (755fb064 against fc9739cc), so the 41/42 is the patch and not the probe.
>
> The mechanism: the cell-fill block raises a cell's leading by exactly the row's shortfall. On 362
> that shift is what the source does - removing it lifts 253 of 257 runs, up to 7.55 pt, and med_dy
> goes -1.3 -> -5.3. On 74 the same pad overshoots and removing it is right. One rule, two opposite
> answers, and the LibreOffice share5 table cannot tell them apart.
>
> ATTEMPT 2 — Arm B, the second item, reproduced from scratch and confirmed.
>
> The 04:59 run claimed table-with-no-header-row goes 46/47 -> 47/47 by charging trHeight 365 to the
> last four of its ten tall rows instead of 370 to all ten. This run did not inherit that; it rebuilt
> the document with ConvertOne and edited the XML itself:
>
>     control (engine as it stands)   46/47 FAIL    n_out 28   med +0.7   worst 4.0
>     arm B (365 on 0-based rows 17,19,22,24)   47/47 PASS   n_out 0   med +0.2   worst 1.8
>
> Reproduced exactly, including the control's 28 and +0.7. The engine writes 350 tw on 16 rows and 370
> on 10 in a repeating 3-row beat; the page draws all 26 rows at exactly 18.40 pt, which is 368 tw,
> between the two rungs. The 370s lay about 0.58 pt tall each and the excess accumulates, so the worst
> runs are the footer and the caption BELOW the table, not the table.
>
> It is still a lead, not a kept change, and the reason is not this run's: the run before this one
> built the rule in the engine, scored 243 documents on the patched engine, and reverted it because
> 77_arabic_rtl_document went share@5 11.57 -> 16.49 but max_pt 18.72 -> 50.40 - one line 50 pt out.
> That is a trade and the gate does not accept trades. The open question is therefore whether
> 77_arabic's max_pt is the rule or the re-measure; the control was never re-scored. This run adds the
> rule's five guard conditions and the four documents that decide it, in
> FINDINGS/18-ARMB-BOUNDED-RUNG-REPRODUCED-AND-THE-ENGINE-RULE-04DEC-fixer.md.
>
> WHY NO FULL CORPUS PASS: the gate needs the corpus reconverted and rescored, which is 220 s of
> conversion plus about 21 minutes of score-slice. Attempt 1 was decided by three probes in under a
> minute and needed no corpus pass, because it was a refutation. Attempt 2 could not be landed without
> one, and the 77_arabic question has to be answered first or the corpus pass lands the same revert.
>
> WHAT THE NEXT RUN DOES FIRST: re-score 77_arabic_rtl_document on the reverted engine (one --force
> pass) to find out whether 18.72 or 50.40 is the true control. If 18.72, the arm is dead and the
> bounded rung needs a tighter guard; if 50.40, the arm never had a cost and should be landed.

## The txt

| | |
|:--|:--|
| Measured | **3.1 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `armcA-01` | can scope.py prove a DocxWriter-only edit cannot mov | 08:30 | 08:45 | 15 min |
| `armcB-01` | which of the 33 one-check-from-clean documents would | 08:30 | 08:45 | 15 min |

## Timing

| | |
|:--|:--|
| Slot window | 08:46 → running · 3 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 12 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| record - attempt, handoff, class rows | **0 min** | `####` |
| report - the report and the chain | **2 min** | `##################` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 3 item(s) you can close - run pending.py and take them in its order before the class below. 18_displacement is a MEASURED construct now, not a mystery. On table-with-no-header-row the failing runs are the running footer (3.99 pt against a 2.24 tolerance) and the four lowest table rows (2.68-3.18 against 2.59), because ten rows declared at 370 tw lay 18.98 pt against a page that draws 18.40 and the excess ACCUMULATES down the table. Charging the lower 365-tw rung to four of the ten tall rows takes it 46/47 -> 47/47 in Google: n_out 28 -> 0, share@5px 94.31 -> 98.03 on the independent ink metric. Implement that as an engine rule - BOUND the cumulative excess, do not shift it: when a table's declared heights alternate across 8 or more rows and the accumulated excess over the page's own row edges passes about 1.5 pt, charge the lower rung to the next tall row. 320_balance_sheet_statutory went clean too, on the same construct: first table 280 -> 270 tw, its second table's five atLeast rows at exact 250 and then exact 240 - n_out 54 -> 11 -> 7 -> 0, 47/47, share@5px 91.08 -> 99.58. NOTE: w:hRule decides whether a row moves at all - atLeast makes the declared value a floor, so the rule must only touch rows the engine emits exact (FINDINGS/18rule-01-SUBAGENT-HAS-NO-CORPUS-AND-THE-HRULE-CAVEAT-04DEC-agent.md). 60 is CLOSED - the face rename is a regression (0 documents gain, 7 lose; check 53 reads the declared name, not the render) - do not reopen it. Arms, numbers and the exact repro: FINDINGS/18-PITCH-DRIFT-BOUNDED-AND-ONE-DOCUMENT-MEASURED-CLEAN-04DEC-fixer.md

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## What this run leaves on disk

| file | what it holds |
|:--|:--|
| `FINDINGS/ARMC-REFUTED-IN-GOOGLE-TWO-CLEAN-DOCUMENTS-REGRESS-04DEC-fixer.md` | Arm C refuted in Google, with the three-probe table and the control |
| `FINDINGS/18-ARMB-BOUNDED-RUNG-REPRODUCED-AND-THE-ENGINE-RULE-04DEC-fixer.md` | Arm B reproduced, the emitted trHeight sequence, the rule, its five guard conditions, 77_arabic's control and the static blast-radius census |
| `FINDINGS/armcA-01-TXT-LEG-SCOPE-AND-ORDERSTAMPS-04DEC-agentA.md` | agent A: the txt leg fingerprints all 11 engine files; a file-level exclusion is unsafe because `orderStamps` was measured to move .txt files |
| `FINDINGS/armcB-01-GOOGLE-CENSUS-OF-ARMC-04DEC-agentB.md` | agent B: of Arm C's 23 claimed share5-0.00 documents, 7 are already clean, 13 are two or more checks away, 3 are one check away |

Pending went from 6 to 4: the two debt-paydown findings now say what Google measured and must not be
landed. The two that remain are the 18_displacement construct findings, and this run's second and
third attempts are the reproduction, the guard conditions and the blast radius for the first of them.

## The three attempts after the refutation

1. **`77_arabic_rtl_document`'s control, re-scored.** The previous run reverted its engine rule
   against a control of max_pt 18.72 that was never re-measured. At HEAD it is 40/47, `18_displacement`
   med_dy +11.1 and worst 34.27 on a budget of 2, plus `17_matched_runs` 44 vs 22 and
   `26_text_overlap` 135. The arm's cost was about +16 pt on one line, not +31.7, on a document that is
   seven checks from clean for RTL reasons.
2. **The blast radius, measured statically over all 243 converted documents.** 39 tables in 20
   documents would fire the bounded-rung rule, every one the same 350/370 pair. The rule cannot reach
   the documents it would be judged on: `77_arabic_rtl_document` has one five-row table of
   370/390/750, `362_price_list_dense` is 168/240 below the alternation bar, and
   `16_right_aligned_amounts_txtpos` is a uniform 380.
3. **The rule is not landed, and the only thing left is the corpus pass** — reconvert and rescore
   before the commit gate. The guard removes the blocker by construction; it does not remove the need
   to measure.
