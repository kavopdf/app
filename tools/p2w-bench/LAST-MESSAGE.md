# P2W Fixer - 29 Dec 2026

slot 19:00 -> running IST · 33 min

**Stage: C (new document fixing).** Google refused **0 of 244**, LibreOffice refused **0 of 244**,
Stage B snapshot **CLEAR** (68 frozen, 0 still open).

**Google clean 36 of 244. LibreOffice clean 77 of 244.** Google is the number that counts.
`.txt` 242 of 244 (2 documents fail `t01_word_accuracy`).

**No patch landed this run.** One attempt, built, converted and measured in Google, reverted.
Engine `3fd8de454c1d069e` unchanged; corpus 244/244 warm on it; `docx-moved.py` 0 moved;
`regress.py --check` PASS; txt gate PASS.

## What the run did

**1. Reopened the gate.** `classpick.py` said NO CLASS reaches 243: `18_displacement` was SKIPPED at
its 10-attempt limit and 200 of 244 documents fail a check that class owns (ceiling 44 of 244).
`skip.py --reset 18_displacement` lifted the skip; the ceiling then read 244 of 244 and the gate was
open. Reason for taking 18_displacement: it is the sole failure of 48 documents and is carried by
200 of 244.

**2. Attempt 63 - the 29 Nov "net-of-rule-and-fill" per-row border, re-derived on HEAD.**
The record's own next lever (`18-DISPLACEMENT-RULED-PERROW-BORDER-29NOV.md`: 303 and 342 cleared in
Google then). Its patch no longer applies after a month of engine change, so it was re-derived in
`DocxWriter.java`: `ROW_RUNG_TW = 15`, a `spacing(...)` overload carrying `w:after`, a per-row
`laid = 15*round(rungPageTw/15) - rungLaidTw` with `rowHeightTw = laid - ruleTwHere`, and a
`cellAfterTw` fill in the cell's `w:after`.

Engine `ba3a3aa318c69b76`, 244/244 converted (4.2 min), **127 of 244 `word/document.xml` moved**.
The first 40 of the 127 measured in Google (`gcheck.py`, release `p2w-perrowfill-29dec`, suffix
`perrowfill29decA`):

| outcome | count | documents |
|---|---:|---|
| **page-count REFUSED** | **5** | `041122-Account_Opening_Form` 9 -> 11 pp, `301_lab_report_panel` 1 -> 2, `306_clinical_protocol_synopsis` 1 -> 2, `324_loan_amortisation_schedule` 7 -> 13, `330_cad_drawing_sheet` 1 -> 2 |
| Google check lost | 3 | `16_right_aligned_amounts_txtpos`, `23_timetable_grid_txtpos`, `320_balance_sheet_statutory` - each +`23_line_pitch` |
| Google check gained | 1 | `335_msds_safety_data_sheet` -`59_shape_anchor` |
| unchanged | 31 | |

LibreOffice pixel table, same 40: three `costs: true` - `balance-sheet-and-profit-loss` 1.75 ->
33.32, `one-page-rotated-180-degrees` 43.32 -> 67.85,
`table-across-page-break-repeated-header` 0.54 -> 31.64 share@5.

**REVERTED.** Five page-count refusals where the gate stands at 0 on both renderers and three check
losses for one gain. Engine restored to `3fd8de454c1d069e`, corpus reconverted 244/244 (1.8 min),
`docx-moved.py` 0 moved, `regress.py --check` PASS, `benchmarks/gverify` and `benchmarks/gverify-lo`
restored to HEAD.

What it proves: the fill compounds with the engine's own `ROW_RUNG_UNDER_TW`, `rungToPitch` and
row-excess budget (all added after 29 Nov) - the row is laid far too tall (324: 7 -> 13 pages).
Any future attempt at this construct must reconcile with those three, not add a fourth.

## Sub-agents: 2 of 2 deployed

1. `eq-inline-01 txt word drop` - located the drop: `PdfToWord.toLines` cuts the line at the
   startcluster gutter bound (`readPage` 1246-1266, x=378.17), and `toParagraphs` then marks the
   tail fragments `b.mate` and skips them at `if (line.mate) continue;` (6107). Proposed a narrow
   guard on the bound. Also showed `Prakashan_Print_Fidelity_Handbook` is a different cause
   (empty `/ToUnicode` destination, 5 glyphs).
2. `18_displacement block offset residual` - classified the 48 solo-18 documents: 5 block,
   30 ramp, 13 scatter. Measured the pre-table spacer's `w:line` share on the built .docx (303: 69
   tw = 3.45 pt of a 15.0 pt residual) - the spacer is NOT the block, and the `w:line -> 1` arm was
   re-measured and refused 26 Dec. No engine-visible predicate selects the block group.

## What remains

Google clean 36 of 244 against 243; LibreOffice 77 of 244 against 243; `.txt` 242 of 244 against
243. 48 documents fail only `18_displacement` (the class is skipped again at 10 attempts after this
attempt - a later run must reset it again to continue). The 29 Nov construct is now measured and
refuted on this engine; the next lever named by the record is the insideH -> `w:pBdr` row construct
with a scope that does not lose `59_shape_anchor`.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **36** |
| **Clean - every check offered, derived by truthnow.py** | **36** of 244 |
| Engine the count describes | 3fd8de454c1d069e |
| Age of that measurement | 203 min |
| Clean across **all** engines | **36** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **77** on the engine in the tree, **77** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **48** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9880** of 10639 (92.9%) on 244 documents |
| Check-instances still failing | **759** |
| Kept attempts vs documents clean | **53** classes with a kept attempt, **36** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **36** of those 36 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (50 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **34** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.48%** — mean 6.71 → 14.67 |
| Regressions | **144** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **36** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 12 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:29 | **reverted** | None/None | attempt 63 (29 Dec, this run): the 29 Nov NET-OF-RULE-AND-FILL per-row border construct, re-derived on HEAD (ROW_RUNG_TW=15, spacing() afterTw overload, rungPageTw/rungLaidTw carry, cellAfterTw fill, writtenRowsTw += rowLaidTw, lastRowHeightTw = rowLaidTw). Engine ba3a3aa318c69b76, 244/244 converted |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
>
>
> A document DID move this run: Google clean 33 -> 36 of 244.
>
> Attempt 60 took attempt 56's Arial auto-box construct unchanged and changed only its SCOPE.
> Attempts 56-59 built the construct and were reverted on the LibreOffice pixel ratchet; read
> together they prove the lift that clears Google (Google is ~2.5 pt low at HEAD) IS the lift
> that costs LibreOffice (LO puts the first baseline of a 240-auto box at 0.936 em, Google at
> 0.905 em), so no w:spacing attribute separates the two readers. What was wrong was the scope:
> gated on boxExactDocOk alone the arm reached 7 anchor-free documents, and four of them (412,
> 416, 417, 602) pay LibreOffice pixels for no Google gain at all. Scoped to docSourcePages == 1
> - the one-sheet scope widgetAuto() already uses - the blast radius is 3 of 244 word/document.xml
> (410, 413, 414) and all three become 42/42 CLEAN in Google. LO share@5 rose on two of them
> (413 0.38->0.78, 414 0.00->0.06; 410 0.00->0.00), justified in DEBT-JUSTIFIED.json and frozen
> because Google gained on the same document (OWNERSHIP 4t).
>
> What the run could not fix, and wrote down instead: regress.py's "a LibreOffice regression is
> ALLOWED when Google improved on the same document" branch is DEAD for any document whose
> word/document.xml moved - google_failed_committed() puts the row in HEAD_STALE (line 1018) and
> the loop at 1618 pops it out of g_before, so the allowance test at 1758 refuses it before the
> comparison at 1760 is reached. Two sub-agents confirmed it from the code and from history: the
> branch has never fired since HEAD_STALE landed (20 Dec), and OWNERSHIP 4t (23 Dec) cites line
> numbers that are not the branch's. That is a real defect in the gate and it is the next run's
> Stage D work, not something to patch in the same commit as an engine change.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-29 18:01** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-03` | where does PdfToWord drop the tail of the eq-inline- | 19:31 | - | - |
| `18_dB-03` | is the residual on the 48 solo-18 documents a table- | 19:32 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 19:00 → running · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 53 |
| Longest silence | **20.8 min** — from 19:08:36, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **23 min of 31 = 73%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **9 min** | `#######` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `###############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 120 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 120 item(s) you can close - run pending.py and take them in its order before the class below. Stage C open: Google clean 36 of 244, LibreOffice 77, refused 0/0 both, snapshot CLEAR. 29 Dec attempt 60 LANDED the ARIAL AUTO-BOX arm scoped to a ONE-SHEET anchor-free document (docSourcePages==1 in DocxWriter.arialAutoFace): 3 of 244 word/document.xml moved (410, 413, 414), all three 42/42 CLEAN in Google, Google clean 33 -> 36. LO share@5 rose on 413 0.38->0.78 and 414 0.00->0.06, justified in DEBT-JUSTIFIED.json and frozen; LO clean 77 unchanged. Engine 3fd8de454c1d069e. DO NOT re-run the Arial auto-box family unscoped: the multi-page anchor-free docs 412/416/417/602 pay LO pixels for no Google gain (417 and 602 gain no check at all). NEXT STAGE D DEFECT, proven by two sub-agents: regress.py's 'a LibreOffice regression is ALLOWED when Google improved on the same document' branch is DEAD for any document whose word/document.xml moved - HEAD_STALE (regress.py:1018) pops the row out of g_before at :1618 so the allowance test at :1758 never reaches the comparison at :1760; it has never fired since 20 Dec, and OWNERSHIP 4t cites the wrong line numbers. Fixing that is the highest-value pipeline work in this slot. The .txt half is 242 of 244 (2 t01_word_accuracy).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
