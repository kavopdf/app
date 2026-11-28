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
