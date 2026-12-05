# Fixer report - 2026-12-05 08:24

```
# P2W Fixer - Run Report

**05 Dec 2026 · slot 08:24 → running IST · 28 min**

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

| Check-instances passing | **8890** of 9432 (94.3%) on 217 documents |
| Check-instances still failing | **542** |
| Kept attempts vs documents clean | **8** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 14.5 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 08:24 vs TIMELINE.jsonl records the claim at 06:02, so the window was reset and the duration is short |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **67** of the **217** re-measured on this engine - **19** of the 236 scored are still on an older engine, and **4** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 19 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (56 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> The rung was already refuted, and the real defect is not the rung.
>
> `ROW_RUNG_UNDER_TW = 0` was the plan on arrival: the 05DEC finding root-caused
> `table-across-page-break-repeated-header` to a 0.5 pt-per-row debit on that one line, and its own
> LibreOffice build with the constant zeroed reproduced the pre-regression build `8fb4f503~1` exactly
> (+0.51 flat, residual 0.91). That is the strongest safety story available for a change to that line.
>
> It is already measured, and it fails: `FINDINGS/18prize-01-18-DISPLACEMENT-PRIZE-CENSUS-28NOV-agent.md`
> ran `ROW_RUNG_UNDER_TW = 0` on the full corpus **in Google** — 4 better, 63 worse,
> `price-list-2col-dense-right-aligned` 2.69 -> 27.89 — and `18D-CENSUS-19-AND-THE-GAP-LAW-AGENT-28NOV.md`
> and `61rank-02-SIXTY-ONE-LOSSES-RANKED-BY-CHECK-28NOV-agent.md` record it closed. Reading that first
> cost ten minutes and saved the slot a 33-minute corpus pass that could only have re-derived 4/63.
>
> Then the document itself was probed in Google, and it is not a rung defect at all. Page 2's whole body
> sits **-52.12 pt flat** on every row — page header, subtitle and table together, the header landing at
> y = -9.32, above the top edge of the page. Page 1 is -2.87. A 0.5 pt debit over 21 rows is 10.5 pt;
> the render is out by 52, and it does not grow down the table. LibreOffice showed the drift shape and
> Google shows a block shift, which is the one thing the proxy cannot be trusted for.
>
> So the honest position is: the mechanism is now measured on the renderer the user opens, and it points
> at page 2's margin or its break, not at the row loop. No fix was built because there were not the
> minutes — see the cost line in the report — and a guess at the margin without a build would have been
> an unmeasured change, which the charter puts in FINDINGS/ anyway.

## The txt

| | |
|:--|:--|
| Measured | **14.5 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **219** (92.8%) |
| Failing at least one check | **17** |
| Moved since the last commit | **1** improved, 0 worse |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 08:24 → running · 28 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 8 |
| Longest silence | **3.2 min** — from 08:43:34, after `OCR the 8 image-only scans so the txt half can score them` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **2 min** | `####` |
| report - the report and the chain | **9 min** | `################` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 110 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
