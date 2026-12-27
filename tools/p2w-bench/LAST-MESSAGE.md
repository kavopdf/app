# P2W Fixer - Run Report

**28 Dec 2026 · slot 23:15 → running IST · 3h 16m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **30** |
| **Clean - every check offered, derived by truthnow.py** | **30** of 244 |
| Engine the count describes | 04d72245eaacb503 |
| Age of that measurement | 68 min |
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
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gate watermark: 2 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
>
>
> Why nothing moved: the document-level autoflow scope, built in the engine for the first time,
> selects 21 documents and LOSES a check on two of them (script-mixed-indian-07 44_header_footer,
> script-telugu-03 34a_span_size_match). Every term that widens the scope past the measured
> 44-document population picks up a new loser, so the scope is fitted to a measurement rather than to
> a mechanism. No document gets worse, so the arm was reverted.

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

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 23:15 → running · 3h 16m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 205 |
| Longest silence | **47.2 min** — from 00:09:03, after `fixer released (forced) (dead claim, not this run's)` |
| Silences over 2 min | 7 |
| Time with no tool call | **86 min of 142 = 61%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **15 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 54m** | `##################` |
| other - not attributed to a tool | **10 min** | `##` |

The unattributed row is 15 distinct beat(s) that matched no phase. They said:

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

---

## This run - Stage B, defect-group-big:field attempt 5/10 KEPT

| | |
|---|---:|
| Stage | **B** - refusals Google 0 of 244, LibreOffice 0 of 244; snapshot 2 of 68 frozen rows still open |
| Google clean | **30 of 244** (was 28), engine 04d72245eaacb503 |
| LibreOffice clean | **75 of 244** (unchanged) |
| .txt | 242 of 244 clean, 244 restamped on this engine, 0 newly clean, 0 newly failing |
| Attempt | defect-group-big:field 5 of 10 - KEPT |
| Patch landed | the ASCENT box for the one-sheet form scope (DocxWriter + PdfToWord) |
| Documents newly clean in Google | 2 - 601_fillable_admission_form 38/42 -> 42/42, checkbox-acroform-08 39/42 -> 42/42 |
| Rows closed | 0 of 2 frozen (field 4 -> 5 of 10; the row stays open) |
| Documents moved | exactly 2 of 244 word/document.xml; the other 242 byte-identical |
| Debt | 601 share@5 0.00 -> 0.61 justified in DEBT-JUSTIFIED.json this commit and frozen; checkbox 0.32 -> 0.00 |
| Gate | regress.py --check PASS, txt gate PASS, selfcheck --save 0 broken |
| Subagents | 0 - the two next-arm audits (field, font) were already in FINDINGS from 27 Dec and were read instead |

### What was tried

Attempt 4 (27 Dec) took the full 1.15 em auto line box out of w:before on the one-sheet form
scope: it cleared both documents in Google and the share@5px ratchet refused it (601 0.00 -> 1.86).
The cause it never named: a lineRule="auto" box is one line height (1.15 em) but its baseline sits
one ASCENT (0.905 em) below its top, where the hairline-exact box puts the baseline 0.8 of a
0.55 pt box below its top - so the full box moves every baseline down 0.245 em (3.7 pt on 601's
15 pt heading). This arm takes only the ASCENT out of w:before and shrinks w:line to the multiple
of the line height that equals it (take 0.905 em, divisor 1.14, the rounding of the integer w:line
paid out of w:before), so the pitch is the page's own to the twip. Scope unchanged:
PdfToWord.Report.widgets counts PDAnnotationWidget, DocxWriter.docWidgets,
autoFlowLines() = LINE_MODE==0 && widgets>0 && pages==1.

### What remains

Stage B: field is 5 of 10, font is 7 of 10; classpick.py still answers PENDING FIRST, so Stage C
has not opened. The next field attempt has to reach Account_Opening_Form_Fillable_filled
(352 widgets / 9 pages, withheld by the one-sheet term). Google clean 30 of 244 against 243.

### Slot

This run's claim (00:54 IST) was superseded: at 02:17 IST another fixer run claimed the slot and is
live (a `corpus-slice: 16 of 16 converted` beat at 02:27:58). `round.py --release-fixer` was NOT
called, because it acts on ROUND.json's shared claim and would have freed a run that is still
working. All of this run's work and this report are committed and pushed.
