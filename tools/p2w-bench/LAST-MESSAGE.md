# P2W Fixer - Run Report

**03 Dec 2026 · slot 12:00 → running IST · 44 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **9629** of 10291 (93.6%) on 236 documents |
| Check-instances still failing | **662** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **62** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - attempts: RUN.json counter 3 vs ATTEMPTS.json history 2; .txt scored: RANKING-TXT says 236 vs corpus says 244 |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **54** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - **the pending list could not be read**: pending.py printed no PENDING line (exit 0) |
| Findings vs landing | **83** finding(s) on this class and **0** documents moved - writing is cheaper than landing, and nothing else says so |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 12:37 | **lead** | 0/None | anchor compensation refuted in three arms: rule applied exactly (2888 anchors, 12/12 docs, delta = pgMar top) but 3.7x-20x worse than guarded-only on 4 documents measured with p2w.measure_doc; page-re |
| 12:44 | **lead** | 0/None | page-top margin gated to multi-page documents: 199 of 211 affected documents are single page and become byte-identical to HEAD (proved on 4 by sha1), but the remaining 12 are 11 worse / 1 unchanged / |

Three carriers of the same idea, all measured on this engine today:

| carrier | outcome |
|:--|:--|
| gap → `w:pgMar`, guarded, every document | 131 of 243 worse (previous run) |
| + compensation on every page-relative anchor | **worse still** — 3.7×–20× the guard alone; the anchors were never charged |
| gap → `w:pgMar`, multi-page documents only | 11 of 12 worse, 1 unchanged, 0 better; two clean documents destroyed |

**The page-top-margin family is closed.** Full numbers, the anchor census and the reproduce block:
`FINDINGS/ANCHOR-COMPENSATION-REFUTED-THREE-ARMS-03DEC-fixer.md`. Both refuted patches are kept in
`PATCHES/` so nobody rebuilds them.

## Why nothing moved, in this run's own words

> The carry-over told me to build one rule and measure it. I built it, and it is worse than the thing it
> was meant to rescue. Then I built the narrower version the census implied, and it is worse again. That
> is two refutations in 90 minutes and no kept change - but the family that has cost this pipeline at
> least three runs is now closed by measurement at every carrier it has, so the next run starts on
> 18_displacement with the margin ruled out instead of re-proposing it.
>
> Nothing moved because I spent the slot proving a proposed landing does not land, rather than landing
> something smaller. The smaller thing was available and I did not take it: the run that closes a class
> by measurement and the run that closes one by a patch both count, and this one is the first.

### The run before this one said

>
>
> The carry-over said APPLY THE PAGE-TOP PATCH FIRST, and its evidence was good: two Google renders, 1:1, a
> `w:before` at a page top after a hard break is dropped (416 lost 87.25 pt on 299 breaks, 412 lost 61.0), and
> both renderers honour `w:pgMar`. So the patch moves the page's top gap out of the before and into the section
> margin. I built it, converted all 244 and scored all 243 on the patched engine - the full table, not a sample,
> because the gate only reads the table.
>
> | | documents |
> |:--|--:|
> | share5 worse by more than 0.5 | **131** |
> | unchanged | 109 |
> | better by more than 0.5 | **3** (best -5.91, eq-fraction-03) |
>
> Then I split the 243 by one property of the page, and the split is the finding:
>
> | | worse | unchanged | better |
> |:--|--:|--:|--:|
> | `pgMar top > 0` **and** a page-relative anchor | **128** | 48 | 3 |
> | `pgMar top > 0`, no page-relative anchor | 3 | 9 | 0 |
> | `pgMar top = 0` - the patch never reaches the document | 0 | 52 | 0 |
>
> **A section top margin is not free.** The writer places a `relativeFrom="page"` anchor from the page edge; the
> renderer places it from the text area. Add 1230 tw of top margin and every one of those boxes moves down by up
> to that margin. One construct, 128 documents.
>
> Two things make this worth more than a failed attempt:
>
> * **The table cannot see what the patch buys.** 412_page_labels_roman reads share5 0.00 before and 0.00 after;
> 416_many_tiny_pages is not scored (300 pages, exempt). The Google gain (40/42 -> 42/42) is real and invisible
> to `RANKING.csv`, while the loss is 131 loud rows. `regress.py --check` refuses - correctly - and would refuse
> this patch for ever however right it is in Google. The landing needs the anchor compensation, not a
> re-argument with the gate.
> * **Three documents got worse without an anchor**: 76_devanagari_table and 78_mixed_english_devanagari_line,
> `pgMar top` 1322, first paragraph `before="0"` (the suppression fires), median 0.96 -> 11.04 pt. Their lines
> are written at `w:line="13"` exact (0.65 pt) and the renderer clamps that, so the flow's height moved, not
> its start. Not explained, and I did not assume it was the same cause.
>
> Full numbers, the twelve worst rows and the reproduce block:
> `FINDINGS/PAGE-TOP-MARGIN-IS-NOT-FREE-ON-ANCHORED-PAGES-REFUTED-AT-CORPUS-SCALE-03DEC-fixer.md`.
>
>
> **Because the repair the last run told me to build is now measured, in Google, and it is eight times worse.**
>
> I came in with the previous run's instruction: start at the root cause, not at the writer. `PdfToWord.java:7873`
> builds each cell rectangle from `keyX`/`keyY` — whole-point integers — so a page drawn at a uniform 18.40 pt
> pitch reaches the writer as 18/19, and the writer's `w:trHeight` alternates 350/370. Emit the slot mean instead,
> the slot already holds the unrounded `Edge` objects, and the page's true geometry comes back.
>
> I built exactly that. Three edits, one function, both axes — and it does what it says: the emitted docx goes
> from `350,350,370,350,370,...` to `358` on all 26 rows. 368 twips is the page's own 18.40 pt; `DocxWriter`
> then subtracts `ROW_RUNG_UNDER_TW` (10) and writes 358.
>
> Then I measured both arms in Google Docs, same four steps, same instrument:
>
> control, HEAD            n_out  12 of 215    med dy +0.09    FIT +0.93 + 0.01022·y
> slot mean applied        n_out 100 of 215    med dy +2.25    FIT +3.86 + 0.01795·y
>
> Eight times worse, and `verify_google.py` scores both `41/42 FAIL` — the binary check cannot tell them apart.
> The alternating 350/370 is not an artefact. It is the compensation `DocxWriter.java:6557` documents in its own
> comment: Google lays a declared `w:trHeight` about 1.5x the declaration's own change. Uniformising the pitch
> removes the compensation and hands Google a value 0.5 pt short of the page, 26 times.
>
> So the previous run was right for the reason it could not see, and its root-cause instruction was wrong in the
> direction it pointed. That is worth more than an attempt that half-worked: **the pitch family stays closed, and
> now it is closed from the parser end as well as the writer end.** The patch is kept at
> `PATCHES/SLOT-MEAN-GEOMETRY-03DEC-REFUTED.patch` so nobody rebuilds it.
>
> **What the control bought.** The control arm is `n_out 12` against a page budget of **11** — one run over, on
> 215. And the residual is not a pitch at all: `FIT dy = +0.93 + 0.01022·y`, top of page −1.36, bottom +3.52.
> The table starts 1.36 pt high and ends 3.52 pt low: **1.2 % too tall over its 26 rows, first row short, last row
> long.** A mean cannot fix a distribution, which is exactly why every uniform arm — six of the last run's, mine
> now — lands worse. The lever is the shape of the 26 declarations or the table's top edge. That is the next
> attempt and it is written down in the finding, not in a memory.
>
> **Two instrument faults found on the way, both real.** `verify_google.py --json` returns
> `detail["18_displacement"] == null` on this document with and without `--docx`, although commit `da43e56f`
> added the per-page `runs / n_out / budget / worst_pt` block at lines 6107-6120 — so the number the previous
> report is built on is not readable from the committed instrument on this document, and I measured both arms
> with `dy.py` instead of trusting the 28 in that report. And the corpus Drive folder holds **four** files named
> `table-with-no-header-row` (25, 27, 27, 30 Nov); `refresh-google.py` keys on name, so "213 names, 213 files"
> is not "213 documents".

Accounts share 8% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **3.4 h ago** |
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
| Slot window | 12:00 → running · 44 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 28 |
| Longest silence | **25.2 min** — from 12:00:37, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **1 min** | `#` |
| fix - diagnose and change the engine | **11 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **25 min** | `############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **5 min** | `###` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `checking gates at HEAD`
- `building patched engine`
- `rebuilding guarded-only arm`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 1 item(s) you can close - run pending.py and take them in its order before the class below. PAGE-TOP-MARGIN-03DEC is refuted as written: it moves 131 of 243 worse and 128 of them carry wp:positionV relativeFrom=page anchors. Landable form is one rule - when pageTopTw>0 subtract pageTopTw from every page-relative anchor offset on that page - then convert+score 243 (4 min + 25 min). Do not re-derive the Google measurement (40/42 -> 42/42 is real); the table reads the two target documents as 0.00 in both arms so it cannot certify the gain. Second, unexplained: 76_devanagari_table and 78_mixed_english_devanagari_line (no anchors, pgMar top 1322, w:line=13 exact) went 0.96 -> 11.04 pt. Third: the 8 page_count_refused are one cause - zero bottom margin, FINDINGS/PAGE-COUNT-REFUSALS-ONE-CAUSE-ZERO-BOTTOM-MARGIN-03DEC-agent.md

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
