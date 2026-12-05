# Fixer report - 2026-12-05 15:57

```
# P2W Fixer - Run Report

**05 Dec 2026 · slot 15:57 → running IST · 6 min**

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
| **Self-check** | **2 disagreement(s)** - run window: RUN.json says this run began at 15:57 vs TIMELINE.jsonl records the claim at 15:18, so the window was reset and the duration is short; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  219 clean of 236 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  220 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (56 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 15:57 | **error** | 0/None | whole-row charge: the finding's tail-paragraph diff AND a narrower !cellPlaced variant both built and measured in Google on 15 documents; each fixed 74_balance_sheet_indented_subitems (41/42 -> 42/42) |

## Why nothing moved, in this run's own words

**Two arms of one hypothesis, both measured in Google, both refuted.**

`18_displacement` is worth 52.9 clean documents. Pending item 2,
`18-WHOLE-ROW-CHARGE-0CXE2G04878RY9AA-05DEC-agent.md`, shipped a diff for the 27 Nov whole-row charge
and no after-state in any renderer. This run built it and scored 15 documents in Google with
`probe-docx.sh`.

| arm | what changed | result in Google |
|:--|:--|:--|
| A | the finding's diff: the row deficit paid as a trailing empty paragraph | 74_balance_sheet_indented_subitems **41/42 -> 42/42 PASS**; 362_price_list_dense **42/42 -> 41/42 FAIL 18**; 13 unchanged |
| B | no new paragraph; skip the rule where the page placed the cell (`&& !cellPlaced`) | 74 **PASS**, 362 **FAIL 18**, bus-timetable and price-list still FAIL |

One document gained, one lost, in each arm: net zero clean and a Google regression, so no engine
change was committed and the tree is clean.

What it settles: the whole-row charge is **load-bearing**. The finding's premise (it fires even when
the page placed the cell) is true, and relaxing it there is exactly what breaks
`362_price_list_dense`. The 892 fired cells are not the defect population. The discriminating pair is
74 (`n_out` 15) against 362 (`n_out` 0); a candidate must hold both.

Arm B existed to remove arm A's confound (a new paragraph in every cell) and reproduced arm A's
result without it, so the mechanism is now localised to one boolean, `cellPlaced`. Next attempt: gate
the charge on the finding's own per-cell `err` over the 1.5 pt floor instead of a global boolean -
four probes, four minutes, acceptance test **74 PASS and 362 PASS in one run**.

The cost that shaped the run: the first sub-agent ran **inline for 27 minutes** and returned a
partial with no after-numbers (40 of 243 documents scored). That is the recorded obstacle -
delegation is synchronous in an unattended slot - and it is why the second agent was registered and
not deployed. One agent of two; the number is 27 minutes.

## The txt

| | |
|:--|:--|
| Measured | **3.7 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 15:57 → running · 6 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 10 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `##` |
| report - the report and the chain | **6 min** | `####################` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 109 item(s) you can close - run pending.py and take them in its order before the class below. 18_displacement: gate the whole-row charge on |err| over 1.5 pt (74 PASS and 362 PASS required); do NOT relax it globally - measured refuted twice in Google 05 Dec

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
