# P2W Fixer - Run Report

**10 Dec 2026 · slot 16:21 → 17:02 IST · 41 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **10** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 111 documents |

## Progress

| Check-instances passing | **7478** of 8145 (91.8%) on 187 documents |
| Check-instances still failing | **667** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 10 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - kept change: 2 code commit(s) in this window, first: revert the tab-run size change: it fixes ten pag vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; subagents: 1 deployed vs no FINDINGS filename carries --ro-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **42** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.40%** — mean 6.71 → 14.66 |
| Regressions | **131** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **10** of the **187** re-measured on this engine - **0** of the 187 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 12 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **57** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 16:45 | **reverted** | 4/6 | A: cell-budget patch alone clears 2 of 6 sampled Google refusals; B: plus cell growth in the rewrite trigger clears 4 of 6; LO share5 worse on 5 docs (A) and 14 (B), worst 80_gstin 5.41->84.88, 76_dev |
| 17:01 | **reverted** | 0/5 | D: the cell-budget arm with FOOTER_SHAVE_MIN_TW raised to 4000 (made a flag). Refuted: the five documents the arm damages still change byte-for-byte, because the ladder charge - not the shave floor - |

## Why nothing moved, in this run's own words

> Both arms clear Google refusals and both destroy LibreOffice layout, and the gate is
> `no document gets worse` on the full corpus.
>
> A (the 13:58 cell-budget patch) clears 2 of 6 sampled refusals in Google through a real Drive round
> trip and moves 5 documents the wrong way on the LO leg, one by 35.83 points.
> B (A plus the table growth in the rewrite trigger) clears 4 of 6 and moves 14 the wrong way, worst
> 80_gstin_pan_cin_ifsc_table 5.41 -> 84.88 and 76_devanagari_table 8.10 -> 63.28.
>
> The reason is located, not guessed: the rewrite re-emits a page that ends inside a table, and those
> rows come back differently in LibreOffice. The guard that would make B landable is a rewrite guard of
> the same shape as the 10 Dec shave guard, and it has to be measured on all 244.

## The txt

| | |
|:--|:--|
| Measured | **39 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `--ro-01` | --role | 16:46 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 16:21 → 17:02 · 41 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 114 |
| Longest silence | **18.8 min** — from 16:25:35, after `landed the tab-run size fix; collecting Google results into the store` |
| Silences over 2 min | 5 |
| Time with no tool call | **30 min of 41 = 73%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **7 min** | `####` |
| fix - diagnose and change the engine | **21 min** | `#############` |
| measure or build - a conversion, screen or compile writes no beacon | **4 min** | `###` |
| record - attempt, handoff, class rows | **2 min** | `#` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 1 to go`
- `landed the tab-run size fix; collecting Google results into the store`
- `00_page_count -> reverted`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 278 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
## Stage A, and the two numbers that decide it

Google **57 refused**, LibreOffice **10 refused**, engine `6e8d25367905235e`, Google clean **10** of
244 against LibreOffice clean **50** of the 187 the matrix scored. Both refusal counts above zero, so
Stage A was the only work available this run: `[page-count]` rows, nothing else. Google did not move.

## The slot

`--claim-fixer` at 16:50 read "fixer busy - last activity 7 min ago" for a run that claimed at
10:24:35 UTC and never beat once. The beat it read was the **baseline** run's, stamped into
`fixer_last_beat` 14 seconds before that run claimed its own slot, because `--heartbeat` wrote the
fixer's fields whoever called it (`git show 6dd533c62`). Released with `--force` on that evidence and
re-claimed at 16:21. `round.py --heartbeat` is now slot-aware (`--slot`, default `fixer`, verified both
ways): a baseline or gverify run can no longer refresh a slot it does not hold.

## Three arms, all measured, none landed

All three build on the 13:58 run's cell-budget patch (A). B adds the table growth to the rewrite
trigger. C adds a guard that leaves a page ending inside a table unrewritten. Each was applied to
`6e8d253`, built, converted over the corpus and measured on both renderers.

Google, six sampled refused documents, a real Drive round trip each:

| document | HEAD | A | B |
|:--|:--|:--|:--|
| 36_embedded_subset_font | refused, 2 pages | **1 page, 40/42** | 1 page |
| question-paper-marks-right-margin | refused, 2 pages | **1 page, 40/42** | 1 page |
| 370_offer_letter | refused, 2 pages | refused | **1 page, 45/47** |
| 76_devanagari_table | refused, 2 pages | refused | **1 page, 43/47** |
| 48_form_coloured_border_coloured_values | refused | refused | refused |
| 68_journal_wide_table_spanning | refused | refused | refused |

A clears 2 of 6, B clears 4 of 6. LibreOffice share@5 over every document each arm moved:

```
A  33 changed    5 worse   0 better   28 unchanged
B  41 changed   14 worse   3 better   24 unchanged
```

Worst: `80_gstin_pan_cin_ifsc_table` 5.41 -> 84.88, `76_devanagari_table` 8.10 -> 63.28,
`bus-timetable-station-left-times-right` 36.47 -> 72.30, `07_stamp_over_table` 16.12 -> 18.11. C was
abandoned at its first LibreOffice measurement: `76_devanagari_table` still 8.10 -> 63.28, so the
guard's test is the wrong test and the damage is the rewrite re-emitting a table's rows. D raised the
footer-shave floor to 4000 to exclude the five documents A damages: all five still change
byte-for-byte, because the ladder charge - not the floor - is what moves them. Every arm
fails `no document gets worse`, so nothing landed and the engine is `6e8d253`.

## What the next run can use

The surplus sheet for this population is the **running footer** alone, measured on four documents.
Those pages are not overflowed by their flow: `370_offer_letter` ends 4763 twips above the paper and
`76_devanagari_table` 4269, and the model's whole Google estimate is still under the paper (16514 and
15905 against 16836) - the height is in the table's rows, so no flow-side lever can pay it. Test any
new arm on `76_devanagari_table` first: it defeats both the naive trigger and the naive guard.

Two instruments were lying and are fixed in this run's commits: `report.py` counted a document clean
on any engine the store had ever seen, so the headline said 10 while the row below it said 0 measured
on the tree's engine (both rows now count the tree's engine and name the older rows separately), and `--heartbeat` wrote the fixer's liveness fields from whichever run called it.

Nothing was deleted, no cron touched, no secret written, nothing in the Drive root; the six
`benchmarks/gverify` records overwritten with builds not in the tree were restored from git.
