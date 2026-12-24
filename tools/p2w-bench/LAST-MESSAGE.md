# P2W Fixer - Run Report

**24 Dec 2026 · slot 18:56 → running IST · 44 min**

## Stage

**Stage B - the frozen snapshot.** Google refused **0 of 244**, LibreOffice refused **0 of 244**
(gverify.py --report), so Stage A is clear. The gate is the snapshot: **19 of 68 frozen rows still
open** (unchanged from the start of this run), 0 undecided. Stage C has not opened.

| | |
|---|---:|
| Google clean (every applicable check) | **28 of 244** |
| LibreOffice clean (every applicable check) | **74 of 244** |
| .txt clean (its own gate) | **240 of 244** |

Google is primary; LibreOffice is the second gate and not the same measurement.

## What landed

Two commits on main, both pushed, no docx change (docx engine `f909929be1cbc03c` unchanged; the
.txt stamp is `482daeb44865cb91` after re-scoring):

* `app/src/main/java/com/kavopdf/app/engine/TxtWriter.java` - `pageOrderByColumn` admits the
  two-column reorder only when the natural order alternates >= 8 consecutive lines, and only on a
  second branch reached when the original `0.8 * rightParas` guard FAILS (`colParas >= 3 &&
  bestCount >= 0.8 * colParas && alt >= 8`). On that relaxed branch only, a straddling paragraph
  and a furniture line are emitted whole instead of being split.
* Measured: `txt-structure.py --corpus` 28 -> **26** documents failing at least one of t15-t18;
  `315_gazette_notification` and `magazine-2col-pullquote-spanning` `t16_columns` FAIL -> PASS, rows
  intact 12/21 and 29/35 (baseline); full .txt gate `regress-txt-gate.sh` **GATE PASSED** (244
  documents compared, 0 worse, 1 improved: `400_comic_page_speech_bubbles` rows 14 -> 15);
  `regress.py --check` PASS (scope txt); .txt clean 240 of 244 unchanged.

## Rows closed

**0 frozen rows closed.** `defect-group:txt-structure` stays open (attempt 3 of 6): 26 documents
still fail at least one of t15-t18.

## Attempts

| Row | Attempt | Outcome |
|---:|---:|---|
| `defect-group:txt-structure` | 2 | reverted - furniture + straddle rule cleared t16 with rows intact, but the `colParas` relaxation reordered nine documents the 0.8 guard blocks (t08_line_order fell on 27, 54, 55, 61, 66, 67, annual-review, journal-2col, newspaper-2col); full .txt gate FAILED |
| `defect-group:txt-structure` | 3 | **landed** - the relaxation gated on the alternation, straddle/furniture scoped to that branch only; full .txt gate PASSED |
| `t16_columns` (class ledger) | 4 | **kept** - 2 of 7 moved |

## Subagents (2)

* **t16 row integrity** - the .txt row metric and `t16_columns` are not in conflict: a row-merged
  shape passes both; the broken rows are the ones `appendPara`'s same-baseline merge welds at HEAD
  (`TxtWriter.java:1349`). That is what the landed arm acts on.
* **defect-group-big:field read** - NOT LANDABLE: the group owns no Google check; all 31 documents
  its files name still fail `18_displacement`; two unapplied patches are an instrument and a
  justified-line rule, neither measured to clear a Google check.

## What remains

19 frozen rows open. `classpick.py` still refuses with PENDING FIRST. The .txt half stands at 240
of 244; the docx half at 28 of 244 Google clean.

---

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 5 min |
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
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries txt-A-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | oldest Google verdict 2026-12-23T01:03:17 (37 h ago); gate watermark: 19 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **2** — 3 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `t16_columns` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:23 | **reverted** | None/None | ATTEMPT 2/6 (24 Dec, fixer slot 18:50 IST) - THE FURNITURE + STRADDLE ARM. Built on attempt 1's finding (the 3 rows attempt 1 broke are running heads, foot lines and stamp lines). Change in TxtWriter.pageOrderByColumn: (a) colEdge = the modal right-column left edge; a right-side line whose x is not  |
| 19:36 | **reverted** | None/None | ATTEMPT 3/6 (24 Dec, fixer slot 18:50 IST) - THE RELAXATION GATED ON THE ALTERNATION, AND THE STRADDLE RULE SCOPED TO IT. Attempt 2 proved the colParas relaxation reorders nine pages the 0.8 guard blocks and breaks their t08_line_order; attempt 2's own numbers also showed 67_two_col_with_sidebar (AL |
| 19:38 | **kept** | 2/7 | 24 Dec, defect-group:txt-structure attempt 3: TxtWriter.pageOrderByColumn admits the two-column reorder only when the natural order alternates >= 8 consecutive lines, on a second branch reached only when the original 0.8*rightParas guard FAILS (colParas>=3 && bestCount>=0.8*colParas && alt>=8); on t |

## Why nothing moved, in this run's own words

> Nothing moved a Google clean document this run, and the reason is the row, not the slot.
>
> The frozen row this slot worked is `defect-group:txt-structure`, a .txt row: its defect is
> `t16_columns` in txt-structure.py, which is not one of the twelve checks the .txt clean count
> (240 of 244) is scored on and not a docx check at all. The arm that landed - the two-column reorder
> is admitted only when the natural order alternates >= 8 consecutive lines, on a second branch
> reached only when the original 0.8*rightParas guard fails - clears t16_columns on
> 315_gazette_notification and magazine-2col-pullquote-spanning (txt-structure failures 28 -> 26) and
> passes the full .txt gate, but no document can become "clean" from it, because clean means all
> twelve verify_txt checks and those two documents were already clean there.
>
> The Google clean count (28 of 244) did not move because no docx byte changed: the engine's docx
> fingerprint is f909929be1cbc03c before and after, and scope.py scoped the change to txt.
>
> What would move Google is the 44 documents that fail 18_displacement and nothing else. The
> text-position group that owns it is at 7 of 10 attempts and every autoEm dose has been measured and
> refuted (1.20 global loses 20 clean, per-face 1.20 clears 3 and refuses 370, 1.12 gains 3 and
> loses 18). This slot did not re-propose a refuted dose.
>
> The other frozen rows: defect-group-big:field was read by a sub-agent this run and has no landable
> Google-check-moving change (it owns no Google check; all 31 documents it names fail 18_displacement
> plus others). The remaining 17 frozen rows are untouched.

### The run before this one said

>
>
>
>
>
>
> Nothing moved a document this run because the two attempts this slot made are pipeline-accounting
> fixes on `defect-group-big:ledger`, not engine changes: report.py printed "Clean against the full
> current set: 0 of those 28" and "1 check from clean: 44" while the store says 28 of 28 and 40. The
> engine (`f909929be1cbc03c`) and the converted corpus were not touched, so no verdict changed - and
> the document-side levers left on the frozen rows are the ones the findings already measure and
> refute (per-face autoEm clears 3 and loses 1 clean + 1 refusal; flowBox clears 1 clean and loses 1
> LO check on admit-card; 401's table-row construct is unbuilt with 1 attempt left).
>
> The frozen gate is still 20 of 68 rows open. `defect-group-big:ledger` moved 5 -> 7 of 10.
>
>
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
>
> Accounts share 13% of their significant words - a different account (the cut is 50%).

Accounts share 14% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-24 19:35** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `txt-A-01` | is the .txt row-integrity metric structurally in con | 19:39 | 19:40 | 1 min |
| `fielA-01` | is there a landable change in defect-group-big:field | 19:40 | 19:40 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 18:56 → running · 44 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 64 |
| Longest silence | **17.4 min** — from 19:05:28, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **29 min of 43 = 69%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 1 parked, with the evidence to re-open them |
| Still a wall | round.py reports "0 agent(s)" for this run, but two subagents were deployed through the delegation tool (defec |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **13 min** | `#######` |
| build - compiling the engine | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **26 min** | `##############` |
| record - attempt, handoff, class rows | **2 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 153. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 153 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
