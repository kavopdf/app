# P2W Fixer - Run Report

**27 Dec 2026 · slot 13:31 → running IST · 36 min**
## Stage, and the arms this run carried

**STAGE B - the frozen snapshot.** Refusals are zero on both renderers: Google refused **0** and
LibreOffice refused **0** on the page count. The gate is `GATE-SNAPSHOT.json`: 68 frozen rows,
**4 still open** at the start of the run (defect-group-big:column, :field, :font, :table), **3 still
open** at the end.

**The row this run took: `defect-group-big:table`, attempts 9/10 and 10/10. Both reverted; the row
is now SKIPPED at its 10-attempt limit.**

**Attempt 9/10 - the "ruled outer grid wins over its unruled subset" arm.** `PdfToWord.keepTables`
dropped any table that contained a smaller table, so on 326_itr_computation the ruled 4x10 slab
grid was dropped in favour of the row-pass 4x7 table. Change: when the outer table is `ruled` and
the inner one is not, keep the ruled grid. Built (`fad5a5e57bc2d9a2`), corpus converted 244/244.
Measured: 5 of 244 `word/document.xml` moved (all Indic documents), `63_table_rows` failures
6 -> 6 - 326, 314 and itr-computation-with-slab-table unchanged. `TableDump` shows the ruled slab
table is never built for that region, so `keepTables` was not the drop point. Reverted.

**Attempt 10/10 - the adjacency-gated word-cut join in `tableFromCells`.** A sub-agent trace found
the real loss point: `PdfToWord.java:9087`, the word-cut guard, drops the whole 4x10 slab lattice
because three centred label rows straddle the rules with a 0.0 pt gap ("T|ax before cess",
"Health an|d education ce|ss @ 4%", "T|otal tax payabl|e"), while every other document where the
guard fires has its two cells 52.7-220 pt apart. Change: join touching fragments into the cell the
run started in (continuing across a second rule); a gap > 0.5 pt still drops the table. Built
(`9f40c6306db5ccdb`), corpus converted 244/244, 3 of 244 `.docx` moved.

Measured in Google (release `p2w-tbl10-27dec`, `gcheck --suffix tbl10a`, 3 of 3 scored):

| document | HEAD | with the change |
|---|---|---|
| 326_itr_computation | 45/47, fails 18_displacement, **63_table_rows** | 44/47, fails 18_displacement, **43_within_10pt_x**, **47_margins** |
| 041122-Account_Opening_Form | 26/47 | 26/47 (identical set) |
| Account_Opening_Form_Fillable_filled | 24/47 | 24/47 (identical set) |

326 gains `63_table_rows` (the docx table goes 4x7 -> 4x10, the three joined rows read correctly)
and loses two position checks because the three ruled rows push the sheet down: net -1. No
document gets worse forbids the trade. Reverted, the 6 store records restored from HEAD, engine
`dc5072e4a11656a6`, corpus reconverted 244/244.

**Patches in hand: 2. Landed: 0.** **Rows closed: 1** - `defect-group-big:table` closed by its
kind's limit (attempt 10/10).

## Stage D - one pipeline fix, landed

`gverify._record_current` read a stale partial pod build as evidence: at boot this clone had 155
`.docx` from an older engine and no stamp, so `snapshot.py` read 5 frozen rows open + 1 undecided
and `classpick.py` refused on 5, while the same commit on a built pod read 4 open, 0 undecided.
Fix: when the build stamp does not certify the cache as a whole build of the engine in the tree,
defer to the committed manifest (`benchmarks/DOCX-HASHES.json`) before calling a record stale.
Test `tools/p2w-bench/test_record_current_stale_build.py` (13 cases, all pass). Committed
`fbf5ab041`. Revert leg `selfcheck.py --save`: 220 tools parse clean, exit 0.

## What remains

- Snapshot: `defect-group-big:column` (8/10), `defect-group-big:field` (3/10),
  `defect-group-big:font` (4/10) - 3 frozen rows open, so Stage C is still shut (`classpick.py`
  exit 3, PENDING FIRST).
- `63_table_rows` now fails on 5 of 244 (326 not fixed; 314 and itr still fail; the row is skipped).
- Sub-agents: 2 deployed (both read-only Explore) - 60_page_border mechanism (the Google failures
  are the 47 anchored text boxes / 53 chars Google does not render; the caption in footer1.xml is
  not the cause; the share5 rise is a stale 19 Nov baseline and the live row is a regression-proxy)
  and the 326 slab lattice trace (found `PdfToWord.java:9087` and the 0.0 pt adjacency gap).




## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | dc5072e4a11656a6 |
| Age of that measurement | 93 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **50** documents - one class fix finishes each outright |
| 2 checks from clean | 51 documents |
| 3 or more | 115 documents |

## Progress

| Check-instances passing | **9841** of 10639 (92.5%) on 244 documents |
| Check-instances still failing | **798** |
| Kept attempts vs documents clean | **46** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:772f4b9e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries clas60page-01-01, clas326slab-01-0 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Queued for re-measure | gate watermark: 3 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.03%** — mean 6.71 → 14.91 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 13:41 | **reverted** | None/None | ATTEMPT 9/10 (27 Dec, this run) - THE 'RULED OUTER GRID WINS OVER ITS UNRULED SUBSET' ARM, the row-set lever the 27 Dec sub-agent named (FINDINGS/27DEC-TABLE-NEXT-ARM-AFTER-ATTEMPT-8-27DEC-agent.md section 4). Change: PdfToWord.keepTables (line ~1464) dropped any table that CONTAINED a smaller table |
| 14:02 | **reverted** | None/None | ATTEMPT 10/10 (27 Dec, this run) - THE ADJACENCY-GATED WORD-CUT JOIN in tableFromCells (PdfToWord.java:9082), the lever the 27 Dec agent trace named (FINDINGS/27DEC-TABLE-326-RULED-PASS-LOSES-THE-SLAB-LATTICE-27DEC-agent.md): the ruled slab lattice IS found (4x10) and thrown away by the word-cut gua |

## Why nothing moved, in this run's own words

> Both frozen-row attempts this run were reverted after measurement, and the row they belonged to
> (defect-group-big:table) is now SKIPPED at its 10-attempt limit. The reason nothing became clean
> is structural, not a mistake in the arm.
>
> Attempt 9 assumed the ruled 4x10 slab table on 326_itr_computation was being dropped by the
> keepTables containment loop. It was not: TableDump shows the ruled table is never built for that
> region, and the change moved five unrelated Indic documents and left 63_table_rows at 6 of 244.
>
> Attempt 10 used the sub-agent's trace and hit the real line (PdfToWord.java:9087, the word-cut
> guard). The adjacency-gated join does exactly what it promises: the docx table goes 4x7 -> 4x10,
> the three straddling rows are joined correctly, and 63_table_rows passes. But the three ruled rows
> it restores push the sheet down, so Google drops 43_within_10pt_x and 47_margins: 45/47 -> 44/47.
> The check that counts rows and the checks that measure position pull in opposite directions on
> this document, and "no document gets worse" decides between them.
>
> What that leaves: 63_table_rows still fails on 5 of 244; the three remaining frozen rows (column
> 8/10, field 3/10, font 4/10) have no untried lever on record; and Stage C stays shut behind them.
> The one pipeline defect this run did find - the gate reading a stale partial pod build as
> evidence - is fixed and tested.

### The run before this one said

>
>
>

Accounts share 4% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-27 09:20** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `clas60page-01-01` | 60_page_border: Google failures are the 47 anchored  | 14:07 | - | - |
| `clas326slab-01-01` | where the ruled pass loses the 326 slab lattice: Pdf | 14:07 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 13:31 → running · 36 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 19 |
| Longest silence | **21.6 min** — from 13:41:10, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **34 min of 35 = 96%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **8 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **27 min** | `#################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 132. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 132 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
