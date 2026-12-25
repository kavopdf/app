# P2W Fixer — Run Report

**26 Dec 2026 · slot 21:59 → 22:33 IST · 33 min**

## Stage

**STAGE B.** Both refusal counts read **0** (`gverify.py --report`: "refused (page count), both
gates: google 0 of 244, libreoffice 0 of 244"), so Stage A is clear and no `[page-count]` row is
the work. `classpick.py` answers `PENDING FIRST: 12 frozen row(s) still open` and the gate is
`snapshot.py`: **68 frozen, 12 still open, 134 deferred** — down from **13** open at the start of
this run.

## The clean counts, side by side

| | |
|---|---:|
| Google — clean of 244 (every applicable check) | **28** |
| LibreOffice — clean of 244 | **75** |
| Google refused (page count) | **0** of 244 |
| LibreOffice refused (page count) | **0** of 244 |
| .txt — clean of 244 (`txt_gate.py --gate`) | **240** |

## What this run did

### 1. Stage B attempt — `defect-group-big:column`, attempt 3/10: INERT, reverted

The last untried arm the 25 Dec next-arm audit named for this row: `FINDINGS/TXT-P2-RAISED.patch`
(162 lines, `PdfToWord.mergeRaisedFragments` + its call site in `toLines`). Applied, built engine
`8b4165abfc7767c2`, corpus converted 244/244 (1.7 min).

* `corpus-changed.py --record`: **0 of 244 `word/document.xml` changed**.
* sha256 of all 244 `.txt` from the patched build vs a HEAD build: **0 of 244 differ**.
* `restamp_txt.py --run` + `--report`: 244 scored, **0 newly clean, 0 newly failing, 244 unchanged**.

The predicate fires on no document in the corpus, including the document it was written for. Reverted,
engine back at `108b18688a15b3fc`, corpus reconverted 244/244, `regress.py --check` PASS.

### 2. Stage B attempt — `defect-group-big:font`, attempt 3/10: REFUSED IN BOTH RENDERERS, reverted

The untried subset: **hunk 1 alone** of the 22DEC 041122 patch (the glyph-field scaling
`if (g.size > 0f && g.sizePt >= 2f * g.size) g.size = g.sizePt;`). Built `dec7cec8506b7c36`,
converted 244/244; **2 of 244** `word/document.xml` moved (the 041122 pair).

| | Google | LibreOffice |
|---|---:|---:|
| 041122-Account_Opening_Form | **REFUSED 12 pages vs 9** | `page_count_refused`, 29/47 |
| Account_Opening_Form_Fillable_filled | **REFUSED 12 pages vs 9** | `page_count_refused`, 27/47 (was 28) |

Google refusals **0 → 2**, LibreOffice refusals **0 → 2**. Reverted; stores restored from HEAD,
engine rebuilt at `108b18688a15b3fc`, corpus reconverted, `regress.py --check` PASS.

### 3. Stage B — `defect-group-big:annotation` CLOSED BY MEASUREMENT (13 → 12 open)

The group's own check is `50_annotation_text`. Read off the Google store (244 records, all on the
engine in the tree): **0 of 244 name it in `failed`**. The only corpus PDF with annotation text is
`600_reviewed_invoice_with_annotations` (census in the 23 Dec finding: "docs with annotation
content: 1"), and its record is 39/44 with `50_annotation_text` passing since this row's attempt 1
landed on 23 Dec. So the defect is measured absent — recorded as a verified-closed skip, the same
path the pipeline used for `defect-group-closed:line-order` on 23 Dec.

### 4. Stage D — BLOCKERS.md corrected

The three 24 Dec entries all say "Unresolved" and are stale: `round.py` now gates the release on
the snapshot (`round.py:2402-2410`, `_owed = _snapshot_open()`, the "N item(s) still pending" text
no longer exists); `truthnow.py` reads 28 of 244 with no STALE line, same as `gverify.py`; and the
column TXT-RESIDUAL Google re-measure was taken on 24 Dec (7 checks lost, 2 clean documents lost →
refused). A dated correction block was added; the old text is kept as the record.
`selfcheck.py --save`: 219 tools, 0 broken.

## Patches in hand

None. Both arms this run were measured and reverted — no engine change is in the tree; the engine
is `108b18688a15b3fc`, the same engine the counts describe.

## Rows closed this run

| Row | How |
|---|---|
| `defect-group-big:annotation` | measured closed — its own check fails on 0 of 244 |
| `defect-group-big:column` | attempt 3/10 recorded (inert, reverted) — row still open, 7 left |
| `defect-group-big:font` | attempt 3/10 recorded (refused, reverted) — row still open, 7 left |

## Subagents — two deployed, both read-only audits

| Agent | Question | What it found |
|---|---|---|
| frozen-row readiness audit | For each of the 13 open frozen rows, is there a landable change left? | 8 of 13 exhausted; only `column`'s `TXT-P2-RAISED.patch` still applied unrefuted (this run measured it inert). Corrected two record errors: `field` DOES own a Google check (`51_field_values`, 3 docs); `50_annotation_text` fails on 0 documents today. Named the structural fact: all 45 one-check-from-clean documents fail `18_displacement`, whose group is skipped at 10/10 — so no row among the 13 can produce a clean document. |
| .txt leg audit | What is the .txt clean count, which documents fail, what unlanded fix exists? | `txt_gate.py --gate` reads **240 of 244 clean, 4 failing** (Prakashan_Print_Fidelity_Handbook t01+t12, eq-inline-01 t01, legal-pleading-us-02 t08, script-telugu-03 t12); `STRUCTURE-LAST.json` is a different instrument (t15–t18, 25 documents) and is not the clean count. All four failures have their row skipped at the limit; no landable .txt lever on record. |

## What remains

12 frozen rows still open: chars-missing, column, encoding, field, font, table, audit, colour,
header-footer, image, margin, stamp. Attempts left on them: ~70. Two of them moved this run
(column 2→3, font 2→3) and one closed.

**26 Dec 2026 · slot 21:59 → 22:33 IST · 33 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 108b18688a15b3fc |
| Age of that measurement | 184 min |
| STALE | newest measurement is 184 min old (limit 180) |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 124 documents |

## Progress

| Check-instances passing | **9818** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **821** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 205 restamped row(s): 205 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-23T20:42:18 (47 h ago); gate watermark: 12 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.70%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 22:20 | **reverted** | None/None | ATTEMPT 4/10 (25 Dec, fixer slot 21:0x IST) - THE DECLARATION INSIDE THE 12.75 PT BUCKET (247 tw), THE ONE BUCKET NEVER REQUESTED, IS REAL AND CLEARS NOTHING. Arm -Dp2w.belowBucket=1 in DocxWriter: on a uniform w:trHeight grid longer than ROW_RUNG_MAX_ROWS that Google lays one bucket too tall (laidT |
| 22:35 | **reverted** | None/None | ATTEMPT 2/10 (25 Dec, fixer slot 22:0x IST) - THE EMISSION HALF ALONE (drawnPt, hunk 1 REMOVED), the arm the 23 Dec attempt-1 finding named: it says the sizePt/size split is real but the dose is wrong and the next attempt should drop the glyph-field scaling. Change: FINDINGS/22DEC-041122-THE-TEXT-IS |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 21:25** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeT-25` |  | - | - | not recorded |
| `gateC-25` |  | - | - | not recorded |
| `defeA-25` |  | - | - | not recorded |
| `txtA-25` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 21:59 → 22:33 · 33 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 68 |
| Longest silence | **10.9 min** — from 22:04:18, after `Stage B: reading the row-height code for the 247-tw below-bucket arm o` |
| Silences over 2 min | 4 |
| Time with no tool call | **22 min of 33 = 66%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **16 min** | `#############` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `#########` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 147. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 147 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
