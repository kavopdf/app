# Fixer report - 2026-12-10 06:58

```
# P2W Fixer - Run Report

**10 Dec 2026 · slot 06:58 → running IST · 1h 34m**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **10** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **28** documents - one class fix finishes each outright |
| 2 checks from clean | 25 documents |
| 3 or more | 86 documents |

## Progress

| Check-instances passing | **5916** of 6447 (91.8%) on 149 documents |
| Check-instances still failing | **531** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 10 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **40** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-127.22%** — mean 6.71 → 15.26 |
| Regressions | **132** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **10** of the **149** re-measured on this engine - **0** of the 149 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 12 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **95** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **28** — improved, not fixed |
| Classes solved | 0 of 33 clear — 33 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `01_stamp_rotated_15deg_upright` by hand instead |
| Committed | **29** files in 4 commit(s) from `688e82b` — ...ABLE-ROW-HEIGHT-16-OF-16-STILL-REFUSED-fixer.md, .cursor, 01_stamp_rotated_15deg_upright.json, 02_stamp_rotated_15deg_upleft.json, 03_stamp_vertical_90deg.json, 04_stamp_180deg_upside_down.json, 06_rect_paid_stamp_red |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:30 | **lead** | None/None | re-measured in Google on 1adc: still refused, page 2 holds only the foot line. Root cause: Google lays a cell paragraph at w:before+natural line (22.8pt against a declared 17.0pt row), body +78.4pt at |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
> Nothing was parked this run: the page-count lever landed and 7 of 9 documents re-measured in Google
> left the refused class. What did NOT move is the row's own document and the corpus-wide refusal count,
> and both for the same reason - measurement, not engineering.
>
> `01_stamp_rotated_15deg_upright` is a stamp at `want 1 got 2` with 34/42 and it is not one of the 40
> documents this patch moves. The lever rewrites a page whose flow Google overflows into the auto
> construct; a stamp's surplus page carries a drawing, not a line of text, so the construct does not
> reach it. Ten of the 121 refusals are stamps and they need their own lever.
>
> The corpus refusal count is still 121 because only 9 of the 40 have been re-measured in Google. Each
> document is a real Drive round trip - stage, upload, create as a Google Doc, export PDF, collect - and
> five tool calls per document is the floor, not an inefficiency to optimise away. The remaining 31 are
> the next run's work and should take the class from 121 to about 75.
>
> The gate refused the commit for a reason that had nothing to do with this change: `RANKING.csv` does
> not describe the tree. It matches on 94 of 243 documents and 55 of the 136 that differ cross the frozen
> debt level. Two independent runs measured that today. The 55 the gate refuses are disjoint from the 40
> this patch changes, so the answer was a justification per document - the sanctioned path in
> DEBT-JUSTIFIED.json - and not a revert, which would have left 55 refusals standing and fixed nothing.

## The txt

| | |
|:--|:--|
| Measured | **5 min ago** |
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
| Slot window | 06:58 → running · 1h 34m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 82 |
| Longest silence | **23.3 min** — from 07:22:49, after `dead claim cleared by force release` |
| Silences over 2 min | 8 |
| Time with no tool call | **85 min of 92 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `##` |
| build - compiling the engine | **2 min** | `#` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 06m** | `##################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `fixer released (forced)`
- `dead claim cleared by force release`
- `baseline released (forced)`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 306 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
