# Fixer report - 2026-12-03 22:02

```
# P2W Fixer - Run Report

**03 Dec 2026 · slot 22:02 → 22:58 IST · 55 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **9629** of 10285 (93.6%) on 236 documents |
| Check-instances still failing | **656** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **7** of those 60 were scored on the full 47-check set; the other 53 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 1 deployed vs no FINDINGS filename carries subfloor-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **60** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - **the pending list could not be read**: pending.py printed no PENDING line (exit 0) |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 22:56 | **lead** | 0/None | row-pitch dither CONFIRMED at XML level: mobile-bill trHeight 350/370 -> 358/357, table-with-no-header-row 350/370 -> 358 uniform. Substitution REFUTED on 03_stamp_vertical_90deg: share@5px 34.38 -> 1 |

## Why nothing moved, in this run's own words

> The change I built is real and I can show it at the XML level, but I could not show it is safe, so I did
> not land it. That is the honest reason nothing moved.
>
> The construct: `rowEdge[]` — the row separators the model detects — arrives snapped to whole points, and
> the engine wrote `w:trHeight` from that snapped value instead of from `rowTw`, the table's own extent
> divided by its row count. Two arms, one build apart, same tree: `mobile-bill` went from `w:trHeight`
> alternating 350 / 370 to 358 / 357, and `table-with-no-header-row` from 350 / 370 to a uniform 358. On
> mobile-bill that is 24 rows of up to 10 twips — up to 12 pt of pure dither, against a check whose whole
> tolerance is clamp(0.35*size, 1.5, 4.5) pt.
>
> The refutation: on `03_stamp_vertical_90deg` the substitution mixes the two pitches — 310 x16 becomes
> 291 x16 while three 240-twip rows keep their own — and its share@5px fell 34.38 -> 12.05 on the corpus
> pass. I built a guard (substitute for the whole table or none of it) and it did not protect that
> document, because the guard scans `keepRows`, which covers only the uniform prefix of the table. The
> fix is one line — scan all of `t.rows` — and it was not measured in this slot.
>
> Two things I could not do and am not dressing up: the Google leg was never run on this patch (every
> number above is XML or the LibreOffice proxy, and the proxy is not the truth), and the corpus pass ran
> out of budget at 48 of 243 documents, so the one "worse" verdict rests on a partial pass.
>
> What is left behind is worth more than a kept attempt would have been: a patch that is one line from
> correct, the exact document that proves the guard is wrong, and the two documents — both in the 14 that
> fail 18_displacement and nothing else — that will show whether it pays.

## The txt

| | |
|:--|:--|
| Measured | **3.3 h ago** |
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
| Slot window | 22:02 → 22:58 · 55 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 60 |
| Longest silence | **20.8 min** — from 22:04:19, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **3 min** | `#` |
| fix - diagnose and change the engine | **6 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **37 min** | `###############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| report - the report and the chain | **0 min** | `#` |
| other - not attributed to a tool | **6 min** | `###` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `checking regress gate`
- `applying row-pitch dither fix`
- `regress after row-pitch fix`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 1 item(s) you can close - run pending.py and take them in its order before the class below. land the carrier-merge patch (needs full corpus conversion + regress.py --check), then re-test the sub-floor 0.069 em box charge on a body-paragraph document (not a table cell) with the proven 4-minute Google loop

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
