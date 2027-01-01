# Fixer report - 2027-01-01 05:02

```
# P2W Fixer - Run Report

**01 Jan 2027 · slot 05:02 → 05:55 IST · 53 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **46** |
| **Clean - every check offered, derived by truthnow.py** | **46** of 244 |
| Engine the count describes | 0bb317f05f7da4c8 |
| Age of that measurement | 394 min |
| Clean across **all** engines | **46** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **80** on the engine in the tree, **80** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **46** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9923** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **716** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **46** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **46** of those 46 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 20 restamped row(s): 20 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (109 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.38%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **46** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 05:43 | **reverted** | None/None | attempt 110 (1 Jan, this run): THE PAGE'S OWN SUM CHARGES THE ADVANCE THE READER LAYS. spacingTw() charges w:before + w:line for every top-level paragraph; a paragraph written w:line=240 lineRule=auto is charged 240 tw whatever the face and the size, while the reader lays w:before + its own box (the |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>

## The txt

| | |
|:--|:--|
| Measured | **2027-01-01 00:38** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_417-ROTATED-FRAME-01` | Explore | 05:56 | - | not recorded |
| `18_334-SHAVE-SQUEEZE-CHAIN-01` | Explore | 05:56 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 05:02 → 05:55 · 53 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 6 |
| Longest silence | **2.2 min** — from 05:53:10, after `attempt 110 refuted and reverted; writing the report` |
| Silences over 2 min | 1 |
| Time with no tool call | **2 min of 2 = 83%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `######################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 106 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. 18_displacement: the cell Google-box arm is refuted (attempt 100, 16 docx moved, all 16 measured in Google: 0 clean, 2 checks gained, 3 lost, med_dy worse on 12 of 16) - do not re-widen DocxWriter's googleBoxTw arm past ctx.autoPage. NEW LAW measured by sub-agent B this round (its finding file is not in the repository; the measurement is quoted here): Google lays a table row at max(w:trHeight, cell content) + the border strokes and in a cell it IGNORES w:line, charging w:before + its own box; eway-bill's 27.1 pt = ~+12.1 pt of exact-line spacer over-charge + ~+9 pt of 0.5 pt border strokes over 18 ruled rows - 7 pt rung, and NOT row pitch. The border stroke is a renderer disagreement (LibreOffice charges 0) so it cannot come out of w:trHeight without shortening LibreOffice's row. The build-time proxy for the attempt-98 face-box predicate does NOT exist (sub-agent A, same round, no finding file in the repository).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

## Stage

**Stage C — new document fixing.** Google refused **0** of 244, LibreOffice refused **0** of 244,
`snapshot.py` **CLEAR** (68 frozen, 0 still open, 106 deferred), `classpick.py` exit 0 suggesting
`18_displacement`.

## Attempt 110 — the page's own sum charged at the reader's box — REFUTED and reverted

`spacingTw()` charges `w:before + w:line` for every top-level paragraph, so a paragraph written
`w:line="240" lineRule="auto"` is charged 240 twips whatever its face and size, while the reader
lays `w:before + its own box`. New `spacingTwLaid()` charges `before + round(em(face)*size*20)` for
an auto paragraph (DejaVuSans 1.215, DejaVuSerif 1.2002, Arial/TNR 1.1499, Courier New 1.1328) and
gates the squeeze and the shave on it. Engine `167f3f17cafb3885`, 244/244 converted, **21 of 244
word/document.xml moved**, all 21 measured in Google (release `p2w-att110-laidpage-1jan`, suffix
`att110laid`): **Google clean 46 -> 46 (0 gained), refused 0 -> 0, LibreOffice 80 -> 83**.
`334_patent_document` 41/42 -> **40/42** (dy -25.93 -> -15.7 but n_out 2 -> 31, med_dy 1.2 -> 10.2,
and it lost 59_shape_anchor) — the squeeze it removed was right. Four documents gained checks
(boq-horizontal-rules-only 39 -> 41 clearing 18_displacement and 23_line_pitch,
academic-paper-ieee-2col-abstract 39 -> 41, 34_monospace_document 40 -> 41,
journal-2col-with-footnotes 38 -> 39); one lost (admission-form-labels-left-boxes-right 39 -> 40,
+25_invisible_text). Reverted: DocxWriter restored, engine 0bb317f05f7da4c8 rebuilt, 244/244
reconverted, regress.py --check PASS, txt gate PASS, gverify 244 verified / 46 clean / 80 LO /
0 refused.

Why it failed: the written sum's over-count of an auto line is not a defect — the squeeze it fires
is what puts the page back where Google lays it. Removing the shave alone leaves 334 at dy
-6.23 pt = 2.54x its 2.45 pt tolerance, so no narrower construct exists by editing the shave or
the squeeze (sub-agent 18_334-SHAVE-SQUEEZE-CHAIN-01, measured).

## Sub-agents (2)

| id | question | what it found |
|---|---|---|
| 18_417-ROTATED-FRAME-01 | is the rotated/mirrored frame the untried lever on 417? | no — plain flow paragraphs, no drawing/txbx/rotate; the frame is carried by w:ind; the drift is 12.0 pt/line from w:line="13" exact under Google's 1.1499 em box plus a 61.35 pt lost page-top gap; no docx-visible predicate isolates it |
| 18_334-SHAVE-SQUEEZE-CHAIN-01 | verify the 334 squeeze/shave chain; narrower construct? | chain right in every twip (baseline pitch 282.7148, squeeze 161 tw, code constant 1.215); no narrower construct; the box-exact arm does not fire on 334 (7 pt < its 9.5 pt floor) |

## Rows closed

0. `18_displacement` stays open at attempt 110 of its limit, streak 0.
