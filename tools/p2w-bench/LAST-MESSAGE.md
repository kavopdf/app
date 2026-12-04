# P2W Fixer - Run Report

**04 Dec 2026 · slot 08:25 → running IST · 20 min**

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

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:45 | **reverted** | 0/None | Arm C (cell-fill disabled) rendered in Google on the three documents that decide it: 362_price_list_dense 42/42 -> 41/42 and 16_right_aligned_amounts_txtpos 42/42 -> 41/42 (both 18_displacement), 74_b |
| 08:46 | **lead** | 0/None | Arm B (bounded rung: trHeight 370->365 on the last four tall rows of table-with-no-header-row) reproduced from scratch on HEAD engine 6c932780c45671c4: control 46/47 n_out 28 med +0.7 worst 4.0; arm B |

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

### The run before this one said

> The engine change was built, compiled and measured, and it did what the previous run's arm predicted: the
> engine's own output now declares 365 tw on exactly rows 17, 19, 22 and 24 of `table-with-no-header-row`
> and `probe-docx.sh` scored it **47/47 in Google** against a control of 46/47. The rule as specified at 1.5 pt
> of budget charged 7 of the 10 tall rows - the shape of the arm that measurement showed makes the document
> *worse* (n_out 28 -> 64) - so the budget was moved to 6 pt, which reproduces the four-row arm exactly.
>
> It is not kept because the corpus refused it. A full re-score of 243 documents on the patched engine
> (`score-slice.py` x5, `rank.py`, `measure_gate.py` READY) put four rows in front of the commit gate: three are
> flat or better on share@5 and worse by hundredths on a neighbouring share, one - `416_many_tiny_pages` - is
> exempt by design and could not carry its exemption into the new table, and one is a real cost:
> `77_arabic_rtl_document` goes share@5 11.57 -> 16.49 (a gain) but max_pt 18.72 -> 50.40, one line 50 pt out.
>
> That is a trade, and non-negotiable 3 does not accept a trade, so the tree was reverted and the arm saved as
> a patch. The question the next run must answer is whether `77_arabic`'s max_pt is the rule or the re-measure:
> the control was never re-scored, and `p2w.py` has no per-document flag, so that costs one `--force` pass.
>
>
> Two attempts, no engine change landed. Both attempts were decided and measured in Google, and the second
> one moved a document all the way to clean on the build it was measured on — the reason it is a lead and not
> a kept change is that the construct lives in the .docx XML, not yet in the engine, and landing it needs a
> corpus-wide regression pass this slot did not have left.
>
> **Attempt 1 — the carry-over, decided.** The previous run left one question: is a face rename that gains
> 11.7 pt of share@5px in Google and loses ~8% of width in the LibreOffice proxy a regression? Measured on 12
> documents in Google, the answer is yes, and not for the LibreOffice reason. The rename does not fix the
> five documents it was aimed at — it converts `60_text_column_right_edge` into `53_embedded_faces` and they
> stay 41/42 — and it costs a check on 7 documents that pass today. The mechanism is in the instrument's own
> comment (`verify_google.py:2171`): the .docx side of check 53 is not bucketed, so a declared family is
> taken for what it says. Three of the seven regressions are pixel-identical renders that lost a check
> anyway. That closes the whole face-rename family and parks 60 with numbers.
>
> **Attempt 2 — 18_displacement, two documents measured clean, and the mechanism is not the one four previous arms were testing.** The
> control's 28 out-of-tolerance runs on `table-with-no-header-row` are the running footer (3.99 pt against a
> 2.24 pt tolerance) and the four lowest table rows (2.68–3.18 against 2.59) — the drift accumulates down the
> table because ten rows declared at 370 tw lay 18.98 pt against a page that draws a uniform 18.40. Charging
> the lower 365-tw rung to four of the ten tall rows: 47/47, `n_out` 28 → 0, and the independent ink metric
> moves 94.31 → 98.03 at 5 px and 59.66 → 67.97 at 1 px. The page moved, not just the number.
> `320_balance_sheet_statutory` is the same shape on two tables and it went clean too: 280 → 270 tw on the
> first table, the second table's five `atLeast` rows at `exact` 250 and then `exact` 240 — `n_out` 54 → 11 →
> 7 → 0, 47/47, and `share@5px` 91.08 → 99.58. A third document, `bus-timetable-station-left-times-right`,
> measured at 155 of 177 runs out with the same ramp, confirms the class rather than the document.
>
> **What stopped it being a kept change.** The arm is an XML edit on a built .docx. To land it the engine has
> to bound the cumulative row excess itself, and that is a corpus-wide change: every table in 244 documents
> would move, and non-negotiable 3 requires a full regression pass before it can be committed. The rule is
> written down precisely in `FINDINGS/18-PITCH-DRIFT-BOUNDED-AND-ONE-DOCUMENT-MEASURED-CLEAN-04DEC-fixer.md`
> and in HANDOFF.md, with the exact arm and the exact commands, so the next run implements rather than
> re-derives.
>
> **One instrument defect found and fixed in the record.** RUN.json and ROUND.json carried the claim start as
> 05:36 while TIMELINE.jsonl records the claim at 04:59:27; the run window was therefore 37 minutes short and
> the report counted 1 attempt over a run that made 2. Both files were aligned to the TIMELINE claim, which
> is the record written at the moment the slot was taken. The report's self-check is clean on that field now.
>
> Accounts share 13% of their significant words - a different account (the cut is 50%).

Accounts share 26% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **3.0 h ago** |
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
| Slot window | 08:25 → running · 20 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 46 |
| Longest silence | **10.1 min** — from 08:30:36, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `#####` |
| build - compiling the engine | **1 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `###########` |
| other - not attributed to a tool | **3 min** | `####` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `armc: recording HEAD Google rows for 3 probe docs, then applying patch`
- `armc: engine built with cell-fill disabled, probing 362_price_list_dense in Google`
- `armc: 362 REGRESSED 42/42 -> 41/42 in Google; probing 16_right and 74`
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

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## What this run leaves on disk

| file | what it holds |
|:--|:--|
| `FINDINGS/ARMC-REFUTED-IN-GOOGLE-TWO-CLEAN-DOCUMENTS-REGRESS-04DEC-fixer.md` | Arm C refuted in Google, with the three-probe table and the control |
| `FINDINGS/18-ARMB-BOUNDED-RUNG-REPRODUCED-AND-THE-ENGINE-RULE-04DEC-fixer.md` | Arm B reproduced, the emitted trHeight sequence, the rule and its five guard conditions |
| `FINDINGS/armcA-01-TXT-LEG-SCOPE-AND-ORDERSTAMPS-04DEC-agentA.md` | agent A: the txt leg fingerprints all 11 engine files; a file-level exclusion is unsafe because `orderStamps` was measured to move .txt files |
| `FINDINGS/armcB-01-GOOGLE-CENSUS-OF-ARMC-04DEC-agentB.md` | agent B: of Arm C's 23 claimed share5-0.00 documents, 7 are already clean, 13 are two or more checks away, 3 are one check away |

Pending went from 6 to 4: the two debt-paydown findings now say what Google measured and must not be
landed. The two that remain are the 18_displacement construct findings, and this run's second attempt
is the reproduction and the guard conditions for the first of them.
