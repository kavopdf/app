# Fixer report - 2026-12-10 19:20

```
# P2W Fixer - Run Report

**10 Dec 2026 · slot 19:20 → running IST · 1h 01m**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **10** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **36** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 114 documents |

## Progress

| Check-instances passing | **7682** of 8365 (91.8%) on 192 documents |
| Check-instances still failing | **683** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 10 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       10 clean of 192 scored in Google;  225 clean of 236 in txt vs the stores say: ['today       10 clean of 192 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **42** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.40%** — mean 6.71 → 14.66 |
| Regressions | **131** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **10** of the **192** re-measured on this engine - **0** of the 192 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 12 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **52** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> **STAGE A, and the two things that were wrong when the run started.**
>
> 1. **The refusal count was reading 0 while 52 documents were refused.** `gverify.py --collect` records a
> page-count mismatch as `status: page_count_refused`; `gvbatch.py` - the path every batch run uses -
> scored the document and wrote no status at all. `--report` counts refusals from `status`, so after a
> batch pass it printed `0 refused (page count)`. Zero Google refusals is the STAGE A gate, so that
> line would have moved this pipeline to STAGE B while 52 documents rendered the wrong number of pages
> (`07_stamp_over_table` source 1 render 2; `041122-Account_Opening_Form` source 9 render 13). Fixed:
> the batch scorer now writes the record `--collect` writes, `--restamp` applied it to the store, and
> the LibreOffice half now carries the same three fields - it carried none, so "LO refused" could not
> be read at all. Google 52, LibreOffice 9, both measured on `807d2127417fe090`.
>
> 2. **232 of 244 Google verdicts and all 244 LibreOffice verdicts described an engine the tree does not
> contain.** Re-measured end to end: 232 Google renders through Drive, 244 LibreOffice renders locally,
> 244 scored. `--matrix` now reads every pair on the tree engine for the first time.
>
> **The `[page-count]` arm, and why it was reverted.** `-Dp2w.debugFlow=1` on `07_stamp_over_table`:
> `FLOW page=1 ... writtenTw=16167` against `budgetTw=16836` - 669 twips of slack, so no rewrite, no
> squeeze, no shave - and `AUTOPAGE ... google=19433 extra=3402`: Google lays 2597 twips more than the
> sheet. The arm paid that overrun out of the page's top-level body gaps, largest first, never the first
> gap, refusing a partial payment. Measured on all 244 through Drive: **refusals 52 -> 28**, 20 of the 52
> now match the source page count, **0 newly refused** - and the **10 documents that were clean went to 0**,
> every one of them on `18_displacement`, because shaving a paragraph gap moves the content it holds.
> `regress.py --check` passed on the LibreOffice leg, so this is a defect the 42-check instrument sees and
> the pixel score does not. A magnitude threshold cannot rescue it: the overruns the arm paid on those ten
> (3212-5365 twips) are larger than most refusals'. Reverted; engine back to `807d2127417fe090`, corpus
> rebuilt, verdict store restored.
>
> **What the next `[page-count]` run should test.** Not the gaps - that is now measured and dead. The line
> height the writer charges: pitch inside the line, scoped to the page the way the auto-page rewrite is.

## The txt

| | |
|:--|:--|
| Measured | **1.0 h ago** |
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
| Slot window | 19:20 → running · 1h 01m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 314 |
| Longest silence | **9.6 min** — from 19:20:42, after `stage A: reading the footer-before findings` |
| Silences over 2 min | 5 |
| Time with no tool call | **26 min of 57 = 45%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **6 min** | `##` |
| fix - diagnose and change the engine | **7 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **42 min** | `################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 123 to go`
- `score-slice: slice 1 starting, 3 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 273 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
