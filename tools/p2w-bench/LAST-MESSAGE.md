# P2W Fixer - Run Report

**08 Dec 2026 · slot 01:18 → 01:51 IST · 32 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **4** documents - one class fix finishes each outright |
| 2 checks from clean | 3 documents |
| 3 or more | 46 documents |

## Progress

| Check-instances passing | **2021** of 2275 (88.8%) on 53 documents |
| Check-instances still failing | **254** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - .txt age: measured 6.5 h ago vs nothing re-measures it on a schedule; subagents: 1 deployed vs no FINDINGS filename carries regrA-03 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       18 clean of 128 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       0 clean of 53 scored in Google;  233 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **67** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+14.13%** — mean 6.71 → 5.77 |
| Regressions | **61** — price-list-2col-dense-right-aligned, salary-slip-factory-wages, 360_restaurant_menu |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **53** re-measured on this engine - **0** of the 53 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **191** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **42** — improved, not fixed |
| Classes solved | 0 of 28 clear — 28 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `regression:price-list-2col-dense-right-aligned` by hand instead |

## Why nothing moved, in this run's own words

**The patch was built, measured on the whole corpus and refused — see "The patch in hand" below.**

### The run before this one said

>
>
> The largest regression construct in the repo was taken apart this run and came back one document short.
>
> The construct is `33863086`'s cell fill - a single-line cell's `w:before` raised to the row's foot so
> that Google, which drops `w:trHeight`, lays the row at its declared height. In any renderer that
> honours `w:trHeight` as a floor the row keeps its height and only the text moves, which is a
> displacement the page never drew. The 07 Dec finding measured it at 43 documents damaged and 9
> repaired and handed forward one build: the share/8 guard and the `w:after` + `w:trHeight -= deficit`
> mechanism together.
>
> Five builds, each compiled (34-36 s) and each measured with the new `tools/p2w-bench/measure1.py` -
> one document, converted by the engine in the tree, rendered and scored against its source PDF:
>
> * **A** (share/8 + the mechanism): price-list 27.89 -> 2.69, bus-timetable 11.40 -> 0.27, 75_merged
> 26.77 -> 7.62, newsletter-3col 0.33 -> 0.20, but 370_offer 8.58 and 68_journal 12.09. The guard and
> the mechanism reach the SAME population, so combining them gives away what the raise was doing.
> * **B** (quarter bound, split at an eighth - repay below the text when the shortfall is at most 1/8 of
> the row, keep the old raise when it is more): five documents improve, three to their 15 Nov baseline
> to the hundredth; 68_journal and 370_offer are recovered to HEAD exactly; six unchanged; **one
> rises** - marksheet-subject-left-marks-right 10.71 -> 11.84.
> * **C/D/E** (`rowParts == 1`, `parasAt(r,c).size() < 2`, `!cellPlaced`): each loses every win and
> keeps the rise. The winners are multi-paragraph cells placed from a measured baseline, which is
> exactly the shape of the one document that refuses.
>
> `regress.py` refuses any rise (`c > pv + 1e-9`, no tolerance), so build B is unlanded and kept as a
> patch. A `p2w.celldebug` dump of the three cells settles that the difference is not geometric: all
> three are single-paragraph, placed, with a deficit between a seventh and a fifth of the row; the raise
> moves price-list's text 2.0 pt, bus-timetable's 2.9 pt and marksheet's 1.4 pt, and it is right for the
> smallest move and wrong for the two larger ones. The next attempt is not another guard - it is
> settling whether `yOf()`'s baseline is right for that document, which is a model question.
>
> Two rows were also taken off the construct by measurement: salary-slip-factory-wages (row 1 of
> `pending.py`, 35.15) and 41_coloured_headings_white_bg (14.14) are identical under every build,
> including deletion. And rows 3 and 4 now have their cause measured rather than attributed: at
> `89263eab` they read 2.16 and 1.30, so `accfd263` alone is worth +11.98 and +12.54.



**Row 1 of `pending.py` was worked. One patch was built, measured on the whole corpus, and refused by the
gate. Nothing was kept. One finding was committed and pushed (`2856cbe14`).**

## The short version

| | |
|:--|--:|
| Patches in hand | **1** (`DocxWriter.lineMode()` default `exact` → `auto`) |
| Patches landed | **0** — the gate refused it, 141 documents worse |
| Findings committed | **1** (`FINDINGS/GOOGLE-IGNORES-EXACT-LINE-RULE-AND-THE-AUTO-BOX-COSTS-141-08DEC-fixer.md`) |
| Rows closed | **0** — the pending queue still holds 279 rows |
| Attempts made | **1** — `regression:salary-slip-factory-wages`, now 2/5 |
| Rows skipped | **0** |
| Rows remaining | **279** (unchanged) |
| Documents moved | **0** (the auto arm moved 20 better / 141 worse, reverted) |
| Documents clean in Google | **0** |
| .docx became CLEAN this run | **0** |
| .txt became CLEAN this run | **0** |
| Structure count | **27 fail of 244 measured** (`STRUCTURE-LAST.json`) |

## The patch in hand, and why it did not land

`salary-slip-factory-wages` is row 1 (share5 18.09 → 35.15). Its Google verdict is
`page_count_refused`: 2 pages where the source has 1, page 2 holding only the running-foot band.

**The overflow is real at HEAD.** Ten documents whose store verdict is `page_count_refused` were
converted on HEAD's own bytes, uploaded, converted to a Google Doc and exported: **10 of 10 render 2
pages**. LibreOffice says 1 page for 42 of 43 of the same corpus. Google rewrites the engine's
`w:line="10" w:lineRule="exact"` to `240 auto` — it does not implement `exact` — so every flow line is
laid out a full line height tall while `fitPage` charged the hairline: ~1.1 pt a line, +108.48 pt over
97 lines, against a foot band with 20.28 pt of headroom.

The engine already ships the construct Google honours: `w:line="240" auto` with the remainder moved
into `w:before` (`before' = before + line − 1.15 em`). Built as the default and re-measured:

| document | Google pages, exact | Google pages, auto |
|:--|--:|--:|
| `salary-slip-factory-wages` | 2 | **1** |
| `79_inr_indian_digit_grouping_table` | 2 | **1** |
| `360_restaurant_menu` | 2 | 2 |
| `table-with-no-header-row` | 2 | 2 |
| `electricity-bill` | 2 | 2 |
| `01_stamp_rotated_15deg_upright` | 2 | 2 |

Two of six fit. Then the whole corpus was measured on the auto engine — 243 of 243 scored, engine
`6d176324f45dd684` — against the committed `RANKING.csv`:

| | documents |
|:--|--:|
| share5 **worse** | **141** |
| share5 better | 20 |
| unchanged | 82 |

Worst: `product-catalogue-code-left-price-right` 0.47 → 94.79, `legal-pleading-us-01` 0.00 → 91.54.
The transform is only preserving where the leading is ≥ 1.15 em; below that the subtraction floors at
zero (`autoFloorHits`) and every line grows by ~1.5 pt. **A trade, not a fix.** Reverted;
`DocxWriter.java` is byte-identical to HEAD. `regress.py --check` now passes on the unchanged tree.

## Per-document share5 against `RANKING-BASELINE.csv` (15 Nov)

243 rows compared, nothing changed by this run:

| | documents |
|:--|--:|
| worse than the 15 Nov baseline at HEAD | **63** |
| better than it | **72** |
| unchanged | **108** |

Worst five, unchanged this run: `price-list-2col-dense-right-aligned` +25.20,
`salary-slip-factory-wages` +17.06, `360_restaurant_menu` +15.75,
`41_coloured_headings_white_bg` +14.14, `365_recipe_card` +13.82.

## What the run also fixed on the way

`regress.py --check` was **red at HEAD for every run**, refusing on
`322_mutual_fund_factsheet: w:before-any 91 now, the mark has 85`. That was not the engine: the
measurement corpus must be `ConvertOne` output (one JVM per document), and a corpus built with
`ConvertAll` carries layout state between documents in a shard — the mark's own 20:22 re-base says so.
Rebuilt with `corpus-convert.py --ensure` (244 documents, 1.8 min) and the gate is **PASS** on the
unchanged tree. Any future run that converts with `ConvertAll` will see the gate go red and mistake it
for an engine regression.

## What the next run should do with row 1

Four of six documents still overflow at the auto construct, so the line box is one cause and not the
whole one. Start from what is on page 2 of `360_restaurant_menu` and `electricity-bill` at auto, not
from the ledger. Do not re-derive the 141/20/82 table: it is the falsifier for the whole line-box
family.

## The txt

| | |
|:--|:--|
| Measured | **6.5 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `regrA-03` | which engine commit regressed price-list-2col-dense- | 03:43 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 01:18 → 01:51 · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 8 |
| Silences over 2 min | 0 |
| Time with no tool call | **0 min of 1 = 0%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| fix - diagnose and change the engine | **24 min** | `#####################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.16 | -51.66 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |
| `two-tables-stacked-with-no-gap` | 17.20 | 0.77 | -16.43 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 278 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
