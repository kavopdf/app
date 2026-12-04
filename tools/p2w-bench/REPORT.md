# Fixer report - 2026-12-04 06:22

```
# P2W Fixer - Run Report

**04 Dec 2026 · slot 06:22 → running IST · 47 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **9629** of 10285 (93.6%) on 236 documents |
| Check-instances still failing | **656** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **7** of those 60 were scored on the full 47-check set; the other 53 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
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
| Working on | `18_displacement` - taken from the pending list (1 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:08 | **lead** | 0/None | Excess bound implemented in the engine; table-with-no-header-row 47/47 in Google (control 46/47), but corpus ratchet refused on 4 rows (3 flat/better, 77_arabic max_pt 18.72->50.40), so nothing commit |

## Why nothing moved, in this run's own words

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

Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **1.4 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 06:22 → running · 47 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 192 |
| Longest silence | **3.9 min** — from 06:25:32, after `relay: locating trHeight in engine` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **6 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **14 min** | `#######` |

The unattributed row is 15 distinct beat(s) that matched no phase. They said:

- `relay: pod prep - corpus fetch`
- `relay: locating trHeight in engine`
- `relay: measuring table-with-no-header-row arm B in Google`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 2 item(s) you can close - run pending.py and take them in its order before the class below. 18_displacement is a MEASURED construct now, not a mystery. On table-with-no-header-row the failing runs are the running footer (3.99 pt against a 2.24 tolerance) and the four lowest table rows (2.68-3.18 against 2.59), because ten rows declared at 370 tw lay 18.98 pt against a page that draws 18.40 and the excess ACCUMULATES down the table. Charging the lower 365-tw rung to four of the ten tall rows takes it 46/47 -> 47/47 in Google: n_out 28 -> 0, share@5px 94.31 -> 98.03 on the independent ink metric. Implement that as an engine rule - BOUND the cumulative excess, do not shift it: when a table's declared heights alternate across 8 or more rows and the accumulated excess over the page's own row edges passes about 1.5 pt, charge the lower rung to the next tall row. 320_balance_sheet_statutory went clean too, on the same construct: first table 280 -> 270 tw, its second table's five atLeast rows at exact 250 and then exact 240 - n_out 54 -> 11 -> 7 -> 0, 47/47, share@5px 91.08 -> 99.58. NOTE: w:hRule decides whether a row moves at all - atLeast makes the declared value a floor, so the rule must only touch rows the engine emits exact (FINDINGS/18rule-01-SUBAGENT-HAS-NO-CORPUS-AND-THE-HRULE-CAVEAT-04DEC-agent.md). 60 is CLOSED - the face rename is a regression (0 documents gain, 7 lose; check 53 reads the declared name, not the render) - do not reopen it. Arms, numbers and the exact repro: FINDINGS/18-PITCH-DRIFT-BOUNDED-AND-ONE-DOCUMENT-MEASURED-CLEAN-04DEC-fixer.md

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
