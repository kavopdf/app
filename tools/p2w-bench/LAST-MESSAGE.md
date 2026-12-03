# Fixer report - 2026-12-03 14:01

```
# P2W Fixer - Run Report

**03 Dec 2026 · slot 14:01 → running IST · 1h 02m**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **9629** of 10291 (93.6%) on 236 documents |
| Check-instances still failing | **662** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **62** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 15:03 | **lead** | 0/None | PAGE-TOP-MARGIN-GUARDED applied, full corpus converted and scored (243/243), regress --check: 159 docx regressions - reverted, gate PASS restored. LO proxy scores 412 clean (share@5 0.0) both sides wh |

## Why nothing moved, in this run's own words

> # Why nothing moved
>
> One attempt, `18_displacement`, and the honest headline is that the fix this run was built to land is
> real in Google and refused by the proxy. Both halves are measured; neither is an excuse.
>
> **What was built.** The 00:18 run left `PATCHES/PAGE-TOP-MARGIN-GUARDED-03DEC.patch` unmeasured on the
> corpus. It said so in its own words: "Two documents clean is measured; 'no document got worse' is
> **not**." That is what this run went to settle, because a patch that takes two documents from 40/42 to
> 42/42 in Google Docs is the goal and it was one sweep away from landing.
>
> **What the sweep found.** The patch applies clean, the engine rebuilds, and the patch is in the output -
> `412_page_labels_roman.docx` goes from `<w:pgMar w:top="0">` to `w:top="1227"` (61.35 pt, against a
> measured `med_dy` of -61.0). Its blast radius is not two documents: 226 of 244 converted `.docx` carry a
> non-zero `w:pgMar w:top`, so the change rewrites the top margin of nearly the whole corpus. That is why
> two documents could not have signed it off.
>
> The full corpus was then converted (244/244) and scored (243/243, seven slices, ~30 minutes) and
> `regress.py --check` returned **159 REGRESSION(S)** in the docx leg, txt clean. `41_coloured_headings_white_bg`
> went 2.16 -> 96.30 `share@5`; `marksheet-subject-left-marks-right` 2.15 -> 43.82; `318_court_summons_form`
> 0.00 -> 26.90. Non-negotiable 3 has no override, so the patch was reverted, `app/` and `benchmarks/`
> returned to HEAD, the corpus re-converted on `e2e92d44fae74de4`, and `regress.py --check` re-run to
> confirm **PASS**.
>
> **Why that refusal is the finding, not the failure.** The LibreOffice store scores
> `412_page_labels_roman` as **`clean`, `share@5` 0.0, `share@1` 0.0** both before and after the patch. The
> proxy cannot see a 61 pt page-top gap at all - on either side of the change. So the leg with the veto is
> blind to the defect the other leg measures, and this construct cannot be landed by any fixer until that
> is decided. That decision is the user's rule, not a fixer's judgement, and it is written down as the
> first item the next run inherits.
>
> **Two things the next run inherits that it did not have.**
>
> 1. `18_displacement`'s real reach is **6 documents, not 52**. Of the 122 failing it, only 6 fail geometry
>    alone with faces Google Docs actually carries; the other 15 geometry-only documents are DejaVu-set and
>    the offset is the substitute face's metrics, not the engine's pitch. The class's 51.8-document leverage
>    is not reachable. Spending more attempts on it as one class is spending them on a renderer.
> 2. The **82 "regressions"** in this report are not a regression set. They are LibreOffice-only, against a
>    15 Nov baseline that records no engine, and `regress.py` already freezes them as debt. Across the 82,
>    Google gained a check on 20, cleared 31, and 12 are Google-clean today - net **-31** check-instances.
>    Nobody should quote them as documents that got worse.
>
> **What was not done.** No second attempt. The sweep consumed the slot's middle and the revert-and-restore
> consumed its end, so the one experiment that would have discriminated the 159 - render
> `41_coloured_headings_white_bg` in Google on the patched engine and see whether Google also moves it -
> was not run. It is the single cheapest next step in this pipeline and it is written at the top of the
> finding.

### The run before this one said

> Two things were settled, and one of them was already settled - which is the honest headline.
>
> **The carry-over's "landable form" is inert.** `PAGE-TOP-MARGIN-03DEC` says the fix is "when pageTopTw>0,
> subtract pageTopTw from every page-relative anchor offset". At HEAD `w:pgMar w:top` is hard-coded `"0"`
> (`DocxWriter.java:2454`), so `pageTopTw > 0` is never true unless the already-refuted margin carrier is in
> the same patch. Compiled with the rule alone and converted `375_attendance_register`: `word/document.xml`
> byte-identical to HEAD. `PATCHES/ANCHOR-COMPENSATION-03DEC-REFUTED.patch` *is* that rule, refuted three
> ways at 12:00 today. The carry-over asked for a thing that cannot fire.
>
> **Then 60, and the wall the previous run had already hit.** `60_text_column_right_edge` is face
> substitution: 68 source PDFs are set in DejaVu, Google does not carry it, substitutes ArialMT 15.2 %
> narrower, and the body column's right edge stops short. I added a metric twin (`dejavuserif -> Libre
> Baskerville`) and measured five solo-60 documents in live Google - upload, copy as a Google Doc, export,
> score. Arm A, engine only: **60 passes and `53_embedded_faces` fails in its place**, `dejavuserif kept 0 %
> of 1638 chars`, 41/42 -> 41/42 on every document. Arm B, adding a `SAME_FACE` entry, gives 42/42 on all
> five - and it is check-blinding: it teaches 53 to stop noticing a real face change, which is
> non-negotiable 4. The 05:37 run today measured the same thing and refused it on the same ground, and I
> only read that text after I had measured it. So: 5 documents would pass and none of them should be counted.
>
> Nothing was kept, and nothing should have been. The tree is back on engine `e2e92d44fae74de4` with a
> matching stamp; `regress.py --check` passes. What the next run gets that it did not have: the refutation
> written down twice, and the bound on 60's real reach - the documents whose widest line is in a family the
> engine already maps to a metric-identical face, where the short edge is something the engine controls.
>
>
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
>
>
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
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).
>
> Accounts share 18% of their significant words - a different account (the cut is 50%).

Accounts share 19% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **5.7 h ago** |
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
| Slot window | 14:01 → running · 1h 02m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 193 |
| Longest silence | **9.5 min** — from 14:04:59, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **15 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **36 min** | `#############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **7 min** | `###` |

The unattributed row is 9 distinct beat(s) that matched no phase. They said:

- `applying PAGE-TOP-MARGIN-GUARDED, rebuilding engine`
- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 195 to go`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 1 item(s) you can close - run pending.py and take them in its order before the class below. DO NOT re-derive the DejaVu Serif -> Libre Baskerville twin: measured twice today, it trades 60 for 53 and the SAME_FACE entry that would make it pass is check-blinding (FINDINGS/60-DEJAVU-METRIC-TWIN-5-CLEAN-IN-GOOGLE-03DEC-fixer.md, CORRECTION at the top). Also refuted: PAGE-TOP-MARGIN-03DEC landable form is inert at HEAD (w:pgMar top hard-coded 0). Next: 60's reach is documents whose widest line is in a family the engine already maps to a metric-identical face - that short edge the engine controls.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

## What this run measured that the last one could not

| Claim | Evidence |
|:--|:--|
| The guarded page-top carrier's blast radius is the corpus | 226 of 244 converted `.docx` carry a non-zero `w:pgMar w:top`; at HEAD every one is `0` |
| It costs 159 documents on the proxy | `regress.py --check` on engine `b4732e49b5588163`: 159 docx regressions, txt clean |
| It is live in the output, not just the source | `412_page_labels_roman.docx`: `w:pgMar w:top="0"` -> `"1227"` (61.35 pt, vs measured `med_dy` -61.0) |
| The proxy cannot see the defect it vetoes | LO store: `412` is `clean`, `share@5` 0.0 and `share@1` 0.0, before **and** after the patch |
| The tree is back where it was found | patch reverted, corpus re-converted on `e2e92d44fae74de4`, `regress.py --check` **PASS** |

## The one experiment the next run should run first

Render `41_coloured_headings_white_bg` in Google Docs on the patched engine (`b4732e49b5588163`) and
score it with `verify_google.py`. It moved 2.16 -> 96.30 `share@5` on LibreOffice. If Google moves it
too, the carrier is genuinely wrong and `18_displacement`'s page-top population is closed. If Google
keeps it clean while LibreOffice says 96.30, the LO leg is misplacing a section margin and must stop
gating the `w:pgMar` carrier - which is a rule decision for the user, not a fixer's call.

## Findings written this run

- `FINDINGS/PAGE-TOP-GUARDED-SWEPT-159-LIBREOFFICE-REGRESSIONS-03DEC-fixer.md` - the sweep, the blast radius, the proxy blindness, and the four things the next run inherits.
