# Fixer report - 2026-12-06 07:16

```
# P2W Fixer - Run Report

**06 Dec 2026 · slot 07:16 → running IST · 40 min**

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
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 8.3 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  221 clean of 241 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  231 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `04_chars_missing` - taken from the pending list (50 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `04_chars_missing` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:55 | **lead** | 0/2 | U+FFFD census: exactly 2 documents (041122-Account_Opening_Form and its fillable twin) carry U+FFFD - 254 chars in the .txt, 282 in the .docx. PyMuPDF reads the same glyph as U+0124 while the engine w |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> The queue handed to this slot was one session out of date, and checking that cost the first quarter of
> the run. Both of its first items are already in HEAD.
>
> **Queue item 1, the column fix, does not apply because it already landed.** `git apply --check` on
> `FINDINGS/TXT-COLUMN-REORDER-FIXED-05DEC-agent.patch` fails at `TxtWriter.java:517`. The change is in
> the tree at `627669db` "txt: two-column reorder, with a third-column guard (landed)", with all five
> parts present: gutter needs lines on both sides, the 10% gap threshold, G547's modal edge, G566's
> prose test, the `rightLines < 10` floor. The fuller 184-line version was measured across the corpus on
> 05 Dec and refused - 0 improved, 10 regressed (`ATTEMPTS.json`, 21:30). Re-measured today by
> converting both target documents at HEAD: journal-2col-with-footnotes gives 9,0,9,9,9,0,9,9,9,9,9,9
> and 66_two_col_footnotes_bottom gives 10,10,0,0,10,0,10,10,10,10. No 57 anywhere.
>
> **Queue item 3, the drawn marks, already landed too** (`8c2eef47`). Re-measured, not assumed:
> `391_survey_questionnaire_grid` writes 8 `X`, one per ticked box, each on its own row and in its own
> answer column - 8 answers out of 24 boxes.
>
> So the run took the largest open structure bucket instead: **t15_page_width, 22 of the 33 failing
> documents** (`t16_columns` 7, `t17_token_split` 5, `t18_structure` 2). Three attempts, three
> refutations, one cause.
>
> **Attempt 1 - wrap the paragraph line at the page, as `appendTable` already does.** t15 fixed 17 of
> 22, none newly failing. Refused on row integrity: `rows_intact` fell on 6 of 8 sampled documents -
> journal 44->40 of 57, 59_landscape 28->19 of 28, 18_centred 22->13 of 22, 312 46->39 of 49,
> Prakashan 381->356 of 471. Wrapping an over-wide row splits it.
>
> **Attempt 2 - a different mechanism: never split a line, bound only the indent.** t15 fixed 7, none
> newly failing, `rows_intact` identical on 10 of 10. Refused on cell placement:
> `364_event_ticket` pushed 0->10 and pushed_bad 0->5, reproduced twice against an unchanged before.
>
> **Attempt 3 - the root cause: floor the ruler.** `documentCharWidth` now raises `charW` to
> `pageWidth/250` when the weighted median would put more than 250 columns across a page - an OCR
> document reports one 2 pt size for every character, so 041122's ruler was 1.0 pt on a 595 pt page,
> 596 columns. Every overflow shrank rather than closed: 041122 596->341 characters, journal 187->178,
> table-of-contents 189->175, and 041122's own placement improved (pushed_bad 17->7). Still refused by
> the same defect - 364's pushed_bad 0->5 survives the ruler floor, so the indent bound is what damages
> it.
>
> **What the three attempts prove, which is the point of spending them.** The remaining 15 are not an
> overflow, they are a ruler disagreement: t15 measures each page's own character advance while the
> writer holds one document-wide `charW`, and for OCR documents that `charW` is the 1.0 pt floor. The
> indent bound is necessary for the OCR pair and is exactly what damages 364, so the order for the next
> run is fixed: repair 364's cell placement first, or report a real size for OCR text in `PdfToWord` -
> which moves the .docx too and is therefore not a `.txt`-leg change. The wrap is measured to cost rows
> and should not be re-tried.

## The txt

| | |
|:--|:--|
| Measured | **8.3 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **231** (94.7%) |
| Failing at least one check | **13** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 9 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-01` | Does the whole-row-charge patch still move the corpu | 07:27 | - | - |
| `18_dB-01` | What exact procedure gives a trustworthy full-corpus | 07:27 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 07:16 → running · 40 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 49 |
| Longest silence | **24.8 min** — from 07:27:13, after `handoff.py: reading or writing the handoff` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `##` |
| build - compiling the engine | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **24 min** | `################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `relay: pending gate`
- `checking the gate at HEAD`
- `txt: re-measuring the 13 failing docs with the current verifier`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 50 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
