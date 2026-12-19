# P2W Fixer - Run Report

**19 Dec 2026 · slot 14:18 → 14:51 IST · 33 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 45 documents |
| 3 or more | 137 documents |

## Progress

| Check-instances passing | **9759** of 10639 (91.7%) on 244 documents |
| Check-instances still failing | **880** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 215 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-18T08:55:19 (24 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:33_sans_nondefault_body` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 14:29 | **reverted** | 0/None | ARM: a sub-box pitch (w:line=17/168 auto, 35 of 70 paragraphs) re-emitted as lineRule=exact so the reader honours the drawn offset. LibreOffice 1 sheet -> 2, the [08] pitch 24.7 -> 40.6 pt against the |
| 14:33 | **reverted** | 0/42 | ARM: the ablation the lead asked for, measured on BOTH gates. -Dp2w.keepauto=0 (no per-page auto construct) on this document, shipped bytes via postpass, LibreOffice and a real Drive render: LibreOffi |
| 14:47 | **reverted** | 0/None | ARM: a fragment that ENDS before the next one starts, on the same baseline, is a prefix of that row, not a column - sameRow's blanket left-hand rejection widened to allow it (PdfToWord:5733). The spli |
| 14:50 | **lead** | 0/42 | MEASURED, both gates, on the shipped bytes. LibreOffice matches the source almost exactly (35 lines both, first baseline 49.9 against 50.9, last 797.3 against 798.5, 1 sheet) - so the LibreOffice leg |

## Why nothing moved, in this run's own words

> Nothing moved because every repair this run could measure was refuted by measurement, and the two
> documents it measured are already at their last attempt.
>
> `350_question_paper` renders 80.7 pt short of its source. Three arms were measured on it. Re-emitting
> the sub-box pitch as `lineRule="exact"` took LibreOffice from 1 sheet to 2 and made the engine merge the
> label into the question paragraph. Removing the per-page auto construct restored the source pitch to
> 26.6 pt exactly - and turned the document into a Google page-count refusal at 34/42, against HEAD's
> 39/42 at one page. Folding the same-baseline fragments into their row was right structurally (70
> paragraphs to 53, only 6 of 244 documents move) and made the page shorter again, 756.6 to 692.2,
> because a fold removes line boxes and every renderer bills what remains. So the fractional line is what
> keeps this document on one Google sheet: the compaction is its price, not its bug, and no arm found so
> far buys the height back without buying a refusal. The height arm is not found; that is the state.
>
> `33_sans_nondefault_body` was measured rather than changed, because it had one attempt left and a
> change guessed at would have spent it. LibreOffice already matches its source to a point (35 lines
> both, last baseline 797.3 against 798.5); Google is 40/42 with `59_shape_anchor` reading 19 judged and
> 1 still in place. The gap is anchoring, not flow, and an anchoring arm needs its own renders.
>
> What did move was the instrument, which is where the run's value went: three defects landed, each of
> which had been telling a run something untrue about its own store - an unbuilt pod reading as a stale
> corpus, a queue handing out rows whose attempts were spent, and a second copy of the currency rule
> that was still byte-blind after the first copy was fixed.

### The run before this one said

>
>
>
>
>
>
>

Accounts share 3% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-19 09:16** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `7E57YY1MBK8ZESBAWDVYQD87C4` |  | - | - | not recorded |
| `2SGYRX3E2J8MQAYTXNA16FMAC7` |  | - | - | not recorded |

## This run, in its own words - 19 Dec 2026, 14:18-15:20 IST

**STAGE B.** Both refusal counts are zero, so the refusal stage is closed and the work is the pending
list. No document became clean. Four attempts were made on the first two rows and all four are
recorded with their numbers; four instrument defects were found and **three of them landed**.

### The numbers that decide the stage

| | |
|---|---:|
| Google refusals (page count) | **0 of 244** |
| LibreOffice refusals (page count) | **0 of 244** |
| Clean in Google - every check offered | **13 of 244** |
| Clean in LibreOffice - every check offered | **62 of 244** |
| Pending rows | 196, down from 199 |
| Engine in the tree | `76ea28c21e01ef34`, 244 of 244 rows current |

Google is the number that matters and it did not move. The LibreOffice figure is a proxy and is not
the answer on its own.

### Patches in hand, and what landed

| change | outcome |
|---|---|
| `gverify._record_current`: an unbuilt pod read as a stale store | **landed** |
| `pending.py`: a row whose attempts are spent was handed out as row 1 | **landed** |
| `report.py`: the currency rule's second copy was still byte-blind | **landed** |
| `report.py`: the next-run block printed a stage the store contradicts | **landed** |
| engine: sub-box pitch as `lineRule="exact"` | refuted, reverted |
| engine: no per-page auto construct (`keepauto=0`) | refuted, reverted |
| engine: same-baseline prefix joins its row | refuted, reverted |

The first one was the expensive lie: `--report` printed "244 record(s) in the store, 0 of them measured
on the engine in the tree" while **244 of 244 carried that engine**, because the byte check has nothing
to hash on a pod that has not built the corpus - and `pending.py` read the same store as "39/42". A run
believing it re-renders 244 documents through Google, about a thousand Drive calls. It now falls back to
the stamp when there are no bytes to compare and prints how many rows rest on that weaker evidence.

The second: nine `regression` rows sat at exactly 5 of 5 attempts with state `open`, so the queue handed
out `eq-display-02` (5 of 5) as row 1 - a sixth attempt on a spent budget. The limit is skip.py's own,
so it cannot disagree with `attempt.py`; the rows are counted and named, not hidden, and
`skip.py --reset` re-opens one. Pending went 198 -> 196 and row 1 became a row with an attempt left.

The third is the same defect as the first, in the second copy of the rule: `report.py` tested the engine
stamp first and returned True on it, so a row measured on bytes this build does not emit read as
current. Proved on one document: before, a `.docx` built with bytes the row never saw read `True`;
after, `False`; same bytes `True`; unbuilt `True` on the stamp.

### Attempts: 4, on the first two rows of the queue

`350_question_paper` (3 attempts, now 5 of 5 and skipped). The page renders 80.7 pt short of its
source: 35 of 70 paragraphs carry a pitch under one line box and are written `w:line="17"` /
`"168"` with `lineRule="auto"`, which every renderer floors.

| | pages | `[08]` pitch | last y | Google |
|---|---:|---:|---:|---:|
| source page | 1 | 26.6 pt | 837.3 | - |
| HEAD, shipped bytes | 1 | 24.7 pt | 756.6 | 39/42 |
| sub-box pitch as `exact` | **2** | 40.6 pt | 840.0 | not rendered |
| no auto construct at all | 1 | **26.6 pt** | 830.3 | **34/42, 2 pages** |
| same-baseline prefix joins its row | 1 | 20.9 pt | 692.2 | not rendered |

The decisive one is the ablation: removing the construct restores the pitch exactly and turns the
document into a **Google page-count refusal**. The fractional line is what keeps this document on one
sheet, so it is not a defect of the emission. The fold is the opposite direction again - it removes
line boxes and Google bills what remains - and only 6 of 244 documents move bytes under it, not the 67
the shape count suggested. The bisect the previous finding asked for is answered: `e46dc8b21`, 10 Dec.

`33_sans_nondefault_body` (1 attempt, now 5 of 5). Measured on both gates on the shipped bytes: the
LibreOffice render matches the source almost exactly (35 lines both, last baseline 797.3 against 798.5),
and Google is 40/42 with `59_shape_anchor` reading 19 judged and 1 still in place - 18 anchored runs
move inside their own boxes, and that is the same cause as `18_displacement`, not a second one. The
text flow is already right in both renderers; the anchoring is not.

### Also established

* The `:50` run was dead, not quiet: claimed 13:13, one beat at 14:02, then 43 minutes silent. The slot
  was taken at 14:18 after the stale window elapsed; nothing was force-released while it beat.
* Build reproducibility, which the byte-proof carry-forward depends on: a forced rebuild of the engine
  in the tree reproduces the committed store on **244 of 244**. The "236 verified" a fresh pod prints
  first is a stale-classes build, not a moved corpus.

### What remains

196 pending rows. The two rows this run measured are both at 5 of 5 and skipped with their numbers
recorded; the next run starts on the row after them. The refusal counts are zero on both renderers and
must stay there. Nothing was deleted, no check was loosened, no document was exempted and no debt row
was added.

This run took **66 minutes**: clone at 14:14, slot claimed 14:18, report written 15:20 IST.

## Timing

| | |
|:--|:--|
| Slot window | 14:18 → 14:51 · 33 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 104 |
| Longest silence | **4.9 min** — from 14:38:12, after `fixer claimed the slot` |
| Silences over 2 min | 7 |
| Time with no tool call | **24 min of 33 = 72%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `#######` |
| build - compiling the engine | **4 min** | `###` |
| fix - diagnose and change the engine | **8 min** | `######` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **6 min** | `#####` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 19 min, last heartbeat`
- `relay: took the slot from a dead :50 run (43+ min without a beat); verifying the instrument before taking pend`
- `instrument fix landed (unbuilt pod no longer reads as a stale store); starting pending row 1, regression:350_q`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 195. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 195 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 76ea28c21e01ef34 - [page-count] is the only legal row. THE THREE: 041122-Account_Opening_Form (11 for 9), Account_Opening_Form_Fillable_filled (11 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10). THE CAUSE IS NOW MEASURED TO HALF A POINT (attempts 207-211, all on the shipped bytes through probe-docx.sh): page 7's table is emitted with a 22.8 pt third column where the page draws 96.8 pt, so that cell's text wraps into 6-8 lines at Google's 2.25 pt clamp and 2.70 pt pitch (declared w:line=24 exact, w:sz=2). Row 22 adds up exactly: declared content 34.80 pt, drawn 56.52 pt (+15.00 pitch, +5.40 w:before at 1.25x, +1.32 line box), row real 57.00 pt against 40.80 declared; page 7 declared 559.60 pt and drew 660.00. THE ARM, MEASURED THIS RUN: give that column the page's width - grid 363/10636/456 -> 363/9162/1936 - and page 7's last rule moves 684.5 -> 602.5 pt, the four tall rows go 52/73/58/57 -> 49/48/42/42, the section loses 82 pt and the 226.5 pt Verification row fits page 7. Add 100 tw off each of the 15 short rows and page 7 reaches 815.5 pt of an 820 pt body with only ONE row left over: 827 tw = 41.35 pt carrying the page number 7. Shaving further moves nothing - those rows are content-bound at 13 pt by column 2's 10 pt text at 12 pt pitch. SO THE NEXT ARM IS THAT ROW, NOT THE TABLE: a trailing row whose only content is the page number is a page FOOT and must not cost 41.35 pt of flow at the bottom of a full page - put it in the section footer, or drop it from the flow where the page has already been charged its bottom (the POST_TABLE_TW trick at 4 pt). On this evidence that takes both forms to 10 pages. It does not reach 9: the Instruction section (pages 9-10) spills on its own 2,220 tw row, a second separate arm. REFUTED THIS RUN, do not rebuild: sz=2 on every unsized text run (11 -> 11, page 8 ink 433.9 -> 482.3 UP); shaving the declaration alone (11 -> 11); scaling the whole grid to the page's band (11 -> 11 - it keeps the wrong RATIO, 531.8:22.8 instead of 175.7:96.8); and an edge-count automation of the column measurement (a band holds 15-170 edges for a table the page draws 4 columns of - see the finding's 7c). FINDING: FINDINGS/THE-ROW-GROWTH-IS-PER-PARAGRAPH-AND-THE-1PT-TEXT-IS-CLAMPED-TO-2.2PT-19DEC-relay.md. LANDED THIS RUN, not a document: attempt.py's heartbeat wrote fixer_started on every attempt, moving the run's own window forward and desynchronising the sandbox marker so round.py --heartbeat stood down on every beat after the first attempt; it now writes fixer_last_beat and the beacon lands (commit 1d0d4eae4).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
