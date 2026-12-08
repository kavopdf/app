# Fixer report - 2026-12-08 13:57

```
# P2W Fixer - Run Report

**08 Dec 2026 · slot 13:57 → running IST · 48 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **4** documents - one class fix finishes each outright |
| 2 checks from clean | 3 documents |
| 3 or more | 47 documents |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       3 clean of 53 scored in Google (14 of 190 refusals now score);  233 clean of 244 in txt vs the stores say: ['today       0 clean of 54 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **64** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+14.81%** — mean 6.71 → 5.72 |
| Regressions | **62** (a rise over 0.05 on share5) — price-list-2col-dense-right-aligned, salary-slip-factory-wages, 360_restaurant_menu |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **0** of the **54** scored re-measured on this engine (8f71d2d3e9039904) - every row was measured on `2f7bfc8ebb567e73` (54 of 54), newest 2026-12-08T08:06:35. **0** of the 54 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 54 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **190** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **39** — improved, not fixed |
| Classes solved | 0 of 28 clear — 28 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> **One patch was measured, twice, and neither variant could be committed - and the reason is a real
> construct, not a dead end.**
>
> The row was `regression:41_coloured_headings_white_bg` (item 1 of `pending.py`, attempt 5 of 5). Its
> Google state at HEAD was 36/42: `01_page_count` 1->2, `23_line_pitch` 18.0 -> 23.7, plus
> `18_displacement`, `32_stroke_lines`, `44_header_footer`, `55_orientation_mix`. The running footer sat
> alone on page 2.
>
> The construct: `DocxWriter` declares every flowed line as a **hairline** (`HAIRLINE_EM = 0.069`, so
> `w:line="13"` = 0.65 pt on a 13 pt run) and solves the pitch in that hairline. Google lays the run's
> own line box - measured on this document, 15.3 pt for a 13 pt run, ~1.18 em. So
> `LINE_BASE * (real box - hairline)` of every advance is never paid, and it compounds: the drift on
> this one sheet is +11.7 pt at the first line, +148.4 pt at the last body line, and the footer goes off
> the paper.
>
> **Variant A** - declare the line as the box the renderer lays (`LINE_FACTOR` = 1.15 em). Google:
> **36/42 -> 41/42, page count 2 -> 1**, only `18_displacement` left. The full-corpus gate refused it on
> `google-safe`, not on `share5`: no document got worse in LibreOffice, but
> `marksheet-subject-left-marks-right` went 5 -> 9 `w:drawing` and
> `report-2col-table-spanning-both-columns` 2 -> 35 - overflow discharged as anchored text boxes, a
> construct Google does not honour. That refusal is correct.
>
> **Variant B** - keep the hairline declared, use the natural box only in the placement arithmetic.
> Google: **37/42**, `23_line_pitch` fixed, page count still 2. The page count needs the declaration, not
> only the arithmetic.
>
> So the answer this run buys is precise: **the hairline line box is the page-count regression on 41, and
> the guard that would let it land is in `fitPage` / `BREAK_WHEN_UNFITTABLE`, not in the box.** The two
> victims are named and the next question is one `-Dp2w.debugFlow` run away. Written up in
> `tools/p2w-bench/FINDINGS/08DEC-HAIRLINE-LINE-BOX-IS-THE-PAGE-COUNT-REGRESSION-fixer.md`.

## The txt

| | |
|:--|:--|
| Measured | **16 min ago** |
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
| Slot window | 13:57 → running · 48 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 275 |
| Longest silence | **14.5 min** — from 13:59:18, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **27 min of 46 = 58%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **9 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **36 min** | `#################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `scoped per-page auto construct built; corpus measuring 192/243`
- `classify stage: lo-stale then matrix`
- `scoped autopage built and gate-passed; re-measuring on final source`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.08 | -51.74 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |
| `two-tables-stacked-with-no-gap` | 17.20 | 0.77 | -16.43 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 88 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
