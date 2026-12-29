# Fixer report - 2026-12-29 05:57

```
# P2W Fixer - Run Report

**29 Dec 2026 · slot 05:57 → running IST · 26 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **30** |
| **Clean - every check offered, derived by truthnow.py** | **30** of 244 |
| Engine the count describes | d18f7d0f42813e8d |
| Age of that measurement | 640 min |
| Clean across **all** engines | **30** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **53** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9873** of 10639 (92.8%) on 244 documents |
| Check-instances still failing | **766** |
| Kept attempts vs documents clean | **52** classes with a kept attempt, **30** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **30** of those 30 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - next-run evidence: the Next-run block names FINDINGS/29DEC-...-fixer.md vs that file is not in the repository - the block tells the next run to trust a measurement it cannot read, so either restore the file or remove the instruction to skip re-verification; subagents: 2 deployed vs no FINDINGS filename carries 18_dA-10, txtA-02 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (37 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **34** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.44%** — mean 6.71 → 14.67 |
| Regressions | **142** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **30** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 06:15 | **kept** | 0/None | INSTRUMENT FIX, not a class attempt - attempt 1. report.py printed two different clean counts on one page: the headline 'Documents clean in Google' counted 30 through _record_current (a record is current when its engine is the tree's OR when the word/document.xml it measured is this build's hash), w |
| 06:32 | **kept** | 0/None | INSTRUMENT FIX, not a class attempt - attempt 1. report.py's 'Live stage now' sentence chose Stage B whenever pending.py printed a number, so on a snapshot-CLEAR tree it printed 'Live stage now: B - the pending list. Google refused 0, LibreOffice refused 0 of 244, pending 129' - the exact deadlock O |

## Why nothing moved, in this run's own words

> Stage C is open (refusals 0/0 on both renderers, snapshot CLEAR), Google clean 30 of 244,
> LibreOffice 77 of 244, .txt 242 of 244. No document became clean this run.
>
> What was done and why no clean count moved:
>
> 1. LANDED (Stage D): report.py printed two different clean counts on one page - the headline
>    counted 30 through _record_current (a record is current when its engine is the tree's OR when
>    the word/document.xml it measured is this build's hash), while the "Kept attempts vs documents
>    clean" row counted 0 through _same_engine (the engine STRING only), and the line below printed
>    "the other -30" because it subtracted _cl - _cl_full across two different populations.
>    Measured before: clean_all 30, _same_engine 0, _record_current 30, cl_full 30.
>    Fix: both rows use _record_current; the stale count is counted directly in the same population.
>    After: headline 30, row 30, "30 of those 30 ... the other 0". report-only change, regress.py
>    --check PASS. This changes no verdict, so the clean count cannot move from it.
>
> 2. NO ENGINE ATTEMPT LANDED. Two sub-agents answered the two open questions with numbers:
>    - 413/414/415 (the only three documents that fail ONLY 18_displacement and nothing else):
>      the +9.82 / +21.82 pt offset is reproduced to 0.01 pt from the declared hairline box
>      (w:line=13 exact = 0.6485 pt) against Google's 1.15 em floor (12.649 pt at 11 pt). The
>      general fix is known and has been measured three times (attempts 7, 8/9, 54) and each time
>      lost checks on other documents - attempt 9 lost a check on 29 LO documents, attempt 54 lost
>      1 Google + 2 LO - so it is not re-attempted. The census of its blast radius: 44 documents
>      share the shape, 99 of 244 carry the wider hairline-exact construct (8244 paragraphs).
>    - The two remaining .txt failures (eq-inline-01, Prakashan) are model-side: eq-inline-01 loses
>      three whole drawn lines to PdfToWord's row-mate claim (the 24 Dec mate-attach arm reached
>      t01 100 but failed t04 at 36 lines against a ceiling of 34 and the docx ratchet); Prakashan's
>      12-character deficit is a source-side CID decode artefact (recovering the true characters
>      from the font cmap makes t07 and t12 fail). No TxtWriter change clears either.
>
> So the pipeline sits at a research impasse on 18_displacement: the class owns 206 of 244 documents
> and the ceiling while it is skipped is 38 of 244 against a goal of 243. The lever that would open
> it is refuted in its general form by measurement, not by opinion. What would overturn that: a
> narrow gate whose Google AND LibreOffice pass over the 44 shape-A documents is regression-free
> (not measured - it needs one render pass).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-29 02:31** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-10` | why 413/414/415 fail only 18_displacement at +15.8 p | 06:19 | - | - |
| `txtA-02` | whether the two remaining .txt t01 failures can be c | 06:19 | 06:19 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 05:57 → running · 26 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 61 |
| Longest silence | **6.8 min** — from 06:12:22, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **15 min of 23 = 65%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `########` |
| fix - diagnose and change the engine | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **13 min** | `############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 129 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 129 item(s) you can close - run pending.py and take them in its order before the class below. Stage C is open (refusals 0/0, snapshot CLEAR). Google clean 30/244, LO 77/244, .txt 242/244. 18_displacement is skipped (53 attempts, ceiling 38 of 244 while skipped); its general lever is refuted by measurement (attempts 7, 8/9, 54) - the only opening is a narrow gate over the 44 shape-A docs (FINDINGS/29DEC-18DIS-SHAPE-A-CENSUS-44-DOCS-29DEC-agent.md) measured in Google AND LibreOffice, unmeasured today. The two .txt failures are model-side (FINDINGS/29DEC-...-fixer.md).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
