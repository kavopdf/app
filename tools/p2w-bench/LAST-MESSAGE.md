# Fixer report - 2026-12-19 20:53

```
# P2W Fixer - Run Report

**19 Dec 2026 · slot 20:53 → 21:39 IST · 46 min**

## This run, in its own words

**Stage B.** Google refused **0** and LibreOffice refused **0** of 244, so the pending list is the
work and row 1 is the row. Google is clean on **13** of 244 and LibreOffice on **62** of 244 -
never the second number alone.

**Row 1, `regression:gst-invoice-multipage-item-table`: bisected, then measured to an arm that
clears it on the LibreOffice leg.** Clean builds reproduce the row at both ends (15 Nov engine
10.44, HEAD 28.55); the bisect puts the loss in three commits on 9-10 Dec (0.43 clean on 9 Dec,
then 0.84, 7.34, 28.55). Attribution is by flag, not by reasoning: the auto construct scoped off
still reads 28.55 and the footer shave disabled still reads 28.55, so the payer is the page
rewrite's `lineRule="auto"` line boxes, and the rewrite fires on a `googleExtraTw` charge of 2033
twips of Google line excess that Google does not lay on a page it renders at its source count
(4 -> 4). The arm - pay each page's overrun out of the page's own last gap before its lines are
re-laid, scoped by the ratio already at `DocxWriter:2742` - measures **share5 0.43, clean/none, 4
LibreOffice pages, no AUTOPAGE on any page, with `300_prescription_rx` and
`330_cad_drawing_sheet` byte-identical to HEAD**. Two other arms are refuted by measurement and
should not be rebuilt: capping the charge by `cellGrowPinnedTw` (pinned is 0/0/0/5, a no-op) and
paying only the distance to the paper (`needTw`, a no-op).

**It is not landed, and that is the run's honest result.** No Google page count was taken for the
arm, and Google is the primary renderer: a change that re-refuses one document breaks the hard
rule that refusals stay at 0. The arm and its full protocol are filed in
`FINDINGS/19DEC-ROW1-THE-TRIGGER-PLAN-AND-THE-ARM-THAT-CLEARS-IT-19DEC-agent.md`, whose first
required measurement is its own prediction 2 - Google still renders 4 pages. The row is at its
attempt budget (5 of 5) and is now skipped; **the next run should
`skip.py --reset regression:gst-invoice-multipage-item-table`, take the Google page count, then the
corpus blast radius, then `regress.py --check`, then land it.**

**Two patches landed, both instrument defects of the kind this pipeline keeps producing.**

| patch | evidence |
|:--|:--|
| `gverify`: the check stamp is a content hash under its own key | `--report` byte-identical before and after; stamp stable across an mtime change, moves on an edit; `test_gverify_checks_stamp.py` 4 of 4. Before it, 244 of 244 verdicts read "measured against an older check" on a clone where no line of `verify_google.py` had changed, and 0 of 244 carried a per-check `18_displacement` detail. |
| `pending.py`: the three kind-counts are over the list the header counts | 196 rows printed "227 closeable" before; 171 + 0 + 25 = 196 after. No row, order or verdict changed. |

**And the trap that made the first bisect lie:** `javac -d out` over an existing build leaves two
engines in one directory, so the first bisect read 10.44 at eight different commits, HEAD
included. `tools/p2w-bench/engine-bisect.py` clears `out/` per step.

**Rows closed: 0. Attempts: 2** (the bisect, and the arm). `regress.py --check` PASS after every
commit, engine unchanged from HEAD, corpus at HEAD, nothing deleted, no check loosened or silenced.
The slot was released with `--force` after 46 minutes: 2 attempts against a gate that wants 3.



## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 45 documents |
| 3 or more | 137 documents |

## Progress

| Check-instances passing | **9714** of 10592 (91.7%) on 243 documents |
| Check-instances still failing | **878** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **8 disagreement(s)** - .txt age: measured 12.4 h ago vs nothing re-measures it on a schedule; gverify engines: 1 engine over the 1 row(s) that are not this tree's document vs 243 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **243** re-measured on this engine - **1** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 21:19 | **reverted** | None/None | Engine bisect, clean build per step (stale classes in out/ had made every step read 10.44): 15 Nov 10.44, i=101 0.43, i=102 0.84, i=103 7.34, i=104 28.55. Attribution by flag: autoScope=single 28.55, |
| 21:39 | **reverted** | None/None | Arm: pay each page's overrun out of the page's own last gap before its lines are re-laid, scoped by the ratio at DocxWriter:2742. Built, measured on the tree engine: share5 28.55 -> 0.43, clean/none, |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>

## The txt

| | |
|:--|:--|
| Measured | **2026-12-19 09:16** - 12.4 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `regrA-01` | the rewrite trigger's googleExtraTw charge on a tabl | 21:38 | - | - |
| `pipeB-01` | sweep tools/p2w-bench for numbers printed against th | 21:38 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 20:53 → 21:39 · 46 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 94 |
| Longest silence | **12.4 min** — from 21:07:15, after `stage B row 1: clean-build engine bisect` |
| Silences over 2 min | 4 |
| Time with no tool call | **33 min of 46 = 71%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **13 min** | `#######` |
| build - compiling the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **26 min** | `#############` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 16 min, last heartbeat`
- `stage B row 1: clean-build engine bisect`
- `report`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 196. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 196 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B - the pending list. MEASURED THIS RUN, not read from the store: Google refused 0 and LibreOffice refused 0 of 244. The store carries no pages_src/pages_out for any of the 244, so its zero is an absent field, not a comparison - the three documents the 15:13 relay called refused were measured on the engine in the tree this run through release p2w-19dec-fixer-3pg with gpage.py: 041122-Account_Opening_Form 9 for 9, Account_Opening_Form_Fillable_filled 9 for 9, Prakashan_Print_Fidelity_Handbook 10 for 10, and the same three are 9/9/10 in LibreOffice. The relay's '11 for 9' does not reproduce; Stage A has nothing to take. PENDING FIRST: 195 rows. Row 1 regression:eq-fraction-03 has 3 of 5 attempts spent - all three measured and reverted (FINDINGS/THE-1-18EM-CHARGE-CANNOT-BE-SCOPED-ON-A-PAGE-PROPERTY-3-ARMS-MEASURED-19DEC-agent.md). DO NOT guess a fourth constant on that charge: 59 of the 89 regression rows and 69 of the 195 pending rows sit on documents the commit that landed it (e46dc8b21) made worse - 114 worse, 3 better, 126 unchanged - and the charge is 12.3 pt per LINE against Google's measured 6.25 pt median page growth on exactly the population it wrecks (FINDINGS/66-PERCENT-OF-THE-PENDING-LIST-IS-ONE-COMMITS-DEBT-19DEC-agent.md). Fit the charge to benchmarks/gverify/*.json displacement.med_dy for all 244 before building again.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
