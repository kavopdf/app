# P2W Fixer - Run Report

**06 Dec 2026 · slot 02:12 → running IST · 1h 16m**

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
| Kept attempts vs documents clean | **2** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  221 clean of 241 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  231 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (51 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 03:19 | **lead** | 0/243 | `whole-row-charge-paid-below-baseline-05dec.patch` applied and compiled: `price-list-2col-dense-right-aligned` **27.89 → 2.69** share5, median 2.40 → 0.96, max 8.64 → 7.20 - the finding's own row, to the decimal. A 243-document re-measure of that engine then reported `243 of 243 measured` and `regress.py --check` **PASS**, but **63 of 243 `dist2/` records held a `docx` key that did not match the .docx on disk** while `rank.py` stamped the table to the new engine. `corpus-changed.py --record` refused with `129 document(s) ... have no verdict on engine 60d238854f23f0d5`; two more `p2w.py --budget` slices closed it to **242 fresh / 1 stale**. Then `rank.py` refused to publish on a second, narrower ground: five documents whose `.docx` mtime is later than their score (`10_stamp_as_image` 1923s, `11_stamp_with_signature_image` 2088s, `14_stamp_chars_positioned_td` 1911s, `15_stamp_on_scanned_page` 2126s, `17_three_column_widths_txtpos` 1780s) - fresh by content key, stale by mtime, because `p2w.py` batches conversion after scoring. Engine reverted; patch left verified in `patches/`. |

> **I could have committed a passing gate. It would have been a false stamp.**
>
> `regress.py --check` said PASS on the patched engine and `--stamp` wrote it. The check that made me
> stop was not the gate, it was the table: `RANKING.csv` came out with the patched engine's name on it and
> `price-list-2col-dense-right-aligned` still at 27.89, the pre-patch number, while the .docx in
> `/scratch/work/p2w/out` - 495 `<w:p>`, the trailing paragraphs present - measured 2.69 when
> `measure_doc` was pointed at it directly. The .docx was re-converted; the score was not.
>
> That is `BLOCKERS.md`'s own defect class, found in `GOOGLE-SAFE-MARK.json` yesterday and fixed there. It
> is in the score store too, and the score store is what every `.docx` commit rests on. A quarter of the
> corpus was the previous engine's numbers under the new engine's stamp - which is exactly the shape that
> makes "243 of 243 measured" mean nothing.
>
> No subagents were deployed this run. Measured cost in this brief: 27 min, 38.7 min, 30.6 min, 49 min of a
> 90-minute slot, because `delegate_task` blocks a scheduled run. This slot spent its minutes on the
> 43-minute re-measure the last three runs named as the whole remaining cost of the 25 documents that fail
> nothing but `18_displacement`. That re-measure ran and it produced the defect above.

## The txt

| | |
|:--|:--|
| Measured | **3.9 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **231** (94.7%) |
| Failing at least one check | **13** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 9 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 02:12 → running · 1h 16m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 255 |
| Longest silence | **4.4 min** — from 03:13:57, after `relay: 242/243 fresh, ranking and stamping` |
| Silences over 2 min | 5 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `##` |
| build - compiling the engine | **22 min** | `######` |
| fix - diagnose and change the engine | **4 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **36 min** | `##########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **6 min** | `##` |

The unattributed row is 12 distinct beat(s) that matched no phase. They said:

- `relay: engine warm, checking gate`
- `relay: patch reproduces 27.89->2.69 on 1 doc, checking corpus pass cost`
- `score-slice: slice 1 starting, 243 to go`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 113 item(s) you can close - run pending.py and take them in its order before the class below. gate: give GOOGLE-SAFE-MARK.json per-document carrier counts, then attribute the +51 w:drawing / +44 w:before-any / +9 w:spacing-letter that three PdfToWord commits (5f025c38, f4fc9555, 2f2def0e) added after the 04 Dec mark - no commit can pass until it is attributed or fixed

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
