# Fixer report - 2026-12-05 16:24

```
# P2W Fixer - Run Report

**05 Dec 2026 · slot 16:24 → running IST · 34 min**

> **5 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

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
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 3; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  219 clean of 236 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  220 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **5** — 3 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `t01_word_accuracy` - taken from the pending list (57 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `t01_word_accuracy` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 16:25 | **failed** | 0/244 | patch applies clean and fixes the 2 target docs (journal 9,57,9,57 -> 9,9,9,9; 66 10,57 -> 10,10) but full-corpus A/B vs HEAD engine: improved 0, regressed 10 - 48_form 19/19->5/19, 63_three_col 10/16->0/16, 17_three_col 12/19->7/19, legal-pleading 9/56->7/56, newspaper 22/41->20/41, journal 45/57-> |
| 16:38 | **failed** | 0/244 | cap blocks the 5 non-column pages (48_form 1.20x, 63 1.81x, 17 1.21x, 54 1.00x, newspaper 0.72x): regressed 10 -> 7, improved still 0. Remaining 4 are one cause - PdfToWord splits a spanning header/footer into a left piece and a right piece at the column cut, so the reorder puts them on different .t |
| 16:52 | **failed** | 0/244 | attempt 3 (both named blockers fixed: cw from page weighted median x0.6 = 3.60, trigger on the SPACE GLYPH). It works on the document that named the defect - 406_passport OF 11->27 (expected 27), INDIA 11->32 (expected 33) - and the gate says improved 0 / regressed 213 of 244. ROOT CAUSE: the .txt's |

## Why the .docx half did not move, in this run's own words

The rotation said `18_displacement` (worth 52.9 clean documents) and the last run left its next step
written down: gate the whole-row charge on the finding's own per-cell `err` over the 1.5 pt floor, with
74 PASS and 362 PASS as the acceptance test. This run read the engine before spending the slot on it,
and the step does not hold.

`err` is not a variable in the engine. Its equivalent - `(rowHeightTw - cellBoxTw) + round(0.8 *
cellBoxTw) - pageBaseTw` - reduces to `deficitTw` for an unclamped placed cell, which is the exact
quantity `DocxWriter.java:7201-7203` already gates on. So `|err| > 1.5 pt` keeps 882 of the 892 fired
cells: a re-spelling of the existing rule, predicted to move nothing. `cellPlaced`, which arm B added,
is not in that gate at all - it is read once, at `:7114`, to pick the fallback placement.

What separates the two documents is a ceiling, not a floor: 362's median err is 1.60 pt with a maximum
of 2.30, 74's median is 2.49. A patch that charges only where `|err| <= 2.0 pt` is predicted to hold
both. It is a threshold picked between two documents' medians, which that file's own comment refuses,
so it needs the four-probe Google run before it is worth anything. Both patches and the analysis are in
`FINDINGS/18-WHOLE-ROW-CHARGE-ERR-GATE-05DEC-relay.md`, unlanded: Google is the truth and this slot
spent its measurement on the `.txt` half instead.

## What was kept, and why it is a real gain

`verify_txt.py`: `t01_word_accuracy`'s source census now drops (a) C0 control characters, which
`_words()` turns into separators so they can never be part of a word, and (b) a character the page
draws twice at one point, which a reader sees once and `PdfToWord.dedupe()` emits once. Both edits only
remove characters from the source census, so a lost count can only fall - that is a property of the
diff, not a hope.

Verified independently with PyMuPDF, not through the patched file: `eq-display-02` carries one U+0015,
`eq-matrix-05` five U+0014 and five U+0015; `script-devanagari-heavy-08` draws U+092F 26 times at one
point, `script-gujarati-04` U+0AB8 9 times, `script-telugu-03` U+0C42 and U+0C3E 5 times each.
`restamp_txt --run` then re-scored the whole corpus: 5 newly clean, 0 newly failing, 238 unchanged.
`test_txt_checks.py` reports 7/8 both with and without the patch - the one failure is pre-existing.

`RANKING-TXT.csv` is NOT applied, and the reason is a tool defect: `restamp_txt --apply` refuses with
`416_many_tiny_pages errored (missing pdf or txt)`, while `corpus-slice.py --status` says
`converted: 244, to go: 0` and `--only 416_many_tiny_pages` says "already converted". The out directory
holds 243 pairs and no file for that document in either form: the progress record says done, the
artefact does not exist. `EXEMPT.json` exempts it from the docx comparison and its txt map is empty, so
one phantom record refuses a whole-corpus table. The five documents are clean in the measurement and
not yet in the store.

### The run before this one said

> Both queue items were built, converted over all 244 documents and A/B'd against the HEAD engine
> converted in the same hour - and both were refuted by their own numbers.
>
> **The column reorder.** The shipped patch fixes the two documents it was built for (`journal-2col`
> first twelve indents 9,57,9,57 -> 9,9,9,9; `66_two_col` 10,57 -> 10,10) and makes ten others worse:
> improved 0, regressed 10. A line cap - `rightLines > 0.6 * leftLineCount` -> natural - blocks the five
> non-column pages (form 1.20x, brochure 1.81x, three-column 1.21x, two-column 1.00x, newspaper 0.72x)
> and takes it to 7 with no new one, improved still 0. The seven left have two causes and neither is a
> threshold. First: `PdfToWord` splits a spanning header or footer into a left piece and a right piece at
> the column cut, so the reorder puts one drawn line on two .txt lines - journal's header at y=54.2,
> 66's footer, 61, annual-review, one or two rows each. Second: the gate's row metric counts a two-column
> page's interleaved rows as broken in BOTH engines, so the twelve rows the patch repairs were never
> counted as repairable - `improved 0` is the metric, not a tuning failure. `Para.boxes` is empty
> (n=0 reach=0 on all eight documents), so the obvious extent-based spanning test cannot run.
>
> **Word placement.** Both named blockers were fixed - the cell now comes from the page's weighted
> dominant size (3.60, not the first line's 6.0) and the word boundary is the SPACE GLYPH, not a gap
> that measures 0.0 on every pair. It lands the columns for the first time in six attempts:
> `406_passport_mrz_page` OF 11 -> 27 (expected 27), INDIA 11 -> 32 (expected 33). And the format refuses
> it: the .txt's column separator IS two or more spaces, so padding a word to its page column turns every
> justified line into a fake table row - `table-with-merged-cells` line 1 goes from
> "BLUE HARBOUR LOGISTICS PVT. LTD." to "BLUE    HARBOUR       LOGISTICS      PVT.  LTD." - improved 0,
> regressed 213 of 244. Six attempts, one cause: in this format horizontal position and column
> separation are the same bytes, and that is a format decision, not a writer patch.
>
> Both engine changes were reverted to HEAD before committing. What landed is the measurement.
>
>
> **Two arms of one hypothesis, both measured in Google, both refuted.**
>
> `18_displacement` is worth 52.9 clean documents. Pending item 2,
> `18-WHOLE-ROW-CHARGE-0CXE2G04878RY9AA-05DEC-agent.md`, shipped a diff for the 27 Nov whole-row charge
> and no after-state in any renderer. This run built it and scored 15 documents in Google with
> `probe-docx.sh`.
>
> | arm | what changed | result in Google |
> |:--|:--|:--|
> | A | the finding's diff: the row deficit paid as a trailing empty paragraph | 74_balance_sheet_indented_subitems **41/42 -> 42/42 PASS**; 362_price_list_dense **42/42 -> 41/42 FAIL 18**; 13 unchanged |
> | B | no new paragraph; skip the rule where the page placed the cell (`&& !cellPlaced`) | 74 **PASS**, 362 **FAIL 18**, bus-timetable and price-list still FAIL |
>
> One document gained, one lost, in each arm: net zero clean and a Google regression, so no engine
> change was committed and the tree is clean.
>
> What it settles: the whole-row charge is **load-bearing**. The finding's premise (it fires even when
> the page placed the cell) is true, and relaxing it there is exactly what breaks
> `362_price_list_dense`. The 892 fired cells are not the defect population. The discriminating pair is
> 74 (`n_out` 15) against 362 (`n_out` 0); a candidate must hold both.
>
> Arm B existed to remove arm A's confound (a new paragraph in every cell) and reproduced arm A's
> result without it, so the mechanism is now localised to one boolean, `cellPlaced`. Next attempt: gate
> the charge on the finding's own per-cell `err` over the 1.5 pt floor instead of a global boolean -
> four probes, four minutes, acceptance test **74 PASS and 362 PASS in one run**.
>
> The cost that shaped the run: the first sub-agent ran **inline for 27 minutes** and returned a
> partial with no after-numbers (40 of 243 documents scored). That is the recorded obstacle -
> delegation is synchronous in an unattended slot - and it is why the second agent was registered and
> not deployed. One agent of two; the number is 27 minutes.
>
> Accounts share 7% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **4.6 h ago** |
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
| Slot window | 16:24 → running · 34 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 24 |
| Longest silence | **21.8 min** — from 16:29:56, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **3 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **22 min** | `###############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| report - the report and the chain | **3 min** | `##` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `t01: restamp_txt --run over 243 docs (patched verifier)`
- `t01: 5 newly clean, 0 failing; applying`
- `t01_word_accuracy -> kept`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 110 item(s) you can close - run pending.py and take them in its order before the class below. gate: give GOOGLE-SAFE-MARK.json per-document carrier counts, then attribute the +51 w:drawing / +44 w:before-any / +9 w:spacing-letter that three PdfToWord commits (5f025c38, f4fc9555, 2f2def0e) added after the 04 Dec mark - no commit can pass until it is attributed or fixed

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
