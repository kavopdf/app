# P2W Fixer - Run Report

**25 Dec 2026 · slot 13:27 → running IST · 2h 17m**
## This run — Stage B, one frozen row attempted with a full-corpus measurement, nothing landed

**Stage: B.** Both refusal counts are 0, so the gate is the frozen snapshot: **15 of its 68 rows are
still open** (all 15 are `defect-group*` rows). Google refused **0** of 244, LibreOffice refused
**0** of 244. Google clean **28**, LibreOffice clean **74**, .txt clean **240** of 244.
`classpick.py` still answers `PENDING FIRST: 15 frozen row(s) still open`.

**Attempt 2 of 10 — `defect-group-big:margin`.** The 23 Dec finding named
`patches/47-margins-cell-border-inset.patch` as measured and unlanded. **It no longer applies** —
`git apply --check` fails: the cell emitter was refactored since 23 Dec. Rebased by hand into
`DocxWriter.table()`: `leftBorderTw = sideSz * 5 / 2` on the cell's own left border (left in column
0, insideV elsewhere), `indTw = max(0, insetTw - leftBorderTw)` used for the emitted `w:ind`.
Measured in the emitted XML: `404_sudoku_grid` cell indents 318 -> **278 tw** (40 tw = 2 pt).

* Engine built, corpus converted, **82 changed `word/document.xml`** measured in **Google** (release
  `p2w-margininset-25dec`, `gcheck --suffix marg25/marg25b/marg25c`, 244 of 244 Google records then
  on this build's docxml) and in **LibreOffice** (same 82, via `collect_lo`).
* **Google: 3 checks gained, 1 lost.** Gained `330_cad_drawing_sheet` 42->43 (`47_margins`),
  `Prakashan_Print_Fidelity_Handbook` 28->29 (`42_justification_edges`),
  `table-with-rotated-header` 42->43 (`47_margins`). **Lost `table-with-merged-cells` 46/47 -> 45/47
  (`23_line_pitch`).** 78 unchanged, refused 0 -> 0. Google clean 28 -> 28 (no document becomes clean).
* **LibreOffice: 3 gained, 0 lost** (`404_sudoku_grid` 46->47, `76_devanagari_table` 45->46, Prakashan
  29->30). LO clean 74 -> 75 on the changed set.
* **The 23 Dec claim did not reproduce**: `404_sudoku_grid` in Google is 43/47 before and 43/47
  after, `47_margins` still failing (the 23 Dec finding recorded 43/47 -> 44/47 there).
* **Not landed — NO DOCUMENT GETS WORSE.** One Google document lost a check, so the engine change and
  the re-measured store were both reverted (`gverify --report` back to 244 verified, 28 clean Google
  / 74 clean LO, 244 of 244 current on engine f909929be1cbc03c).
* A narrowing was tried first (wrap arithmetic on the page's own inset, subtract only in the emitted
  `w:ind`): **all 244 `word/document.xml` came out byte-identical**, so it changed nothing.
* Next lever named, not built: scope the subtraction by border weight (`sideSz >= 8`), measured
  expectation Google **+2 / -0**, LO **+2 / -0** (the one loss carries `w:sz=4`).

**Subagents: two deployed, both read-only.**

1. *23_line_pitch bucketing audit* — falsified my own hypothesis that the loss is the check's 2 pt
   column bucketing: `verify_google.py` builds columns from the **source only** and the render's
   buckets only gate the pairing, so a horizontal shift cannot move `median(_d)`. The loss is real.
2. *Audit of the other 13 frozen defect groups* — from the group listings only: `annotation` and
   `colour` look exhausted; `audit` and `txt-structure` need a file read; the rest name an
   apparently untried mechanism. Suggested next order: txt-structure -> chars-missing -> stamp ->
   header-footer -> image.

**Rows closed: 0.** **Patches in hand: one** (the rebased border-inset), measured, not landed.
**Attempts recorded: 1** (`defect-group-big:margin`, now 2 of 10). Snapshot 15 open, before and after.
The finding is committed as
`FINDINGS/25DEC-MARGIN-BORDER-INSET-REBASED-GOOGLE-3-GAINED-1-LOST-REVERTED-25DEC-fixer.md`.



## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | f909929be1cbc03c |
| Age of that measurement | 192 min |
| STALE | newest measurement is 192 min old (limit 180) |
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
| **Self-check** | **2 disagreement(s)** - .txt age: measured 6.2 h ago vs nothing re-measures it on a schedule; subagents: 2 deployed vs no FINDINGS filename carries txt failing docs - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | oldest Google verdict 2026-12-23T01:03:22 (57 h ago); gate watermark: 15 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 15:33 | **reverted** | None/None | ATTEMPT 1/10 - the 23DEC unlanded patch patches/47-margins-cell-border-inset.patch REBASED onto HEAD (DocxWriter.java table(): leftBorderTw = sz*2.5 on the cell's own left border; indTw = max(0,insetTw-leftBorderTw) used for the emitted w:ind; pInsetA for wrap arithmetic kept on page geometry). Engi |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> The only document that became clean this run was 41_coloured_headings_white_bg, on the exact-line-box
> pass — and the same pass cost four Google documents one check each, so it was reverted and no
> document is clean on the tree. The clean count is 28 before and 28 after: the work this run did was to
> measure a class that had never been measured whole (the 19 solo-18 documents that carry an exact line
> box below Google's floor) and to close one frozen row at its attempt limit.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 09:35** - 6.2 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_displacement lever audit` |  | - | - | not recorded |
| `txt failing docs audit` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 13:27 → running · 2h 17m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 32 |
| Longest silence | **81.9 min** — from 14:20:27, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **126 min of 134 = 94%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **2h 02m** | `####################` |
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
