# Fixer report - 2026-12-12 08:56

```
# P2W Fixer - Run Report

**12 Dec 2026 · slot 08:56 → running IST · 1h 05m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 39 documents |
| 3 or more | 139 documents |

## Progress

| Check-instances passing | **8906** of 9702 (91.8%) on 223 documents |
| Check-instances still failing | **796** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-117.36%** — mean 6.71 → 14.59 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **223** re-measured on this engine - **0** of the 223 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **21** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:58 | **reverted** | None/None | REWRITE RESERVE = the page's own googleExtraTwSeen paid by shaveToFit on pages the rewrite already fired. VERIFIED ON GOOGLE via a real Drive round trip: 300_prescription_rx 2 pages -> 1 (page 1 ends |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> **Nothing moved because the corpus had no true numbers to move, and that came first.**
>
> The store held 1 Google row and 4 LibreOffice rows on the engine in the tree and 243 rows on an
> older one, so every clean count, refusal count and pending row in this pipeline described a
> different engine. OWNERSHIP 4b says re-measuring is then the only work, and it was: 244 documents
> through Google in three programs at concurrency 10 with 0 failures, and 244 through LibreOffice in
> two. Google now reads 244 of 244 measured, 13 clean, 21 page-count refused. LibreOffice reads
> 244 of 244, 7 refused. Both halves are on 73963ce9cfcf57b9. That is the first time this pipeline
> has had one engine under both renderers, and it is the reason this run's refusals can be counted at
> all: 21 and 7, not the 60 and 10 the brief quotes from 10 Dec.
>
> **The one attempt was the page-count row, and it is a measured refusal, not a shrug.** The
> one-sheet auto line box was built, converted on all 244, and measured on BOTH renderers: Google
> refusals 21 -> 14, nine documents cleared, and two documents that were fine became refused
> (07_stamp_over_table, bank-statement-horizontal-rules-only); LibreOffice 7 -> 8 with
> 300_prescription_rx newly refused. A document gets worse, so it does not land. Narrowing it was
> tried on evidence and does not exist: the three losers share no structural property with each other
> that no winner has - 07 and 300 carry tables and anchors like the winners, bank-statement has no
> table at all - and a per-paragraph floor fallback would change four winners, eq-matrix-05 among
> them with 70 floored paragraphs. A twips model built from both docx (before + 1.15 em box, real
> w:sizes) reads bank-statement and 300 as TIGHTER under auto, and they still grow a page, so the
> overflow is not the flow pitch. It is in row height or the page-first adjustment, and that is the
> next arm, written down in ATTEMPTS.json so the next run starts from the lever.
>
> **What did land is three fixes that stop the pipeline lying about itself.** The page-count numbers
> were present in all 244 Google records inside checks.01_page_count and the report read a top-level
> field that does not exist, so it printed "0 of 223 scored carry the numbers"; it now reads 243 of
> 244 and the refusal count can be recomputed from the numbers instead of trusted from a status
> string - audited: 21 refused, 0 records whose numbers disagree without being refused. The heartbeat
> never reached origin, so this run was force-reaped as "dead 36.8 min with zero beats" while beating
> every 12 minutes; it now pushes to refs/heads/beacon-fixer and claim() reads it before reaping. And
> a run past the 45-minute window restamped its own start, so a 57-minute run reported as 1 minute
> with 0 attempts; the beacon now proves the run is the same run.
>
> **Nothing was made clean, and no document was made worse.** The tree, the engine, the corpus and
> the store are on one engine and regress.py --check passes on the full corpus.

## The txt

| | |
|:--|:--|
| Measured | **3.6 h ago** |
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
| Slot window | 08:56 → running · 1h 05m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 162 |
| Longest silence | **11.4 min** — from 09:12:53, after `corpus-slice: 91 of 91 converted` |
| Silences over 2 min | 4 |
| Time with no tool call | **27 min of 64 = 43%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `#` |
| build - compiling the engine | **5 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **49 min** | `##################` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 207 to go`
- `score-slice: slice 1 starting, 169 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 243 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
