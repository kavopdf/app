# P2W Fixer - Run Report

**28 Nov 2026 · slot 16:47 → 17:01 IST · 13 min**

> **Nothing was kept, and both attempts were measured in Google.** The second closes `18_displacement` on
> `320_balance_sheet_statutory` and opens two other checks, 46/47 -> 45/47, so the ladder construct is now
> bounded from both ends by measurement. The two agents found the two things that were wrong with the tools
> rather than the engine: check 60 is an instrument misread, and the Regressions row named the improvements.

## Progress

| Check-instances passing | **8480** of 9011 (94.1%) on 213 documents |
| Check-instances still failing | **531** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - kept change: 5 code commit(s) in this window, first: txt: restamp the .txt table on the current engin vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; subagents: 2 deployed vs no FINDINGS filename carries 60_tA-01, 415_A-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (63 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 16:47 | **lead** | 0/None | per-row ladder declaration: `FOOT_ROOM_MIN_TW` 100->75 plus a per-row `d` minimising `|laid(d)-pitch|`. `320` emits 275/245 tw against the HEAD 280/260. Google: 46/47, `med_dy 7.2 -> 0.4`, `worst_dy 16.2 -> 4.5`; `18_displacement` still fails on the +0.25 pt/row bias |
| 17:16 | **lead** | 0/None | dither the rung: carry `rungDriftPt` down the table and declare each row at the `u` that cancels it (275,260,275,... / 245,260,...). Google on `320`: **45/47** - `18_displacement` PASSES (`worst_dy 2.8`, `bad_pages []`) but `46_text_crossing_rule` and `59_shape_anchor` open. Net loss |
| | | | Both engine changes reverted; engine rebuilt to HEAD; `320` re-measured in Google at HEAD to restore its row (46/47, `med_dy 7.2`, `worst_dy 16.2`, `a05b20eb`, 11:14 today) |

## Why nothing moved, in this run's own words

`18_displacement` is a **ladder bias**, and this run walked it from both ends. Google lays a declared
`w:trHeight` on `laid(d) = 0.75*(round(d/0.75)+1)`, so a 14.00 pt row can only be declared to land at
**+0.25 pt** (275 tw) or **-0.50 pt** (255/260 tw) - nothing in between. Sixteen rows of +0.25 is the
`worst_dy 4.5` that still fails. Cancelling it with -0.50 rows closes the check (`worst_dy 2.8`) and pays
`46_text_crossing_rule` and `59_shape_anchor`, because the rows that must give up the rung have only 4.25 pt
and 3.75 pt of clearance and a -0.50 row is a 1.25 pt shrink.

**So the declaration arithmetic is spent.** The next lever is the **rule**: if a row's bottom rule is drawn
from the row's own box instead of the page's edge, a shorter row moves its rule with its text and 46 stops
charging the shrink. That is a different construct in a different place, and it should be proved on `320` with
the three-call loop before anything else is built.

**The tool that was lying is fixed.** Every report since the row was written printed the three biggest
IMPROVEMENTS as its "Regressions" examples, next to a count of the real regressions. Measured on the two
documents it named every time: `415_inline_images` 89.04 -> 0.00 and `411_nested_xobject_transforms`
31.05 -> 0.00, where 0.00 is the best possible share5, and `415` is CLEAN at 42/42 in Google. `report.py` now
lists the regressed documents, largest first - verified independently against `RANKING.csv`:
`table-with-no-header-row` 0.61 -> 47.48, `boq-tender-bill-of-quantities` 7.10 -> 41.95,
`very-long-single-column-table` 6.87 -> 41.14.

**And check 60 was measuring the wrong edge.** The agent's own measurement over the 56 store-failing
documents: the produced `.docx` table is a median **1.000x** the source's (max 1.342x, none at 2.0x). The
"2.4x" is the source's masthead edge being filed into a table column by the check's left-edge clustering.
Ceiling if fixed: **5** documents. Do not spend a run on table geometry for that class.

The Google loop is cheap and proven: stage into `/scratch/output`, mint the `s3key` with the platform `upload`
tool, `GOOGLEDRIVE_CREATE_FILE`, export, `gverify.py --collect`. One document is ~90 s of Drive calls, so an
engine change is measurable inside a slot - this run did it three times.

### The run before this one said

> `18_displacement` is a **ladder bias**, and this run walked it from both ends. Google lays a declared
> `w:trHeight` on `laid(d) = 0.75*(round(d/0.75)+1)`, so a 14.00 pt row can only be declared to land at
> **+0.25 pt** (275 tw) or **-0.50 pt** (255/260 tw) - nothing in between. Sixteen rows of +0.25 is the
> `worst_dy 4.5` that still fails. Cancelling it with -0.50 rows closes the check (`worst_dy 2.8`) and pays
> `46_text_crossing_rule` and `59_shape_anchor`, because the rows that must give up the rung have only 4.25 pt
> and 3.75 pt of clearance and a -0.50 row is a 1.25 pt shrink.
>
> **So the declaration arithmetic is spent.** The next lever is the **rule**: if a row's bottom rule is drawn
> from the row's own box instead of the page's edge, a shorter row moves its rule with its text and 46 stops
> charging the shrink. That is a different construct in a different place, and it should be proved on `320` with
> the three-call loop before anything else is built.
>
> **The tool that was lying is fixed.** Every report since the row was written printed the three biggest
> IMPROVEMENTS as its "Regressions" examples, next to a count of the real regressions. Measured on the two
> documents it named every time: `415_inline_images` 89.04 -> 0.00 and `411_nested_xobject_transforms`
> 31.05 -> 0.00, where 0.00 is the best possible share5, and `415` is CLEAN at 42/42 in Google. `report.py` now
> lists the regressed documents, largest first - verified independently against `RANKING.csv`:
> `table-with-no-header-row` 0.61 -> 47.48, `boq-tender-bill-of-quantities` 7.10 -> 41.95,
> `very-long-single-column-table` 6.87 -> 41.14.
>
> **And check 60 was measuring the wrong edge.** The agent's own measurement over the 56 store-failing
> documents: the produced `.docx` table is a median **1.000x** the source's (max 1.342x, none at 2.0x). The
> "2.4x" is the source's masthead edge being filed into a table column by the check's left-edge clustering.
> Ceiling if fixed: **5** documents. Do not spend a run on table geometry for that class.
>
> The Google loop is cheap and proven: stage into `/scratch/output`, mint the `s3key` with the platform `upload`
> tool, `GOOGLEDRIVE_CREATE_FILE`, export, `gverify.py --collect`. One document is ~90 s of Drive calls, so an
> engine change is measurable inside a slot - this run did it three times.
>
>
> `18_displacement` is a **ladder bias**, and this run walked it from both ends. Google lays a declared
> `w:trHeight` on `laid(d) = 0.75*(round(d/0.75)+1)`, so a 14.00 pt row can only be declared to land at
> **+0.25 pt** (275 tw) or **-0.50 pt** (255/260 tw) - nothing in between. Sixteen rows of +0.25 is the
> `worst_dy 4.5` that still fails. Cancelling it with -0.50 rows closes the check (`worst_dy 2.8`) and pays
> `46_text_crossing_rule` and `59_shape_anchor`, because the rows that must give up the rung have only 4.25 pt
> and 3.75 pt of clearance and a -0.50 row is a 1.25 pt shrink.
>
> **So the declaration arithmetic is spent.** The next lever is the **rule**: if a row's bottom rule is drawn
> from the row's own box instead of the page's edge, a shorter row moves its rule with its text and 46 stops
> charging the shrink. That is a different construct in a different place, and it should be proved on `320` with
> the three-call loop before anything else is built.
>
> The Google loop is cheap and proven: stage into `/scratch/output`, mint the `s3key` with the platform `upload`
> tool, `GOOGLEDRIVE_CREATE_FILE`, export, `gverify.py --collect`. One document is ~90 s of Drive calls, so an
> engine change is measurable inside a slot - this run did it three times.
>
> **On the self-check.** `report.py` reads `attempt 131` as a kept change because its subject says "18 closes".
> It touches no file under `app/`. Nothing was kept, the engine is byte-identical to HEAD, and `measure_gate.py`
> confirms tree = engine `a05b20eb05fe0fc8`.
>
>
> **Three things were measured. The first unblocks every future slot, the third moved the drift 3x closer to
> zero, and none of them turned a document CLEAN — which is the standard, so the honest count is 0 kept.**
>
> **1. The Google loop works today, and the blocker that said it did not is wrong.** `BLOCKERS.md` recorded at
> 12:15 today that a locally built `.docx` cannot reach Google because the upload call needs an `s3key`, and
> concluded only a public probe branch works. The `s3key` is minted by the platform `upload` tool — which is
> not importable and not named `GOOGLEDRIVE_*`, which is why runs looking only at the Drive tools conclude it
> does not exist. It refuses a file under `/scratch/work` **before** any Drive call, and the refusal arrives as
> the Drive tool's 403 "file key does not belong to this project or session" — read as a permission problem by
> three earlier runs, and it is a path rule. `bank-statement-5-pages` was put through the three calls end to end
> and scored **42/47**, failing exactly the five checks already stored for it, with `med_dy -54.1` on the same
> engine. The path reproduces the stored number, so it measures the same thing.
>
> **2. `ROW_RUNG_UNDER_TW` is inert, and that refutation saved the slot from a wrong change.** 21 rows x 0.75 pt
> = 15.75 pt matched `320`'s `worst_dy` 16.2 too well to ignore, so the constant went 10 -> 25 twips. The emitted
> heights were identical at both settings — all 21 rows write 280 twips — because the subtraction is guarded by
> `pitchBinds && footRoom` and one of them is false on every row. The constant cannot reach the document.
>
> **3. `footRoom` is the lever, and it is measured in Google both ways.** Instrumenting the row loop rather than
> reading it: `pitchBinds` is true on all 21 rows, `footRoom` is false on all 21, and the guard misses by 0.75 pt
> on one table and 1.25 pt on the other — it demands 5.0 pt of clearance below the lowest baseline and the rows
> have 4.25 and 3.75. At `FOOT_ROOM_MIN_TW = 75` the rows emit 270/250 twips instead of 280/260 and the rung
> finally runs: **`worst_dy` 16.2 -> 5.2 pt, `med_dy` 7.2 -> 0.4 pt**, still 46/47 because `18_displacement`
> keeps failing.
>
> **Why that is a lead and not a kept change.** `regress.py --check` refuses an unmeasured engine, and landing
> it means a corpus-wide Google re-measure and `--stamp` — 206 documents x 3 Drive calls, which is not a slot.
> So the change was reverted, the corpus rebuilt for HEAD, the gate re-run and passing, and `320` re-measured at
> HEAD so the stored row still describes the engine in the tree. What the next run inherits is a construct that
> is 11 pt closer with a named residual: T2's five rows are ladder-inert at 260 -> 250, because both land on
> 13.50 pt, and they need 240 twips to move. Apply both in one change, measure `320` first — three minutes with
> the loop above — and 19 documents that fail `18_displacement` alone are in reach.
>
>
> **Two things were measured and neither moved a document, and that is the honest shape of this slot.**
>
> The first is a blocker, and unblocking it was worth more than a document. `BLOCKERS.md` says, at 12:15
> today, that a locally built `.docx` cannot reach Google because the upload call needs an `s3key`, and
> concludes that only a public probe branch works. That is wrong: the platform `upload` tool mints an
> `s3key` for any file that is **already in a saved location**, and the reason four runs concluded otherwise
> is that a file under `/scratch/work` is refused *before* any Drive call, and the refusal arrives as the
> Drive tool's 403 "file key does not belong to this project or session" — which reads like a permission
> problem and is a path rule. `bank-statement-5-pages` was put through the three calls end to end today and
> `gverify.py --collect` scored it **42/47**, failing exactly the same five checks as the row already stored
> for it (`18_displacement, 25_invisible_text, 27_text_off_page, 44_header_footer, 59_shape_anchor`, engine
> `a05b20eb05fe0fc8`, `med_dy -54.1`). The path reproduces the stored number, so it measures the same thing.
> That is the reason any future slot can build an engine change and measure it in Google inside the slot.
>
> The second was an attempt on `18_displacement`, the biggest class (108 documents) and the one that decides
> whether 19 documents become CLEAN, since 19 of them fail that check **alone**. `320_balance_sheet_statutory`
> fails only `18_displacement` at `worst_dy 16.2` over 21 `w:trHeight` rows, and 21 x 0.75 pt = 15.75 pt — the
> quantum law's number to within a rounding. The hypothesis was that the engine's existing
> `ROW_RUNG_UNDER_TW = 10` twips (0.5 pt) under-declaration is short of the 0.75 pt rung and the residual
> accumulates; 25 twips should remove it.
>
> **The hypothesis is refuted, and the refutation is the result.** The engine was rebuilt with the constant at
> 25 and the corpus reconverted, and the emitted heights are identical: all 21 rows write `280` twips at both
> settings. The subtraction is guarded by `if (pitchBinds && footRoom && ...)` and one of those predicates is
> false for every row of a dense balance sheet — so the declaration is the raw pitch, uncompensated, and the
> rung is charged on top of it. The constant cannot reach this document at all. **The lever is `footRoom`,
> which asks whether the row's own text leaves 5 pt of room below it — a question a dense table always answers
> "no", which is why the compensation that exists to stop this drift is switched off exactly where the drift
> accumulates.**
>
> The change was reverted, the engine left byte-identical to HEAD, and `regress.py --check` passes. What the
> next run should do first is the experiment this one could not finish: drop the `footRoom` guard (or lower
> its threshold) and measure `320` in Google with the loop above — one document, one number, 19 documents at
> stake. The measurement apparatus now exists for it; when this slot began, it did not.
>
> Accounts share 44% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **3.2 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `60_tA-01` | is the produced table 2.4x the source or does the ch | 16:57 | - | not recorded |
| `415_A-01` | is the zero SSIM a regression or a metric misread | 17:00 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 16:47 → 17:01 · 13 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 22 |
| Longest silence | **5.2 min** — from 16:47:39, after `classrow.py: refreshing the class file` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **5 min** | `#########` |
| report - the report and the chain | **8 min** | `#############` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 35 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
