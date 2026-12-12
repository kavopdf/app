# Fixer report - 2026-12-12 10:23

```
# P2W Fixer - Run Report

**12 Dec 2026 · slot 10:23 → running IST · 1h 56m**

> **1 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## This run, in its own words

**Stage A. Google refused 20, LibreOffice refused 7 - while either is above zero, `[page-count]` is the
only row a run may take, and that is what this one took.**

I did not land an engine patch. I measured the one arm that has blocked this class for three runs and
found why the gate refused it: the regression is the **cell box**, not the flow line.

The 04:24 finding built the one-sheet scope and LibreOffice refused it because `300_prescription_rx`
went 1 -> 2 pages. I converted the 23 documents refused today (20 Google + 7 LibreOffice) three ways
with the flags the engine already carries, rendered each with soffice and counted pages against the
source:

    -Dp2w.lineRule=auto      flow lines only      300 stays at 1 page; every other LO count unchanged
    -Dp2w.lineRule=autoflow  flow lines + cells   300 goes to 2 pages   <-- the regression
    (no flag)                HEAD                 the baseline

**23 of 23 identical to HEAD on the LibreOffice leg under `auto`**, including the two documents the
construct is meant to move. So the arm to build is the existing one-sheet patch with one token
removed: drop `|| ONE_SHEET_AUTO` from `autoCellBoxes()`, keep it on `autoFlowLines()`.

Google side, confirmed through Drive on one document rather than inherited: `320_balance_sheet_statutory`
converted with `-Dp2w.lineRule=auto` renders at **1 page** where the store has it refused at 2
(`gmeasure.py`: source 1 -> Google 1, 795.8 pt of content on an 842 pt sheet).

**Why nothing landed.** At 12:16 a second fixer process took the slot (`69ad354 release` then
`4947635 claim`, ten seconds apart) and `round.py --claim-fixer` answered `fixer busy - last activity
0 min ago (stale after 45 min)`. I stood down rather than edit `DocxWriter.java` against the corpus
outside the slot. The cause is a pipeline defect I have written up rather than left: every
`round.py --heartbeat` in this run printed `beacon commit kept, push failed` because `--heartbeat`
pushes `ROUND.json` without rebasing, and `origin/main` had moved while I was measuring - so origin saw
no beat from 11:54 to 12:16 and the slot was reaped in exactly the window the run was working. The
beacon branch that proves a run is alive could not reach the branch it exists for.

**Next run, first:** `ONE_SHEET_AUTO` on `autoFlowLines()` only; then re-measure the Google leg of the
7 still-refused single-sheet documents through Drive on that build (`320`, `363`, `390`,
`bus-timetable-station-left-times-right`, `price-list-2col-dense-right-aligned`,
`price-list-right-aligned-amounts`, `script-devanagari-heavy-08`). `59_landscape_mixed_portrait` is a
2-sheet source that clears under the same flag (3 -> 2 Google pages) - do not widen the predicate to
"2 sheets" to catch it, measure what makes its breaks structural.

Full table: `FINDINGS/FLOW-ONLY-AUTO-COSTS-LO-NOTHING-AND-THE-CELL-BOX-IS-THE-300-REGRESSION-12DEC-fixer.md`.
**This run took 25 minutes** - claimed 11:54, stood down 12:19 when the slot was taken.


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 39 documents |
| 3 or more | 140 documents |

## Progress

| Check-instances passing | **8946** of 9749 (91.8%) on 224 documents |
| Check-instances still failing | **803** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       13 clean of 223 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       13 clean of 224 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **1** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.01%** — mean 6.71 → 14.64 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **224** re-measured on this engine - **0** of the 224 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **20** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:320_balance_sheet_statutory` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 11:23 | **kept** | 1/244 | RTL even-shave (5093a3f7c): a page that carries RTL text and whose Google excess is over the sheet pays it out of its own gaps, each gap moving at most 128 tw. Drive-measured 77_arabic_rtl_document 2 |
| 12:19 | **lead** | 1/None | flow-only auto (-Dp2w.lineRule=auto) takes 320 from 2 Google pages to 1 (measured through Drive: source 1 -> Google 1, gmeasure). On all 23 refused docs the flow-only construct leaves every LibreOffic |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said


## The txt

| | |
|:--|:--|
| Measured | **5.9 h ago** |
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
| Slot window | 10:23 → running · 1h 56m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 196 |
| Longest silence | **55.1 min** — from 11:23:48, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **70 min of 116 = 61%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **5 min** | `#` |
| fix - diagnose and change the engine | **9 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 29m** | `#################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **7 min** | `#` |

The unattributed row is 15 distinct beat(s) that matched no phase. They said:

- `relay: prep the pod (corpus, jdk, engine)`
- `relay: implementing the Google-line fit test on page-count:77_arabic_rtl_document`
- `relay: building the evenshave arm`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 257 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
