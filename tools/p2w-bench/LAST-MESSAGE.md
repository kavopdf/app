# P2W Fixer - Run Report

**30 Dec 2026 · slot 03:22 → running IST**

> **Stage C, and the class that held it shut is open again.** `18_displacement` was SKIPPED at its
> 10-attempt limit with 196 of 244 documents behind it; this run reset it (classpick ceiling
> **48 -> 244 of 244**) and fixed the skip rule that parked a class which had just landed two clean
> documents. One attempt was made on it (attempt 66) and reverted. No document became clean.

## This run, in numbers

| | |
|---|---:|
| Stage | **C** - new document fixing (Stage A and Stage B both closed) |
| Google refused (page count) | **0** of 244 |
| LibreOffice refused (page count) | **0** of 244 |
| Google clean (gverify.py --report) | **38** of 244 |
| LibreOffice clean (gverify.py --report) | **76** of 244 |
| Stage B snapshot | **CLEAR** - 68 frozen, 0 still open, 112 deferred |
| Patches in hand | 0 - no patch was landable this run |
| Rows closed | 1 - `18_displacement` reopened (skip reset); 0 documents closed |
| Attempts | 1 - attempt 66 on `18_displacement`, measured, **reverted** |
| Ceiling while a class is skipped | 48 -> **244 of 244** after the reset |
| Run time | ~1 h 45 m at the report checkpoint; the slot is still held |

### What attempt 66 measured

The box-exact line box in the **AUTO branch** of `DocxWriter.spacing()`, scoped to a document with
no anchored TEXT BOX (`w:txbxContent`) - the predicate that excludes `312_affidavit_stamp_paper`, the
one document attempt 55 broke when the arm was unscoped. Engine `5512edd57b1c2493`, 244/244
converted, **37 of 244 word/document.xml moved**. Google measured on 4 (release
`p2w-att66-autobox-30dec`, suffix `att66auto30dec`): displacement fell on every document scored
(303_discharge_summary med 15.0 -> 8.2, worst 15.6 -> 9.5, n_out 37 -> 26; 302_radiology_report
12.6 -> 10.1; 301_lab_report_panel 17.6 -> 16.4), **none became clean**, and
`300_prescription_rx` became a **page-count refusal (1 -> 2 pages)**. Reverted: engine
`748d29186d4dd1ee`, 0 of 244 docxml moved, 38 clean / 0 refused on both renderers.

### Pipeline fix landed this run (Stage D)

`skip.py`: the attempt limit now counts the **streak of attempts since the row last landed** instead
of the lifetime tally. `18_displacement` had a lifetime tally of 64 against a limit of 10 and was
parked two minutes after attempt 65 landed two clean documents - the ceiling was 48 of 244 and
classpick said no class could reach 243. A row that never landed keeps the old arithmetic; a row that
just landed is parked again after the same number of consecutive failures. `18_displacement` now
reads `attempts 65/10 (streak 1)` and stays **OPEN**.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **38** |
| **Clean - every check offered, derived by truthnow.py** | **38** of 244 |
| Engine the count describes | 748d29186d4dd1ee |
| Age of that measurement | 91 min |
| Clean across **all** engines | **38** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **76** on the engine in the tree, **76** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **52** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 103 documents |

## Progress

| Check-instances passing | **9909** of 10639 (93.1%) on 244 documents |
| Check-instances still failing | **730** |
| Kept attempts vs documents clean | **54** classes with a kept attempt, **38** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **38** of those 38 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 8 restamped row(s): 8 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (59 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.69%** — mean 6.71 → 14.68 |
| Regressions | **149** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **38** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:41 | **reverted** | None/None | attempt 66 (30 Dec, this run): THE BOX-EXACT EXACT CONSTRUCT IN THE AUTO BRANCH, scoped to a document with no anchored TEXT BOX (w:txbxContent), no form widget and >=1 auto paragraph - the structural predicate that excludes 312_affidavit_stamp_paper (28 text boxes, the one document attempt 55 broke  |

## Why nothing moved, in this run's own words

> **Stage C is open and the class that was holding it shut is open again — but the one attempt this
> run made did not clear a document.**
>
> `18_displacement` was SKIPPED at its 10-attempt limit, holding back 196 of 244 documents and capping
> `classpick.py`'s ceiling at 48 of 244. It had been parked two minutes after attempt 65 landed two
> clean documents, because `skip.py` compares the LIFETIME tally (64) with the limit (10). This run
> reset the class (ceiling 48 -> 244) and fixed the rule: the limit now counts the streak of attempts
> since the row last landed.
>
> Attempt 66 then built the box-exact construct in the AUTO branch of `DocxWriter.spacing()`, scoped
> to a document with no anchored TEXT BOX (`w:txbxContent`) — the structural predicate that excludes
> `312_affidavit_stamp_paper`, the one document attempt 55 broke when the arm was unscoped. 37 of 244
> `word/document.xml` moved. Google measured on 4: displacement fell on all three scored documents
> (303_discharge_summary med 15.0 -> 8.2, worst 15.6 -> 9.5, n_out 37 -> 26; 302 12.6 -> 10.1; 301
> 17.6 -> 16.4) but **none became clean**, and `300_prescription_rx` became a PAGE-COUNT REFUSAL
> (1 -> 2 pages). Reverted: engine 748d29186d4dd1ee, 0 of 244 docxml moved, 38 clean / 0 refused.
>
> So nothing moved because the AUTO-branch box-exact arm lowers the displacement without removing it
> (the residual is the table cells the exact branch writes), and the same arm grows one document by a
> page — a refusal, which Stage A forbids.

### The run before this one said

>
>
>
>
>
>
>
>
> See `tools/p2w-bench/REPORT.md` for the previous run's own words.

Accounts share 5% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-30 03:29** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 03:22 → running · 22 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 62 |
| Longest silence | **7.7 min** — from 03:33:46, after `Stage C: 18_displacement reset (ceiling 48->244); building attempt 66 ` |
| Silences over 2 min | 1 |
| Time with no tool call | **7 min of 20 = 37%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **14 min** | `##############` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `########` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 112 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 112 item(s) you can close - run pending.py and take them in its order before the class below. Stage C open: Google clean 36 of 244, LibreOffice 77, refused 0/0 both, snapshot CLEAR. 29 Dec attempt 60 LANDED the ARIAL AUTO-BOX arm scoped to a ONE-SHEET anchor-free document (docSourcePages==1 in DocxWriter.arialAutoFace): 3 of 244 word/document.xml moved (410, 413, 414), all three 42/42 CLEAN in Google, Google clean 33 -> 36. LO share@5 rose on 413 0.38->0.78 and 414 0.00->0.06, justified in DEBT-JUSTIFIED.json and frozen; LO clean 77 unchanged. Engine 3fd8de454c1d069e. DO NOT re-run the Arial auto-box family unscoped: the multi-page anchor-free docs 412/416/417/602 pay LO pixels for no Google gain (417 and 602 gain no check at all). NEXT STAGE D DEFECT, proven by earlier sub-agent findings: regress.py's 'a LibreOffice regression is ALLOWED when Google improved on the same document' branch is DEAD for any document whose word/document.xml moved - HEAD_STALE (regress.py:1018) pops the row out of g_before at :1618 so the allowance test at :1758 never reaches the comparison at :1760; it has never fired since 20 Dec, and OWNERSHIP 4t cites the wrong line numbers. Fixing that is the highest-value pipeline work in this slot. The .txt half is 242 of 244 (2 t01_word_accuracy).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
