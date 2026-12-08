# Fixer report - 2026-12-08 16:21

```
# P2W Fixer - Run Report

**08 Dec 2026 · slot 16:21 → 16:55 IST · 34 min**

> **Account_Opening_Form_Fillable_filled** improved — 98.65 → 97.62. Corpus ratchet clean across 244 documents.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **10** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **19** documents - one class fix finishes each outright |
| 2 checks from clean | 10 documents |
| 3 or more | 63 documents |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **8** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 10 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       0 clean of 54 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       10 clean of 102 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **92** — 1 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **63** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+13.97%** — mean 6.71 → 5.78 |
| Regressions | **62** (a rise over 0.05 on share5) — price-list-2col-dense-right-aligned, salary-slip-factory-wages, 360_restaurant_menu |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **102** scored re-measured on this engine (2f7bfc8ebb567e73) - every row was measured on `8f71d2d3e9039904` (102 of 102), newest 2026-12-08T10:17:33. **10** of the 102 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **2** run(s) for the 102 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **142** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 31 clear — 31 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 16:54 | **kept** | 92/243 | engine-level: reverted 6fc88ecea's auto-page construct (08 Dec). It was rewritten for a Google-side page-count overrun but the test fired on pages that never turned, laying every flow line at LINE_FAC |

## Why nothing moved, in this run's own words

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
> ### Why the bad commit's own measurement said zero
>
> The docx fingerprint does move for a `DocxWriter.java` change, so the fingerprint was not the hole. The hole is the staleness test: `p2w` compares each `.docx` mtime against the **compiled class**, and the class the previous run had already built was newer than the `.docx` it was about to describe. The corpus was never reconverted, so 121 rewritten documents were scored on output written by the engine before them — a `DocxWriter` change measured that way reports zero movement by construction.
>
> The same trap caught this run twice: two corpus runs came back in 50 s claiming `243/243` on a tree that had converted nothing. What works, and is now in the commit message: touch the engine, rebuild, `--force`, then confirm that a document the change *should* move actually moved before believing a zero.
>
> ### Patches in hand
>
> | # | Patch | Verdict |
> |---|---|---|
> | A | `rungRepairs()` must test the **declaration** (`rowHeightTw > pitchTw`), not Google's staircase, so the 0.5 pt row rung stops firing where the row already equals the pitch | **Built and measured, refused.** `365_recipe_card` 14.75 → **4.63** on that document alone, but the corpus put **92 documents worse** — measured on top of `6fc88ecea`, which was itself costing 92. Not attributable, not landed, and not disproved: it needs one clean measurement on today's base |
> | B | Revert `6fc88ecea`'s auto-page construct | **LANDED** — `7fe79a039` |
>
> ### The numbers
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
> ### The one regression, and why it is justified
>
> `Prakashan_Print_Fidelity_Handbook` 85.40 → 100.00. It is not this diff: it measures 100.00 on `6fc88ecea`, on its parent `df05af71e` and on this tree. Every engine this pod builds renders **11 pages for a 10-page source** and the tail cascades. 85.40 was a measurement of output this pod does not reproduce; the document is 98.19 in the 15 Nov baseline already. The reason is written into `DEBT-JUSTIFIED.json` rather than left blank.
>
> ### What is now at risk
>
> The construct was right for Google: `19_hanging_indent_txtpos` went 2 pages refused → **42/42**, `41_coloured_headings` 36/42 → **41/42**. Its **discriminator** is wrong — it fires on pages whose predicted Google overrun never turns a page. That is the next attempt: same construct, a test that only rewrites a page that actually spills, measured on today's clean base. Patch A waits on the same base, where `365_recipe_card` has 13.84 to give back.

### The run before this one said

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
>
> The patch I was looking for was in the auto line box, and it does not exist as a constant.
>
> `spacing()` writes `w:line="240" w:lineRule="auto"` with `before' = before + line - AUTO_LINE_EM*size`,
> `AUTO_LINE_EM = 1.15`. Every reader lays that box at the substituted face's own line height `r*size`,
> so the pitch it produces is `pitch_written - (1.15 - r) * size`: one sign, every line, accumulating
> down the page. That is the failure the file's own comment describes for the hairline construct, and
> the auto construct reintroduced it with the face ratio left as a constant.
>
> Two patches were built, and each was refused by its own measurement on the row that asked for it:
>
> - **Patch A - `AUTO_LINE_EM` 1.15 → 1.36, plus a bail that returns a page to its exact construct when
> the auto remainder floors.** Built, measured, refused: `33_sans_nondefault_body` 34.86 → **43.36**.
> A larger box tightens the written pitch, so the reader drifts further, not less. The bail never
> fired because the remainder never floored at 1.36 em. Reverted in full.
> - **Patch B - `AUTO_LINE_EM` 1.15 → 0.95.** Built, measured on five documents, refused: it restores
> `33_sans_nondefault_body` to **10.73** and `35_four_typefaces_one_page` to **9.10**, and wrecks
> `41_coloured_headings_white_bg` (19.72 → **77.82**) and `365_recipe_card` (14.75 → **28.03**). One
> constant cannot serve two faces, which is what the construct's own doc comment says.
>
> **Patches in hand: 2. Patches landed: 0.** Neither is on a branch: a constant that is measurably wrong
> for half the documents it touches is not worth the minute a branch costs. What landed is the finding
> that measures it - `FINDINGS/08DEC-1630-AUTOPAGE-BOX-EM-IS-THE-FACE-AND-THE-TABLE-UNDERSTATES-IT-fixer.md`
> - plus four attempt records in `ATTEMPTS.json`.
>
> Accounts share 12% of their significant words - a different account (the cut is 50%).

Accounts share 77% of their significant words - **the same blocker, named twice** (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **39 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Expl-01` | Explore: 33_sans bisect, 5b0480b29 then 6fc88ecea | 16:36 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 16:21 → 16:55 · 34 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 30 |
| Longest silence | **17.4 min** — from 16:36:49, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **31 min of 34 = 91%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **31 min** | `#####################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.08 | -51.74 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |
| `two-tables-stacked-with-no-gap` | 17.20 | 0.77 | -16.43 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 259 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
