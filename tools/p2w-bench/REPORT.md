# Fixer report - 2026-12-12 17:15

```
# P2W Fixer - Run Report

**12 Dec 2026 · slot 17:15 → running IST · 15 min**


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
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries Google page-coun, LibreOffice page - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.01%** — mean 6.71 → 14.64 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **224** re-measured on this engine - **0** of the 224 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **20** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:newspaper-2col-fullwidth-headline` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 17:23 | **reverted** | 0/None | auto line box (-Dp2w.lineRule=auto -Dp2w.autoEm=1.18) measured live through Drive: Google 2 pages before and 2 after, source 1. Pitch is NOT the defect - Google lays the body at 12.1 pt against the so |
| 17:25 | **reverted** | 0/None | band-row overflow hypothesis, measured over all 23 refusals with the new tools/p2w-bench/rowband.py: 19 of 23 have no band row at all, 4 have one, and exactly 1 (Prakashan, by 5.8 pt) overflows its sh |
| 17:30 | **lead** | 0/None | the writer's own band placement, measured against Google: it writes the band row at rowTop=169.80 pt and Google's masthead+headline ink ends at 288.0 pt, so a 576.60 pt row starts 118 pt lower than th |

## Why nothing moved, in this run's own words

> The refusal count did not move because this run measured two hypotheses on the one row the order
> gives it (page-count:newspaper-2col-fullwidth-headline) and both came back negative, with numbers.
>
> 1. The auto line box. Built -Dp2w.lineRule=auto -Dp2w.autoEm=1.18 and pushed three refused
>    documents through Drive: Google 2 -> 2 (newspaper), 2 -> 2 (newsletter), 14 -> 14 (041122).
>    The construct reached them (12, 22 and 240 distinct w:spacing values changed) and the pitch it
>    controls is already correct - Google lays the body at a 12.1 pt median line gap against the
>    source's 12.4. So the line box is not what sets this document's page count.
>
> 2. The band row. New tool tools/p2w-bench/rowband.py reads -Dp2w.debugRow=1 for every document and
>    compares each column-band row's top+height against the sheet. Over all 23 refused documents: 19
>    have no band row at all, 4 have one, 1 overflows (Prakashan by 5.8 pt). Refuted as the class
>    explanation - and that is worth the run, because a band-model change for the whole class would
>    have been built on a mechanism that 19 of the 23 do not have.
>
> No engine change was committed because an engine commit resets all 244 Google verdicts to
> "unmeasured" and the Google leg costs one Drive upload per document; 244 uploads do not fit this
> slot. OWNERSHIP 4b forbids landing a change that leaves the tree unmeasured, so the tree is left
> exactly as it was measured (244 of 244 on 30b5fab92ee3657c).

## The txt

| | |
|:--|:--|
| Measured | **5.2 h ago** |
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
| Slot window | 17:15 → running · 15 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 63 |
| Longest silence | **3.8 min** — from 17:15:59, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **10 min of 15 = 67%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `##############` |
| fix - diagnose and change the engine | **3 min** | `######` |
| record - attempt, handoff, class rows | **1 min** | `###` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 242 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
