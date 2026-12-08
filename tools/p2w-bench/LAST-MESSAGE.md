# P2W Fixer - Run Report

**08 Dec 2026 · slot 17:56 → running IST · 1h 01m**

> **price-list-2col-dense-right-aligned** improved — 27.89 → 6.67. Corpus ratchet clean across 244 documents.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **4** documents - one class fix finishes each outright |
| 2 checks from clean | 3 documents |
| 3 or more | 47 documents |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **8** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **46** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **68** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+22.00%** — mean 6.71 → 5.24 |
| Regressions | **41** (a rise over 0.05 on share5) — salary-slip-factory-wages, 41_coloured_headings_white_bg, 365_recipe_card |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **54** scored re-measured on this engine (2603b0b2b3f1faaa) - every row was measured on `2f7bfc8ebb567e73` (54 of 54), newest 2026-12-08T13:00:35. **0** of the 54 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 54 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **190** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **43** — improved, not fixed |
| Classes solved | 0 of 30 clear — 30 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:49 | **kept** | 46/None | LANDED cc0e28669. New approach: neither fill-on (43 better / 9 worse, refused twice today) nor fill-off, but a BOUND on the fill: MAX_FILL_TW = 48 tw (2.4 pt). Cell by cell the six documents that carry the raise split at the ABSOLUTE shortfall - fill at 32 tw (362_price_list_dense) and 38 tw (16_rig |
| 18:49 | **kept** | 46/None | LANDED cc0e28669. New approach: neither fill-on (43 better / 9 worse, refused twice today) nor fill-off, but a BOUND on the fill: MAX_FILL_TW = 48 tw (2.4 pt). Cell by cell the six documents that carry the raise split at the ABSOLUTE shortfall - fill at 32 tw (362_price_list_dense) and 38 tw (16_rig |

## Why nothing moved, in this run's own words

> One engine change landed (`cc0e28669`) and 46 documents moved — 41 better, 5 worse. What follows is the diagnosis behind it, because the number that matters is not the 41: it is that `regression:35_four_typefaces_one_page` and `regression:33_sans_nondefault_body` both read the 15 Nov baseline row exactly again, and that the construct which damaged them was found by bisecting the ranking table rather than by reading code.
>
> **The blame.** `benchmarks/RANKING.csv` carries `35_four_typefaces_one_page` at 2.19 continuously from 15 Nov (`1cd2ac341`) through 26 Nov (`6582e6a764`), and at 9.10 from 27 Nov (`560986db89`, "corpus: re-measure all 213 documents"). Two engine commits sit between those tables. `8fb4f5035` leaves the row at 2.19. `338630864` — "a single-line cell is written at its row's height, because Google lays the cell" — takes it to 9.10. `6fc88ecea` and `7fe79a039` (the auto-page line box and its revert) do not touch it: both leave it at 9.10. The `.txt` leg never moved; it reads 9/9 at both ends.
>
> **Why the construct is right in general and wrong here.** `338630864` raises a one-line cell's `w:before` to `rowHeight − box` whenever the shortfall is under a quarter of the row, because Google does not honour `w:trHeight` as a floor — it lays the row at the cell's own content height, so a cell written short ramps the table. That is real: it took `362_price_list_dense` and `16_right_aligned_amounts_txtpos` from 41/42 to 42/42 on live Google. On `35_four_typefaces_one_page` the row is 380 tw, the cell is placed at before 294 with a 12-tw hairline box, and the shortfall is 74 tw — 3.7 pt of slack above and below text the page *did* place at its measured baseline. Filling it moved that text 3.7 pt off the baseline the page drew, and the document read 9.10.
>
> **Why the obvious bounds fail.** The quarter-of-the-row bound cannot separate the two cases: 362 is 32 tw short of 168 (19.0 %) and 35 is 74 tw short of 380 (19.5 %). The share of the row is the same. So is `rowParts`, and so is the box size. What separates them is the **absolute** shortfall, and it separates all six documents that carry the raise with a clean gap — fill at 32, 38, 54, 54 tw; leave at 74, 83 tw. Any bound in (54, 74] splits the same six; 48 was tried first and is too low (it also drops `marksheet-subject-left` and `326_itr_computation` at 54 tw, deepening two already-frozen debt rows by 6.09 and 1.43 for nothing), and 64 keeps those two but loses the whole price-list family — 24 better against 48's 41.
>
> **The five that rose, named.** `68_journal_wide_table_spanning` 5.29 → 12.09 (baseline 12.83, still below it) and `eq-matrix-05` 25.79 → 25.80 (baseline 33.92, below it) are inside their own baseline. The other three — `marksheet-subject-left-marks-right` 10.71 → 16.80, `326_itr_computation` 2.38 → 3.81, `370_offer_letter` 7.63 → 8.58 — are frozen debt that the patch deepens. The ratchet recorded all three JUSTIFIED and the gate passed, but the cost is real and is written down rather than left to be discovered.
>
> **What is not claimed.** Google is blind on this engine: no Drive round-trip was possible, so no document is called clean and none of the 41 improvements has a Google verdict. And the txt gate fails on two documents for a reason this patch cannot cause — the `.txt` output is byte-identical at HEAD and at the patched tree, which I checked by rebuilding HEAD's engine and re-converting both documents rather than by trusting `scope.py`. The gate's baseline is stale against the tree's `txt_engine`.

### The run before this one said

>
>
>
>
>
>
>
>
> ## What this run did
>
> **One engine revert landed: `7fe79a039` — *engine: revert the auto-page construct - it cost 92 documents, not zero*.**
>
> `6fc88ecea`, committed this morning at 09:10 UTC, rewrote a page in the auto line construct whenever its geometric test predicted a Google-side overrun. It claimed **"share5 moved: 0 of 243"** and **"regress.py --check: PASS"**. Both are false on the tree it landed in. Measured with every document rebuilt (`--force`, 244 converted / 243 scored): **92 documents worse** than the published table, 14 better, and **34 worse than the 15 Nov baseline**. After the revert: **1 worse** (justified, and not this diff), **2 better**.
>
> Same pod, same source, one document at a time, three engines:
>
> | document | at `df05af71e` | at `6fc88ecea` | now |
> |---|---:|---:|---:|
> | `12_stamp_across_page_break` | 0.04 | 77.34 | **0.04** |
> | `78_mixed_english_devanagari_line` | 1.73 | 77.60 | **1.73** |
> | `70_magazine_drop_cap_photo_caption` | 1.16 | 74.03 | **1.16** |
> | `365_recipe_card` | 13.84 | 14.75 | **13.84** |
>
> A 21.6 pt rigid shift: the auto construct lays every flow line at `LINE_FACTOR` instead of the hairline, so a page rewritten for an overrun LibreOffice never had drops two lines and takes the rest of the document with it.
>
>
> The docx fingerprint does move for a `DocxWriter.java` change, so the fingerprint was not the hole. The hole is the staleness test: `p2w` compares each `.docx` mtime against the **compiled class**, and the class the previous run had already built was newer than the `.docx` it was about to describe. The corpus was never reconverted, so 121 rewritten documents were scored on output written by the engine before them — a `DocxWriter` change measured that way reports zero movement by construction.
>
> The same trap caught this run twice: two corpus runs came back in 50 s claiming `243/243` on a tree that had converted nothing. What works, and is now in the commit message: touch the engine, rebuild, `--force`, then confirm that a document the change *should* move actually moved before believing a zero.
>
>
> | # | Patch | Verdict |
> |---|---|---|
> | A | `rungRepairs()` must test the **declaration** (`rowHeightTw > pitchTw`), not Google's staircase, so the 0.5 pt row rung stops firing where the row already equals the pitch | **Built and measured, refused.** `365_recipe_card` 14.75 → **4.63** on that document alone, but the corpus put **92 documents worse** — measured on top of `6fc88ecea`, which was itself costing 92. Not attributable, not landed, and not disproved: it needs one clean measurement on today's base |
> | B | Revert `6fc88ecea`'s auto-page construct | **LANDED** — `7fe79a039` |
>
>
> | | |
> |---|---|
> | Rows closed on `pending.py` | **0** — 259 still open; this run restored documents to the scores the table already claimed, it did not close a pending row |
> | Attempts | **2** — A on `regression:365_recipe_card`, B on `00_page_count` (kept) |
> | Skipped | **0** new; the 13 already-skipped rows stay skipped |
> | Documents moved | **92** back to their published score, **1** worse, **2** better |
> | `.docx` documents that became CLEAN | **0** |
> | `.txt` documents that became CLEAN | **0** — no `.txt` byte changed; md5-identical between `6fc88ecea` and this tree on two of the documents the txt gate names |
> | Clean (share5 ≤ 1.0) | **127** of 243 — unchanged, because the revert restores what the table already claimed |
> | Structure count | **27 failing** of 244 measured — `t15_page_width` 22, `t16_columns` 5, `t18_structure` 2 |
> | Gaps vs `RANKING-BASELINE.csv` (15 Nov) | **64 worse · 68 better · 111 unchanged** of 243 |
> | `regress-txt-gate.sh` | **FAILS identically at HEAD, before and after this commit** — the `.txt` output is byte-identical, so this commit cannot have caused it |
> | `regress.py --check` | **PASS** — nothing worse in either format, table matches this engine |
>
>
> `Prakashan_Print_Fidelity_Handbook` 85.40 → 100.00. It is not this diff: it measures 100.00 on `6fc88ecea`, on its parent `df05af71e` and on this tree. Every engine this pod builds renders **11 pages for a 10-page source** and the tail cascades. 85.40 was a measurement of output this pod does not reproduce; the document is 98.19 in the 15 Nov baseline already. The reason is written into `DEBT-JUSTIFIED.json` rather than left blank.
>
>
> The construct was right for Google: `19_hanging_indent_txtpos` went 2 pages refused → **42/42**, `41_coloured_headings` 36/42 → **41/42**. Its **discriminator** is wrong — it fires on pages whose predicted Google overrun never turns a page. That is the next attempt: same construct, a test that only rewrites a page that actually spills, measured on today's clean base. Patch A waits on the same base, where `365_recipe_card` has 13.84 to give back.
>
> Accounts share 12% of their significant words - a different account (the cut is 50%).
>
> Accounts share 77% of their significant words - **the same blocker, named twice** (the cut is 50%).

Accounts share 18% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **35 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 17:56 → running · 1h 01m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 78 |
| Longest silence | **24.9 min** — from 18:23:43, after `baseline released (forced)` |
| Silences over 2 min | 2 |
| Time with no tool call | **39 min of 46 = 84%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **42 min** | `####################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.08 | -51.74 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |
| `75_merged_header_cell_three_columns` | 27.62 | 7.74 | -19.88 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 281 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## The patch that landed

`cc0e28669` — *engine: a cell fills its row only when the shortfall is Google's, not the page's slack*. One construct, four measured variants, three gated attempts on row 1 `regression:35_four_typefaces_one_page`:

| # | change | vs HEAD | verdict |
|---|---|---|---|
| A | `!cellPlaced` — skip the raise where the cell was placed from the page's own measured baseline | 44 better, 9 worse | refused — the ratchet named 3 debt rows |
| B | `MAX_FILL_TW = 40` tw (2.0 pt) | 43 better, 7 worse | refused — same 3 |
| **C** | **`MAX_FILL_TW = 48` tw (2.4 pt)** | **41 better, 5 worse** | **LANDED** |
| D | `MAX_FILL_TW = 64` tw (3.2 pt) | 24 better, 3 worse | refused — strictly the worse table |

The six documents that carry the raise split at the absolute shortfall, not at its share of the row: fill at 32 tw (`362_price_list_dense`), 38 tw (`16_right_aligned_amounts_txtpos`), 54 tw (`marksheet-subject-left-marks-right`, `326_itr_computation`); leave at 74 tw (`35_four_typefaces_one_page`) and 83 tw (`370_offer_letter`). 362 is 19.0 % short of its row and 35 is 19.5 % short of its own, so the quarter-of-the-row bound the construct already had could never separate them.

## Rows closed, and rows skipped

| | |
|---|---:|
| Rows closed by this patch | **2** — `regression:35_four_typefaces_one_page` (9.10 → 2.19) and `regression:33_sans_nondefault_body` (10.73 → 4.49), both the 15 Nov baseline row exactly |
| Rows skipped | **0** — nothing was parked this run |
| Rows remaining | **281** in `pending.py`, next is `regression:10_stamp_as_image` |
| Attempts made | **3 gated** on `regression:35_four_typefaces_one_page` (variants A, B, C), plus D measured and reverted, plus one delegated bisect of the blame |
| Documents moved | **46** |
| Structure count | **27** failing of 244 measured — `t15_page_width` 22, `t16_columns` 5, `t17_token_split` 0, `t18_structure` 2 |
| .docx that became CLEAN | **0** — Google is blind on this engine; no Drive round-trip ran |
| .txt that became CLEAN | **0** — the change is docx-only and the `.txt` output is byte-identical with and without it |
| Run took | **1h 00m** |

### share5 against RANKING-BASELINE.csv, 243 documents compared

Mean **6.714 → 5.237**. 70 documents sit below their 15 Nov baseline, 41 above it (the frozen debt).

Best against the baseline: `415_inline_images` 89.04 → 0.00, `itr-computation-with-slab-table` 68.82 → 17.08, `411_nested_xobject_transforms` 31.05 → 0.00, `report-2col-table-spanning-both-columns` 22.58 → 1.18, `75_merged_header_cell_three_columns` 27.62 → 7.74, `two-tables-stacked-with-no-gap` 17.20 → 0.77, `71_invoice_space_aligned_no_rules` 26.88 → 12.53, `600_reviewed_invoice_with_annotations` 63.08 → 49.97.

Best against HEAD: `price-list-2col-dense-right-aligned` 27.89 → 6.67, `bus-timetable-station-left-times-right` 11.40 → 0.27, `price-list-right-aligned-amounts` 12.37 → 2.72, `75_merged_header_cell_three_columns` 26.77 → 7.62, `73_marksheet_subject_marks_grade` 7.95 → 0.41, `36_embedded_subset_font` 4.91 → 0.00, `16_right_aligned_amounts_txtpos` 3.83 → 0.00, `35_four_typefaces_one_page` 9.10 → 2.19, `33_sans_nondefault_body` 10.73 → 4.49.

Still in debt: `salary-slip-factory-wages` 18.09 → 35.15, `41_coloured_headings_white_bg` 0.00 → 14.14, `365_recipe_card` 0.02 → 13.84, `marksheet-subject-left-marks-right` 4.55 → 16.80, `marksheet-university-consolidated` 16.78 → 27.14.

## The txt gate fails, and this patch cannot be the cause

`regress-txt-gate.sh` fails on `62_two_col_newsletter_pull_quote` (28/31 → 26/31 rows intact) and `magazine-2col-pullquote-spanning` (29/35 → 27/35). Proved not this diff rather than assumed: HEAD's engine was rebuilt, both documents re-converted, and the `.txt` diffed against the patched tree's — identical both times. The gate's baseline is stale against the tree's own `txt_engine` (`7fc00f67685775ed` where the table was measured on `c5b81f1d18672a9d`). That staleness is the next run's row 1 candidate.

## Next run

1. The `.txt` table is stale against the tree's txt engine and the gate fails on it. Re-measure and restamp — nothing else closes that row.
2. Google is blind for engine `2603b0b2b3f1faaa`. A `gverify` pass is needed before any of the 41 improvements can be called clean; until then "fixed" means fixed on a renderer the user does not open.
3. Row 1 of the queue is `regression:10_stamp_as_image`, 0 of 5 attempts, 0.00 → 5.90.
