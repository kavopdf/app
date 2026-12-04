# Fixer report - 2026-12-04 15:23

```
# P2W Fixer - Run Report

**04 Dec 2026 · slot 15:23 → running IST · 17 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **54** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **33** documents - one class fix finishes each outright |
| 2 checks from clean | 27 documents |
| 3 or more | 73 documents |

## Progress

| Check-instances passing | **9650** of 10283 (93.8%) on 236 documents |
| Check-instances still failing | **633** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **54** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **11** of those 54 were scored on the full 47-check set; the other 43 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 9.9 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.44%** — mean 6.71 → 7.62 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **68** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (71 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What this run actually did

**The slot.** Free on origin, claimed at 15:23 on origin, first attempt. `--phase` said `fix`.

**Two agents in the first ten minutes**, both returned inside the slot: one digested the 15
`18_displacement` patches already built (9 refused by a gate, 3 refuted in Google), the other located the
emitter line that compresses an empty spacer - `DocxWriter.java:6191`, `SPACER_SPEND_FRAC = 0.70`, which
puts 70 % of a pre-table gap in `w:before` and 30 % in `w:line`, which Google lays at 6.5 %, so the reader
draws 0.765 of the gap.

**The measurement.** 17 of the 24 documents that fail `18_displacement` and nothing else carry a split
spacer; their gaps are 81-813 tw, so the shortfall is 0.9-9.5 pt on the documents that are one check from
clean. I built `spend = min(want, max(0.70*want, room))` - the whole gap where the page's own ink leaves
the room, never less than the fraction the 27 Nov sweep measured clean - converted six documents and
measured five in Google (the sixth export id was mistyped and was not re-fetched inside the slot):

| document | before | after | change in worst |
|:--|:--|:--|--:|
| `403_crossword_puzzle` | 41/42, n_out 14, worst 10.57 pt | 41/42, n_out 14, worst 8.44 pt | -2.13 pt |
| `eway-bill` | 46/47 | 46/47 | 0 |
| `343_air_waybill` | 41/42 | 41/42 | 0 |
| `marksheet-university-consolidated` | 46/47 | 46/47 | 0 |
| `320_balance_sheet_statutory` | 46/47 | 46/47 | 0 |

Nothing got worse; nothing became clean. `roomTw` binds: `403`'s spacer took 55 tw of the 349 it wanted
because the page had 55 tw of room, and `marksheet`'s three spacers could not move at all.

**The gate refused it.** `regress.py --check` printed `REFUSED - a construct Google ignores has spread:
w:before-any: 21614 instances, the mark is 21602`. The change moves twips from `w:line` into `w:before`,
which is on the `google_safe.py` list. No override was attempted; the engine change and the five store
rows stamped with the patched build were reverted, so HEAD stays `ffc0602ac3221d26`.

**One lead closed as already-done.** The previous slot's lead - "apply `cellBaseY - rowTopPagePt` to the
single-paragraph cell path" - is already implemented at `DocxWriter.java:6952-6985` with the same
`wantPt >= LINE_BASE * size` bound the multi-paragraph path uses at `:7098-7106`. That lead is exhausted,
not open.

The work is in
`tools/p2w-bench/FINDINGS/18-SPACER-SPEND-IS-A-REAL-2PT-LEVER-AND-THE-GATE-REFUSES-IT-04DEC-fixer.md`.

## The txt

| | |
|:--|:--|
| Measured | **9.9 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 15:23 → running · 17 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 30 |
| Longest silence | **6.2 min** — from 15:23:52, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **9 min** | `############` |
| measure or build - a conversion, screen or compile writes no beacon | **6 min** | `########` |
| report - the report and the chain | **1 min** | `##` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 70 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
