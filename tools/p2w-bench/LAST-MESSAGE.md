# P2W Fixer - Run Report

**04 Dec 2026 · slot 06:02 → running IST · 56 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **9629** of 10285 (93.6%) on 236 documents |
| Check-instances still failing | **656** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **7** of those 60 were scored on the full 47-check set; the other 53 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries txt_B-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **60** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - the pending list is empty, so this is a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 06:58 | **lead** | 1/None | foot-rung rule implemented in DocxWriter and measured 47/47 in Google on the engine's own build (table-with-no-header-row 46/47 -> 47/47, content hash ce573050 = arm C); NOT committed because rank.py |

## Why nothing moved, in this run's own words

> > One engine rule was written, compiled and measured 47/47 in Google this run, and it is a patch rather
> > than a commit for one reason: the re-score that the gate needs did not finish. That is the whole story.
> >
> > **Attempt 1 — the carry-over, turned into code.** The previous run left an arm as a hand edit on a built
> > .docx and said the next run should implement it. It could not be implemented as written: "charge the
> > lower rung once the accumulated excess crosses the bound" charges 8 of the 10 tall rows, and that is the
> > previous run's own refuted arm A (28 -> 64 runs out). Five arms measured in Google this slot settle the
> > shape — charging the last 2, 3, 4 or 5 of the tall rows gives 47/47; charging 8 or all 10 gives 46/47. The
> > excess is bounded at the FOOT of the table, so the count is small, not large.
> >
> > Instrumenting the row loop showed why the previous description could not be implemented directly: the
> > writer holds 360/380 tw, not 350/370 — the 350/370 in the finding is what survives the existing
> > `ROW_RUNG_UNDER_TW = 10` charge, which fires on all 26 rows. The rule therefore walks up from the foot,
> > charges 5 tw to each tall row passed (a row whose declared pitch exceeds the table's modal pitch), and
> > stops when those rows' excess reaches 30 tw. On this document that charges rows 24 and 22 — measured
> > 47/47, and the engine's own build carries the same content hash as that hand arm (`ce573050`).
> >
> > **What stopped it being a kept change.** Not the rule and not a regression: `regress.py --check` says
> > "docx: no document got worse, and no new one joined the debt" on the rebuilt corpus. `rank.py` refuses to
> > publish a table measured on 232 of 243, so the stamp cannot be written and the hook will not let the
> > commit land. Six `score-slice.py` passes measured 48, 45, 49, 48, 42 and then 0 documents; the last 11 are
> > every multi-page document in the corpus, and three of them are long tables — the documents most exposed to
> > a row-height rule. Committing on 232 of 243 would be the unmeasured pass the gate exists to refuse, so
> > the change is a patch in `FINDINGS/` with the exact sequence, not a commit.
> >
> > **Blast radius, measured rather than hoped.** 8 of the 232 scored documents moved at all on the
> > LibreOffice pixel metric: 5 up, 3 down, every one inside +/-1.4 `share5`. The target itself moves down
> > 0.19 there while gaining a check in Google — recorded, not argued away, because Google is the truth and
> > the proxy is not.
> >
> > **Two agents, both landed with files.** One wrote an independent engine variant and found the wall this
> > run then walked around: the writer emits `w:hRule="atLeast"` on content tables, so the "only charge rows
> > the engine emits exact" guard from the previous run's finding is unsatisfiable at the only site that has
> > the alternation. The other took the .txt half and found that 11 of the 13 `t01_word_accuracy` failures are
> > present-but-short (7 Indic, 4 equation), that `TxtWriter.java:118` cannot delete a non-ASCII codepoint, and
> > that 12 of those 13 documents are missing from `CAUSES-TXT.json` altogether — the store covers 214
> > documents and the failing ones are not in it.

### The run before this one said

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

Accounts share 23% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **1.3 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-01` | write the bounded-foot engine patch against DocxWrit | 06:59 | - | - |
| `txt_B-01` | root-cause t01_word_accuracy from the stored txt tab | 06:59 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 06:02 → running · 56 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 184 |
| Longest silence | **10.5 min** — from 06:02:36, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **13 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **35 min** | `##############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **7 min** | `###` |

The unattributed row is 8 distinct beat(s) that matched no phase. They said:

- `corpus built; running regress --check`
- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 195 to go`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 1 item(s) you can close - run pending.py and take them in its order before the class below. 18_displacement is a MEASURED construct now, not a mystery. On table-with-no-header-row the failing runs are the running footer (3.99 pt against a 2.24 tolerance) and the four lowest table rows (2.68-3.18 against 2.59), because ten rows declared at 370 tw lay 18.98 pt against a page that draws 18.40 and the excess ACCUMULATES down the table. Charging the lower 365-tw rung to four of the ten tall rows takes it 46/47 -> 47/47 in Google: n_out 28 -> 0, share@5px 94.31 -> 98.03 on the independent ink metric. Implement that as an engine rule - BOUND the cumulative excess, do not shift it: when a table's declared heights alternate across 8 or more rows and the accumulated excess over the page's own row edges passes about 1.5 pt, charge the lower rung to the next tall row. 320_balance_sheet_statutory went clean too, on the same construct: first table 280 -> 270 tw, its second table's five atLeast rows at exact 250 and then exact 240 - n_out 54 -> 11 -> 7 -> 0, 47/47, share@5px 91.08 -> 99.58. NOTE: w:hRule decides whether a row moves at all - atLeast makes the declared value a floor, so the rule must only touch rows the engine emits exact (FINDINGS/18rule-01-SUBAGENT-HAS-NO-CORPUS-AND-THE-HRULE-CAVEAT-04DEC-agent.md). 60 is CLOSED - the face rename is a regression (0 documents gain, 7 lose; check 53 reads the declared name, not the render) - do not reopen it. Arms, numbers and the exact repro: FINDINGS/18-PITCH-DRIFT-BOUNDED-AND-ONE-DOCUMENT-MEASURED-CLEAN-04DEC-fixer.md

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## Next run

APPLY THE PATCH FIRST: `git apply FINDINGS/18-FOOT-RUNG-BOUNDED-04DEC.patch` - 59 lines, it compiles, and it is measured 47/47 in Google on its own build. Then `corpus-slice.py --budget 250 -j 4` twice (prints DONE and writes the stamp), then `score-slice.py --budget 250` until `remaining 0`. The 11 documents that would not score in this slot are `041122-Account_Opening_Form`, `324_loan_amortisation_schedule`, `412_page_labels_roman`, `602_bookmarked_annual_report`, `Account_Opening_Form_Fillable_filled`, `Prakashan_Print_Fidelity_Handbook`, `bank-statement-5-pages`, `gst-invoice-multipage-item-table`, `landscape-page-inside-portrait-document`, `table-across-page-break-repeated-header`, `very-long-single-column-table` - all multi-page, three of them long tables, so score them FIRST and read their rows before ranking. Then `rank.py`, `regress.py --stamp --only docx`, `regress.py --check`, and commit. Of the 232 that did score, 8 moved on the LibreOffice metric (5 up, 3 down, all inside +/-1.4 share5) and `regress.py --check` already says no document got worse on the rebuilt corpus. SECOND PRIZE, untouched this run: `FINDINGS/txt-t01-INSTRUMENT-ASYMMETRY-AND-THE-CENSUS-04DEC-agent.md` - 11 of the 13 t01 failures are present-but-short (7 Indic, 4 equation), `TxtWriter.java:118` cannot delete a non-ASCII codepoint, and 12 of the 13 are absent from `CAUSES-TXT.json`. The query that settles engine-vs-instrument is `Counter(src) - Counter(txt)` per document.
