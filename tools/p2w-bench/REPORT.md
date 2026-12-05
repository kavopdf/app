# Fixer report - 2026-12-05 17:33

```
# P2W Fixer - Run Report

**05 Dec 2026 · slot 17:33 → running IST · 38 min**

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
| Kept attempts vs documents clean | **1** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - run window: RUN.json says this run began at 17:33 vs TIMELINE.jsonl records the claim at 17:23, so the window was reset and the duration is short; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  219 clean of 236 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  221 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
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
| Working on | `-` - taken from the pending list (55 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 17:33 | **kept** | 5/244 | txt half: corpus-slice.missing() skipped EXEMPT docs, so 416_many_tiny_pages had no .txt artefact and restamp_txt --apply refused all 244 rows; converting it (10 s) let the table publish. 5 rows moved |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> The rotation said `18_displacement` (worth 52.9 clean documents) and the last run left its next step
> written down: gate the whole-row charge on the finding's own per-cell `err` over the 1.5 pt floor, with
> 74 PASS and 362 PASS as the acceptance test. This run read the engine before spending the slot on it,
> and the step does not hold.
>
> `err` is not a variable in the engine. Its equivalent - `(rowHeightTw - cellBoxTw) + round(0.8 *
> cellBoxTw) - pageBaseTw` - reduces to `deficitTw` for an unclamped placed cell, which is the exact
> quantity `DocxWriter.java:7201-7203` already gates on. So `|err| > 1.5 pt` keeps 882 of the 892 fired
> cells: a re-spelling of the existing rule, predicted to move nothing. `cellPlaced`, which arm B added,
> is not in that gate at all - it is read once, at `:7114`, to pick the fallback placement.
>
> What separates the two documents is a ceiling, not a floor: 362's median err is 1.60 pt with a maximum
> of 2.30, 74's median is 2.49. A patch that charges only where `|err| <= 2.0 pt` is predicted to hold
> both. It is a threshold picked between two documents' medians, which that file's own comment refuses,
> so it needs the four-probe Google run before it is worth anything. Both patches and the analysis are in
> `FINDINGS/18-WHOLE-ROW-CHARGE-ERR-GATE-05DEC-relay.md`, unlanded: Google is the truth and this slot
> spent its measurement on the `.txt` half instead.

## The txt

| | |
|:--|:--|
| Measured | **5.8 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **221** (93.6%) |
| Failing at least one check | **15** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 12 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 17:33 → running · 38 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 54 |
| Longest silence | **20.5 min** — from 17:45:47, after `lastmessage.py: running report.py for the numbers` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `####################` |
| other - not attributed to a tool | **2 min** | `##` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `t01_word_accuracy -> kept`
- `relay: pushing commit, then docx score slices`
- `relay: docx score slice (gate leg 3)`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 111 item(s) you can close - run pending.py and take them in its order before the class below. gate: give GOOGLE-SAFE-MARK.json per-document carrier counts, then attribute the +51 w:drawing / +44 w:before-any / +9 w:spacing-letter that three PdfToWord commits (5f025c38, f4fc9555, 2f2def0e) added after the 04 Dec mark - no commit can pass until it is attributed or fixed

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
