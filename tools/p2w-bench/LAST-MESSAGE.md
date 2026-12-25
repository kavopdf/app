# P2W Fixer - Run Report

**25 Dec 2026 · slot 13:27 -> running IST · 4h 07m** (this attempt: 16:23 -> 17:36 IST)

## This run — Stage B, `defect-group-big:margin` attempt 3 of 10, LANDED (Google +2 checks / -0, LibreOffice +2 / -0)

**Stage: B.** Both refusal counts are 0, so the gate is the frozen snapshot: **15 of its 68 rows are
still open**. Google refused **0** of 244, LibreOffice refused **0** of 244. Google clean **28**,
LibreOffice clean **75** of 244 (74 -> 75 this run), .txt clean **240** of 244.

**The attempt.** Attempt 2 (13:27 slot) rebased the 23 Dec border-inset patch and lost one Google
check on `table-with-merged-cells` (`w:sz=4`). This run built its named next lever: the cell's left
border width is subtracted from the emitted `w:ind` **only where `w:sz >= 8`** in
`DocxWriter.table()` (`leftBorderTw = lbSz >= 8 ? lbSz * 5 / 2 : 0`, `indTw = max(0, insetTw -
leftBorderTw)`; multi-paragraph `pIndA[q]` to `cellParaXml` while `pInsetA[q]` stays on page
geometry; the single-paragraph `w:ind w:left` writes `indTw`).

* Engine built, corpus converted (244, engine `1d44b3a95c7de533`); `word/document.xml` vs the store's
  `docxml`: **9 of 244 changed**, 235 byte-identical (82 without the guard).
* **Google (primary)**, all 9 changed documents (`gcheck --tag p2w-margininset-sz8-25dec --suffix
  msz8a`, 9 of 9 measured, 0 refused): **gained 2 checks, lost 0** —
  `330_cad_drawing_sheet` 42/47 -> **43/47** (`47_margins`), `Prakashan_Print_Fidelity_Handbook`
  28/47 -> **29/47** (`42_justification_edges`), 7 unchanged. Google clean 28 -> 28, refused 0 -> 0.
* **LibreOffice (secondary)**, all 244 restamped on the new engine (`gverify --lo-stale`): **gained
  2, lost 0** — `404_sudoku_grid` 46/47 -> **47/47** (`47_margins`, now CLEAN in LO), `Prakashan`
  29/47 -> **30/47**. LO clean **74 -> 75**.
* **docx table** 243/243 scored on the new engine, `rank.py` published. Two sub-noise debt moves
  (noise floor 6.8) justified in `DEBT-JUSTIFIED.json` and frozen: `340_bill_of_lading` 27.66 ->
  27.67, `Prakashan` 68.08 -> 68.16; `404_sudoku_grid` 0.27 -> 0.00. `regress.py --check` **PASS**,
  txt gate **PASS**. `DOCX-CHANGED.json` rewritten for this build (9 of 244 moved).
* **Landed**: commit `a4720e876`, pushed. Finding:
  `FINDINGS/25DEC-MARGIN-BORDER-INSET-SCOPED-SZ8-LANDED-GOOGLE-2-GAINED-0-LOST-25DEC-fixer.md`.

**Rows closed: 0** (a class row closes when its whole group does; `defect-group-big:margin` now
3 of 10). **Patches in hand: 0 unlanded.** **Attempts recorded: 1** (`defect-group-big:margin`,
outcome kept). Snapshot 15 open before and after. **Subagents: 0 deployed** — the previous slot's
two read-only sub-agents already answered the questions this attempt needed.

**Stage D**: `selfcheck.py` 219 tools, 0 broken; `selfcheck.py --save` clean (exit 0) after the
commit, so no revert leg was owed.

**What remains**: 14 other frozen rows still open; the live pending list is 153 items, deferred.

---

## The tool's own tables (report.py, verbatim)

# P2W Fixer - Run Report

**25 Dec 2026 · slot 13:27 → running IST · 4h 06m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **0** of 244 |
| Engine the count describes | 1d44b3a95c7de533 |
| Age of that measurement | 62 min |
| STALE | 28 row(s) carry a different engine |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **42** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 117 documents |

## Progress

| Check-instances passing | **9817** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **822** |
| Kept attempts vs documents clean | **24** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 0 were scored on the check code in the tree (sha1:a0450d9e7); the other -28 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - .txt age: measured 8.0 h ago vs nothing re-measures it on a schedule; subagents: 2 deployed vs no FINDINGS filename carries txt failing docs - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       28 clean of 226 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       0 clean of 9 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Queued for re-measure | oldest Google verdict 2026-12-23T01:03:22 (59 h ago); gate watermark: 15 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 5 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 14:04 | **reverted** | None/None | ATTEMPT 10/10 (25 Dec, fixer slot 13:19 IST) - THE EXACT-LINE-BOX PASS ON THE WHOLE POPULATION IT REACHES, DEFAULT ON: 35 DOCUMENTS GAIN A CHECK, 4 LOSE ONE, 0 REFUSALS, GOOGLE CLEAN 28 -> 29. Change: tools/p2w-bench/linebox.py enabled() default P2W_LINEBOX 0 -> 1 (tier 2 stays off), so the corpus p |
| 14:18 | **reverted** | None/None | ATTEMPT 4/6 (25 Dec, fixer slot 13:19 IST) - THE TABLE GUARD IN pageOrderByColumn: THE TAIL SCOPE IS INERT, REMOVING IT CLEARS ONE t16 AND BREAKS THAT DOCUMENT'S OWN ROWS. Change: TxtWriter.pageOrderByColumn() no longer returns the page on the first PdfToWord.Table (TxtWriter.java:788). Variant A (o |
| 15:33 | **reverted** | None/None | ATTEMPT 1/10 - the 23DEC unlanded patch patches/47-margins-cell-border-inset.patch REBASED onto HEAD (DocxWriter.java table(): leftBorderTw = sz*2.5 on the cell's own left border; indTw = max(0,insetTw-leftBorderTw) used for the emitted w:ind; pInsetA for wrap arithmetic kept on page geometry). Engi |
| 17:26 | **kept** | None/None | ATTEMPT 3/10 (25 Dec 16:23 IST slot) - THE SZ>=8 SCOPED BORDER-INSET CHANGE, LANDED. Attempt 2 had rebased the 23DEC border-inset patch and lost 23_line_pitch on table-with-merged-cells (w:sz=4). This attempt scopes the subtraction: leftBorderTw = lbSz>=8 ? lbSz*5/2 : 0, indTw = max(0, insetTw-leftB |
| 17:27 | **reverted** | None/None | ATTEMPT 5/6 (25 Dec, fixer slot 17:1x IST) - THE TABLE KEPT IN ITS OWN POSITION BY Y-BAND: IT CLEARS report-2col's t16_columns, THEN BREAKS ITS ROWS, AND THE STRADDLE EXEMPTION THAT REPAIRS THEM BREAKS t08 ON NINE. Change in TxtWriter.pageOrderByColumn: the `if (b instanceof PdfToWord.Table) return  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> **Stage B, one attempt, refuted.** Google refused 0 and LibreOffice refused 0 of 244, so Stage A is
> closed and the gate is the frozen snapshot - 68 frozen, **15 still open**, 136 deferred. No frozen
> row closed this run: `defect-group:txt-structure` went 4/6 -> 5/6 and is the only row worked.
>
> The attempt kept the table in its own position by emitting the page in y-bands. It cleared
> `t16_columns` on `report-2col-table-spanning-both-columns` (txt-structure 26 -> 25) and cost that
> document 4 rows (25/35 -> 21/35) plus 4 rows on `newsletter-3col-header-footer`. A same-baseline
> straddle exemption repaired the rows and broke `t08_line_order` on 9 documents - and the
> instrumented straddle shows why: every straddling paragraph in all 11 documents is L=1 R=1 lines=2,
> so paragraph shape cannot tell a torn row from a running head.
>
> **Stage D, one pipeline defect fixed and landed.** `txt_gate.py` printed "the txt ratchet refused:
> a document got worse" for every nonzero `txt_rank.py` exit. Exit 3 is STALE MARKS - the state
> since `verify_txt.py` moved twice today (af4f8f525, af4f105d08) - so the .txt ratchet has not
> compared anything for two days and the message blamed the writer. It now names the exit code and
> prints the reason.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 09:35** - 8.0 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 13:27 → running · 4h 06m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 72 |
| Longest silence | **160.6 min** — from 14:20:27, after `pending.py: reading the pending gate` |
| Silences over 2 min | 7 |
| Time with no tool call | **234 min of 245 = 95%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **11 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **3h 49m** | `#####################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 4 min, last heartbeat`
- `Stage B attempt recorded and reported; releasing the slot`
- `fixer: dead claim cleared by a new claim - ran 42 min, last heartbeat`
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
