# P2W Fixer - Run Report

**24 Dec 2026 · slot 17:02 → running IST · 29 min**

## Stage: B - the frozen snapshot

| | count |
|---|---:|
| Google refused (page count) | **0** of 244 |
| LibreOffice refused (page count) | **0** of 244 |
| Frozen snapshot | 68 frozen, **20 still open**, 0 undecided |

Both refusal counts are 0, so no [page-count] row is the work; `classpick.py` refuses with
`PENDING FIRST: 20 frozen row(s) still open`.

## Clean count, both renderers

| | on the engine in the tree | across all engines |
|---|---:|---:|
| **Google (primary)** | **28** of 244 | **28** of 244 |
| **LibreOffice (secondary)** | **74** of 244 | **74** of 244 |

## Attempts: 2, both on `defect-group-big:ledger` (5/10 -> 7/10)

| attempt | what was wrong | before -> after |
|---|---|---|
| 6/10 | report.py and cronreport.py judged "the full current set" as total == max(totals); the same check code yields total 41/42/44/47 per document | "Clean against the full current set" **0 of 28 -> 28 of 28** |
| 6/10 | FIXER-BRIEF charter said 211 scored in Google, the stores say 212 | charter.py --check exit 1 -> exit 0; self-check "1 disagreement" -> every field agrees with its second source |
| 7/10 | the distance-to-clean row scoped by the docxml byte proof only and never read checks_stamp; 4 of 44 solo-18_displacement records carry the PREVIOUS verify_google.py stamp | 1 check from clean **44 -> 40**, 2 checks **48 -> 41**, 3 or more **124 -> 103** |

**Patches in hand: 0. Engine patches landed: 0.** Commits `b41c77a64`, `f84f648a7`; finding
`FINDINGS/24DEC-THE-REPORT-SAID-0-OF-28-ON-THE-CURRENT-CHECK-SET-AND-THE-ANSWER-WAS-28-24DEC-fixer.md`.
`regress.py --check` PASS after each (no document worse); `selfcheck.py --save`: 219 tools, 195
start, 0 broken, 24 unknown.

**Rows closed: 0 frozen rows.** 20 of 68 still open.

**Sub-agents: 2** - `defeA-06` read `defect-group-big:annotation` and found no landable candidate
(.txt side and markup ink already in the tree; no check grades markup ink); `defeB-07` independently
re-derived the checks_stamp numbers from a fresh clone and confirmed 28 of 28 clean carry the
current stamp (claim TRUE).

## What remains

20 frozen rows open (17 defect-groups + `open:401_trifold_brochure`); `18_displacement` is the solo
class on 40 documents; the remaining engine levers are the refuted ones the findings name (per-face
autoEm, flowBox, 401 table-row construct). `.txt` is 240 of 244.


| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 116 min |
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
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | oldest Google verdict 2026-12-23T01:03:17 (35 h ago); gate watermark: 20 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `defect-group-big:ledger` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 17:20 | **lead** | None/None | ATTEMPT 6/10 (24 Dec) - THE REPORT'S 'CLEAN AGAINST THE FULL CURRENT SET' READ 0 OF 28 WHILE ALL 28 WERE ON THE CHECK CODE IN THE TREE. Change: report.py and cronreport.py judged 'full current set' by total == max(totals); the same check code yields total 41/42/44/47 per document (which checks apply |
| 17:28 | **lead** | None/None | ATTEMPT 7/10 (24 Dec) - THE DISTANCE-TO-CLEAN ROW COUNTED VERDICTS THE CHECK CODE IN THE TREE DID NOT PRODUCE. report.py's 1/2/3+-checks-from-clean block scoped records by gverify._record_current (the docxml byte proof) only and never read checks_stamp. Measured: 4 of the 44 solo-18_displacement rec |

## Why nothing moved, in this run's own words

> Nothing moved a document this run because the two attempts this slot made are pipeline-accounting
> fixes on `defect-group-big:ledger`, not engine changes: report.py printed "Clean against the full
> current set: 0 of those 28" and "1 check from clean: 44" while the store says 28 of 28 and 40. The
> engine (`f909929be1cbc03c`) and the converted corpus were not touched, so no verdict changed - and
> the document-side levers left on the frozen rows are the ones the findings already measure and
> refute (per-face autoEm clears 3 and loses 1 clean + 1 refusal; flowBox clears 1 clean and loses 1
> LO check on admit-card; 401's table-row construct is unbuilt with 1 attempt left).
>
> The frozen gate is still 20 of 68 rows open. `defect-group-big:ledger` moved 5 -> 7 of 10.

### The run before this one said

>
>
>
>
> Nothing landed because the one arm this run built clears a check and then fails the construct
> ratchet.
>
> The arm: cap the FOOTERGAP shave at the room between the foot's own bottom and the 0.90 band line,
> minus the continuation page's top gap (Ctx.pageTopGapTw, the emitted w:before of the page's first
> paragraph - 1040 tw asked, 777 tw emitted). Measured in Google on balance-sheet-and-profit-loss:
> page 1 last ink 782.0 (frac 0.929), page 2 788.4 (0.936, was 623.5 at HEAD); 46/47 with
> 18_displacement the only failure, med_dy -11.9 unchanged and the worst run 194.3 -> 40.0 pt. That is
> 44_header_footer cleared and nothing else worse.
>
> regress.py --check refused it twice: 32 documents carry no verdict on the bytes this build emits
> (the cap's blast radius), and the construct ratchet sees w:before-any rise 69->70 on
> 326_itr_computation and 62->63 on 381_incident_report_timeline. Both are one-page documents where
> the cap cuts the shave from 2848 tw to 288 tw, so the footer's w:before comes back where HEAD had
> shaved it to nothing. There is no override, so the arm is reverted, the corpus is reconverted at
> HEAD (f909929be1cbc03c) and regress.py --check is PASS again.
>
> Next: the cap's max(0, ...) form is the defect - it is right only when the body ends well below the
> band line. A page whose body ends just above it (326: footBottomPt 771.98 against a 757.8 band line)
> loses almost the whole shave. Cap at min(cellGrowTw, overrunTw, room) with
> overrunTw = autoTw + cellGrowTw - pageBudgetTw, and measure 326 and 381 in Google first.

Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 17:25** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-06` | is there a landable candidate left in the annotation | 17:31 | - | - |
| `defeB-07` | independent verification of the checks_stamp claim | 17:31 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 17:02 → running · 28 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 79 |
| Longest silence | **8.4 min** — from 17:10:34, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **11 min of 28 = 39%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **11 min** | `#########` |
| build - compiling the engine | **1 min** | `#` |
| fix - diagnose and change the engine | **11 min** | `#########` |
| record - attempt, handoff, class rows | **4 min** | `###` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 157. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 157 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
