# P2W Fixer - Run Report

**25 Dec 2026 · slot 03:55 → running IST · 45 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 7 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **40** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 103 documents |

## Progress

| Check-instances passing | **9815** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **824** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries defeA-01, defeA-02 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | oldest Google verdict 2026-12-23T01:03:17 (46 h ago); gate watermark: 18 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:04 | **reverted** | 24/None | ATTEMPT 7/10 (25 Dec) - THE FLOW-ONLY AUTO BOX (-Dp2w.lineRule=autoflow, no source edit) ON THE 44 HAIRLINE-EXACT DOCUMENTS, MEASURED IN GOOGLE: CLEAN 0 -> 8, BUT 12 DOCUMENTS LOST A CHECK. Arm: variant-convert P2W_PROPS=-Dp2w.lineRule=autoflow (LINE_MODE 1, flow lines only, autoEm default 1.15) ->  |
| 04:30 | **reverted** | 0/None | ATTEMPT 3 of 6 (25 Dec, this run) - THE FLOWBOX ARM AS A DEFAULT, WITH THE RECURSION GUARD, IS REFUTED IN GOOGLE: FIVE PAGE-COUNT REFUSALS. Change: DocxWriter.anchorBox() routes every box to flowFromBox() by default (the 24 Dec attempt-1 arm, property-gated then) plus a ThreadLocal FLOWBOX_IN guard. |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
>

## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 04:37** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-01` | are the 18 frozen rows' attempt counts keyed correct | 04:39 | 04:39 | not recorded |
| `defeA-02` | which of chars-missing/column/field/margin has a con | 04:39 | 04:39 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 03:55 → running · 45 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 74 |
| Longest silence | **17.7 min** — from 04:07:17, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **28 min of 44 = 64%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **15 min** | `########` |
| build - compiling the engine | **4 min** | `##` |
| fix - diagnose and change the engine | **21 min** | `###########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 151. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 151 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.


---

# P2W Fixer - Run Report - 25 Dec, Stage B

**Stage B.** Both refusal counts are 0 (`gverify.py --report`: google 0 of 244, libreoffice 0 of 244),
so no page-count row is the work; the gate is the frozen snapshot - 68 frozen, 18 still open, and
`classpick.py` refuses with PENDING FIRST. **Google clean 28 of 244, LibreOffice clean 74 of 244.**
The engine in the tree at the start and at the end is f909929be1cbc03c.

**What landed: 1 patch.**
`e48335d89` - round.py: a beat origin does not have is not the rival's activity. This run could not
claim at all until that was fixed: `--claim-fixer` answered "fixer busy - last activity 1 min ago
(stale after 45 min)" against a rival claim that had been dead for an hour (origin 21:49Z, last beat
20:35Z, beacon 20:43Z, no fixer_doing_since key), because this sandbox's own unpushed claim left a
local fixer_doing_since that the remote merge kept. `--release-dead-fixer` refused it as "this
sandbox's own". The fix pops the beat origin does not have; test_claim_remote.py case 4b passes.

**Attempt: 1 of mine, reverted.** defect-group:colour attempt 3 of 6 - the flow-box arm as a DEFAULT
(DocxWriter.anchorBox -> flowFromBox) with a ThreadLocal recursion guard. Built, corpus converted
(244/244, 4.1 min), engine f83245aeee3fd56e, 22 of 244 documents moved (not the 5 the 24 Dec
attempt 1 reported). Measured in Google on all 22 (gcheck.py --tag p2w-flowbox-25dec --suffix fb25,
17 scored of 22): FIVE BECOME PAGE-COUNT REFUSED - 322_mutual_fund_factsheet 2 pages vs 1,
330_cad_drawing_sheet 2 vs 1, 400_comic_page_speech_bubbles 2 vs 1, magazine-2col-pullquote-spanning
2 vs 1, Prakashan_Print_Fidelity_Handbook 11 vs 10. That is google refusals 0 -> 5, which Stage A
forbids. Of the 17 scored 20_numbered_list_separate_column_txtpos went 36/42 -> 42/42 CLEAN; two
Google losses (Account_Opening_Form_Fillable_filled 23 -> 24, eq-matrix-05 11 -> 12). LibreOffice on
all 22: 10 worse, 5 better. regress.py --check REFUSED. Arm reverted: source restored, engine rebuilt
(f909929be1cbc03c), corpus reconverted (4.3 min), Google and LO stores restored from HEAD,
regress.py --check PASS. Finding: FINDINGS/25DEC-FLOWBOX-AS-DEFAULT-IS-REFUTED-IN-GOOGLE-FIVE-PAGE-
COUNT-REFUSALS-25DEC-fixer.md. Release p2w-flowbox-25dec keeps the 22 arm .docx assets.

**Rows closed: 0. The snapshot still owes 18.** Attempt budgets stand at 1-8 of 10 (big groups) and
1-3 of 6 (defect-group).

**Sub-agents: 2.**
1. Stage B ledger audit - two of the 18 rows are mis-keyed: defect-group-big:header-footer is split
   across defect-group-big:header-footer (1) and defect-group:header-footer (1), the gate reads 1 of
   the 2 real attempts; defect-group-big:margin has no defect-group-big: key at all (its attempt sits
   under defect-group:margin, limit 6 where the frozen id gives 10). defect-group-big:stamp is no
   longer split. Not fixed this run; no closure is blocked by it today.
2. Next attempt for four frozen rows - read the newest FINDINGS of chars-missing, column, field,
   margin and named an untried engine lever for each: re-derive GAPCAP (its patch no longer applies
   at DocxWriter.java:395); narrow the raised-fragment predicate off math faces (TXT-P2-RAISED.patch
   applies clean); build TXT-P3-JUSTIFIED (PdfToWord outlier floor, applies clean) and read
   23_line_pitch on journal-2col-with-footnotes; the margin class fix (w:lineRule="auto" flow-line
   emitter + first-line ink ascent), measured only as hand-edited probes so far.

**selfcheck.py --save: exit 0** - no tool that was working is broken by this run's commits.

