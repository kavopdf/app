# Fixer report - 2026-12-01 15:05

```
# P2W Fixer - Run Report

**01 Dec 2026 · slot 15:05 → running IST · 47 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **7210** of 7624 (94.6%) on 175 documents |
| Check-instances still failing | **414** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 1 deployed vs no FINDINGS filename carries p2w general-purp - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **175** re-measured on this engine - **31** of the 206 scored are still on an older engine, and **4** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 31 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (57 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 15:49 | **lead** | 0/None | corpus-wide ratchet: all 213 documents re-measured on the engine that carries this class's kept fix; regress.py --check PASS in both formats (no document worse, google-safe clean). 0 moved this run - |
| 15:49 | **lead** | 0/None | corpus-wide ratchet: all 213 documents re-measured on the engine that carries this class's kept fix; regress.py --check PASS in both formats (no document worse, google-safe clean). 0 moved this run - |
| 15:49 | **lead** | 0/None | corpus-wide ratchet: all 213 documents re-measured on the engine that carries this class's kept fix; regress.py --check PASS in both formats (no document worse, google-safe clean). 0 moved this run - |
| 15:49 | **lead** | 0/None | corpus-wide ratchet: all 213 documents re-measured on the engine that carries this class's kept fix; regress.py --check PASS in both formats (no document worse, google-safe clean). 0 moved this run - |

## Why nothing moved, in this run's own words

> No engine change was made, and that was the decision, not an accident.
>
> The two candidates on the table were both engine changes whose only judge is a Google render, and the
> slot's 90 minutes hold exactly one 43-minute corpus pass. Spending it on a change I could not verify
> in Google would have ended the run with an unmeasured engine change and a gate it cannot pass.
>
> So the run took the pipeline's own blocker first, because it is the thing every future engine change
> waits behind:
>
> 1. The instrument could not close the corpus. `p2w.py` counted only real measurements as progress, so
>    a document that fails deterministically stayed "remaining" for ever and `score-slice.py` could
>    never print DONE. Measured before/after on 12 real documents: remaining 3 -> remaining 0 with the
>    3 failures named. Committed 7059f34c.
> 2. With that fixed, the full corpus ran on this pod: 213/213, 0 remaining, 0 failures; rank.py
>    published 213 rows; regress.py --check PASS in both formats and google-safe clean. Four pending
>    ratchet items are closed by it - the whole corpus has now been re-measured on the engine that
>    carries their kept fixes, and no document got worse.
> 3. The 18_displacement dither lead, which the last two runs carried, was measured and stopped: it
>    cannot fire. For a single-line row `rowLineTw` is `cellLineHere`, the table's average pitch
>    (DocxWriter.java:6525/6531), so `rowHeightTw = max(pitch, pitch)` (6571) and the only lever is the
>    flat 0.5 pt rung at 6601. Declaring below the pitch - what a dither needs - requires lowering the
>    one-line cell's line height, which 6347-6349 records as moving 42 documents' cell text. That is
>    the finding, with before-numbers on the five documents the 25 Nov dither finding names.
>
> What did not move: no document, because no engine byte changed. What did move: the gate that stands
> between an engine change and a commit.

## The txt

| | |
|:--|:--|
| Measured | **4.4 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **210** (98.1%) |
| Failing at least one check | **4** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `p2w general-purpose-01` | why benchmarks/p2w.py stops at 204 of 213 and the mi | 15:52 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 15:05 → running · 47 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 157 |
| Longest silence | **5.9 min** — from 15:06:06, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **28 min** | `#############` |
| other - not attributed to a tool | **15 min** | `#######` |

The unattributed row is 14 distinct beat(s) that matched no phase. They said:

- `gate work: instrument fix then corpus score`
- `score-slice: slice 1 starting, 213 to go`
- `score-slice: slice 1 starting, 199 to go`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 28 item(s) you can close - run pending.py and take them in its order before the class below. apply PATCHES/ANNOT-CONTENTS-PRINTING-ONLY-01DEC.patch, build, convert --force, then START score-slice.py BY MINUTE 10 - a fresh pod pays 43 min for 213 docs and the store is not in git

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
