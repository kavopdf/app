# P2W Fixer - Run Report

**03 Dec 2026 · slot 12:59 → running IST · 3 min**

> **Nothing was kept.** One attempt, measured through seven live Google renders, and it is a refutation:
> the font route to `60_text_column_right_edge` is closed for every twin, not only the Verdana one.

## Progress

| Check-instances passing | **9629** of 10291 (93.6%) on 236 documents |
| Check-instances still failing | **662** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **62** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - .txt scored: RANKING-TXT says 236 vs corpus says 244; run window: RUN.json says this run began at 12:59 vs TIMELINE.jsonl records the claim at 12:20, so the window was reset and the duration is short; subagents: 2 deployed vs no FINDINGS filename carries 60_tA-02, 18_dB-02 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **54** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `-` - **the pending list could not be read**: pending.py printed no PENDING line (exit 0) |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 12:58 | **lead** | 0/None | DejaVu Serif -> Libre Baskerville (serif twin, +0.00% prose width) measured on 7 live Google renders: 60 PASS on all 5 targets, 53 FAIL on all 7, the trade exact - same score, one check swapped, on every document (340_bill_of_lading 40/42 (18,60) -> 40/42 (18,53)). The 28 Nov refutation generalises: |

## Why nothing moved, in this run's own words

> # Why nothing moved
>
> The attempt was chosen because it was the last untested variant of a family the repo had already
> refuted, and the refutation's own reasoning did not cover it.
>
> `FINDINGS/FONT-MAP-REFUTED-53-FORBIDS-ANY-WIDTH-CHANGING-RENAME-28NOV-fixer.md` closed "declare a Google
> face for DejaVu" using **Verdana**: a serif arriving as a sans, 1.5-3.7 % wide. That breaks `SAME_FACE`
> rule 2 twice, so the file could not say whether the wall was the twin's *width* or the *rename itself*.
> A serif twin at matched prose width - `Libre Baskerville`, measured at +0.00 % against DejaVu Serif on
> 1 Dec, against Arial's -13.06 % - had never been put through a Google render. That is the variant this
> run tested, on seven documents, with `--collect` so `53_embedded_faces` was in the instrument.
>
> It is a wall, not a width. On all five targets `60_text_column_right_edge` passed and `53_embedded_faces`
> failed in its place: `dejavuserif kept 0 % of 1638 chars` on 313. The score out of the total is identical
> before and after on every document measured (41/42 -> 41/42, 46/47 -> 46/47, 45/47 -> 45/47, and the
> non-target control 40/42 -> 40/42 with `18` still there). One check swapped for another, document for
> document. Nothing became clean; nothing got worse in count.
>
> The reason is structural and does not depend on the twin: `53` asks the `.docx` to keep the family the
> page drew, and the only forgiveness is a `SAME_FACE` entry whose rule 2 requires advance identity. A
> prose-width match over the words one document happened to contain is not advance identity, and admitting
> it would make 53 blind by construction. So no entry in `DocxWriter.faceName` can fix `60` on a DejaVu
> document, and the class's real reach is the 27 documents whose widest line is drawn in a family the
> engine already maps to a metric-identical face - where the short edge is something the engine controls.
>
> The patch was reverted; the tree and the corpus are back on engine `e2e92d44fae74de4` with a matching
> stamp, and `regress.py --check` and `measure_gate.py` both pass. The seven Google results were recorded
> in the finding and then removed from `benchmarks/gverify/`, so the published store still describes the
> engine that exists in the tree.
>
> Second angle, landed by the delegated angles in the first ten minutes: `18_displacement` is an exact
> `w:line` box (`w:line < 240`, `w:lineRule="exact"`) carried on every paragraph, and a table row's height
> is the sum of `before + line` over its rows (20/20, 21/21 rows on two documents) - which is why every
> `w:trHeight`-only patch has been inert. 32 of the 35 documents fail on page 0 alone, so the page-break
> `w:before` drop is not their cause.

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

Accounts share 16% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **22 min ago** |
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
| Slot window | 12:59 → running · 3 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 10 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| report - the report and the chain | **2 min** | `################` |
| other - not attributed to a tool | **0 min** | `######` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `60_text_column_right_edge -> lead`
- `gate checks before the report`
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

## What the two delegated angles left behind

Both landed as files in `FINDINGS/`, named with their ledger ids:

- **`18_dB-01-18-DISPLACEMENT-EXACT-LINEBOX-AND-TRHEIGHT-03DEC-agent.md`** - `18_displacement` is an exact
  line box (`w:spacing w:line="L"` with `w:lineRule="exact"`, `L` as small as 13 twips against a 12 pt run)
  carried on every paragraph; a table row's `w:trHeight` equals the sum of `before + line` over its rows
  (20/20 and 21/21 on two documents), which is why every `w:trHeight`-only patch has been inert. 32 of the 35
  fail on page 0 alone, so the page-break `w:before` drop is not their cause. Cheapest refutation: the
  compiled `-Dp2w.lineRule=autoflow` flag on `marksheet-university-consolidated`.
- **`60_tA-01-59-60-ANCHOR-AND-COLUMN-EDGE-03DEC-agent.md`** - `59_shape_anchor` measures text offset inside
  its own box from the box centre (tol 3.0 pt), so a wrong `relativeFrom`, a missing `wp:wrap*` and
  `behindDoc` are all refuted; what convicts is a 3.2-3.65 pt `dy`, i.e. the line box again. `60`'s residual
  on 27 documents is not a face at all: their widest line is drawn in Liberation, which the engine already
  maps to a metric-identical face, so the short edge is a construct the engine controls.

## Where the next run should start

1. `18_displacement` with the line-box finding: 122 documents fail it and 21 fail nothing else.
2. The 27 Liberation documents in `60`, which are engine-controlled rather than renderer-limited.
3. Do not spend a slot on a DejaVu rename. `53` refuses it, at any width.
