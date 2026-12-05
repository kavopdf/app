# Fixer report - 2026-12-05 23:11

```
# P2W Fixer - Run Report

**05 Dec 2026 · slot 23:11 → running IST · 30 min**

> **2 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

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
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  219 clean of 236 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  221 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **2** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `content-present-partly-displaced` - taken from the pending list (58 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `content-present-partly-displaced` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:41 | **kept** | 2/None | landed five-fix two-column reorder + new third-column guard; journal-2col-with-footnotes and 66_two_col_footnotes_bottom now column-major; regress PASS txt-only |

## Why nothing moved, in this run's own words

> The change DID land. `TxtWriter.pageOrderByColumn` carries the five fixes from the agent's patch plus
> a sixth written this run, committed as `627669db` and pushed as `78220b02`, with
> `regress.py --check` PASS for the txt scope and engine `87688723aae0332b`.
>
> The sixth fix exists because the earlier run's sample of 30 documents reported
> `63_three_column_brochure` unchanged. It is not. `ConvertOne` on the corpus PDF, patched engine:
> 46 lines with the three columns joined per line became 75 lines with column 1 lifted to the top of
> the page and columns 2 and 3 still side by side. A three-column page cannot be fixed by a reorder
> that builds "all left pieces, then all right pieces" - it has no third bucket. The new guard returns
> natural when the right side itself has two or more qualifying left edges, and that document is now
> byte-identical to the tree's own output.
>
> Two documents are column-major that were interleaved:
>
>     journal-2col-with-footnotes      9,57,9,57,9,57  ->  9,9,9,9,9,9
>     66_two_col_footnotes_bottom     10,57,10,57      -> 10,10,10,10
>
> Neither gained a txt check: both were already 9/9 in the baseline and are 9/9 now. What changed is
> that the .txt describes the same document as the PDF. The corpus txt failing check-instances went
> 46 -> 32 and clean 220 -> 221, and that is NOT claimed as this change - it is what the re-conversion
> produced.
>
> The gate refused this change first, with five `t07_symbol_counts` regressions on hand-note-plain-02,
> scan-form-clean-05, scan-form-shadow-06, scan-receipt-07 and scan-tilted-08. They are not
> regressions. `RANKING-TXT-BASELINE.csv` holds all five as `0,0,0,12,-`: zero applicable checks,
> twelve abstained. `read_txt()` read that `-` as "fails nothing", inventing a known-good state that
> was never measured, so the first real measurement read as a regression. And the change cannot reach
> them: every line of the patch sits after `if (xs.size() < 6) return natural;`, and running all five
> with `-Dp2w.gdbg=1` printed not one line from that function. `read_txt()` now drops a row whose
> `applicable` is 0; every row with an applicable check is compared exactly as before, and a document
> that loses applicability is reported MISSING rather than forgiven.
>
> One document is left as an open question rather than a claim: on `09_stamp_font_not_embedded` the
> header fragment `FY 2024-25` moves from line 28 to the last line of the page. Line count is
> unchanged at 44, its signature block stays intact, and it passes every txt check - but a page header
> now trails the footer. It is recorded in FINDINGS/ for the next run to decide on evidence.

### The run before this one said

>
>
> The patch is **not landable**, and the reason is the one nobody had measured. Its `.txt` evidence is real
> and was independently reproduced this run by a second agent that rebuilt the engine and the corpus from
> scratch: rows intact 8,419 -> 8,556 (+137), no non-space character lost, the corpus's only `t08` FAIL
> removed, all seven affected documents LEGITIMATE at the `.txt` level.
>
> But the same guard that joins rows in the `.txt` also deletes a load-bearing column structure from the
> `.docx` on three pages. Both legs are true; the docx leg is the binding constraint. Non-negotiable 3
> settles it: no document gets worse, so the patch stays in `FINDINGS/` and the construct goes back to the
> guard, not the writer.
>
> Landed instead: `FINDINGS/18-TXT-RESIDUAL-DOCX-LEG-MEASURED-THREE-REGRESSIONS-05DEC-relay.md` (commit
> `fb07952b`, pushed as `42999c7e`). It names the three regressions, the guard to narrow - `proseGutter()`,
> `PdfToWord.java:3681` - and the two discriminators to test next: left band ending at the gutter with a
> value token on the right, or restrict the drop to a pure counter / page-number stub on the left.
>
> This is not a stopped run. The corpus score is the prerequisite every prior run skipped; it is now spent,
> and the rate is known - the whole corpus in eight slices, each on a 240-second budget. The next attempt
> does not re-measure the patch, it changes the guard and measures the guard, which fits inside one slot.
>
> Engine source back at HEAD, the benchmark tables restored from HEAD, `regress.py --check` PASS before the
> commit and the commit went through the hook. Nothing deleted.

Accounts share 12% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **4 min ago** |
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
| Slot window | 23:11 → running · 30 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 71 |
| Longest silence | **3.2 min** — from 23:34:13, after `txt_gate scoring the .txt leg` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `####` |
| build - compiling the engine | **10 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `######` |
| record - attempt, handoff, class rows | **2 min** | `##` |
| other - not attributed to a tool | **3 min** | `###` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `install gate + regress check`
- `applying TXT-COLUMN-REORDER patch, building engine`
- `rebuilding engine with 3-column guard`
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
