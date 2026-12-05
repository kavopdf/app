# Fixer report - 2026-12-05 08:24

```
# P2W Fixer - Run Report

**05 Dec 2026 · slot 08:24 → running IST · 45 min**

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

| Check-instances passing | **8890** of 9432 (94.3%) on 217 documents |
| Check-instances still failing | **542** |
| Kept attempts vs documents clean | **8** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 14.8 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **67** of the **217** re-measured on this engine - **19** of the 236 scored are still on an older engine, and **4** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 19 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `t13_amount_columns` - taken from the pending list (56 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `t13_amount_columns` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:09 | **lead** | 0/None | t13 on price-list-2col-dense-right-aligned: measured with verify_txt.compare on the current .txt - 4 source amount columns, 1 preserved. Cause is structural, not a bug: the row-per-line writer pads ea |

## Why nothing moved, in this run's own words

> The gate refuses every commit on this tree, so nothing could land - and that is the finding, measured
> three ways.
>
> 1. `.txt` stamp. `restamp_txt.py --run` re-scored 244/244 in 35 s: 0 newly clean, 0 newly failing, 244
>    unchanged. The published table IS what this engine produces; `--apply` wrote it (227 clean, 93.0%).
>    `regress.py --stamp --only txt` then refused because the table's last commit (ffa91ef0, 01:46)
>    predates the engine's (b98fdb5d, 02:25) - and the commit that would fix that is refused by the hook
>    the stamp is blocking. `_measured_on_this_tree()` breaks exactly this deadlock in `stamp()`; `check()`
>    never calls it, so the hook side cannot see the measurement.
>
> 2. google-safe. The leg had been SILENTLY SKIPPED, not passed: it exits 3 when the mark's 244 does not
>    equal the .docx on disk, and the corpus was 243 - `416_many_tiny_pages` was counted converted by
>    pod-prep and never written. Built by hand (300 pages, 900 paragraphs), the leg ran and refused:
>    w:drawing 14034 vs 13983, w:spacing-letter 406/27 documents vs 397/26, w:before-any 22639 vs 22595.
>    Rebuilt the engine at the mark's commit d32e63ef and converted the corpus with the same ConvertAll;
>    the old side reproduces the mark to the digit, so the delta is the engine and nothing else. All of it
>    is in six documents: eq-matrix-05 (+35 drawings), checkbox-acroform-08 (+26), eq-inline-01 (+10), and
>    letter-spacing in eq-display-02, eq-integral-04, eq-mixed-06. Mechanism: glyph truth (5f025c38 widget
>    states, f4fc9555 ZapfDingbats) now reads symbols the engine dropped, and DocxWriter writes every glyph
>    it cannot put in the line flow as an anchored text box - a floating drawing Google discards. The .txt
>    gains characters; the .docx gains constructs the user's renderer throws away.
>
> 3. t13. `price-list-2col-dense-right-aligned` fails t13 (4 source columns, 1 preserved). Measured, not
>    inferred: the row-per-line writer pads each cell to its own x-derived column, and a cell whose text
>    overruns its column pushes the amount right (62 on twelve rows, 66 and 72 on the two that overflow).
>
> Nothing was patched into the engine, because a docx-side change needs a full 244-document score (~43 min)
> and there was no slot left to run it in; a patch measured only for constructs would have been a guess
> about pixels. The whole attribution is in FINDINGS/05DEC-THE-GATE-BLOCKS-EVERY-COMMIT-ON-A-FRESH-POD-fixer.md.

### The run before this one said

> The rung was already refuted, and the real defect is not the rung.
>
> `ROW_RUNG_UNDER_TW = 0` was the plan on arrival: the 05DEC finding root-caused
> `table-across-page-break-repeated-header` to a 0.5 pt-per-row debit on that one line, and its own
> LibreOffice build with the constant zeroed reproduced the pre-regression build `8fb4f503~1` exactly
> (+0.51 flat, residual 0.91). That is the strongest safety story available for a change to that line.
>
> It is already measured, and it fails: `FINDINGS/18prize-01-18-DISPLACEMENT-PRIZE-CENSUS-28NOV-agent.md`
> ran `ROW_RUNG_UNDER_TW = 0` on the full corpus **in Google** — 4 better, 63 worse,
> `price-list-2col-dense-right-aligned` 2.69 -> 27.89 — and `18D-CENSUS-19-AND-THE-GAP-LAW-AGENT-28NOV.md`
> and `61rank-02-SIXTY-ONE-LOSSES-RANKED-BY-CHECK-28NOV-agent.md` record it closed. Reading that first
> cost ten minutes and saved the slot a 33-minute corpus pass that could only have re-derived 4/63.
>
> Then the document itself was probed in Google, and it is not a rung defect at all. Page 2's whole body
> sits **-52.12 pt flat** on every row — page header, subtitle and table together, the header landing at
> y = -9.32, above the top edge of the page. Page 1 is -2.87. A 0.5 pt debit over 21 rows is 10.5 pt;
> the render is out by 52, and it does not grow down the table. LibreOffice showed the drift shape and
> Google shows a block shift, which is the one thing the proxy cannot be trusted for.
>
> So the honest position is: the mechanism is now measured on the renderer the user opens, and it points
> at page 2's margin or its break, not at the row loop. No fix was built because there were not the
> minutes — see the cost line in the report — and a guess at the margin without a build would have been
> an unmeasured change, which the charter puts in FINDINGS/ anyway.

Accounts share 15% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **14.8 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **219** (92.8%) |
| Failing at least one check | **17** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 08:24 → running · 45 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 30 |
| Longest silence | **7.7 min** — from 08:39:40, after `old-engine corpus pass: 173/244` |
| Silences over 2 min | 7 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **18 min** | `#########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| report - the report and the chain | **6 min** | `###` |
| other - not attributed to a tool | **15 min** | `#######` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `old-engine corpus pass: 173/244`
- `old-engine corpus pass 2: 69/244`
- `old-engine corpus pass 3: 147/244`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 110 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
