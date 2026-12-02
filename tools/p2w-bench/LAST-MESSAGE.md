# Fixer report - 2026-12-02 21:13

```
# P2W Fixer - Run Report

**02 Dec 2026 · slot 21:13 → running IST · 19 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8495** of 9011 (94.3%) on 206 documents |
| Check-instances still failing | **516** |
| Kept attempts vs documents clean | **0** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1 |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.12%** — mean 6.15 → 7.20 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (59 still open), not a new class |
| Findings vs landing | **83** finding(s) on this class and **0** documents moved - writing is cheaper than landing, and nothing else says so |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 21:31 | **lead** | 0/None | scoped cell-box rewrite (cols<=10 && totalTw<=12000) measured in Google Docs on the two documents that decide it: 74_balance_sheet 41/42 -> 42/42 PASS, 390_wide_data_appendix 44/47 unchanged check-for |

## Why nothing moved, in this run's own words

> **Nothing moved on the corpus because the corpus pass did not run — and the two Google renders that did
> run say the change is worth running it for.**
>
> The patch in hand is the unscoped cell-box rewrite from 21:01, bounded to narrow tables
> (`cols <= 10 && totalTw <= 12000`). It was applied, built (`41 s`, engine `e3cd1f96ed3be97a`), and the
> whole corpus converted on it (`214/214`, `1.5 min`, `-j 8`). Then the two documents that decide it were
> uploaded to Google Docs, imported as Docs, exported as PDFs and scored against their sources:
>
> - `74_balance_sheet_indented_subitems` **41/42 → 42/42 PASS** — a document that becomes clean in the
>   renderer the user opens.
> - `390_wide_data_appendix` **44/47 → 44/47**, failing exactly the three checks it failed at baseline. This
>   is the document that refused the unscoped patch at 21:01 (44/47 → 43/47). On the scoped patch it does
>   not move at all, which is what the predicate was written to buy.
>
> So the refutation that stopped the last run is answered, in Google, on both sides of the trade.
>
> **The gate was not asked, and that is the whole gap.** `score-slice` × 6 is ~28 minutes and the slot had
> 21 left when the second render landed. The expected answer is known and recorded: the patch fires on the
> same six narrow tables the unscoped one did, and the 04:24 slot measured `+0.03`–`+1.71` share@5 on them
> in LibreOffice — inside the 6.8 ratchet noise floor, outside the commit gate's zero tolerance. `rank.py`
> passed that engine; `regress.py --check` refused it.
>
> That leaves one decision for the next run, and it is a decision, not another attempt: land a patch that
> makes Google-clean documents out of `74` (and fires on `71`, `bus-timetable`, `price-list-2col-dense`,
> `341`, `306`, `320`, `325`, `342`, `303`) at a cost of 0.03–1.71 share@5 in a renderer the user does not
> open — or do not. If the answer is do not, the next lever is `60_text_column_right_edge`'s solo five, and
> the first thing it needs is one Google round trip on `302_radiology_report` to settle whether Google
> honours `w:jc` on a one-line paragraph before any extent-pinning is built.

## The txt

| | |
|:--|:--|
| Measured | **6.0 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 3 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-02` | does a width/column-scoped cell-box predicate fire o | 21:19 | - | - |
| `60_tB-02` | what causes 60 solo-5 - answered: rightTw is hard 0  | 21:19 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 21:13 → running · 19 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 28 |
| Longest silence | **6.7 min** — from 21:22:43, after `relay: converting corpus 65/214 on scoped engine` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `#######` |
| fix - diagnose and change the engine | **2 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **8 min** | `##########` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **1 min** | `##` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `relay: classpick + pending decisions`
- `relay: scoped cell-box patch applied, building engine`
- `relay: building engine (scoped cell-box)`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 28 item(s) you can close - run pending.py and take them in its order before the class below. Land the single-line cell-box patch: git apply tools/p2w-bench/patches/18-displacement-SINGLE-LINE-CELL-BOX-HALF-ROW-02DEC.patch, build (engine ffff788a45e8e14f), corpus-convert --ensure, score-slice the full corpus (~28 min), regress.py --stamp, then attempt.py --moved <n> --outcome kept. Both content legs already PASS on that engine (FINDINGS/18-displacement-CELLBOX-PATCH-GATE-VERIFIED-ON-TODAYS-TREE-02DEC-relay.md). Do NOT open 59-C as written - falsified 29 Nov.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
