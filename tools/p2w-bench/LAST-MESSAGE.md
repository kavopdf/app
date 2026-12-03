# Fixer report - 2026-12-03 10:24

```
# P2W Fixer - Run Report

**03 Dec 2026 · slot 10:24 → running IST · 44 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **9629** of 10291 (93.6%) on 238 documents |
| Check-instances still failing | **662** |
| Kept attempts vs documents clean | **1** classes with a kept attempt, **62** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - .txt scored: RANKING-TXT says 236 vs corpus says 244; run window: RUN.json says this run began at 10:24 vs TIMELINE.jsonl records the claim at 09:23, so the window was reset and the duration is short; charter: FIXER-BRIEF says: today       54 clean of 236 scored in Google;  211 clean of 214 in txt vs the stores say: ['today       54 clean of 236 scored in Google;  228 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **54** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - **the pending list could not be read**: pending.py printed no PENDING line (exit 0) |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 11:07 | **lead** | 0/None | PAGE-TOP-MARGIN-03DEC applied, engine 08267f4d1c2afade built, 243/243 converted and scored: 131 of 243 worse, 128 of them carry page-relative anchors (a section top margin displaces every one); 3 bett |

## Why nothing moved, in this run's own words

The carry-over said APPLY THE PAGE-TOP PATCH FIRST, and its evidence was good: two Google renders, 1:1, a
`w:before` at a page top after a hard break is dropped (416 lost 87.25 pt on 299 breaks, 412 lost 61.0), and
both renderers honour `w:pgMar`. So the patch moves the page's top gap out of the before and into the section
margin. I built it, converted all 244 and scored all 243 on the patched engine - the full table, not a sample,
because the gate only reads the table.

| | documents |
|:--|--:|
| share5 worse by more than 0.5 | **131** |
| unchanged | 109 |
| better by more than 0.5 | **3** (best -5.91, eq-fraction-03) |

Then I split the 243 by one property of the page, and the split is the finding:

| | worse | unchanged | better |
|:--|--:|--:|--:|
| `pgMar top > 0` **and** a page-relative anchor | **128** | 48 | 3 |
| `pgMar top > 0`, no page-relative anchor | 3 | 9 | 0 |
| `pgMar top = 0` - the patch never reaches the document | 0 | 52 | 0 |

**A section top margin is not free.** The writer places a `relativeFrom="page"` anchor from the page edge; the
renderer places it from the text area. Add 1230 tw of top margin and every one of those boxes moves down by up
to that margin. One construct, 128 documents.

Two things make this worth more than a failed attempt:

* **The table cannot see what the patch buys.** 412_page_labels_roman reads share5 0.00 before and 0.00 after;
  416_many_tiny_pages is not scored (300 pages, exempt). The Google gain (40/42 -> 42/42) is real and invisible
  to `RANKING.csv`, while the loss is 131 loud rows. `regress.py --check` refuses - correctly - and would refuse
  this patch for ever however right it is in Google. The landing needs the anchor compensation, not a
  re-argument with the gate.
* **Three documents got worse without an anchor**: 76_devanagari_table and 78_mixed_english_devanagari_line,
  `pgMar top` 1322, first paragraph `before="0"` (the suppression fires), median 0.96 -> 11.04 pt. Their lines
  are written at `w:line="13"` exact (0.65 pt) and the renderer clamps that, so the flow's height moved, not
  its start. Not explained, and I did not assume it was the same cause.

Full numbers, the twelve worst rows and the reproduce block:
`FINDINGS/PAGE-TOP-MARGIN-IS-NOT-FREE-ON-ANCHORED-PAGES-REFUTED-AT-CORPUS-SCALE-03DEC-fixer.md`.

### The run before this one said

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

## The txt

| | |
|:--|:--|
| Measured | **1.8 h ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

**One deployed, and it earned its slot.** Root-cause of the 8 `page_count_refused` documents. It read all 8 and
found **one cause for all of them**: every source page is written as a single page-break-delimited chunk laid
out to 96-100 % of the printable height at `w:pgMar` top/bottom = 0, so the last line or last unsplittable row
is always the first thing to fall onto a new page. Two case studies with numbers: `041122-Account_Opening_Form`
9 / 10 / 11 pages (PDF / LibreOffice / Google), where chunk 7's row 23 is a 233.75 pt `w:cantSplit` row with
85.5 pt left; `350_question_paper` 1 / 1 / 2, where the extra Google page holds exactly the word `schemas.`
under a `w:line="11"` exact. Verdict: **engine, not instrument** - no extra page in the census is empty, so
gverify's own `<- EMPTY` test never fires. It recorded what it could not do: the platform `upload` tool was not
available to it, so its Google counts are the store's, not new ones. Landed as
`FINDINGS/PAGE-COUNT-REFUSALS-ONE-CAUSE-ZERO-BOTTOM-MARGIN-03DEC-agent.md`.

**A second was not deployed, and that is a decision, not an oversight.** Delegation runs synchronously in this
unattended slot - the first agent ran 21 minutes inside the turn - so a second would have taken the last 20
minutes the corpus measurement needed. The measurement was the thing that could move a document.

**The run window was reset by a tool at 11:07** (RUN.json `started_ts` 11:07:45 while the claim is 10:24:43);
I restored the claim stamp, which is the truth this report is measured from. The previous report called this
"the derived-clock fault" and it is still there.

## Timing

| | |
|:--|:--|
| Slot window | 10:24 → running · 44 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 162 |
| Longest silence | **5.0 min** — from 10:26:40, after `engine built with page-top patch; converting corpus` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **4 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **31 min** | `################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| report - the report and the chain | **0 min** | `#` |
| other - not attributed to a tool | **4 min** | `##` |

The unattributed row is 9 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 185 to go`
- `score-slice: slice 1 starting, 133 to go`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

PAGE-TOP-MARGIN-03DEC is refuted as written: it moves 131 of 243 worse and 128 of them carry wp:positionV relativeFrom=page anchors. Landable form is one rule - when pageTopTw>0 subtract pageTopTw from every page-relative anchor offset on that page - then convert+score 243 (4 min + 25 min). Do not re-derive the Google measurement (40/42 -> 42/42 is real); the table reads the two target documents as 0.00 in both arms so it cannot certify the gain. Second, unexplained: 76_devanagari_table and 78_mixed_english_devanagari_line (no anchors, pgMar top 1322, w:line=13 exact) went 0.96 -> 11.04 pt. Third: the 8 page_count_refused are one cause - zero bottom margin, FINDINGS/PAGE-COUNT-REFUSALS-ONE-CAUSE-ZERO-BOTTOM-MARGIN-03DEC-agent.md

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
