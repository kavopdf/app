# P2W Fixer - Run Report

**05 Dec 2026 · slot 16:24 → running IST · 29 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **9671** of 10283 (94.0%) on 236 documents |
| Check-instances still failing | **612** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 0 vs ATTEMPTS.json history 3; subagents: 1 deployed vs no FINDINGS filename carries stagA-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  219 clean of 236 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  220 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (57 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 16:25 | **failed** | 0/244 | patch applies clean and fixes the 2 target docs (journal 9,57,9,57 -> 9,9,9,9; 66 10,57 -> 10,10) but full-corpus A/B vs HEAD engine: improved 0, regressed 10 - 48_form 19/19->5/19, 63_three_col 10/16->0/16, 17_three_col 12/19->7/19, legal-pleading 9/56->7/56, newspaper 22/41->20/41, journal 45/57-> |
| 16:38 | **failed** | 0/244 | cap blocks the 5 non-column pages (48_form 1.20x, 63 1.81x, 17 1.21x, 54 1.00x, newspaper 0.72x): regressed 10 -> 7, improved still 0. Remaining 4 are one cause - PdfToWord splits a spanning header/footer into a left piece and a right piece at the column cut, so the reorder puts them on different .t |
| 16:52 | **failed** | 0/244 | attempt 3 (both named blockers fixed: cw from page weighted median x0.6 = 3.60, trigger on the SPACE GLYPH). It works on the document that named the defect - 406_passport OF 11->27 (expected 27), INDIA 11->32 (expected 33) - and the gate says improved 0 / regressed 213 of 244. ROOT CAUSE: the .txt's |

## Why nothing moved, in this run's own words

> Both queue items were built, converted over all 244 documents and A/B'd against the HEAD engine
> converted in the same hour - and both were refuted by their own numbers.
>
> **The column reorder.** The shipped patch fixes the two documents it was built for (`journal-2col`
> first twelve indents 9,57,9,57 -> 9,9,9,9; `66_two_col` 10,57 -> 10,10) and makes ten others worse:
> improved 0, regressed 10. A line cap - `rightLines > 0.6 * leftLineCount` -> natural - blocks the five
> non-column pages (form 1.20x, brochure 1.81x, three-column 1.21x, two-column 1.00x, newspaper 0.72x)
> and takes it to 7 with no new one, improved still 0. The seven left have two causes and neither is a
> threshold. First: `PdfToWord` splits a spanning header or footer into a left piece and a right piece at
> the column cut, so the reorder puts one drawn line on two .txt lines - journal's header at y=54.2,
> 66's footer, 61, annual-review, one or two rows each. Second: the gate's row metric counts a two-column
> page's interleaved rows as broken in BOTH engines, so the twelve rows the patch repairs were never
> counted as repairable - `improved 0` is the metric, not a tuning failure. `Para.boxes` is empty
> (n=0 reach=0 on all eight documents), so the obvious extent-based spanning test cannot run.
>
> **Word placement.** Both named blockers were fixed - the cell now comes from the page's weighted
> dominant size (3.60, not the first line's 6.0) and the word boundary is the SPACE GLYPH, not a gap
> that measures 0.0 on every pair. It lands the columns for the first time in six attempts:
> `406_passport_mrz_page` OF 11 -> 27 (expected 27), INDIA 11 -> 32 (expected 33). And the format refuses
> it: the .txt's column separator IS two or more spaces, so padding a word to its page column turns every
> justified line into a fake table row - `table-with-merged-cells` line 1 goes from
> "BLUE HARBOUR LOGISTICS PVT. LTD." to "BLUE    HARBOUR       LOGISTICS      PVT.  LTD." - improved 0,
> regressed 213 of 244. Six attempts, one cause: in this format horizontal position and column
> separation are the same bytes, and that is a format decision, not a writer patch.
>
> Both engine changes were reverted to HEAD before committing. What landed is the measurement.

### The run before this one said

> **Two arms of one hypothesis, both measured in Google, both refuted.**
>
> `18_displacement` is worth 52.9 clean documents. Pending item 2,
> `18-WHOLE-ROW-CHARGE-0CXE2G04878RY9AA-05DEC-agent.md`, shipped a diff for the 27 Nov whole-row charge
> and no after-state in any renderer. This run built it and scored 15 documents in Google with
> `probe-docx.sh`.
>
> | arm | what changed | result in Google |
> |:--|:--|:--|
> | A | the finding's diff: the row deficit paid as a trailing empty paragraph | 74_balance_sheet_indented_subitems **41/42 -> 42/42 PASS**; 362_price_list_dense **42/42 -> 41/42 FAIL 18**; 13 unchanged |
> | B | no new paragraph; skip the rule where the page placed the cell (`&& !cellPlaced`) | 74 **PASS**, 362 **FAIL 18**, bus-timetable and price-list still FAIL |
>
> One document gained, one lost, in each arm: net zero clean and a Google regression, so no engine
> change was committed and the tree is clean.
>
> What it settles: the whole-row charge is **load-bearing**. The finding's premise (it fires even when
> the page placed the cell) is true, and relaxing it there is exactly what breaks
> `362_price_list_dense`. The 892 fired cells are not the defect population. The discriminating pair is
> 74 (`n_out` 15) against 362 (`n_out` 0); a candidate must hold both.
>
> Arm B existed to remove arm A's confound (a new paragraph in every cell) and reproduced arm A's
> result without it, so the mechanism is now localised to one boolean, `cellPlaced`. Next attempt: gate
> the charge on the finding's own per-cell `err` over the 1.5 pt floor instead of a global boolean -
> four probes, four minutes, acceptance test **74 PASS and 362 PASS in one run**.
>
> The cost that shaped the run: the first sub-agent ran **inline for 27 minutes** and returned a
> partial with no after-numbers (40 of 243 documents scored). That is the recorded obstacle -
> delegation is synchronous in an unattended slot - and it is why the second agent was registered and
> not deployed. One agent of two; the number is 27 minutes.

Accounts share 7% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **4.5 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `stagA-01` | per-document share5 diff vs RANKING-BASELINE: 243 co | 16:48 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 16:24 → running · 29 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 10 |
| Longest silence | **20.5 min** — from 16:26:02, after `corpus-slice: 40 of 112 converted` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `################` |
| report - the report and the chain | **6 min** | `#####` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 109 item(s) you can close - run pending.py and take them in its order before the class below. gate: give GOOGLE-SAFE-MARK.json per-document carrier counts, then attribute the +51 w:drawing / +44 w:before-any / +9 w:spacing-letter that three PdfToWord commits (5f025c38, f4fc9555, 2f2def0e) added after the 04 Dec mark - no commit can pass until it is attributed or fixed

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## Queue items, rows and attempts

| | |
|:--|:--|
| Queue items worked | **2** - item 1 (land the column fix, 2 attempts) and item 2 (word placement, 1 attempt) |
| Rows closed | **0** fixed - both rows worked and recorded as failed with the number that failed them |
| Rows skipped | **0** - neither row reached a skip.py entry; both are recorded in ATTEMPTS.json |
| Attempts this run | **3** - column reorder x2, word placement x1 |
| Documents moved | **0** - both engine changes reverted to HEAD; `regress.py --check` PASS on the landed tree |
| Still open | **56** a fixer can close (pending.py) |

## Structure count

`STRUCTURE-LAST.json`: **fail 37** of 244 measured - t15_page_width 22, t16_columns 12,
t17_token_split 5, t18_structure 2.

## Per-document share5 diff against RANKING-BASELINE.csv

| | |
|:--|--:|
| Compared | **243** (416_many_tiny_pages has no share5 in either file) |
| Better | **52** |
| Same | **107** |
| Worse | **84** |
| Mean | **6.7140 -> 7.6548** (+0.9408, **+14.01%**) |

Worst five: table-with-no-header-row 0.61 -> 46.58, boq-tender-bill-of-quantities 7.10 -> 41.48,
very-long-single-column-table 6.87 -> 38.84, balance-sheet-and-profit-loss 6.20 -> 36.69,
price-list-2col-dense-right-aligned 2.69 -> 27.89. The table family is attributed to `8fb4f503`
(ROW_RUNG_UNDER_TW = 10 twips), price-list-2col to `33863086`, and `360_restaurant_menu` is not
attributed. Full table: `FINDINGS/STAGE0-SHARE5-DIFF-05DEC-fixer.md` and the CSV beside it.

## What the next run must not repeat

- Do not re-apply `TXT-COLUMN-REORDER-FIXED-05DEC-agent.patch` alone. Use
  `TXT-COLUMN-FIX-PLUS-LINE-CAP-05DEC-fixer.patch`, which is 10 -> 7, and expect 7.
- Do not look for a spanning-line test in `Para.boxes`. It is empty on every document measured.
- Do not spend a seventh attempt on word placement without first changing what a column separator is.
