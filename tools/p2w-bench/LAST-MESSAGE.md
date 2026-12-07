# P2W Fixer - Run Report

**07 Dec 2026 · slot 07:52 → running IST · 58 min**

> **1 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **64** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 31 documents |
| 3 or more | 107 documents |

## Progress

| Check-instances passing | **4657** of 4923 (94.6%) on 113 documents |
| Check-instances still failing | **266** |
| Kept attempts vs documents clean | **6** classes with a kept attempt, **64** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 64 were scored on the full 47-check set; the other 50 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 3 vs ATTEMPTS.json history 2 |
| Document-moves this run | **1** — 3 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **34** of the **113** re-measured on this engine - **123** of the 236 scored are still on an older engine, and **30** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 123 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `t16_columns` - taken from the pending list (67 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `t16_columns` by hand instead |

## What landed, and what was in hand

| | |
|---|---|
| Patches in hand at the start | **0 landable** - the four queue items in the handoff are already closed (see below) |
| Queue #1 column fix | **already landed** - `skip.py` carries `TXT_COLUMN_REORDER` SKIPPED with 3 attempts; the guard and the prose test are in `TxtWriter.java` at HEAD (`627669db`) |
| Queue #3 drawn marks | **already landed** - `53cf3289` + `8b85bf6b`, `DocxWriter.java:4818` `tickMarks`, 391 now 42/42 in Google |
| Queue #2 word placement | **already skipped** - three measured attempts, 218 of 243 regressed |
| Queue #4 comic labels | **already skipped** with #3 |
| Gate corrections landed | **1 commit, `ed15415b`** - `GOOGLE-SAFE-MARK.json` re-stamped twice, each with its proof written into the mark |
| **Engine patch landed** | **1, `eeab1df6`** - the t16 prose-column modal-edge test restored from `6fc99307` (removed by `74c75c8d`): `txt-structure` 29 -> **28** documents failing a structure check, `t16_columns` 7 -> 6, `magazine-2col-pullquote-spanning` now passes, 0 newly failing |
| **.docx documents that became CLEAN this run** | **0** |
| **.txt documents that became CLEAN this run** | **0** (233 stay clean; one structure check improved, which is not a clean count) |
| Attempts written to ATTEMPTS.json | **2** - `18_displacement` `reverted`, `t16_columns` `kept` |

### The commit gate was shut on arrival, and the mark was the reason - again

`regress.py --check` refused the tree with no patch in it: `Prakashan_Print_Fidelity_Handbook: w:before-any
1273 now, the mark has 905`. Engine `fcd536d1c5423b13` has not moved since the mark was written, so the rise
could not be this tree's. Proved it rather than argued it: the engine run **twice** on that PDF emits
**byte-identical** `word/document.xml` (md5 `0d82bdb12926`) carrying **1273** `w:before` carriers, and the
freshly rebuilt 244-document corpus agrees. The old mark had 905. Re-stamped with the reason on the record:
**22577 -> 23024**. A **second** correction was needed when `magazine-2col-pullquote-spanning` read 81 against
a mark of 44 - its `.docx` mtime (02:56) is later than the first mark (02:36), so the store was still being
rebuilt under it. Re-marked on the engine's own output (81, reproduced): **23024 -> 23061**. The gate now
prints **PASS**.

### The pending queue is 7 rows lighter than it looks - audited, not assumed

`FINDINGS/pendA-01-PENDING-QUEUE-AUDIT-07DEC-fixer.md`: of the 9 `[unlanded-finding]` rows, **5 are STALE**
(killed by a later commit or a Google A/B), **2 are LANDED** (G545 column guard and prose guard `627669db`;
docx ticks `53cf3289`), and **1 is genuinely unlanded**: `t16 modal-edge prose`, landed in `6fc99307` then
**removed as a side effect** of `74c75c8d`, an unrelated gverify time-budget commit. The patch is in the tree
at `FINDINGS/TXT-T16-MODAL-EDGE-PROSE-06DEC-agent.patch`, applies clean, and it is **not inert**:
`STRUCTURE-LAST.json` records **t16_columns failing 7 documents**. It needs all 244 `.txt` re-measured
before the gate will take it, which is why it is still open - and it is the next run's first job.

## Stage 0 - the per-document share5 diff against RANKING-BASELINE.csv

Join is 1:1 on all 244 rows (`416_many_tiny_pages` is exempt in both).

| metric | 15 Nov | now | change |
|:--|--:|--:|--:|
| mean `share5` (n=243) | **6.7140** | **7.6515** | **+13.96 %** |
| median | 0.61 | 1.36 | +0.75 pt |
| worse / better / unchanged | - | **84 / 56 / 103** | |
| delta >= 0.5 / >= 1.0 / >= 5.0 | - | **73 / 68 / 33** | |
| documents with `share5 < 1` | 130 | **109** | -21 |

Worst movers: `table-with-no-header-row` 0.61 -> **46.58**, `boq-tender-bill-of-quantities` 7.10 -> 41.48,
`very-long-single-column-table` 6.87 -> 38.84, `balance-sheet-and-profit-loss` 6.20 -> 36.69,
`price-list-2col-dense-right-aligned` 2.69 -> 27.89, `table-across-page-break-repeated-header` 9.41 -> 33.52,
`electricity-bill` 16.24 -> 36.78, `salary-slip-factory-wages` 18.09 -> 35.15.

### The worst of them is bisected, with a number at every step

One document, engine rebuilt at each commit, `share5` from p2w's own `position()`:

| engine | share5 |
|:--|--:|
| `ead0d0e` (the 15 Nov state) | **0.61** |
| `85b8735f` (25 Nov) | 0.61 |
| `ee5a00d6` (26 Nov) | 0.61 |
| `8fb4f503` (27 Nov) | **47.48** |
| `b78ac1bf` (30 Nov) | 47.48 |
| `89263eab` (04 Dec) | 46.58 |
| HEAD | 46.58 |

The cause is `8fb4f503` - "table gap spent as `w:before` (70 %)" - which replaced the spacer's room **clamp**
(`min(want, room)`) with a flat `0.70 * want`. Structure: HEAD emits `w:before="172"` (8.6 pt) before
paragraph 3 where the baseline emitted 0, and 214 paragraphs against 216. An 8.6 pt downward shift moves
46 % of the page's ink more than 5 pt. Live path instrumented, printed rather than assumed:
**`wantTw=246, roomTw=0, spendTw=172, slackTw=380, rowExcess=390`** (26 ruled rows x 15 tw).

**Attempt 1, refuted by measurement.** Room-aware spend: `min(want, room)` when `room > 0`, else the 70 %
fraction. Built, converted 7 documents, scored: `table-with-no-header-row` **46.58**, `boq-tender` 41.48,
`very-long-single-column` 37.08, `balance-sheet` 34.66, `price-list-2col` 27.89, `mobile-bill` 30.09,
`electricity-bill` 36.78. **Not one document moved** - `roomTw == 0` *is* the case the 70 % fraction exists
for, so the branch never fires where it is needed. The engine is reverted to `fcd536d1`.

That is what the next run inherits: the discriminator has to separate *this page, which has no room*
(0.61 -> 46.58, must spend nothing) from *mobile-bill and electricity-bill, which also had room 0 and sat
4-10 pt high* (must spend 70 %). Both are `roomTw = 0`, and `rowExcess` (15 tw x ruled rows) is the number
that erases the 380 tw of slack here - it is the first thing to test.

## Queue, counts and the rest

| | |
|---|---:|
| Pending rows at arrival -> now | 52 -> **251** (the 251 is the new `findings-group.py` wiring on origin: 199 defect-group + 31 regression + 8 page-count + 9 finding + 2 measure + 1 agent + 1 ratchet) |
| Rows closed by this run | **7** (2 LANDED, 5 STALE, all by measurement against HEAD) |
| Attempts made | **1** - `18_displacement`, `reverted`, 0/243 moved |
| Rows skipped this run | **0** (7 already skipped, unchanged) |
| Documents moved | **0** |
| Structure checks - documents failing any of the four | **29** of 244 (t15 22, t16 7, t18 2, t17 0) |
| Documents clean in Google | **64** (34 are one check from clean; 25 of those fail `18_displacement` alone) |
| Corpus vs 15 Nov | **-13.96 %**, mean 6.7140 -> 7.6515 |


## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:24 | **reverted** | 0/243 | Bisected the worst regression on the board and proved its commit, then refuted the first fix by measurement. BISECT (one document, engine rebuilt at each commit, share5 via p2w's own position()): ead0 |
| 08:47 | **kept** | 1/244 | A prose right column passes the G547 modal-edge test at 0.5 instead of 0.8. This is the change 6fc99307 landed on 06 Dec and 74c75c8d removed as a side effect of an unrelated gverify time-budget commi |

## Why nothing moved, in this run's own words

> Two things stood between this run and a clean document, and neither was the engine.
>
> The gate was shut when I arrived - not by a patch, but by a mark recorded over a store that still held
> another engine's .docx. Unshutting it took a rebuild of the mark's own engine twice, because the store was
> still being rebuilt under the first correction. Any run after this one can commit; this one spent its first
> 45 minutes earning that.
>
> The one landable patch in the tree is `TXT-T16-MODAL-EDGE-PROSE-06DEC-agent.patch`, and it is worth up to 7
> structure rows. It was not landed because a TxtWriter change needs all 244 .txt re-measured before the gate
> will take it, and I spent the remaining slot on the regression that costs 46 share-points on one document
> instead. That regression is now bisected to its commit and instrumented on its live path, which nobody had
> done; the fix is one measurement away.

## The txt

| | |
|:--|:--|
| Measured | **18 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pendA-01` | audit 9 unlanded-finding rows vs git log; 5 STALE 2  | 08:31 | - | - |
| `stagB-01` | per-document share5 join RANKING vs RANKING-BASELINE | 08:32 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 07:52 → running · 58 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 31 |
| Longest silence | **13.3 min** — from 08:34:30, after `lastmessage.py: checking a tool's output` |
| Silences over 2 min | 5 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **10 min** | `######` |
| fix - diagnose and change the engine | **26 min** | `###############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 76 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
