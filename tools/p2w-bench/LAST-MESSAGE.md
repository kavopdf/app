# Fixer 06 Dec — the column fix was already landed; the .docx tick half is now measured

**06 Dec 2026 · slot 19:52 → running IST · 1h 44m**

**Queue worked:** item 1 (the column fix) first — it is **already landed** at commit `627669db`, so I verified it live rather than re-applying the stale 05 Dec patch (which no longer applies to HEAD). Item 2 (word placement) an agent re-checked: it is **measured net-negative, 218 of 244 regressed, 0 improved**, so it correctly stays skipped — landing it buys a 43-minute risk for zero closable documents. Item 3 (drawn marks): the `.txt` half was closed last run; this run built and **measured the `.docx` half** on the real documents.

| | |
|---|---:|
| Real attempts this run | **1** (TXT_DRAWN_MARKS .docx leg — measured) |
| Rows closed | **0** new (column fix already closed by 627669db) |
| Rows skipped this run | **1** (TXT_DRAWN_MARKS — .docx patch measured, blocked by the docx re-score gate) |
| Documents moved | **2** on the .docx (391 +8 ticks, 318 +1 tick); **0** on the .txt |
| Structure: docs failing a check | **27** of 244 (t15 22, t16 5, t17 0, t18 2) |
| Clean in Google | **71** of 244 |

## The .docx drawn-marks patch — measured on the real documents

`FINDINGS/TXT-DOCX-TICKS-PATCH-06DEC-fixer.patch` (DocxWriter.java only) reads the page's own stroked shapes and writes one `X` per ticked box at its column. Converted each document with the patched and the HEAD engine and compared `word/document.xml` text runs:

    391_survey_questionnaire_grid   X runs 0 -> 8   (THE DEFECT, FIXED)
    318_court_summons_form          X runs 0 -> 1   (a genuine single tick)
    361_product_catalogue_grid      X 0 -> 0, text identical   (grid protected)
    69_two_col_legal_numbered_clauses  X 1 -> 1, text identical
    mobile-bill                     X 1 -> 1, text identical

It is **not committed to the engine**: `regress.py --check` refuses an unstamped docx engine ("An unmeasured change is not a pass. Re-measure, then --stamp"), and the docx truth is a 43-minute Google score this slot did not hold. The patch and its numbers are committed as a ready-to-land artifact.

## The txt

| | |
|:--|:--|
| Measured | **4.0 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **229** (93.9%) |
| Failing at least one check | **15** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 11 documents |

## Timing

| | |
|:--|:--|
| Slot window | 19:52 → running · 1h 44m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 75 |
| Longest silence | **30.1 min** — from 20:02:10, after `corpus-slice: 80 of 210 converted` |
| Silences over 2 min | 8 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **39 min** | `#########` |
| measure or build - a conversion, screen or compile writes no beacon | **58 min** | `#############` |

## Corpus against the 15 Nov reference (RANKING.csv vs RANKING-BASELINE.csv, 243 compared)

    mean share5   7.65 now  vs  6.71 baseline   (+0.94, +14.0% relative)
    worse 82   better 56   same 105

Worst movers (unchanged by this run — nothing here touches a committed .docx byte):

    table-with-no-header-row            0.61 -> 46.58
    boq-tender-bill-of-quantities       7.10 -> 41.48
    very-long-single-column-table       6.87 -> 38.84
    balance-sheet-and-profit-loss       6.20 -> 36.69
    price-list-2col-dense-right-aligned 2.69 -> 27.89

## What the three-attempt rule proved

TXT_DRAWN_MARKS reached 3 attempts. Attempt 3 is the .docx leg: the `.txt` half was closed last run by measurement; the `.docx` half is a real DocxWriter change, measured on 391/318/361/69/mobile-bill, blocked only by the un-run docx re-score. The earlier note that "the ticks are lost" was true of the `.docx` and false of the `.txt` — recorded so the next cycle starts from the patch, not the search.
