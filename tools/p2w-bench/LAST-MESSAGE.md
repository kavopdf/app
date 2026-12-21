# P2W Fixer - Run Report

**21 Dec 2026 · slot 19:30 → running IST · 29 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 8 row(s) still carrying an older engine |
| Clean on an engine that is not in the tree | **8** - not counted above, and not this engine's number |
| **Documents clean in LibreOffice** | **63** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 126 documents |

## Progress

| Check-instances passing | **9413** of 10262 (91.7%) on 235 documents |
| Check-instances still failing | **849** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - gverify engines: 2 engines over the 9 row(s) that are not this tree's document: 52aee07e3fb0f26f=8, bd92cc904b0c3beb=1 vs those rows are a sum across builds; 235 row(s) are the tree's document (235 by the byte proof, the rest on the engine stamp because the document is not built on this pod) |
| Restamp proof | 155 restamped row(s): 155 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:19 (78 h ago); gate watermark: 25 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **235** re-measured on this engine - **9** of the 244 scored are still on an older engine, and **8** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 9 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:57 | **reverted** | 8/61 | rowgap arm flipped on by default (rowgap.py enabled() 0->1): 61 of 244 documents' document.xml move. Measured on the LibreOffice leg, same build, flag off vs on, one measure1 run per document per arm: 8 BETTER, 28 identical, 25 WORSE - 41_coloured_headings_white_bg share5 19.72->48.33, 50_invoice_co |

## Why nothing moved, in this run's own words

> Nothing moved in the clean count because the one change this run built and measured made 25
> documents worse, and the hard rule in OWNERSHIP 4d does not trade one document against another.
>
> The change was the pipeline's own live lead. `18_displacement` fails 217 of 244 documents and 47 fail
> nothing else, so it is worth more than every other class combined; `rowgap.py` was committed dormant
> with a measured win on `362_price_list_dense` and a sentence saying the only thing between it and a
> landing was a full-corpus measurement. This run did that measurement. On the LibreOffice leg, same
> build, flag off versus on, 61 documents moved: 8 better, 28 identical, 25 worse, and the worst are
> not marginal - `50_invoice_coloured_total_row` max 3.36 -> 119.52 pt. The arm's neutrality claim came
> from a 14-document panel that happened to hold the eight documents it helps.
>
> That is a real answer to a question the pipeline has carried for weeks, and it closes a route rather
> than a document. It is recorded as attempt 34 of `18_displacement` and the class is now SKIPPED.
>
> The second reason nothing moved is larger than the first and is the reason this run did not try a
> second engine change. With the arm switched on in the tree, `regress.py --check` printed PASS and
> named not one of the 25 documents the measurement proves got worse. The gate compares the stored
> verdicts against HEAD's copy of the same stores and never re-measures the tree, so a change that has
> not been written into the stores is compared against itself. The Google leg already refuses in this
> situation - the file records the 30 Nov run that PASSed while 30 new failing check-instances arrived
> - but the docx leg has no such clause.
>
> So every engine attempt this pipeline makes lands or falls on a gate that cannot see it. Landing a
> sixth engine change on top of that would have made the numbers wronger, not the documents better.
> The fix is written up, narrow and unapplied, in
> FINDINGS/21DEC-THE-ROWGAP-ARM-WORSENS-25-DOCUMENTS-AND-THE-GATE-PASSED-IT-21DEC-relay.md, and it is
> the first thing the next run should do.

### The run before this one said

> **Stage B, and both refusal counts are zero: Google 0 of 244 refused, LibreOffice 0 of 244 refused.**
> So the pending list is the work. This run took row 1 and measured it to a decision.
>
> **Row 1 `regression:351_omr_answer_sheet`, attempt 5 of 5 - recorded `reverted`.** The cell-growth arm
> (`PATCHES/19DEC-CELL-GROWTH-OVER-THE-DECLARED-LINE`) was rebuilt on `bd92cc904`, the corpus converted
> on it, and six documents measured in Google through Drive (`gcheck.py`, release
> `fix21dec-cellgrowth-armb`, suffix `armb21dec`). It takes the invented 1830 twips of cell line-excess
> charge out of a table both renderers lay at the declared pitch, and it does what it claims:
> `351_omr_answer_sheet` worst displacement **85.4 -> 15.1 pt** and LibreOffice **41/42 -> 42/42**.
> It also makes five documents worse - `314` 69->70, `325` 80->81, `326` 72->73, `333` 112->113,
> `381` 63->64 runs outside the 4-run budget, and on `326` three runs move 25.62 -> 38.07 pt. Nothing
> becomes clean in Google. **No document gets worse** is the rule, so the engine is reverted, the corpus
> reconverted at `bd92cc904`, and the row is closed at 5 of 5 with the measurement in
> `FINDINGS/21DEC-THE-CELL-GROWTH-ARM-IS-70PT-BETTER-ON-ONE-AND-WORSE-ON-FIVE-21DEC-relay.md`.
>
> **Why the previous run thought it was free, and what changed.** The last report said of those five
> documents *"not one check lost or gained"*. That was true and blind: `18_displacement` passes only when
> **every** run is inside the budget, so a document already failing it keeps its count however much
> fidelity it loses - and the same blindness hid the arm's 70 pt gain on the other side. `regress.py` now
> reads the two numbers the records already carry. New clause `displacement_worse()`: a document whose
> Google `n_out` rose is refused unless its failing-check count fell in the same change. Tested both
> ways in this run - **REFUSED** on the arm, naming all five with both numbers; **PASS** at HEAD, no
> false refusal. Landed as `b3dd09c7f`.
>
> **The LibreOffice half is now honest.** The matrix read *"measured on a252139c6eb989ca, tree now
> bd92cc904b0c3beb - 229 of 244 pairs not on this engine"* under a table that claims one instrument. Both
> halves now read 244 of 244 pairs on the tree engine. This run restamped the 229 itself (25 + 80 + 124,
> 0 failed) and dropped its own commit when it found a concurrent run had already landed the same state -
> the record is on main either way, and `BLOCKERS.md` carries the coordination rule the next run needs.
>
>
> Row 1 did not close, and every step of the way is measured rather than argued. `18_displacement` on
> `351_omr_answer_sheet` is caused by 1830 twips of invented cell growth that the engine charges for a
> table both renderers lay at the declared pitch. Bounding that charge by the declared box moves the
> signature block from 100.5 pt high to 1.8 pt from the source in LibreOffice, and in Google takes the
> worst displacement from 85.4 pt to 15.1 pt - but it flips no check, and it costs five documents one
> `w:before-any` each. Those five were measured in Google before and after: 44/47, 46/47, 44/47, 45/47,
> 45/47, identical both sides, not one check lost or gained. So the rise is bookkeeping, exactly as
> `google_safe.py`'s docstring says - and the arm still does not earn a mark, because nothing becomes
> clean. A fourth arm, `p2w.pitchinline=1`, was refuted on the bytes: the digits move from 0.5 pt out to
> 1.7 pt out and the footer does not move at all. The next run has the patch, the five names, both
> Google measurements, and the one term that is left.
>
>
> Row 1 did not close because the fix it needs cannot land yet, and that is measured rather than
> argued. `18_displacement` on `351_omr_answer_sheet` is caused by 1830 twips of invented cell growth
> that the engine charges for a table both renderers lay at the declared pitch; bounding that charge by
> the declared box moves the signature block from 100.5 pt high to 1.8 pt from the source in
> LibreOffice, and Google agrees on the direction. The arm was built, measured on both renderers and
> refused by the gate: five documents each gain one `w:before-any`. That rise was checked against a
> stale mark by rebuilding the corpus at HEAD and re-scanning, and it is the change's own, so the
> no-regression rule is right to refuse it. The next run has the patch, the five document names, and
> the one measurement that decides whether the rise is bookkeeping or a real loss.
>
>
> **This pass is the relay, and it found the slot alive.** It took nothing, released nothing and changed
> nothing, because STEP 0 of its brief says a slot whose heartbeat is inside `CLAIM_STALE_MIN` belongs to
> the run that holds it. Read from origin, not remembered: `fixer_started` 17:02 IST, `fixer_last_beat`
> 17:04 IST, and the holder's own commit on `main` at 17:16 IST - ten minutes before this pass looked. The
> beacon `refs/heads/beacon-fixer` carries the holder's `fixer_doing`: "phantom-claim fix landed
> (3d7d07f87); row 1 = 351_omr_answer_sheet, diagnosing the new 18_displacement". Twenty-two minutes of
> beat against a forty-five minute window is a working run, and two owners on one slot is the failure this
> relay exists to prevent.
>
> **The stage is B, and both refusal counts are zero.** Google refused 0 of 243 and LibreOffice refused 0
> of 244, so Stage A is clear - the user's first order, refusals to zero on both renderers, is met on the
> corpus as measured. Pending is 181, so the work is Stage B and Stage C is not reachable until that list
> empties. Of the 181: 152 are closeable by a patch, 29 have no verdict, and 0 are blocked on a Google
> page-count measurement.
>
> **Clean counts, Google first because Google is primary.** Google 21 of 244 pass every check offered;
> LibreOffice 70 of 244. The gap is the reason the LO number is never quoted alone.
>
> **No attempt, so nothing to diagnose in the engine.** A run that records an attempt it did not measure
> is the waste this pipeline keeps paying for, and a relay that fabricates one to look busy is worse. The
> next move on row 1 belongs to the run holding the slot, and its brief already names the probe: section
> 6b of `FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md`,
> the source anchor measured in both renderers rather than a charge function fitted to one.
>
>
> Row 1 is still open because the two defects on these pages trade against each other, and one of them
> is a page-count refusal in disguise.
>
> The duplicate is fixed and that is a real, if small, move: `Annexure-1` is written once instead of
> twice, the sliver cell no longer carries six 1 pt paragraphs of the text column, and
> `25_invisible_text` stops failing on the fillable form. It did not close the class because the
> column the text was duplicated INTO is still there - 456 twips of band between the form's right
> border (572.723) and the page frame (595.526) - and `62_table_columns`, `63_table_rows`,
> `66_table_cell_width` and `60_text_column_right_edge` are all judgements about that grid, not about
> the duplicate. Removing the column means clamping the table region to the form's own borders, which
> leaves a one-column grid that `buildTables` drops outright at `:9641 if (keep.size() < 2) continue;`
> - page 7 would become prose. That is a different change with a 24-document reach, and it was not
> measured today, so it was not made.
>
> The size defect is the other half: these pages write `1 Tf` with a `6.5 0 0 6.5 Tm`, so the type is
> drawn at 6.5 pt and reported as 1 pt, and `10_font_sizes` and `34a_span_size_match` fail on it.
> Attempt 5 measured the decoupling and it is a genuine improvement in the checks - 041122 goes 29 to
> 30 of 47 with both of those flipping to passing - and it is still not landable, because the
> LibreOffice page count goes 9 to 11. The geometry was held: `sizePt` fed the line box, the pitch,
> the row height, the page budget and the squeeze exactly as before, and only `w:sz` was written from
> the drawn size. The page count moved anyway. That is the finding worth having: the renderer takes
> the line box from `w:sz` and not from the `w:line` the writer emits, so where `spacing()` emits no
> line rule the line height is derived from the font size, and 6.5 pt of type in a 1 pt line is a
> taller line. Until the paragraph's line rule is pinned to the geometry size wherever `drawn != size`,
> every attempt on this class will buy two checks with a page-count refusal, and a page-count refusal
> is forbidden.
>
> So: one defect closed, one defect measured to its boundary, and the class stays open at 28 of 47 in
> LibreOffice and 24 of 47 in Google. The next attempt should pin the line rule first and measure
> `01_page_count` on `041122` before anything else - that check decides whether the attempt may exist.
>
>
>
>
> The change was right and it could not land, and both halves of that are measured.
>
> Row 1, `regression:Account_Opening_Form_Fillable_filled`, and its sibling `041122`. The engine
> takes a run's size from the `Tf` operand, which is the drawn size only when the text matrix does not
> scale it. A page writing `1 Tf` with a `6.5 0 0 6.5 Tm` draws 6.5 pt and reports 1.0, which is why
> both forms emitted 1442 runs at 1 pt. The drawn size is the text matrix's own vertical scale, checked
> against PyMuPDF on four documents: scaleY matched the span size exactly in every case, including the
> 6.565 that PyMuPDF calls 6.53 and the 16 on `411_nested_xobject_transforms` that `Tf` misses.
>
> It measured: both forms 99.02 -> 92.33 share@5, the emitted `w:sz` set became the source's own, and
> `10_font_sizes` and `34a_span_size_match` were fixed. `392`, `360` and `411` measured identical - the
> gate is the geometry, not a guess about documents, so the change is inert wherever the text matrix
> does not scale, which is 240 of 244.
>
> It could not land because it turns both documents into page-count refusals: 9 pages becomes 22-23
> against the source's 9, and the pair goes 27/47 -> 25/47. A refusal is the state Stage A forbids and
> this run opened with both counts at zero.
>
> The second leg is one page, not a model. `Annexure-1` / `FORM NO.60` is written as a three-column
> table, grid `[363, 10636, 456]` twips at `tblInd 456`, so the outer columns are 18.15 pt and 22.80 pt
> slivers outside the paper's own borders at x 40.95 and x 572.75 - and the row's heading is written
> into the right sliver as well as the wide column. Verified in the committed
> `benchmarks/gv-auto/Account_Opening_Form_Fillable_filled.docx`: row 1 carries the same 271-character
> heading in cell 1 and cell 2. At 1 pt that duplicate costs two pages; at the drawn 6.5 pt it costs
> twelve. That is the whole of 9 -> 23.
>
> So the next move is to kill the duplicate on its own, measure the page count on the pair, and only
> then re-apply the size. Two commits, not one.
>
> Two more things this run has to say about itself, because both are its own defects:
>
> * The attempt was recorded twice, at 14:41 and 14:44. The first `attempt.py` call was OOM-killed by
> the pod's 1607 MiB limit *after* it had written its row; the retry wrote it again. They are one
> attempt on one change, not two, and nothing here should be read as two.
> * `gverify.py --lo` renders the shared `/scratch/work/p2w/out`, which a second run on these same rows
> had rebuilt on its own engine. My "22 pages" is a reading of a directory I did not write; that
> run's 23 is the number measured on a corpus it built. The conclusion is the same either way, but
> the number in this run's attempt row is not mine to stand behind and the finding says so.
>
>
>
>
>
>
> Accounts share 4% of their significant words - a different account (the cut is 50%).
>
> Accounts share 20% of their significant words - a different account (the cut is 50%).
>
> Accounts share 8% of their significant words - a different account (the cut is 50%).
>
> Accounts share 11% of their significant words - a different account (the cut is 50%).
>
> Accounts share 14% of their significant words - a different account (the cut is 50%).

Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-21 19:31** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 19:30 → running · 29 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 39 |
| Longest silence | **9.5 min** — from 19:30:53, after `relay 19:10: slot recovered from a dead 18:18 claim, corpus rebuild + ` |
| Silences over 2 min | 4 |
| Time with no tool call | **22 min of 28 = 80%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **14 min** | `############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **2 min** | `##` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `heartbeat from a run that does not hold fixer: gverify: measuring final 1 document through Google`
- `fixer: dead claim cleared by a new claim - ran 18 min, last heartbeat`
- `relay 19:10: slot recovered from a dead 18:18 claim, corpus rebuild + pending row work`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 183. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 183 item(s) you can close - run pending.py and take them in its order before the class below. Row 1 regression:payslip-label-left-amount-right is at 3 of 5 attempts. DO NOT build a charge: this run measured that the band needs 1640 twips (82 pt) and the engine charges 3153 (157.65 pt), and 82 pt is the model's own flow error, not the renderer's growth. Build the SOURCE ANCHOR instead - before' = sourceY - flowY for the page's last flow paragraph, refusing rather than clamping when that would exceed the sheet. The single probe that decides it is in section 6b of FINDINGS/20DEC-ROW1-PAYSLIP-THE-FOOT-BAND-IS-82PT-HIGH-AND-THE-PAGE-HAS-ROOM-20DEC-relay.md: put the anchor's computed gap in the tree's docx and render it in BOTH renderers, recording each residual beside each renderer's (rendered table bottom - flow y). If they differ by the same ~23 pt the two table bottoms do, no charge function can ever close it and the arm must be reported as a renderer split, not fitted away. Also: -Dp2w.autoEm=1.10 is now CLOSED on the Google leg (38/42, med_dy 6.5 -> 7.1) - do not spend the 185-document page-count pass on it. pending.py now deepens a shallow clone itself; the queue is 194, not 243.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## Stage, and the two numbers that decide it

| | |
|---|---|
| **Stage** | **B - pending zero** |
| Google refused (page count) | **0** - none of the 235 rows comparable to this build is refused |
| LibreOffice refused (page count) | **0** of 244 |

Refusals are zero on both renderers, so no `[page-count]` row is takeable and the pending list is the
work. Stage A is finished and Stage C has not started.

**The two clean counts, Google first, never the LibreOffice one alone:** Google **21 of 244** pass
every check offered; LibreOffice **70 of 244**. On the engine in the tree that is Google **13** clean over those 235 rows
and LibreOffice **63 of 244** - the same corpus at two populations, and both are printed here because
quoting either alone is a number that does not describe the thing it is printed against.

## What this run did with the slot

| | |
|---|---|
| Patches in hand | **0** landed. 1 measured and reverted (the rowgap arm). No document's bytes changed. |
| Rows closed | **1** - `18_displacement`, closed by measurement at 34 attempts of 3, now SKIPPED |
| Attempts | **1** recorded: `18_displacement` attempt 34, `reverted`, 8 of 61 moved |
| Pending now | **183** (`pending.py`), of which 151 are closeable by a patch |
| Run duration | claimed 19:30, report 20:00 - **30 minutes** |
| Pipeline defects fixed | **2** - the stale charter (`charter.py --write`, self-check disagreements 2 -> 1) and the dead claim recovered from the 18:18 run |

**The slot was held by a dead run when this one started.** The 18:18 run claimed, made one attempt at
18:36, tried to release at 18:47, was refused by the 30-minute / 2-attempt gate, committed the message
`state: slot released` without touching `ROUND.json`, and stopped. This run recovered the claim through
`--claim-fixer`'s own dead-claim path once it aged past `CLAIM_STALE_MIN`.

**What remains.** Google is at 21 of 244 against a target of 243. 47 documents fail only
`18_displacement` and that route is now closed - it needs one that does not move a table's start gap.
The docx-leg gate hole is the first thing the next run should fix, because every engine attempt
depends on a gate that can see the change it is judging.
