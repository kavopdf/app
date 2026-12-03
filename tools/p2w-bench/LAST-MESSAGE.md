# P2W Fixer - Run Report

**03 Dec 2026 · slot 11:17 → running IST · 20 min**

> **2 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

## Progress

| Check-instances passing | **9629** of 10291 (93.6%) on 238 documents |
| Check-instances still failing | **662** |
| Kept attempts vs documents clean | **2** classes with a kept attempt, **62** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt scored: RANKING-TXT says 236 vs corpus says 244; charter: FIXER-BRIEF says: today       54 clean of 236 scored in Google;  211 clean of 214 in txt vs the stores say: ['today       54 clean of 236 scored in Google;  228 clean of 244 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **2** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **54** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `45_char_accuracy` - **the pending list could not be read**: pending.py printed no PENDING line (exit 0) |
| The rotation says | `18_displacement` - the run chose `45_char_accuracy` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 11:36 | **kept** | 2/None | instrument fix: 45_char_accuracy read 0% when source and render are BOTH empty (max(1,...) denominator). 6 image-only docs fail this check and nothing else; 2 of them re-measured in Google 41/42->42/4 |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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

## The txt

| | |
|:--|:--|
| Measured | **2.2 h ago** |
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
| Slot window | 11:17 → running · 20 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 33 |
| Longest silence | **7.1 min** — from 11:17:51, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `#######` |
| build - compiling the engine | **5 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `########` |
| record - attempt, handoff, class rows | **0 min** | `#` |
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

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 12:33 | **kept** | 2/2 | `45_char_accuracy` read 0 % when source and render are BOTH empty: `ratio = 100*common/max(1, max(len(s), len(g)))` with both empty gives 0. Six image-only documents fail this check and nothing else. Google, end to end, before and after: hand-note-plain-02 41/42 FAIL to **42/42 PASS**; scan-tilted-08 41/42 FAIL to **42/42 PASS** |

## The gate was blocked, and that was the first half hour

The first `regress.py --check` REFUSED - `corpus: could not be built (1) - no corpus PDFs found`.
The corpus is release assets, not repository content, so a fresh pod has none and nothing the gate
does can pass until `pod-prep.sh` has fetched them. `install-gate.sh` calls `pod-prep.sh` and that
step alone exceeds the 300 s a command gets here, so the first call timed out and looked like a
dead gate. It is idempotent: the second call found corpus, JDK, libs, stubs and engine warm,
converted the remaining 111 documents and wrote the stamp for engine `e2e92d44fae74de4`.
`regress.py --check` then PASSED and `measure_gate.py` reads `READY - every document measured`.
A run that finds the gate refusing should run `pod-prep.sh` before it concludes anything.

## What I now know that I did not know before

**`45_char_accuracy` charged 0 % to a document whose source and render are both empty.** The
denominator `max(1, max(len(s_cs), len(g_cs)))` exists to stop a divide-by-zero and it silently
turned "no glyphs on either side" into "nothing matched". Eight PDFs in the corpus have no text
layer at all; the engine's `.txt` for each is 0 bytes and Google's `.txt` export of the same
`.docx` is 3 bytes - a UTF-8 BOM and nothing else. Source and render agree perfectly and the check
failed them.

The fix fires only when **both** sides are empty, so it cannot flatter a real failure: text lost
(source non-empty, render empty) still reads 0, and text invented (source empty, render non-empty)
still reads 0. `regress.py --check` PASS.

**What this does not say.** A green `45_char_accuracy` on an image-only PDF means the check does
not apply, not that the scan converted well. What distinguishes a good scan is whether the picture
survived - `15_stamp_on_scanned_page` and the visual SSIM - and those are untouched here. This is
the third instrument fault of the same shape: a check answering a question the document cannot be
asked.

## Why not `18_displacement`

It is the largest prize by leverage (51.8 clean documents, 21 failing it and nothing else) and I
did not spend the slot on it, for a measured reason. It has **207 recorded attempts** and is
**PARKED** at a 120 ceiling. Reading the ledger and the 03 Dec findings, the class is at least two
populations: 57 failing documents declare only faces Google Docs does not carry (DejaVu), where the
displacement is a constant plus or minus 3.6 pt offset with no drift - a substituted face's ascent,
and both levers that would close it are refused by design; and a smaller Google-carried subset
where the engine's arithmetic is the cause. The 21 solos split `med_dy` across **both signs**
(-7.7 to +8.0), so no global constant exists, and both attempts that tried one (the
`0.961*gap - 0.58` inversion and whole-gap-into-`w:before`) measured 0 documents clean. The
reachable remainder is the page-top gap, and this morning's run refuted the section-margin form at
corpus scale: 131 of 243 worse, 128 of them carrying a `relativeFrom="page"` anchor. Landing it
needs anchor compensation, which is a build, not a slot's last forty minutes.

## What the next run should do

1. **Re-measure the other four image-only documents** - hand-note-ruled-01, scan-form-clean-05,
   scan-form-shadow-06, scan-receipt-07. Same construct, same check set, predicted not measured.
   Four Google round trips, not a run.
2. **`charter.py --write`** - the charter every run reads first is stale in both its counts.
3. **The `.txt` store is short by 8**: `RANKING-TXT.csv` says 236, the corpus says 244.
4. `18_displacement` needs the anchor-compensated page-top patch built with
   `table-with-no-header-row` as the acceptance test before it is measured corpus-wide.

## Evidence

`FINDINGS/45-CHAR-ACCURACY-EMPTY-SOURCE-READS-ZERO-SIX-DOCUMENTS-03DEC-fixer.md`, and the same file
under `tools/p2w-bench/FINDINGS/` where `attempt.py` looks. Commit `8e1376be`.
Probe files created this run and left in `kavopdf-verify-213`: relay-probe-handnote.docx,
relay-probe-handnote-gdoc, relay-probe-scan-tilted.docx, relay-probe-scan-tilted-gdoc.
