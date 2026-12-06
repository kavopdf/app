# Fixer report - 2026-12-06 04:24

```
# P2W Fixer - Run Report

**06 Dec 2026 · slot 04:24 → 04:59 IST · 35 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **9671** of 10283 (94.0%) on 236 documents |
| Check-instances still failing | **612** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - .txt age: measured 6.8 h ago vs nothing re-measures it on a schedule; subagents: 2 deployed vs no FINDINGS filename carries gateA-01, gateB-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  221 clean of 241 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  231 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (49 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> The queue handed to this slot was one session out of date, and checking that cost the first quarter
> of the run. Both of its first items are already in HEAD.
>
> **Queue item 1, the column fix, does not apply because it already landed.** `git apply --check` on
> `FINDINGS/TXT-COLUMN-REORDER-FIXED-05DEC-agent.patch` fails at `TxtWriter.java:517`. The change is in
> the tree at `627669db` "txt: two-column reorder, with a third-column guard (landed)", and all five
> parts are present: gutter needs lines on both sides, the 10% gap threshold, G547's modal edge, G566's
> prose test, the `rightLines < 10` floor. The fuller 184-line version was measured across the corpus
> on 05 Dec and refused - 0 improved, 10 regressed (`ATTEMPTS.json`, 21:30). Re-measured today by
> converting both target documents at HEAD: journal-2col-with-footnotes gives 9,0,9,9,9,0,9,9,9,9,9,9
> and 66_two_col_footnotes_bottom gives 10,10,0,0,10,0,10,10,10,10. No 57 anywhere.
>
> **Queue item 3, the drawn marks, already landed too.** `8c2eef47`. Re-measured, not assumed:
> `391_survey_questionnaire_grid` writes 8 `X`, one per ticked box, each on its own row and in its own
> answer column, 8 answers out of 24 boxes.
>
> So the run took the largest open structure bucket instead: **t15_page_width, 22 of the 33 failing
> documents** (`t16_columns` 7, `t17_token_split` 5, `t18_structure` 2).
>
> **Attempt 1 - bound the paragraph line at the page width, wrapping exactly as `appendTable` already
> does.** Built, converted all 22. t15 fixed 17 of 22, none newly failing. Refused on row integrity:
> `rows_intact` fell on 6 of 8 sampled documents - journal 44->40 of 57, 59_landscape 28->19 of 28,
> 18_centred 22->13 of 22, 312 46->39 of 49, Prakashan 381->356 of 471. Wrapping an over-wide row
> splits it, and rows_intact is the metric this leg is charged on.
>
> **Attempt 2, a different mechanism - never split a line, bound only the indent.** `appendPara` clamps
> `pad` to `PAGE_COLS - len` before the row test, so the text never moves and no line is split. t15
> fixed 7, none newly failing, `rows_intact` identical on 10 of 10. Refused on cell placement:
> `364_event_ticket` pushed 0->10 and pushed_bad 0->5, reproduced twice against an unchanged before.
> One document worse on a check is still worse. Tree reverted clean; both attempts are recorded in
> `ATTEMPTS.json` under `TXT_PAGE_WIDTH`.
>
> **What the two attempts prove, which is the point of spending them.** The remaining 15 are not an
> overflow, they are a ruler disagreement. `documentCharWidth` returns the 1.0 pt floor for OCR
> documents: the entire model of `041122-Account_Opening_Form` carries one font size, 2 pt, so a 595 pt
> page becomes 596 columns, line 668 is 596 characters and its first 400 are spaces - MAX_INDENT
> saturating, not a position. No per-line bound can see an overflow the ruler says is not there. The
> fix is upstream in the size the model reports for OCR text, and it moves the .docx too, so it is not
> a `.txt`-leg change and it was not attempted here.

### The run before this one said

> The gate refused every `.docx` commit, and **both refusals were instrument defects, not engine
> defects**. That is why there is no attempt: a fix built this run could not have been committed, and
> the two things standing in the way were measurable and closeable inside the slot.
>
>
> The pre-commit gate refused five `w:before-any` rises: policy-2col-spanning-section-heading 69 -> 130,
> legal-lineno-table-04 57 -> 80, gst-invoice-horizontal-rules-only 34 -> 38, delivery-challan 80 -> 82,
> property-tax-receipt 115 -> 117.
>
> Attribution, measured:
>
> * **No engine commit** between the mark's commit `b27469b4` (05 Dec 20:02 UTC) and HEAD.
> * The engine in the tree, converted **twice** from the same PDF, emits **130 both times**, with a
> byte-identical `word/document.xml` (117,641 bytes) and the same `.docx` size as the cache.
> * The mark says 69.
>
> So the mark's numbers came from a corpus that still held the previous engine's documents - the mixed
> store `56a8a910` measured on the score table the same night (63 of 243 rows on the old engine's key).
> `google_safe.py` now writes its engine into the mark and prints `ENGINE MOVED` when the mark's engine
> is not the tree's; the ratchet is unchanged and raising it still needs `--reason`. The mark was
> re-stamped with that reason on the record.
>
>
> `measure_gate.py` said **NOT READY**: `RANKING.csv measured on docx engine 60d238854f23f0d5, tree
> ebbffd9f8191d9ca`. That stamp was written at 21:58 UTC by the run that measured the below-baseline
> charge patch, which was **never landed** - so the table described HEAD plus a patch that no longer
> existed. `regress.py --check` cannot catch this by design: `scope.py` classified the tree as a `.txt`
> change, and a format proved immovable is not stamp-checked.
>
> Closed by measuring, not by stamping: `score-slice.py` x 6 slices, **243/243 scored on
> `ebbffd9f8191d9ca`**, `rank.py` published, `regress.py --stamp --only docx`, `measure_gate.py` ->
> **READY - every document measured**.
>
>
> | | mixed-engine table | measured on `ebbffd9f` |
> |:--|--:|--:|
> | Documents compared | 243 | **243** |
> | Worse than 15 Nov | 84 | **84** |
> | Better | 52 | **56** |
> | Unchanged | 107 | **103** |
> | Mean share5 | 7.6548 | **7.6515** |
>
> The mixed table was **not** distorted: the mean moved -0.0033 pt, the regression count did not move,
> and four documents the mixed table had as unchanged are better. The 84 regressions are real at this
> engine, and `table-with-no-header-row` (+45.97) is still the worst of them.

Accounts share 10% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **6.8 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **231** (94.7%) |
| Failing at least one check | **13** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 9 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `gateA-01` | attribute the +51 w:drawing / +44 w:before-any / +9  | 04:59 | - | - |
| `gateB-01` | which engine produced GOOGLE-SAFE-MARK.json, and is  | 04:59 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 04:24 → 04:59 · 35 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 159 |
| Longest silence | **2.4 min** — from 04:50:19, after `p2w.py: scoring bank-statement-5-pages (12 in this pass)` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `################` |
| other - not attributed to a tool | **6 min** | `####` |

The unattributed row is 17 distinct beat(s) that matched no phase. They said:

- `gate: determinism test on policy-2col`
- `gate: score table stale - checking score-slice`
- `score: slice 1 of ~11, re-measuring docx corpus on ebbffd9f`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 104 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
