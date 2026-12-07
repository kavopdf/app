# P2W Fixer - Run Report

**07 Dec 2026 · slot 08:58 → 12:13 IST · 3h 15m**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **64** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 31 documents |
| 3 or more | 107 documents |

## Progress

| Check-instances passing | **9651** of 10283 (93.9%) on 236 documents |
| Check-instances still failing | **632** |
| Kept attempts vs documents clean | **6** classes with a kept attempt, **64** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 64 were scored on the full 47-check set; the other 50 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **64** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (63 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> The patch was in hand and it applied cleanly. It did not land because it costs two documents, and
> that is a measurement, not a judgement.
>
> `FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch` guards the 27 Nov rung
> (`ROW_RUNG_UNDER_TW`, DocxWriter:7085) so the row is shortened only where the shortening moves the
> height Google will lay. I built it, and two conditional variants of it, and measured each against HEAD
> on 15 probe documents with p2w.py's own measure_doc() - one document at a time through ConvertOne, so
> the score is the document's and not its batch's. The harness reproduced RANKING.csv to the digit on
> HEAD before I used it.
>
> All three forms take table-with-no-header-row from 46.58 to 34-36 and eight other documents with it.
> All three also push table-inside-two-column-page 30.72 -> 36.86 or very-long-single-column-table
> 38.84 -> 40-41. The rung is load-bearing on those two: it is a per-document calibration being applied
> corpus-wide, and no guard written in terms of Google's 0.75 pt staircase separates the rows where it
> is right from the rows where it is pure shrink.
>
> The corpus rule refused all three. regress.py --check and the txt gate both PASS with any of them in
> the tree - the gate does not re-measure the .docx leg on a changed engine, so it would have let a
> two-document regression land silently. The refusal came from the measurement, not from the gate.
>
> What would land it: a Google verdict on those two documents (gverify.py --lo), because both are
> LibreOffice rises with no Google measurement behind them, and Google is the truth.

## The txt

| | |
|:--|:--|
| Measured | **3.1 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `ExplA-01` | patch landing map: 131 .patch files triaged against  | 10:20 | - | - |
| `ExplA-02` | regression suspect map: 88 engine commits since 14 N | 10:20 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 08:58 → 12:13 · 3h 15m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 33 |
| Longest silence | **110.2 min** — from 10:22:39, after `lastmessage.py: checking a tool's output` |
| Silences over 2 min | 5 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **8 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **2h 12m** | `####################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 65 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*


## Patches in hand, and which one landed

**`FINDINGS/18-FOOT-RUNG-BOUNDED-04DEC.patch` was in hand and did not land.** Written, compiled and
Google-measured on 04 Dec at **47/47** on `table-with-no-header-row`, blocked only by an unfinished
re-score of 11 slow multi-page documents - a slot, not a bug. This run picked it up first.

`git apply --check` fails at `DocxWriter.java:52`, and the reason is supersession, not drift:
**`89263eab` (4 Dec) landed the same lever five days later** - the forward excess walk at
`DocxWriter.java:7160-7172` (`ROW_EXCESS_BUDGET_TW = 120`, `ROW_RUNG_DOWN_TW = 5`,
`ROW_EXCESS_MIN_ROWS = 4`). The 04 Dec finding's control arm no longer exists. The rule was therefore
re-implemented against HEAD's row loop, in two arms.

**Arm 1 - replace the forward walk with the foot walk.**

| document | HEAD share5 | arm 1 | delta |
|:--|--:|--:|--:|
| very-long-single-column-table | 38.84 | **41.14** | **+2.30** |
| table-with-no-header-row | 46.58 | 47.29 | +0.71 |
| balance-sheet-and-profit-loss | 36.69 | 36.69 | 0.00 |
| table-across-page-break-repeated-header | 33.52 | 33.52 | 0.00 |

41.14 is the **pre-`89263eab`** value for `very-long-single-column-table`: removing the forward walk
gives back the 2.30 it had bought. Refused - two documents worse, two neutral.

**Arm 2 - keep the forward walk, add the foot charge only where it did not already spend a rung.**

| document | HEAD share5 | arm 2 | delta |
|:--|--:|--:|--:|
| very-long-single-column-table | 38.84 | 38.84 | 0.00 |
| table-with-no-header-row | 46.58 | 46.58 | 0.00 |
| balance-sheet-and-profit-loss | 36.69 | 36.69 | 0.00 |
| table-across-page-break-repeated-header | 33.52 | 33.52 | 0.00 |

Four documents, four identical scores. The foot predicate selects a **subset** of the rows the forward
walk has already charged, so it is inert. Refused - a change that moves no document is not a fix.

**`FINDINGS/ROW-RUNG-ONE-BUCKET-PREDICATE-06DEC-agent.patch` was in hand and was not retried:** already
measured to fire on **no row at all**.

## What this run knows that it did not

1. The 04 Dec foot-rung patch is **not transferable** - its control arm was removed by `89263eab`.
2. The forward excess walk is worth **2.30 share5** on `very-long-single-column-table`.
3. Foot-bounded and head-walked excess are the **same predicate** on this corpus, not two levers.
4. `regression/row-rung-zero-arm` is now **3/3 without closing - SKIPPED**, with `18_displacement` and
   `row-rung-one-bucket` already at 3/3. The row-rung line is closed as a line of work.
5. The cheapest unfinished work is not a regression row. It is the four `[page-count]` rows already
   visually right:

| document | source pages | rendered pages | share5 |
|:--|--:|--:|--:|
| 60_page_border | 1 | 4 | 0.06 |
| 401_trifold_brochure | 1 | 2 | 0.03 |
| 350_question_paper | 1 | 4 | 0.11 |
| 05_round_company_seal_curved_text | 1 | 4 | 0.19 |

`60_page_border` and `05_round_company_seal_curved_text` spill the same way: the page draws a curved
seal as 43 single characters on one 80 x 85 pt arc, and `para()` writes **one paragraph per character** -
43 line heights where the page drew one arc. The engine already recognises the construct (`b.ring`); it
is a flow-charging bug, not a reflow, and it is the next run's target.

`FINDINGS/FOOT-RUNG-DOES-NOT-TRANSFER-TO-HEAD-07DEC-fixer.md` carries both arms, the measurement
tables and the reproduce commands.

