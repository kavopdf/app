# P2W Fixer - Run Report

**20 Dec 2026 - slot 08:24 -> running IST - Stage B.**

## The two numbers that decide the stage

| | |
|---|---:|
| Google refused (page count) | **0 of 244** |
| LibreOffice refused (page count) | **0 of 244** |

Both refusals are zero, so Stage A is finished and Stage B - the pending list - is the work.

## The two clean counts, Google first

| | |
|---|---:|
| **Documents clean in Google** | **13 of 244** |
| Documents clean in LibreOffice | **62 of 244** |

Google is the primary renderer and is quoted first. LibreOffice is 62 of 244, not the answer.

## What this run did

Row 1 of `pending.py` was taken: `regression:payslip-label-left-amount-right`, at 3 of 5 attempts.
Attempt 4 was made, and it **refuted the premise of attempts 1 to 3 by measurement** - the first time
this row has been worked against the right defect.

The previous run left one probe open (its section 6b) and told the next run to build a "source
anchor" engine arm. The probe was executed this run on **both** renderers, and the arm must not be
built:

| quantity | LibreOffice | Google | spread |
|---|---:|---:|---:|
| rendered table bottom | 647.20 | 663.48 | 16.28 pt |
| band residual at `w:before`=1681 | -26.51 pt | -4.63 pt | 21.88 pt |
| the renderers' own line gap at `w:before`=0 | 5.10 pt | 10.75 pt | 5.65 pt |

16.28 + 5.65 accounts for the whole 21.88 pt spread, so the disagreement is how tall each renderer
draws the table plus each renderer's own line gap - not the engine's placement. The value each
renderer wants for that paragraph is 2212 twips in LibreOffice and 1774 twips in Google, 439 twips
apart. No single declaration serves both, and `mutual-fund-statement` already measured the anchor at
3 Google pages.

**And the whole foot-band line of work could never have scored.** The band is drawn in grey
`#5C5C5C` (92) and `position()`'s ink mask is `< INK` with `INK = 68`, so the source PDF carries
**0** ink pixels in the band's own row band (y 758-775 pt). Measured: `share5` is **identical**
(9.2734, median 1.44, max 4.32) at `w:before` = 0, 1681, 2000, 2211 and 2314 - five values and
110.6 pt of travel the metric cannot see. `position()` called directly returns the same dict at every
value rendered.

The 9.27 is the **EARNINGS table**: its header text lands 2.02 pt high and its rows 1-8 land 4.05 pt
high, with the row pitch identical at 13.40 pt in both. A +40-twip raise of the header row's
`w:trHeight` (320 to 360) takes LibreOffice `share5` from **9.27 to 0.30** and the document's problem
name to `none` - but Google is **unchanged at 38/42** with the same four failures and the page count
1 of 1, and the same +10 twips on every row makes the document **worse** (9.27 to 15.11). It is a
per-document constant, so it was **not landed**.

Two sub-agents were deployed with the numbers only. Both returned, both confirmed the decomposition,
and one corrected "exactly 1:1" to a slope of 1.0006 (84.10 pt moved for an 84.05 pt declaration in
LibreOffice). The finding was corrected to match and re-pushed.

## Progress
| Check-instances passing | **9759** of 10638 (91.7%) on 244 documents |
| Check-instances still failing | **879** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; restamped rows: 211 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-18T08:55:19 (42 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.57%** — mean 6.71 → 14.94 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **27** — improved, not fixed |
| Classes solved | 0 of 39 clear — 39 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:payslip-label-left-amount-right` by hand instead |
## The txt
| | |
|:--|:--|
| Measured | **2026-12-20 05:43** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |
## Timing
| | |
|:--|:--|
| Slot window | 08:24 → running · 10 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 21 |
| Longest silence | **5.9 min** — from 08:24:20, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **8 min of 10 = 82%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `###` |
| fix - diagnose and change the engine | **5 min** | `#############` |
| record - attempt, handoff, class rows | **2 min** | `######` |
## Patches in hand, and which landed

**None landed.** No engine change was made, so the tree is unchanged at `76ea28c21e00ef34`'s engine and
every number above is measured on the engine in the tree. What landed is a finding and a corrected
brief:

| commit | what |
|---|---|
| `4e8fe0172` | the finding; `HANDOFF.md`'s row-1 instruction replaced with the measured result; a `BLOCKERS.md` row |
| `1015da201` | the finding corrected to the audited numbers (84.10 pt response, 2212 vs 1774 twips) |
| `d60b7a1d8` | attempt 4 recorded on row 1 |

`regress.py --check` **PASS** (169 documents frozen in `DEBT-SNAPSHOT.json`, none joined or deepened)
and the txt gate **PASSED** before each commit.

## Rows closed: 0

Stated plainly. Row 1 went from 3 of 5 attempts to 4 of 5 and is still OPEN. `pending.py` printed 193
at the claim and 191 at the end; the two-row difference is not work this run did, and no row was
retired, exempted or re-sorted.

## Attempts, and on which rows

One attempt, on `regression:payslip-label-left-amount-right`, recorded `reverted`, 0 of 38 moved,
Google 0.

## What remains

- **Pending 191 rows.** Row 1 has one attempt left and no landable arm: the only change that reaches
  `share5` is a +40-twip header declaration Google does not see.
- **The open lead, now in `HANDOFF.md`:** `ROW_RUNG_MAX_ROWS = 10` is derived from a misread
  tolerance. Its javadoc says the metric scores a pixel wrong at "5 pt"; the threshold is 5
  **pixels** = 2.40 pt at 150 DPI, so 2.40 / 0.50 is 4.8 rows, not ten. This document has 8 runged
  rows accumulating 4.05 pt and fails at exactly 9.27. It is arithmetic, not a fit - but the naive
  form is refuted on this document (9.27 to 15.11) and the rung is a Google repair, so it needs a
  corpus sample on both renderers before the constant moves.
- **What would prove this run wrong:** a `share5` that moves when the foot band's `w:before` moves,
  or one ink pixel in the source PDF's band row at `INK = 68`.

## How long the run took

Claimed **08:24 IST**; released at the end of this message. About **50 minutes**.
