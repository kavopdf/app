# P2W Fixer - Run Report

**08 Dec 2026 · slot 16:21 → running IST · 14 min**

> Two patches were built and measured this run. Both were refused by their own numbers. What landed
> is the measurement that says why, and the four attempt records that stop the next run re-deriving it.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **10** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **19** documents - one class fix finishes each outright |
| 2 checks from clean | 10 documents |
| 3 or more | 63 documents |

## Progress

| Check-instances passing | **4003** of 4378 (91.4%) on 102 documents |
| Check-instances still failing | **375** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 10 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       0 clean of 54 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       10 clean of 102 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **64** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+14.81%** — mean 6.71 → 5.72 |
| Regressions | **62** (a rise over 0.05 on share5) — price-list-2col-dense-right-aligned, salary-slip-factory-wages, 360_restaurant_menu |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **10** of the **102** re-measured on this engine - **0** of the 102 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **142** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **39** — improved, not fixed |
| Classes solved | 0 of 31 clear — 31 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

The patch I was looking for was in the auto line box, and it does not exist as a constant.

`spacing()` writes `w:line="240" w:lineRule="auto"` with `before' = before + line - AUTO_LINE_EM*size`,
`AUTO_LINE_EM = 1.15`. Every reader lays that box at the substituted face's own line height `r*size`,
so the pitch it produces is `pitch_written - (1.15 - r) * size`: one sign, every line, accumulating
down the page. That is the failure the file's own comment describes for the hairline construct, and
the auto construct reintroduced it with the face ratio left as a constant.

Two patches were built, and each was refused by its own measurement on the row that asked for it:

- **Patch A - `AUTO_LINE_EM` 1.15 → 1.36, plus a bail that returns a page to its exact construct when
  the auto remainder floors.** Built, measured, refused: `33_sans_nondefault_body` 34.86 → **43.36**.
  A larger box tightens the written pitch, so the reader drifts further, not less. The bail never
  fired because the remainder never floored at 1.36 em. Reverted in full.
- **Patch B - `AUTO_LINE_EM` 1.15 → 0.95.** Built, measured on five documents, refused: it restores
  `33_sans_nondefault_body` to **10.73** and `35_four_typefaces_one_page` to **9.10**, and wrecks
  `41_coloured_headings_white_bg` (19.72 → **77.82**) and `365_recipe_card` (14.75 → **28.03**). One
  constant cannot serve two faces, which is what the construct's own doc comment says.

**Patches in hand: 2. Patches landed: 0.** Neither is on a branch: a constant that is measurably wrong
for half the documents it touches is not worth the minute a branch costs. What landed is the finding
that measures it - `FINDINGS/08DEC-1630-AUTOPAGE-BOX-EM-IS-THE-FACE-AND-THE-TABLE-UNDERSTATES-IT-fixer.md`
- plus four attempt records in `ATTEMPTS.json`.

## The thing that outranks the patch: the table understates the damage

Four documents measure worse at HEAD than `benchmarks/RANKING.csv` says they are, on the same stamped
engine (`regress.py --check` prints "the table matches this engine"):

| document | RANKING.csv share5 | measured at HEAD | delta |
|---|---:|---:|---:|
| `33_sans_nondefault_body` | 10.73 | **34.86** | +24.13 |
| `35_four_typefaces_one_page` | 9.10 | **27.15** | +18.05 |
| `41_coloured_headings_white_bg` | 14.14 | **19.72** | +5.58 |
| `365_recipe_card` | 13.84 | **14.75** | +0.91 |

All four carry the auto line box that landed at `6fc88ecea`, whose message reads "share5 moved on the
LO leg: 0 of 243 - not one document, up or down". Four measured documents contradict it, the worst by
24 share-points. The first job for the next run is not a patch: it is re-measuring the 121 documents
that carry the construct and republishing the table, so the gate stops certifying a table that four
documents disagree with.

## Documents that became CLEAN this run

**0 .docx and 0 .txt.** No engine change was kept, so nothing could become clean. Both formats were
re-measured where the patches touched them and neither moved a document to zero failing checks.

## Attempts

**4 attempts**, all recorded with `skip.py --attempt`, none of them a kept change:

| row | what was tried | measured | verdict |
|---|---|---|---|
| `regression:33_sans_nondefault_body` | box em 1.36 + bail on floor | 34.86 → 43.36 | refused |
| `regression:33_sans_nondefault_body` | box em 0.95 | 34.86 → 10.73, but 41_coloured 19.72 → 77.82 | refused |
| `regression:35_four_typefaces_one_page` | box em 0.95 | 27.15 → 9.10, same constant wrecks 41_coloured | refused |
| `regression:365_recipe_card` | re-measure, then box em 0.95 | table 13.84, HEAD 14.75, em 0.95 → 28.03 | refused, row now skipped at 5/5 |

## The txt

| | |
|:--|:--|
| Measured | **20 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

One `Explore` subagent was started at the top of the run on `33_sans_nondefault_body` and returned a
bisect of the two stacked regressions: `5b0480b29` (single-line cell guard removed) 5.14 → 10.73, and
`6fc88ecea` (the auto line box) 10.73 → 34.86. Its second number is the one this run then re-measured
independently with `measure1.py` and confirmed. Its first is the next row's work.

## Timing

| | |
|:--|:--|
| Slot window | 16:21 → running · 15 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 16 |
| Longest silence | **13.9 min** — from 16:21:38, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Time with no tool call | **13 min of 15 = 91%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **14 min** | `#####################` |

## Next run

Take `pending.py` row 1. `365_recipe_card` is now skipped at 5/5, so the next row is
`35_four_typefaces_one_page` (3/5) and then `33_sans_nondefault_body` (2/5). Do not re-derive the box
em: the sweep is in the finding, and the answer is that no single constant serves both faces. Two paths
that do not need face metrics are written up there - put the whole pitch in `w:before` with the box at
`w:line="1"` so Google's 0.069 em floor binds for every face, or convert both constructs and keep the
lower `share5`. Before either, re-measure the 121 documents carrying the construct: the published table
understates them by up to 24 share-points, and the gate cannot see it.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
