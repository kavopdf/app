# P2W Fixer - 06 Dec 2026 · slot 15:57 → running IST

**Queue #1 and #3 are already landed - verified by measurement, not by reading the log. #2 is
skipped on its three recorded attempts. Then one real attempt on the cause of the 15 Nov regression,
which its own gate refutes.**

## What I did, in order

1. **Setup from nothing.** Fresh clone, gate installed, 244 corpus PDFs, JDK + libs, engine
   compiled, corpus converted **244 of 244** on `ebbffd9f8191d9ca`, `regress.py --check` **PASS**.
2. **Queue #1, the column fix: LANDED.** Measured on the freshly converted corpus.
   `journal-2col-with-footnotes` indent histogram `{9: 53, 57: 14}` - two columns on their own
   indents, order intact; `66_two_col_footnotes_bottom` `{10: 20, 57: 9, 81: 1, 96: 1}`;
   `361_product_catalogue_grid` still a three-column grid (PROTECTED). Nothing was left to land.
3. **Queue #3, the drawn marks: LANDED.** `391_survey_questionnaire_grid.txt` carries **8 X
   glyphs**, one per statement, each in the column of the box ticked, none for the 16 unticked
   boxes - exactly the eight answers the 81 drawings predicted.
4. **Queue #2, word placement: skipped on record** (three measured attempts: rows 8410->4900->5565->8410,
   t02 220/0/24 -> 217/2/25). I did not spend a fourth; the cause on record is the `.txt` cell
   separator, not the writer.
5. **Two agents**: Stage 0 share5 diff against the 15 Nov baseline, and an audit of all 48 pending
   rows. `FINDINGS/STAGE0-SHARE5-DIFF-AGAINST-15NOV-06DEC-agent.md`,
   `FINDINGS/PENDING-QUEUE-AUDIT-06DEC-agent.md`.

## Stage 0 - every number from RANKING.csv vs RANKING-BASELINE.csv

| | |
|---|---:|
| Measured pairs | **243** (244 documents; `416_many_tiny_pages` unmeasured on both sides) |
| Worse than 15 Nov | **84** |
| Better than 15 Nov | **56** |
| Unchanged at 2dp | **103** |
| Mean share5 | **6.7140 -> 7.6515 (+13.96%)** |

Worst five: `table-with-no-header-row` **+45.97**, `boq-tender-bill-of-quantities` **+34.38**,
`very-long-single-column-table` **+31.97**, `balance-sheet-and-profit-loss` **+30.49**,
`price-list-2col-dense-right-aligned` **+25.20**. Gross worsening +575.18 points over 84 documents
against -347.37 over 56 - the mean is a residue of two opposing flows, top-heavy (top 10 carry
45.6%). 61 of the 84 are signature `displacement`.

## The attempt: the row rung's one-bucket gate

`ROW_RUNG_UNDER_TW 10 -> 0` was measured at **51 better / 166 same / 20 worse**, and could not land.
Its recorded next step was to take the rung only where a row's declaration sits one laid bucket over
the page pitch. I applied that patch, compiled, converted the 11 deciding documents on both arms and
scored them with `benchmarks/p2w.py`'s own `render()` + `position()`:

| document | HEAD share5 | gated share5 | delta |
|---|---:|---:|---:|
| table-with-no-header-row | 46.58 | 0.61 | -45.97 |
| boq-tender-bill-of-quantities | 41.48 | 0.63 | -40.85 |
| very-long-single-column-table | 37.08 | 2.26 | -34.82 |
| balance-sheet-and-profit-loss | 34.66 | 0.17 | -34.49 |
| electricity-bill | 36.78 | 1.33 | -35.45 |
| salary-slip-factory-wages | 35.15 | 0.73 | -34.42 |
| table-across-page-break-repeated-header | 22.51 | 0.29 | -22.22 |
| mutual-fund-statement | 14.31 | 0.12 | -14.19 |
| 71_invoice_space_aligned_no_rules | 14.32 | 25.27 | **+10.95** |
| 03_stamp_vertical_90deg | 23.28 | 26.15 | **+2.87** |
| table-inside-two-column-page | 30.72 | 35.87 | **+5.15** |

    compared 11   better 8   same 0   worse 3
    mean share5  30.62 -> 8.49  (-72.3%)

**These are the zero-rung numbers to the second decimal.** Instrumenting the gate
(`-Dp2w.rungdbg=1`) and converting each document alone shows why: `laidTw(decl) - laidTw(pitch)` is
**0 on all 365 table rows** measured across the 11 documents. No row is one bucket over the pitch, so the
predicate never fires, the gate equals "rung off", and the same three documents regress. The rung is
not mis-gated here - it is unfounded: the condition it was written for does not occur, and its 10
twips come out of rows already at the pitch (26 rows x 0.5 pt = the 13 pt the finding measured).

**Not landed** - rule 3 is not met (3 documents worse, +2.87 to +10.95). Engine tree restored clean.
Recorded as `row-rung-one-bucket` attempt 1 of 3. The next attempt is a Google export of the two
regressors on both arms, not another predicate: `share5` is a LibreOffice number on a construct the
project already records as moving the other way in Google.

## The txt

| | |
|:--|:--|
| Measured | **5.8 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **231** (94.7%) |
| Failing at least one check | **13** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 9 documents |

Structure checks, re-measured today from `txt-structure.py --corpus`: **33 of 244 fail** -
t15 22, t16 7, t17 5, t18 2 - identical to `STRUCTURE-LAST.json`.

## Subagents

* 2 deployed: Stage 0 share5 diff; audit of the 48 pending rows (14 closable by existing
  measurement, 34 genuinely open).

## Timing

| | |
|:--|:--|
| Slot window | 15:57 → 17:30 · 93 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 31 |
| Longest silence | **6.5 min** — from 16:02:54, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `####` |
| build - compiling the engine | **6 min** | `######` |
| fix - diagnose and change the engine | **6 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **6 min** | `######` |

## Numbers

| | |
|---|---:|
| Queue items worked | 3 verified/closed on record + 1 new attempt |
| Rows closed this slot | 0 - no row met its closing measurement |
| Attempts made | **1** (`row-rung-one-bucket`) |
| Rows skipped | 0 new; 6 already skipped keep their notes |
| Pending rows remaining | **48** |
| Documents converted | 244 of 244 |
| Documents moved by the attempt | 11 scored, **8 better, 3 worse** |
| Structure count | **33 of 244 fail** |
| Regression gate | `regress.py --check` **PASS** |

## What the next run should do

Close the 14 rows the audit proves are already landed or already refuted - rows 4, 5 and 6 (the
three column findings) are landed, rows 1-3 (whole-row charge) are refuted at corpus scale. That is
14 rows without a build. Then the row rung needs Google, not another LibreOffice predicate.
