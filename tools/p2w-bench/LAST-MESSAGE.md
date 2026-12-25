# P2W Fixer - Run Report

**25 Dec 2026 · slot 13:27 → running IST · 4h 10m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **0** of 244 |
| Engine the count describes | 1d44b3a95c7de533 |
| Age of that measurement | 66 min |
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
| **Self-check** | **3 disagreement(s)** - .txt age: measured 8.1 h ago vs nothing re-measures it on a schedule; subagents: 2 deployed vs no FINDINGS filename carries txt failing docs - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       28 clean of 226 scored in Google;  240 clean of 244 in txt vs the stores say: ['today       0 clean of 9 scored in Google;  240 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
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

**This attempt: Stage B, slot 17:02-17:40 IST. 0 documents became clean; 0 frozen rows closed.**
Google refused 0 and LibreOffice refused 0 of 244, so Stage A is closed and the gate is the frozen
snapshot - 68 frozen, **15 still open**, 136 deferred. `classpick.py` still answers
`PENDING FIRST: 15 frozen row(s) still open`.

1. **`defect-group:txt-structure` attempt 5 of 6 - the table kept in its own position by y-band.
   Refuted and reverted.** `TxtWriter.pageOrderByColumn()`: the `Table -> return natural` guard
   replaced by a tables list and the emission rebuilt as y-bands. Built 8 s, corpus converted
   244/244, 12 of 244 `.txt` moved. `txt-structure.py --corpus` **26 -> 25**:
   `report-2col-table-spanning-both-columns` `t16_columns` FAIL -> PASS. The .txt gate (gate_metrics
   + gate_compare, 244 documents): **GATE FAILED, 2 regressed** - report-2col rows 25/35 -> 21/35
   (4 rows torn) and newsletter-3col-header-footer rows 25/57 -> 21/57. Arm B added a same-baseline
   straddle exemption: report-2col's rows preserved at 25/35, but the gate fails on **9 documents at
   t08_line_order**. Why: `-Dp2w.sdbg` shows EVERY straddling paragraph in those 11 documents is
   L=1 R=1 lines=2 - shape cannot separate a torn row from a running head. Reverted, corpus
   reconverted at HEAD (0 of 244 `.txt` differ), `regress.py --check` PASS.
2. **Stage D - `txt_gate.py` blamed the writer for a stale ratchet.** It printed "the txt ratchet
   refused: a document got worse" for every nonzero `txt_rank.py` exit. Exit 3 is STALE MARKS.
   Fixed: it now names the exit code, prints the reason and says nothing was proved.
3. **Stage D - the .txt ratchet was inert and is live again.** `verify_txt.py` moved twice on 25 Dec
   (af4f8f525, faf105d08) after `RATCHET-TXT.json` was stamped f0a8ee791c9a, so `txt_rank.py` exited 3
   and compared nothing for two days. Re-scored the corpus with the live instrument 18d2c574309a
   (244 scored, 240 clean, 4 failing - the same 4) and re-stamped the marks with a reason; the old
   marks are archived as `RATCHET-TXT-20261225T120337.json`. After: `txt_rank.py --limit 2` prints
   "ratchet: no document got worse".

Another fixer attempt in the same slot landed `defect-group-big:margin` attempt 3/10 (sz>=8
border-inset, Google +2 checks / -0, LibreOffice +2 / -0, LibreOffice clean 74 -> 75) - that is its
report, not this attempt's.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-25 09:35** - 8.1 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **240** (98.4%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `t16 table-position reading` | where the table sits in reading order on the t16 documents, and what change keeps it in place | 17:0x | yes - FINDINGS/defect-group:txt-structure-25DEC-TABLE-BAND-... | 6 min |
| `frozen-row ledger audit` | count integrity of the 15 open frozen rows in ATTEMPTS.json | 17:1x | yes - FINDINGS/25DEC-FROZEN-ROW-LEDGER-COUNT-AUDIT-25DEC-fixer.md | 3 min |

The table-position agent found only 68_journal_wide_table_spanning and report-2col have a table
between the columns (65, eq-mixed-06, magazine have none) and proposed the y-band emission this
attempt measured. The audit found `defect-group-big:gate` attempts 8 against 10 history entries (2
of them leads, so 8 is the real count), `defect-group-big:field` attempts 2 with an empty history,
sibling-tier sums differing for header-footer (4 vs 3) and margin (2 vs 1), and four routes that
close a defect-group row besides its limit.

## Timing

| | |
|:--|:--|
| Slot window | 13:27 → running · 4h 10m |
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

**Stage B.** Google refused 0, LibreOffice refused 0 of 244; the frozen snapshot owes 15 rows.

1. `defect-group:txt-structure` is at **5/6** - one attempt left. The angle is in
   `FINDINGS/defect-group:txt-structure-25DEC-TABLE-BAND-CLEARS-report-2col-t16-BUT-STRADDLE-EXEMPTION-BREAKS-t08-25DEC-fixer.md`:
   the y-band emission clears report-2col's t16_columns, so the straddle exemption has to be scoped
   to the page's own row band (a running head or a folio must keep being split), not to the
   paragraph's shape - every straddler measured is L=1 R=1 lines=2.
2. The other 14 frozen rows are untouched by this attempt, at 1-4 attempts against limits of 6 or 10.
3. .txt is 240 of 244 clean and its ratchet now compares again; the 4 failing are t01/t08/t12 on
   Prakashan_Print_Fidelity_Handbook, eq-inline-01, legal-pleading-us-02, script-telugu-03.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
