# Fixer report - 2026-12-27 01:54

```
# P2W Fixer - Run Report

**27 Dec 2026 · slot 01:54 → running IST · 26 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **28** |
| **Clean - every check offered, derived by truthnow.py** | **28** of 244 |
| Engine the count describes | 658d89848a3cca19 |
| Age of that measurement | 525 min |
| Clean across **all** engines | **28** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **75** on the engine in the tree, **75** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 48 documents |
| 3 or more | 123 documents |

## Progress

| Check-instances passing | **9820** of 10639 (92.3%) on 244 documents |
| Check-instances still failing | **819** |
| Kept attempts vs documents clean | **44** classes with a kept attempt, **28** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **28** of those 28 were scored on the check code in the tree (sha1:a0450d9e7); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Queued for re-measure | gate watermark: 6 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-121.97%** — mean 6.71 → 14.90 |
| Regressions | **145** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **28** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 02:13 | **reverted** | None/None | ATTEMPT 6/10 (27 Dec 01:50 IST slot) - THE CHECK-SIDE FALSE POSITIVE THE 26 DEC TABLE FINDING NAMED, BUILT AND MEASURED ON THE FULL CORPUS. Change: tools/p2w-bench/tablechecks.py - _page_rects split a lattice rectangle on the rules the page draws inside it (_page_walls/_cut/_walls from tablegrid._se |

## Why nothing moved, in this run's own words

> **STAGE B. Google refused 0 of 244 and LibreOffice refused 0 of 244, so the gate is the frozen
> snapshot: 68 frozen, 7 still open (`defect-group-big:column`, `encoding`, `field`, `font`,
> `table`, `defect-group:image`, `defect-group-big:stamp`). Nothing new may start until those
> close.**
>
> **One attempt this run, on `defect-group-big:table` (5 -> 6 of 10): the check-side false
> positive the 26 Dec table finding named, built and measured on the full corpus, and REFUSED.**
>
> `tools/p2w-bench/tablechecks.py` `_page_rects` read a table's page-side cells as the bounding
> boxes `tablegrid` welds out of the rule lattice, so a rectangle whose bounding box swallows an
> interior rule reads as ONE merged cell. The change split a rectangle on the rules the page
> actually draws inside it (`_page_walls` / `_cut` / `_walls` from `tablegrid._segments`) and on
> the glyph bands its own text occupies (`_page_bands`), and `measure()` built `ptabs` through
> `TG.page_spans` / `page_tables` / `fill_text` so the page side carries `_spans` / `_vw` / `_hw`.
>
> Measured: `tablechecks.checks_for` over all 244 documents before and after. 15 documents fail
> any of 62-66 on both sides, and EXACTLY ONE document changes -
> `75_merged_header_cell_three_columns`: `65_table_span_down` False -> True and
> `66_table_cell_width` True -> False. The 65 false positive is real and cleared; the same change
> charges a NEW failure of 66 on the same document (its row-0/1 `gridSpan=2` cell covers the rule
> the page draws at x=456 - a true defect the old bounding box hid). The document loses a check,
> so the change is refused under OWNERSHIP 4d and reverted. The strictly-smaller row-band-only
> variant measures the same 66 flip.
>
> **What it proved:** the page reader is wrong about 65 and the `.docx` is wrong about 64 and 66
> at the same time. No change to the measurer alone clears this document, and the engine lever
> (emit two cells for the last two header columns) is a rule for one document, which OWNERSHIP
> forbids. The measurer-side lever on this row is closed by measurement - do not rebuild it.
>
> **Two sub-agents, both answered:**
> 1. `defeA-04` (table) - is the 64/65 failure on `75_merged_header_cell_three_columns` a false
>    positive of the page reader? **65 yes, 64 no** (the page really merges the last two columns
>    and really draws the rule the `.docx`'s `gridSpan=2` cell swallows). Their proposed patch
>    clears 65 but flips 66 to failing on the same document and changes nothing on the other 243.
>    Both committed findings' proposed fix - the engine's band test applied to the column axis -
>    was implemented and refuted (it creates two new false 64 failures).
> 2. `defeB-05` (stamp) - is the `share@5` refusal of the rot-only stamp arm a true regression,
>    and is there a variant that clears `35_rotation` without raising it? **A true regression, and
>    no landable variant.** `share@5` is the % of the source's ink more than 5 px from our
>    render's ink - higher is worse; rendered both sides with LibreOffice, the arm moves the
>    stamp's frame ink far-in-box 2.92 % -> 53.92 % (03) and 0.00 % -> 70.07 % (04). The only
>    variant that leaves share@5 exactly at HEAD is the split anchor (attempt 3), blocked by the
>    `google_safe.py` construct ratchet.
>
> **Stage D (pipeline, same slot):** `truthnow.py` decided "is this measurement current?" by the
> engine STRING and then called the store STALE whenever the newest `at` was older than 180 min.
> `gverify._record_current()` accepts 244 of 244 Google records on the engine in the tree, so
> `gverify.py --report` said current and `truthnow.py` said STALE on the same store in the same
> run. `truthnow.py` now asks `gverify._record_current` per row - one implementation of the
> currency rule for gverify, pending and truthnow - and `stale` means a row that is not a
> measurement of the bytes this tree emits, or no timestamp; the age is still printed. Measured
> before and after: clean 28 -> 28 (unchanged), `stale` True -> False, `--strict` exit 1 -> 0.
>
> **State left:** engine docx `658d89848a3cca19`, txt `6c484e951aeb6c7e` (unchanged this run);
> Google clean 28 of 244, LibreOffice clean 75 of 244, both refused 0 of 244; `.txt` 242 of 244;
> snapshot 7 open; `regress.py --check` PASS; `selfcheck.py --save` exit 0.
> **Stage B closed one row by measurement: `defect-group-big:encoding` (7 of 10).** Its own check is
> `t06_encoding` - the only live check id carrying the group key in `verify_txt.py` CHECKS - and it
> fails on **0 of 244** in the .txt store (`RANKING-TXT.csv`, 244 rows, `restamp_txt.py --apply`
> 2026-12-27 01:27: scored 244, clean 242, failing 2 - both `t01_word_accuracy`). Its subject check
> `t12_word_invention` also fails on **0 of 244**: attempt 7 landed in the 00:56 slot
> (`TxtWriter` `ReTold`/`reToldCells`/`rowSharesBaseline`, Prakashan t12 89 -> 0, .txt clean 241 ->
> 242, txt gate PASS). No attempt can close what the store already measures clean, so the row was
> closed the way `defect-group-big:annotation` was: `skip.py --skip` with the measurement in the
> reason. **`snapshot.py` now reads 68 frozen, 6 still open** (was 7). The row stays in
> `ATTEMPTS.json`, re-openable with `skip.py --reset`.
>
> `defect-group:image` (2 of 6) was NOT closed: its files name no live check, so "0 of 244" over an
> empty check set is vacuous. Its subject checks in the Google registry - `08_image_count`,
> `39_image_position`, `48_image_area` - are each 0 of 244 failing, but the group's own files never
> name them, and its findings are about page-count and drawing defects.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-27 01:27** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **242** (99.2%) |
| Failing at least one check | **2** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 2 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `defeA-04` | is the 64/65 failure on 75_merged_header_cell_three_ | 02:15 | 02:15 | not recorded |
| `defeB-05` | is the share@5 refusal of the rot-only stamp arm a t | 02:15 | 02:15 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 01:54 → running · 26 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 42 |
| Longest silence | **11.9 min** — from 01:58:51, after `Stage B: 7 frozen rows open (column encoding field font table image st` |
| Silences over 2 min | 2 |
| Time with no tool call | **14 min of 26 = 54%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **13 min** | `############` |
| measure or build - a conversion, screen or compile writes no beacon | **11 min** | `##########` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 39/42, failing 17_matched_runs, 18_displacement |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 38/42, failing 17_matched_runs, 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 138. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 138 item(s) you can close - run pending.py and take them in its order before the class below. STAGE B: 7 frozen rows still open. Take defect-group-big:table (5/10, nearest the limit) or defect-group-big:column/encoding/field/font (3/10 each). NOTE from 26 Dec attempt 10: the page's own measured flow (ctx.measuring pass, needTw/writtenTw vs pageBudgetTw) is the one quantity that separated the hoist's refusing page; no box predicate did (attempts 7-9). The hoist arm is now SKIPPED at 10/10 - do not re-open it without a new mechanism.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
