# P2W Fixer - Run Report

**25 Dec 2026 · slot 13:27 → running IST · 51 min**


## This run — Stage B, one frozen row closed, two attempts measured, nothing landed

**Stage: B.** Both refusal counts are 0, so the gate is the frozen snapshot: 15 of its 68 rows are
still open. Google refused 0 of 244, LibreOffice refused 0 of 244. Google clean **28**, LibreOffice
clean **74**, .txt clean **240** of 244.

**Attempt 1 — `defect-group-big:text-position`, 10 of 10. Row closed at its limit (SKIPPED); the
snapshot went 15 -> 14, and back to 15 when another run's audit re-opened `defect-group-big:gate`.**

* Lead: the 22 Dec finding censused the exact-line-box pass (`linebox.py`) at 19 solo-18 documents and
  had measured only 7. The other **13, measured in Google** (release `p2w-linebox13-25dec`,
  `gcheck --build-from`, 13 of 13 scored, 0 refused): `41_coloured_headings_white_bg` 41/42 ->
  **42/42 CLEAN**, the other 12 unchanged, LibreOffice unchanged on all 13. Class now measured whole:
  19 documents, 2 clear, 0 lost, 0 refused.
* Then the pass as a **default**, whole corpus (`linebox.py enabled()` default on; corpus rebuilt
  244/244; **99 of 244 `word/document.xml` moved**; all 99 measured in Google, release
  `p2w-linebox-all-25dec`, 99 of 99 scored): **Google clean 28 -> 29**, **35 documents gain a check**,
  **4 lose one** (76_devanagari_table 44->43 `47_margins`, balance-sheet-and-profit-loss 45->44
  `23_line_pitch`, checkbox-acroform-08 39->38 `59_shape_anchor`, script-telugu-03 36->35
  `34a_span_size_match`), 0 refusals. LibreOffice: 4 gain, **3 lose one**.
* **Not landed**: NO DOCUMENT GETS WORSE — four Google documents and three LibreOffice documents lose
  one check each, on four different checks, so no single scope predicate removes them. Reverted,
  corpus rebuilt at HEAD `f909929be1cbc03c`, store restored, `gverify --report` back to 244 verified /
  28 clean / 0 refused / 244 of 244 current.

**Attempt 2 — `defect-group:txt-structure`, 4 of 6.**

* Lead: the table guard at `TxtWriter.java:788` returns every page carrying a table untouched, and all
  five `t16_columns` documents carry a table. Baseline this run: `txt-structure.py --corpus` **26**
  documents failing, row integrity 8413 of 9572 (87.9%).
* Variant A (a table at the tail no longer ends the reorder): built, corpus reconverted, **26 -> 26**
  — inert, none of the five carries its table at the tail.
* Variant B (the guard removed entirely, tables appended after the columns): **26 -> 25**,
  `report-2col-table-spanning-both-columns` clears `t16_columns` — and the gate refuses it:
  `regress-txt-gate.sh` **GATE FAILED**, that document's rows 25/35 intact -> 21/35 intact. The one
  document the arm clears is the one whose rows it breaks. Reverted; txt store restored to HEAD.

**Subagents: 2 deployed.** One read every recorded lever for `18_displacement` (208 of 244 fail it, 43
fail nothing else) and returned the refuted list plus six untried leads — the one taken here was the
unmeasured 13. One audited the 4 failing .txt documents and named the untried `TxtWriter.java:788`
lever this run then measured.

**Patches in hand: 2, both measured, neither landed** (one line of code each, both reverted on a
measured regression). Rows closed 1. Attempts recorded 2. Both findings are committed under
`FINDINGS/25DEC-*`.

## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 107 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **74** on the engine in the tree, **74** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **42** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 115 documents |

## Progress

| Check-instances passing | **9815** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **824** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries txt failing docs - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | oldest Google verdict 2026-12-23T01:03:22 (56 h ago); gate watermark: 15 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **32** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.72%** — mean 6.71 → 14.95 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 14:04 | **reverted** | None/None | ATTEMPT 10/10 (25 Dec, fixer slot 13:19 IST) - THE EXACT-LINE-BOX PASS ON THE WHOLE POPULATION IT REACHES, DEFAULT ON: 35 DOCUMENTS GAIN A CHECK, 4 LOSE ONE, 0 REFUSALS, GOOGLE CLEAN 28 -> 29. Change: tools/p2w-bench/linebox.py enabled() default P2W_LINEBOX 0 -> 1 (tier 2 stays off), so the corpus p |
| 14:18 | **reverted** | None/None | ATTEMPT 4/6 (25 Dec, fixer slot 13:19 IST) - THE TABLE GUARD IN pageOrderByColumn: THE TAIL SCOPE IS INERT, REMOVING IT CLEARS ONE t16 AND BREAKS THAT DOCUMENT'S OWN ROWS. Change: TxtWriter.pageOrderByColumn() no longer returns the page on the first PdfToWord.Table (TxtWriter.java:788). Variant A (o |

## Why nothing moved, in this run's own words

> The only document that became clean this run was 41_coloured_headings_white_bg, on the exact-line-box
> pass — and the same pass cost four Google documents one check each, so it was reverted and no
> document is clean on the tree. The clean count is 28 before and 28 after: the work this run did was to
> measure a class that had never been measured whole (the 19 solo-18 documents that carry an exact line
> box below Google's floor) and to close one frozen row at its attempt limit.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 09:35** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_displacement lever audit` | Explore | 14:10 | - | not recorded |
| `txt failing docs audit` | Explore | 14:10 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 13:27 → running · 51 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 29 |
| Longest silence | **24.5 min** — from 13:39:28, after `Stage B: text-position attempt 10/10 - measuring linebox tier1 on the ` |
| Silences over 2 min | 4 |
| Time with no tool call | **44 min of 51 = 88%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **41 min** | `##################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 4 min, last heartbeat`
- `Stage B attempt recorded and reported; releasing the slot`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 149. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 149 item(s) you can close - run pending.py and take them in its order before the class below. READ FIRST: FINDINGS/22DEC-THE-ROW-IS-A-FOOTER-AT-180PT-PLUS-A-DROPPED-TOP-GAP-PLUS-035PT-A-LINE-22DEC-fixer.md. Row 1 (open:balance-sheet-and-profit-loss) is now attempt 3 of 3 and its three mechanisms are separated and measured: the foot band is -180 pt (the FOOTERGAP shave, refuted as a standalone arm on 22 Dec), page 2 starts 40 pt high (the dropped page-top gap), and both pages' pitch is 0.35 pt per line loose. Line counts are IDENTICAL (173 vs 173) so this is not a flow-length defect. Pay them in the order pitch -> top gap -> foot; the pitch term is measurable on one document in one Drive round trip with gcheck --tag <new> --suffix <new> --keep, so do not spend a corpus conversion before it moves the exported PDF's per-line dy.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
