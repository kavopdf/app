# P2W Fixer - Run Report

**05 Dec 2026 · slot 17:58 → running IST · 1h 18m**

> The column-interleaving patch was rebuilt, measured on all 244 documents, and **not landed**: it
> fixes `t16_columns` on five documents and makes every one of those five worse on word position.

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
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 0 vs ATTEMPTS.json history 4; .txt age: measured 6.9 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  219 clean of 236 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  221 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 18:50 | **lead** | 8/12 | whole-row charge paid below the baseline (agent 0CXE2G04878RY9AA's diff) measured before/after on 12 documents: 8 improved, 4 unchanged to 2dp, 0 worse; not landed because regress.py --check needs a ~ |
| 18:55 | **refuted** | 0/244 | structure: t16 12->7, fails 37->33, 7 docs changed, 0 newly failing. position: all 7 changed docs 1-2 words worse (measured by the 16:25 A/B). Not landed. |
| 19:04 | **reverted** | None/None | test |
| 19:06 | **reverted** | None/None | verify |

## Why nothing moved, in this run's own words

The queue item was **1, land the column fix**. It was landed as far as a full-corpus rebuild, and
then refused by its own measurement.

`FINDINGS/TXT-COLUMN-REORDER-FIXED-05DEC-agent.patch` (five defects) applies clean and, on a full
244-document rebuild, does exactly what the handoff promised on structure:

| | before | after |
|---|---:|---:|
| documents failing a structure check | 37 | **33** |
| `t16_columns` | 12 | **7** |
| `t15` / `t17` / `t18` | 22 / 5 / 2 | 22 / 5 / 2 |
| documents whose `.txt` changed | - | 7 of 244 (237 byte-identical) |
| documents newly failing a check | - | **0** |

The five `t16` fixes are `66_two_col_footnotes_bottom`, `61_two_col_abstract_spanning`,
`54_two_column_body_full_width_header_footer`, `annual-review-2col-uneven-columns` and
`journal-2col-with-footnotes` (its `9,57,9,57` is gone, all lines at 9). `09_stamp_font_not_embedded`
and `361_product_catalogue_grid` are byte-identical, so the two protections held.

The patch alone regressed `63_three_column_brochure` - the widest qualifying gap on a three-column
page falls between column 1 and column 2, so the "right side" carried two columns and the re-flow
broke a page that had passed. I added one guard, `rightHasOwnGutter()`: if the right side is itself
split by a second qualifying gutter, the page has three columns and returns to natural order. A
count guard (`rightLines > leftLineCount`) was tried first and is wrong - it sent
`27_two_column_left_short_txtpos` (right 18, left 15, a real two-column page with a short left column)
back to natural order and that page then failed `t16` instead. The internal-gutter test separates the
two on structure and both come out clean.

**Why it was still not landed.** Two full-corpus positional A/Bs recorded in `ATTEMPTS.json` at 16:25
and 16:38 measured this same patch and found every changed document slightly worse on word position:
journal 45/57 -> 44/57, 66 13/21 -> 11/21, 61 20/29 -> 19/29, 54 6/17 -> 5/17, annual-review
26/34 -> 24/34, legal-pleading 9/56 -> 7/56, newspaper 22/41 -> 20/41. My guard removes three of
their ten regressions (`48_form`, `63`, `17` are now byte-identical to HEAD) but the seven above
remain, and all seven trade a `t16` pass for words off their column. `t16` is one of four structure
checks; word position is what Google renders. That is not a landing.

The engine is reverted to `ef0f3dc7`, the corpus is re-converted on it (0 of 244 differ from the
pre-patch run), the `.txt` stamp is restored and `regress.py --check` passes. The guarded source is
kept pod-local at `/scratch/work/TxtWriter-column-guarded.java`; the analysis is
`FINDINGS/TXT-COLUMN-PATCH-STRUCTURE-OK-POSITION-WORSE-05DEC-fixer.md`.

The next attempt should attack the **ruler, not the order**: the page advances 6.88 pt per character
while the document cell is 3.60, so a column that is now correctly separate is still written at the
wrong column. Fix the cell, then re-measure this patch - it may become net-positive.

### The run before this one said

>
>
> The queue item was **1, land the column fix**. It was landed as far as a full-corpus rebuild, and
> then refused by its own measurement.
>
> `FINDINGS/TXT-COLUMN-REORDER-FIXED-05DEC-agent.patch` (five defects) applies clean and, on a full
> 244-document rebuild, does exactly what the handoff promised on structure:
>
> | | before | after |
> |---|---:|---:|
> | documents failing a structure check | 37 | **33** |
> | `t16_columns` | 12 | **7** |
> | `t15` / `t17` / `t18` | 22 / 5 / 2 | 22 / 5 / 2 |
> | documents whose `.txt` changed | - | 7 of 244 (237 byte-identical) |
> | documents newly failing a check | - | **0** |
>
> The five `t16` fixes are `66_two_col_footnotes_bottom`, `61_two_col_abstract_spanning`,
> `54_two_column_body_full_width_header_footer`, `annual-review-2col-uneven-columns` and
> `journal-2col-with-footnotes` (its `9,57,9,57` is gone, all lines at 9). `09_stamp_font_not_embedded`
> and `361_product_catalogue_grid` are byte-identical, so the two protections held.
>
> The patch alone regressed `63_three_column_brochure` - the widest qualifying gap on a three-column
> page falls between column 1 and column 2, so the "right side" carried two columns and the re-flow
> broke a page that had passed. I added one guard, `rightHasOwnGutter()`: if the right side is itself
> split by a second qualifying gutter, the page has three columns and returns to natural order. A
> count guard (`rightLines > leftLineCount`) was tried first and is wrong - it sent
> `27_two_column_left_short_txtpos` (right 18, left 15, a real two-column page with a short left column)
> back to natural order and that page then failed `t16` instead. The internal-gutter test separates the
> two on structure and both come out clean.
>
> **Why it was still not landed.** Two full-corpus positional A/Bs recorded in `ATTEMPTS.json` at 16:25
> and 16:38 measured this same patch and found every changed document slightly worse on word position:
> journal 45/57 -> 44/57, 66 13/21 -> 11/21, 61 20/29 -> 19/29, 54 6/17 -> 5/17, annual-review
> 26/34 -> 24/34, legal-pleading 9/56 -> 7/56, newspaper 22/41 -> 20/41. My guard removes three of
> their ten regressions (`48_form`, `63`, `17` are now byte-identical to HEAD) but the seven above
> remain, and all seven trade a `t16` pass for words off their column. `t16` is one of four structure
> checks; word position is what Google renders. That is not a landing.
>
> The engine is reverted to `ef0f3dc7`, the corpus is re-converted on it (0 of 244 differ from the
> pre-patch run), the `.txt` stamp is restored and `regress.py --check` passes. The guarded source is
> kept pod-local at `/scratch/work/TxtWriter-column-guarded.java`; the analysis is
> `FINDINGS/TXT-COLUMN-PATCH-STRUCTURE-OK-POSITION-WORSE-05DEC-fixer.md`.
>
> The next attempt should attack the **ruler, not the order**: the page advances 6.88 pt per character
> while the document cell is 3.60, so a column that is now correctly separate is still written at the
> wrong column. Fix the cell, then re-measure this patch - it may become net-positive.
>
>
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
| Measured | **6.9 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 17:58 → running · 1h 18m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 109 |
| Longest silence | **25.3 min** — from 18:15:23, after `corpus-slice: 110 of 228 converted` |
| Silences over 2 min | 10 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **48 min** | `##############` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `########` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 109 item(s) you can close - run pending.py and take them in its order before the class below. gate: give GOOGLE-SAFE-MARK.json per-document carrier counts, then attribute the +51 w:drawing / +44 w:before-any / +9 w:spacing-letter that three PdfToWord commits (5f025c38, f4fc9555, 2f2def0e) added after the 04 Dec mark - no commit can pass until it is attributed or fixed

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

## Per-document share5 against RANKING-BASELINE.csv

Nothing landed, so this is the standing diff, re-measured from the two tables rather than remembered:
**243 documents compared, 82 worse, mean 7.65 against the 15 Nov baseline of 6.71 (-14.01%)**. The
five worst are `table-with-no-header-row` 0.61 -> 46.58, then 7.10 -> 41.48, 6.87 -> 38.84,
6.20 -> 36.69 and 2.69 -> 27.89.

## Attempts, skips and what remains

| | |
|---|---:|
| Queue items worked | 1 - `TXT_COLUMN_REORDER` |
| Attempts made | 1 on `TXT_COLUMN_REORDER` (its 3rd and last: now `refuted`, not skipped) |
| Rows closed | 0 |
| Rows skipped | 0 - the row is `refuted` with a measured reason, not parked |
| Items still open | 56 in `pending.py`; `TXT_WORD_PLACEMENT` 1/3, `18_displacement` 2/3, `D2` 1/3, `t01_word_accuracy` 1/3 |
| Structure count | **33 of 244** fail at least one check (`STRUCTURE-LAST.json`), from 37 |

The word-placement item also got a measurement it did not have: a sub-agent built the specified
design exactly - weighted dominant size for the ruler, word boundary on the space glyph, placement on
word starts only - converted all 244 documents twice and probed both. It fixes `BLOCKER 1`
(charW is 3.60, not 6.0) and lands `OF` on column 27 exactly on the passport page, and it is
net-negative on the corpus: displaced words 39,561 -> 40,951, 66 documents worse. The relative pad
`round((wordX - firstX)/charW)` does not add to the line's own `round(lineX/charW)`, and on any line
whose glyph advance is wider than the cell the pad is a no-op. The absolute form
`column(wordX) - column(lineX)` is the next attempt there, and it was not built.
