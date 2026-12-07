# Fixer report - 2026-12-08 01:18

```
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
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       18 clean of 128 scored in Google;  233 clean of 244 in txt vs the stores say: ['today       0 clean of 53 scored in Google;  226 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **67** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+14.13%** — mean 6.71 → 5.77 |
| Regressions | **61** — price-list-2col-dense-right-aligned, salary-slip-factory-wages, 360_restaurant_menu |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **53** re-measured on this engine - **0** of the 53 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **191** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **42** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `regression:price-list-2col-dense-right-aligned` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **3.4 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **226** (92.6%) |
| Failing at least one check | **18** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

*None deployed this run.*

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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 284 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

---

# This run, in its own words

**Run window 23:58 → 02:20 IST, 2 h 22 m. Nothing landed. Five builds were made, converted over the whole 244-document corpus and measured,
and `regress.py --check` refused every one.** The numbers below are what was tried and what each
build proved wrong.

## Patches in hand, and which one landed

| # | patch | docx improved | docx worse | Σ share5 gained | landed |
|--:|:--|--:|--:|--:|:--|
| 1 | deficit paid as the cell's `w:after` | 34 | 5 | — | no |
| 2 | `w:after` **and** `w:trHeight -= deficit` | **45** | 7 | **190.0** | no |
| 3 | the fill deleted outright | 43 | 9 | 177.8 | no |
| 4 | attempt 3, fill only where `!exactRows` | 43 | 9 | 177.8 | no |
| 5 | the raise bounded by the page's own `cellBaseY` | 43 | 9 | 177.8 | no |

**Patches in hand: 5. Patches landed: 0.** Build 2 is the one worth having — it returns
`price-list-2col-dense-right-aligned` 27.89 → **2.69**, `price-list-right-aligned-amounts`
12.37 → **1.79`** and `bus-timetable-station-left-times-right` 11.40 → **0.27**, all three exactly
their 15 Nov baseline, and `itr-computation-with-slab-table` 17.16 → **2.24**. It is refused because
seven documents rise, and `newsletter-3col-header-footer` rises 0.33 → **86.30** on a 9781 tw
full-page row.

Build 3, 4 and 5 produce the identical table to the hundredth: the `!exactRows` guard never fires
(every affected table is exact) and `yOf` is NaN on the single-line cell path, so neither
discriminator exists in the writer.

## Rows

| | |
|---|---:|
| Rows closed by a patch that landed | **0** |
| Rows closed by attempt exhaustion | **1** — `regression:price-list-2col-dense-right-aligned`, 5/5, now SKIPPED |
| Rows still pending | **284** |
| Attempts made this run | **5**, all on `regression:price-list-2col-dense-right-aligned` |
| Rows skipped | **1**, and it proved the fill cannot be deleted, cannot be relocated into `w:after`, and cannot be bounded by the row's geometry |

## Documents

| | |
|---|---:|
| Documents moved in the committed tree | **0** — the tree is byte-identical to `51bc7087` |
| Documents that moved in the best build (build 2) | **45** improved for **190.0** share5 points |
| `.docx` that became CLEAN this run | **0** |
| `.txt` that became CLEAN this run | **0** (226 of 244 already clean) |

## Structure

`STRUCTURE-LAST.json`: **27** of **244** measured documents fail a structure check
(`t15_page_width` 22, `t16_columns` 5, `t18_structure` 2, `t17_token_split` 0).

## share5 against `RANKING-BASELINE.csv`, per document

243 of 244 compared (1 exempt). **63 documents are worse than 15 Nov, 72 better** — unchanged from
HEAD, because nothing landed. The five worst:

| document | 15 Nov baseline | at HEAD and after this run | Δ |
|:--|--:|--:|--:|
| price-list-2col-dense-right-aligned | 2.69 | 27.89 | +25.20 |
| salary-slip-factory-wages | 18.09 | 35.15 | +17.06 |
| 360_restaurant_menu | 34.43 | 50.18 | +15.75 |
| 41_coloured_headings_white_bg | 0.00 | 14.14 | +14.14 |
| 365_recipe_card | 0.02 | 13.84 | +13.82 |

## What this run established

`33863086` (27 Nov, the single-line cell fill) is the culprit for **five of the seven worst
regressions**, attributed from the committed ranking tables alone before any build:
`6582e6a7` → `560986db` is exactly two engine commits, `33863086` and `8fb4f503`. The population it
touches splits cleanly into **43 documents the raise damages** and **9 it repairs**
(`itr-computation-with-slab-table`, `marksheet-subject-left-marks-right`,
`68_journal_wide_table_spanning`, `salary-slip-corporate`, `326_itr_computation`,
`600_reviewed_invoice_with_annotations`, `370_offer_letter`, `gst-invoice-3line-items`,
`eq-matrix-05`). No number that lives inside the cell can serve both populations.

The relay run at 01:21 IST found the switch that reaches the 43 — `deficitTw * 8 <= rowHeightTw`,
8 of its 10 decisive documents improved, refused on exactly 2. This run found the mechanism that
reaches those 2 — `w:after` with `w:trHeight -= deficit`, the only build that moved
`370_offer_letter` the right way. **The hand-forward is one build carrying both**, and it is written
into `FINDINGS/CELL-FILL-IS-LOAD-BEARING-ON-NINE-AND-DAMAGING-ON-FORTY-THREE-07DEC-fixer.md`.

## Also committed

The whole corpus re-measured on this tree's engine (`51bc7087`, 243 of 243 scored, `RANKING.csv`
published and stamped) — the published table had described an engine the tree does not contain, 244
rows on other engines.

Gate at close: **PASS** — nothing worse in either format, and the table matches this engine.
