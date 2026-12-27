# P2W Fixer - Run Report

**28 Dec 2026 · slot 23:15 → running IST · 4h 31m**

## Where this run stands

**Stage B** — both refusal counts are 0 (`gverify.py --report`: google 0 of 244, libreoffice 0 of
244), so the gate is the frozen snapshot: **68 frozen, 2 still open** (`defect-group-big:field`
6/10, `defect-group-big:font` 8/10), 130 deferred.

| | Google (primary) | LibreOffice |
|---|---:|---:|
| Clean, every check offered | **30** of 244 | **75** of 244 |
| Refused (page count) | **0** | **0** |

Engine in the tree `04d72245eaacb503`; both stores carry it (google 244/244, libreoffice 244/244).

## Patches in hand and what landed

**Nothing landed this run.** Two attempts were built, measured and reverted:

| attempt | row | change | measured | outcome |
|---|---|---|---|---|
| 6/10 | `defect-group-big:field` | the ascent-box widget scope widened to every widget-carrying document (`docSourcePages == 1` dropped from `DocxWriter.widgetAuto()`), moving 1 of 244 (`Account_Opening_Form_Fillable_filled`) | **Google 24/47 -> 23/47, lost `25_invisible_text`**; LO 28/47 unchanged (18_displacement med_dy -50.6 -> -8.7 pt, 51_field_values render 112 -> 116, share@5 99.02 unchanged) | REVERTED |
| 8/10 | `defect-group-big:font` | the duplicate text layer — the last untried arm: the `wps:txbx` runs written a second time as a flow paragraph, in `DocxWriter.stampBox` and `DocxWriter.anchorBox`, 24 of 244 moved | **8 of 24 Google page-count REFUSED** (041122 12 for 9, Prakashan 18 for 10, six more 2 for 1); the 16 scored: 58 check-instances gained, 29 lost; `311_fir_police_form` 42/42 CLEAN -> 41/42; `10_font_sizes` gained on 3 | REVERTED |

Rows closed: **0**. Attempts spent: **2** (field 5 -> 6, font 7 -> 8). No document became clean and
no refusal was added to the tree; both arms were reverted to HEAD's engine and the corpus rebuilt.

## What remains

The snapshot's two frozen rows, both now at **attempt-limit work**: 4 attempts left on `field`
and 2 on `font`. Two read-only audits this run (fielC-01, fontC-01) each walked the record and
returned the same verdict — no untried, defensible engine lever is left on either row: every
construct on the anchor and every dose of the 1-pt size fix has been measured and refused, and
the one arm the record still called untried (the duplicate text layer) was measured here.

## Subagents

Two deployed, both read-only audits, both landed:

* **fielC-01** — "is any untried narrow lever left for `51_field_values` on
  `Account_Opening_Form_Fillable_filled`?" → no: 13 candidate levers each already measured/refuted
  or closed by a measured limit (verdict: attempt-limit work).
  `FINDINGS/28DEC-fielC-01-FIELD-ROW-NO-UNTRIED-LEVER-LEFT-AFTER-ATTEMPT-6-28DEC-agent.md`
* **fontC-01** — "is any untried lever left for `10_font_sizes` after attempt 8?" → no; it also
  corrected the count: `10_font_sizes` fails on **9** of 244 (attempt 5's 9 -> 8 was reverted).
  `FINDINGS/28DEC-fontC-01-FONT-ROW-NO-UNTRIED-LEVER-LEFT-AFTER-ATTEMPT-8-28DEC-agent.md`

## Timing

Slot claimed 03:04 IST; the two attempts, their reverts and the report take about 60 minutes.



## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **30** |
| **Clean - every check offered, derived by truthnow.py** | **30** of 244 |
| Engine the count describes | 04d72245eaacb503 |
| Age of that measurement | 142 min |
| Clean across **all** engines | **30** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **53** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 110 documents |

## Progress

| Check-instances passing | **9861** of 10639 (92.7%) on 244 documents |
| Check-instances still failing | **778** |
| Kept attempts vs documents clean | **47** classes with a kept attempt, **2** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **30** of those 2 were scored on the check code in the tree (sha1:7f52ee3e2); the other -28 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries fielfielC-01-01, fontfontC-01-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | gate watermark: 2 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 5 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.08%** — mean 6.71 → 14.91 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **30** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 00:06 | **reverted** | None/None | ATTEMPT 4/10 (27 Dec, fixer slot 22:59 IST) - THE FORM-WIDGET SCOPE FOR THE AUTO LINE BOX IS REFUTED BY THE DEBT RATCHET EVEN THOUGH IT CLEARS EVERY GOOGLE CHECK. Change: PdfToWord.Report.widgets counts PDAnnotationWidget annotations in readAnnotationAppearances; DocxWriter.docWidgets (set in write( |
| 00:20 | **kept** | None/None | ATTEMPT 7/10 (27 Dec, fixer slot claimed 23:11 IST) - PER-PIECE FACE AND SIZE INSIDE BORDERLESS TABLE CELLS. PdfToWord.CellSpan gains a face; sizeSpansOf/sizeSpansOfGlyphs cut on the glyph's face (after DocxWriter.faceName) as well as its size and accept a split when either differs; the borderless c |
| 02:22 | **kept** | None/None | ATTEMPT 5/10 (28 Dec, fixer slot 00:54 IST) - THE ASCENT BOX: the auto line box's baseline sits one ASCENT (0.905 em) below its top where the hairline-exact box puts it 0.8 of 0.55 pt below its top, so attempt 4's full 1.15 em taken out of w:before moved every baseline down 0.245 em (3.7 pt on 601's |
| 03:25 | **reverted** | None/None | ATTEMPT 6/10 (28 Dec, fixer slot 03:0x IST) - THE WIDGET AUTO SCOPE WIDENED TO EVERY WIDGET-CARRYING DOCUMENT IS REFUTED IN GOOGLE: it removes the one-sheet term from DocxWriter.widgetAuto() (LINE_MODE==0 && docWidgets>0), so the ascent box of attempt 5 also lands on Account_Opening_Form_Fillable_fi |
| 03:40 | **reverted** | None/None | ATTEMPT 8/10 (28 Dec, fixer slot 03:5x IST) - THE DUPLICATE TEXT LAYER IS REFUTED ON PAGE COUNT: the one untried arm left by the 27 Dec font audit (write the wps:txbx runs a second time as a flow paragraph) built in DocxWriter.stampBox (single-line boxes) and DocxWriter.anchorBox (the general text-b |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said


## The txt

| | |
|:--|:--|
| Measured | **2026-12-28 02:12** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `fielfielC-01-01` | which levers remain for 51_field_values on Account_O | 03:45 | 03:45 | not recorded |
| `fontfontC-01-01` | which levers remain for 10_font_sizes after attempt  | 03:45 | 03:45 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 23:15 → running · 4h 31m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 244 |
| Longest silence | **47.2 min** — from 00:09:03, after `fixer released (forced) (dead claim, not this run's)` |
| Silences over 2 min | 11 |
| Time with no tool call | **157 min of 216 = 72%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **25 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **2h 58m** | `##################` |
| other - not attributed to a tool | **10 min** | `#` |

The unattributed row is 16 distinct beat(s) that matched no phase. They said:

- `fixer released (forced) (dead claim, not this run's)`
- `fixer: dead claim cleared by a new claim - ran 103 min, found dead, no beat`
- `score-slice: slice 1 starting, 243 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 132. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 132 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
