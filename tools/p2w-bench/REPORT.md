# Fixer report - 2026-12-06 04:24

```
# P2W Fixer - Run Report

**06 Dec 2026 · slot 04:24 → running IST · 33 min**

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
| **Self-check** | **1 disagreement(s)** - charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  221 clean of 241 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  231 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (52 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> **Both blockers the handoff named are real, both are fixed, and the fix moves zero charged checks.**
>
> Blocker 1: `TXT_CHARW` was 6.0 because a lazy init took the first line's size. `convert` now reads the
> document twice and `docCharWidth(Result)` is a port of `TxtWriter.documentCharWidth` - weighted median
> of `lineSize`, weighted by trimmed line length. `406_passport_mrz_page` measures `charW = 3.6`.
>
> Blocker 2: `gap` is 0.0 on every pair because the page separates words with a SPACE GLYPH. The trigger
> is now `endsWithSpace(sb)`. The line the arithmetic was done for reads
> `REPUBLIC        OF   INDIA` with **OF at column 27**, the expected value.
>
> Then it was measured on the corpus: structure **33 → 33**, `t15` **22 → 22**, `t16`/`t17`/`t18`
> **7/5/2 → 7/5/2**, documents clean **+0**. `txt-position.py` displaced > 3 columns: `406_passport`
> 17 → 15, `18_centred_heading_left_body` 168 → 164, `table-of-contents-dot-leaders` 46 → 44,
> `electricity-bill` 70 → 65, `364_event_ticket` 37 → 40.
>
> **Why, measured.** Placement only pads forward. Where the page's advance is narrower than the cell -
> 4.33 pt against a 6.0 pt cell on `18_centred_heading_left_body_txtpos` - the text already runs ahead
> of the grid and `target < sb.length()` on every word. That is the majority of the `t15` documents: 135
> page characters cannot be squeezed into 90 cells without deleting characters. So `t15` is not charging
> a displacement the writer can remove by placing words - it divides page width by the PDF's median WORD
> advance while the .txt is laid out at `0.6 x dominant size`. Two rulers, one document.
>
> **Not landed** because "if this works, which documents become CLEAN?" answers **none**, and the second
> read doubles corpus conversion (1.8 min → 3.5 min at 6 workers). Tree back at HEAD, engine rebuilt,
> cache restored to the HEAD output and re-verified at 33. Full record in
> `FINDINGS/TXT-WORD-PLACEMENT-BOTH-BLOCKERS-FIXED-ZERO-CHECKS-MOVE-06DEC-fixer.md`.

## The txt

| | |
|:--|:--|
| Measured | **5.4 h ago** |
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
| Slot window | 04:24 → running · 33 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 143 |
| Longest silence | **2.4 min** — from 04:50:19, after `p2w.py: scoring bank-statement-5-pages (12 in this pass)` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `################` |
| other - not attributed to a tool | **6 min** | `####` |

The unattributed row is 15 distinct beat(s) that matched no phase. They said:

- `gate: determinism test on policy-2col`
- `gate: score table stale - checking score-slice`
- `score: slice 1 of ~11, re-measuring docx corpus on ebbffd9f`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 105 item(s) you can close - run pending.py and take them in its order before the class below. gate: give GOOGLE-SAFE-MARK.json per-document carrier counts, then attribute the +51 w:drawing / +44 w:before-any / +9 w:spacing-letter that three PdfToWord commits (5f025c38, f4fc9555, 2f2def0e) added after the 04 Dec mark - no commit can pass until it is attributed or fixed

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
