# P2W Fixer - Run Report

**02 Jan 2027 · slot 09:59 → 11:55 IST · 1h 55m**> **Stage C, class `18_displacement`. Attempt 137 REFUTED: 0 documents better, 2 newly page-count
> refused. No patch landed. Google 48 / LibreOffice 81 of 244, refused 0/0, snapshot CLEAR.**

## Which stage, and the two refusal counts

**Stage C.** Google refused **0 of 244** and LibreOffice refused **0 of 244** - Stage A is closed.
The gate snapshot is **CLEAR** (68 frozen, 0 still open) - Stage B is closed. `classpick.py` names
`18_displacement` and the gate is open. The `.txt` half is at its goal, **243 of 244**.

## Clean count, Google first

**Google 48 of 244** (primary) - **LibreOffice 81 of 244** (secondary), refused 0 / 0. The 48 are
carried by the word/document.xml byte proof on engine `8eaed717a7692fbb`.

## Patch in hand

**None landed.** Attempt 137 was built, converted, measured on all 33 moved documents in Google and
LibreOffice, and reverted - it made 2 documents worse on the hard gate. Record:
`FINDINGS/02JAN-ATT137-FOOTERGAP-SHAVE-IS-NOT-A-DOUBLE-COUNT-AND-THE-GATE-THAT-REMOVED-IT-REFUSED-TWO-02JAN-fixer.md`.

## Rows closed, attempts, sub-agents

- Attempts: **1** - attempt 137 on `18_displacement` (reverted). Rows closed: **0**.
- Sub-agents: **2**, both landed.
  - `18_dautotwundercount-01` - `autoTw` under-counts by the table row growth `spacingTw()` skips
    inside `w:tbl`; 341 also spills to 2 pages without the shave.
  - `18_dfshavedose-01` - 341's minimum safe shave is ~221 tw of the 3,450 taken; not
    docx-computable.
- What remains: 44 documents one class from clean, all `18_displacement`; 152 more fail two or more
  checks.

> **7 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **48** |
| **Clean - every check offered, derived by truthnow.py** | **48** of 244 |
| Engine the count describes | 8eaed717a7692fbb |
| Age of that measurement | 96 min |
| Clean across **all** engines | **48** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **81** on the engine in the tree, **81** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **44** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9925** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **714** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **48** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **48** of those 48 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (139 h ago) |
| Document-moves this run | **7** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.40%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **48** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 10:21 | **kept** | 7/None | attempt 136 (2 Jan, this run): attempt 135's spacer-auto scope widening LANDED. Scope predicate: anchored shape count (wp:anchor) <= 2 AND spacer gap > 200 tw, on documents that carry a w:drawing (the 44 solo-18 documents all do, so attempt 112/114's !w:drawing scope never fired on the class). 7 of  |
| 11:20 | **reverted** | None/None | attempt 137 (2 Jan, fixer 10:55): THE FOOTERGAP SHAVE IS DOUBLE-COUNTED AFTER THE SCOPED REWRITE - and the gate that removes it is REFUTED by page count. Measured on 341_shipping_manifest's live Google render: after the rewrite the page's own model autoTw is 11755 tw (587.75 pt) and the render puts  |

## Why nothing moved, in this run's own words

> Stage C, class `18_displacement` (Google 48 of 244 clean, LibreOffice 81 of 244, refused 0/0,
> snapshot CLEAR, .txt at 243 of 244). One attempt this run, attempt 137, and it was REFUTED.
>
> Attempt 133 measured the FOOTERGAP shave at 3,280.7 pt across the 44 solo-18 documents and proposed
> gating it. This run built that gate: the scoped rewrite re-lays the page with autoCellBoxes(), so
> the shave of `cellGrowTw` out of the footer's `w:before` looked like a second charge of the same
> growth, and 341_shipping_manifest's live render agreed (autoTw 11,755 tw = the unshaved footer at
> 11,886 tw less the baseline offset). Gated on the rewritten page's own overrun, built, corpus
> converted 244/244, 33 word/document.xml moved, and all 33 measured in Google AND LibreOffice.
>
> 0 documents better, 31 unchanged, 2 newly PAGE-COUNT REFUSED (07_stamp_over_table 1 -> 2 pages,
> 360_restaurant_menu 1 -> 2 pages). Reverted, engine back at 8eaed717a7692fbb.
>
> Two sub-agents answered the question the refutation opened. `18_dautotwundercount-01` rendered the
> tree's own .docx in Google twice per document and named the term: `spacingTw()` charges a table by
> w:trHeight and skips every w:before/w:line inside a w:tbl, so autoTw under-counts the row growth
> Google lays (+716 tw on 07, +2,116 on 360, +398 on 341, +333 on 320, -74 on 390) and 341 also
> spills to 2 pages without the shave (604.88 pt on a 595.28 pt sheet). The shave is therefore NOT a
> double-count: it is paying a real overflow the model does not carry.
> `18_dfshavedose-01` dosed the .docx directly: the dose is 1:1 in Google's flow, 341's minimum shave
> is 190 < D <= 250 tw (about 221 tw) against the 3,450 the engine takes - 6.4% - and 320 and
> mobile-bill need 0. The dose is not docx-computable: the docx sum answers "0 tw needed" on 27 of
> the 29 shaved documents and is refuted by the render on 341.
>
> So the class is still 44 documents, and the family that looked like the largest term left in it
> (3,280.7 pt, 5x the exact-line family) is closed to any change that does not know the render
> measurement. Nothing landed this run.

## The txt

| | |
|:--|:--|
| Measured | **2027-01-02 10:18** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dmarksheetbefore-01` | the exact vertical charge of 73_marksheet's table he | 10:38 | 10:38 | not recorded |
| `18_dheaderbefore-01` | is the table-header cell w:before systematically too | 10:38 | 10:38 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 09:59 → 11:55 · 1h 55m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 49 |
| Longest silence | **71.9 min** — from 10:42:44, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **106 min of 115 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **34 min** | `#################` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `18_displacement -> kept`
- `landing committed; writing the report`
- `fixer released`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 105 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. Stage C, class 18_displacement. Google 48 / LibreOffice 81 of 244, refused 0/0, snapshot CLEAR, .txt at goal 243/244. LANDED THIS RUN: attempt 136 = attempt 135's spacer-auto scope widening (anchored shapes <= 2 AND spacer gap > 200 tw), engine 8eaed717a7692fbb, commit bc6e13d05 - 7 of 244 word/document.xml moved, 0 checks lost, no document worse; Google clean 48 (unchanged), LO 81 (unchanged). The docx table was re-measured 243/243 on the new engine (rank.py) and all 7 moved documents were re-scored in Google (gcheck release p2w-att135b-02jan, suffix att135c-land); regress.py --check PASS, txt gate PASS. NEXT CONSTRUCT, measured by two sub-agents this run: 73_marksheet_subject_marks_grade is 41/42 with 18_displacement n_out 6 against a budget of 4, all six out-runs in the table HEADER row at +4.3 pt; its header cells carry w:before=200 twips and w:before is charged 1:1 by BOTH renderers, so 200 -> 120 twips moves the header baseline up exactly 4.000 pt in Google and in LibreOffice and is predicted to take the document to 42/42 (FINDINGS/18_dmarksheetbefore-01). BUT the census says this is a per-document value, not a systematic error: modal header-row cell w:before over the 44 solo-18 is 69 twips (3.45 pt), exactly 200 in ONE document, and the only docx-visible predicate that isolates it (w:before >= 200 on every row-0 cell) admits 1 of 44 and 11 of 244; no other solo-18 document is predicted to clear on this lever (FINDINGS/18_dheaderbefore-01). So a header-before arm needs a scope that admits 73_marksheet and is measured safe on the other 10 documents the predicate admits. Do NOT redo: attempt 133's two negative measurements (declared layout at source; Google lays hRule=exact as atLeast), the row-staircase arm (0 of 44 per row), the exact-line family ceiling (1 of 44).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
