# P2W Fixer — Run Report

**08 Dec 2026 · slot 09:27 → running IST**

> One patch was built, measured over the whole corpus and did not land. The reason is upstream, not
> the patch: another run moved the engine while this one was measuring.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| .docx that became clean this run | **0** |
| .docx that became clean on the LibreOffice / 2-axis metric | **1** — `41_coloured_headings_white_bg`, `content-present-wholly-displaced` → `none` |
| .txt that became clean this run | **0** — 233 of 244 clean, nothing changed |
| Attempts made | **1** (attempt 5 of 5 on `pending.py` row 1) |
| Patches in hand | **1** |
| Patches landed on `main` | **0** |
| Patches preserved | **1**, on branch `relay/41-rung-per-page` |

## The patch in hand

`pending.py` row 1, `regression:41_coloured_headings_white_bg`, attempt 5 of 5.

One page, three stacked price tables (4, 5, 3 rows) at an 18.00 pt pitch. HEAD declares every row
`w:trHeight 350 atLeast`, so every row is laid 17.50 pt — 0.50 pt short — and the shortfall is a
running sum. Line tops, source vs ours: +0.91, +0.41, −0.09, −0.59 … −3.59 at the last price row,
**−6.26 pt at the running footer**. `share@5px` 14.14, `18_displacement`.

Post-processing the docx to change the declaration and nothing else:

| declaration | runged rows | drift at foot | share@5px | problem |
|---|---:|---:|---:|---|
| HEAD — all 12 rows `350` | 12 | 6.00 pt | **14.14** | content-present-wholly-displaced |
| 9 rows `350`, 3 rows `360` | 9 | 4.50 pt | **7.93** | content-present-wholly-displaced |
| 4 rows `350`, 8 rows `360` | 4 | 2.00 pt | **0.00** | **none** |
| all 12 rows `360` | 0 | 0.00 pt | **0.00** | **none** |

The change is `Ctx.rungTablePageNo`: a table takes the pitch rung only where no other table on the
same page already has. `ROW_RUNG_MAX_ROWS` bounds the rung at ten rows **of one table** — every table
here is under that (4, 5, 3) while the page carries twelve. The unit of the defect is the page.

Full corpus on engine `3f5f2f706bb6d2ce` — 244 converted, 243 scored, .txt restamped 244:
**improved 1, worse 0**, `41_coloured_headings_white_bg` 14.14 → 0.00, mean `share@5px` 5.765 → 5.707,
`docx: no document got worse`, `txt: no document worse than baseline`, **PASS**.

## Why it is not on `main`

Upstream landed `d7449f4a7` (pitch-in-line) while this run was measuring. Rebased onto it the tree is
a new engine (`a47a935001acee74`, docx `3427f0568771c55a`), and 21 documents whose `.docx` the new base
moved would not re-render: `soffice` returns nothing inside its 5 s window for
`balance-sheet-two-columns-of-figures.docx` and its neighbours, on every retry and on a fresh profile.
Without those rows `rank.py` refuses to publish and the gate cannot be stamped, so the patch stays on
branch `relay/41-rung-per-page` and `main` was reset to `origin/main`. **The gate was not bypassed.**

## What is not proven

The Google leg is blind on every engine this run touched. The last Google result for this document is
`page_count_refused` on `7937e17cfa17d32a`, superseded by `41/42, 18_displacement, med_dy −4.3,
worst_dy 8.58` on `ea8e0248`. Commit `9bd8886fb` records the no-rung form of these same rows as
**42/42, 3.1 pt worst** in Google — a neighbouring engine's measurement, not this one's. The next
gverify pass must collect this document and confirm 42/42.

## Attempts

1. **Row 1, attempt 5 — the rung is a per-page repair.** Changed, built, measured before (14.14) and
   after (0.00), compared against HEAD, full corpus 0 worse. Not landed: upstream moved mid-run.

Attempts 1 and 2 on this row (earlier runs) were per-row guards on `rungRepairs()`. Neither asked how
many rows on the page are already paying, so neither could see a table that is individually innocent
and collectively six points out.

## The txt

| | |
|:--|:--|
| Measured | **59 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Timing

| | |
|:--|:--|
| Slot window | 09:27 → running · 1h 48m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 15 |
| Longest silence | **91.7 min** — from 09:37:24, after `corpus-slice: 73 of 73 converted` |
| Silences over 2 min | 2 |
| Time with no tool call | **96 min of 99 = 97%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **7 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 31m** | `####################` |
