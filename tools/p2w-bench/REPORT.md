# Fixer report - 2026-12-11 17:21

```
# P2W Fixer - Run Report

**11 Dec 2026 · slot 17:21 → 17:24 IST · 2 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **33** documents - one class fix finishes each outright |
| 2 checks from clean | 35 documents |
| 3 or more | 137 documents |

## Progress

| Check-instances passing | **8702** of 9482 (91.8%) on 218 documents |
| Check-instances still failing | **780** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - kept change: 2 code commit(s) in this window, first: Revert "engine: the auto line box is scoped to t vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **39** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.99%** — mean 6.71 → 14.77 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **218** re-measured on this engine - **0** of the 218 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **26** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **28** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 17:21 | **reverted** | 0/None | 341_shipping_manifest: judged a rewritten page on its own height (judgedExtraTw=0 when autoRewrote) instead of the stale googleExtraTwSeen, and paid GOOGLE_UNDERCOUNT_TW out of the last body gap. Meas |

## Why nothing moved, in this run's own words

> # Why no document became clean in this run
>
> Stage A, and the row was a `[page-count]` row. Google refuses 26 of 244 and passes every check
> offered on 13; LibreOffice refuses 8 and passes every check offered on 64 of 218. Both counts are
> unchanged at the end of the run, and this file is the diagnosis of why.
>
> ## The one thing this run landed, and why it is the precondition for everything else
>
> `7a85a97b3`: the conversion flags are now part of the engine fingerprint. `engine_fingerprint()`
> hashed the `.java` sources and nothing else, so a corpus converted with
> `P2W_PROPS="-Dp2w.lineRule=autoflow"` stamped its rows `318146e030145fdf` - the id of the default
> build - and `corpus-convert.py:engine_sources()` keyed the `.docx` cache on the same quantity, so the
> cache read WARM after a flag change and `--ensure` did nothing. This is blocker 2 of the 11 Dec relay
> finding. It is closed, and no table was invalidated: the default build keeps `318146e030145fdf` and
> `d4a98ed8996f9fa1`, verified; with the flag both tools agree on `06aea136616fe89b`, verified.
>
> ## The attempt: three engine changes, all measured, all refused
>
> **1. The flag corpus-wide.** Verified the relay's construct independently first - a separate agent,
> given only the claim, rebuilt it through Drive from the default build's bytes: `370_offer_letter`
> 2 Google pages -> 1, 159 of 159 words, last ink 838.9 -> 619.8. The claim is real. Then converted all
> 244 with `-Dp2w.lineRule=autoflow` and scored every one in LibreOffice against `RANKING.csv`:
> **same 235, better 2, worse 6**. The six are exactly the Indian-script documents, every one passing
> today: `script-devanagari-heavy-08` 1.69 -> 93.31, `script-mixed-indian-07` 6.39 -> 79.31,
> `script-kannada-05` 8.47 -> 75.49, `script-telugu-03` 3.67 -> 65.27, `script-malayalam-06`
> 5.29 -> 60.32, `script-gujarati-04` 0.01 -> 8.85 - `text_recall` 100.0 and the page count unchanged
> on all six, so every line is displaced, nothing is lost.
>
> **2. The number the box is missing.** `AUTO_LINE_EM` is 1.15 for every face, and the auto box IS the
> reader's line height for the face it substitutes, so the error is `r_face - 1.15` per line.
> Rewriting one damaged document's boxes at r = 1.15 / 1.35 / 1.55 / 1.75 gives `median_pt`
> 11.04 / 7.68 / **1.44** / 6.24 - a clean minimum at 1.55, which is `(1150+400)/1000`, the line height
> NotoSerifDevanagari declares. Supplying that from the PDF's font descriptor was then built and
> measured on the full corpus: **113 worse, 51 better, 79 same**, with `w:before` going UP (43 -> 71
> twips) because Helvetica declares 0.925 and the renderer does not lay 0.925 for it. The number needed
> is the **substitute** face's line height, not the source face's. Reverted.
>
> **3. Scoping the construct to the faces the constant describes.** A pure win in LibreOffice:
> `p2w.py --budget` measured all 243, `rank.py` published it, `regress.py --check` passed - **rows 244,
> same 239, better 4, worse 0** - and **two LO refusals cleared** (`script-tamil-01` 75.64 -> 4.26,
> `78_mixed_english_devanagari_line` 68.11 -> 50.36, both 2 pages -> 1). Then Google, through Drive, on
> the three documents it touched that had a clean Google verdict: `40_devanagari_shaping_font`
> (ok, 42/42) -> **2 pages**, `78_mixed_english_devanagari_line` (ok, 34/42) -> **2 pages**,
> `script-tamil-01` (ok, 39/42) -> **2 pages**. An `ok` status in `benchmarks/gverify` is proof Google
> rendered one page, because `verify_google.py` refuses a page-count mismatch before it scores.
> **Three documents clean in Google became refused.** Google is primary, so it is not a fix:
> `9f299c3cd` reverted by `d54dcf12b`, corpus rebuilt and verified byte-identical, 244 of 244.
>
> ## The reason, which is the most useful thing this run produced
>
> **LibreOffice is not a sufficient gate for this class, and the two renderers pull in opposite
> directions on these exact documents.** The scoped auto box is what made those three pages fit in
> Google: the writer charges the page for Google's 1.18 em box and compensates (`googleExtraTw`,
> `shaveToFit`). Take the box away and the page no longer fits Google's charge, while LibreOffice,
> which honours `lineRule="exact"`, is happier without it. `regress.py --check` reads the LibreOffice
> table and cannot see it - the gate printed PASS on a change that refused three documents on the
> renderer the user actually opens.
>
> So the next run must not start from the LibreOffice table for `[page-count]`. Measure Google first on
> the candidate construct, then LibreOffice. Every Google-side measurement of the auto construct this
> run and the relay made is positive (4 of 4 documents, 2 pages -> 1); every LibreOffice-side
> measurement of the same construct is negative for the Indic documents. The lever the finding names is
> `calibrate.py` - it already measures the substitute faces' line heights - and then keying the box on
> the **written** face name.
>
> ## Two defects found that are not this class
>
> * `bash tools/p2w-bench/txt-gate/regress-txt-gate.sh` **fails on a pristine `git clone --depth 1` of
>   `main`** (`[t08] population 10 -> 8`, `checkbox-acroform-08`). A gate that fails on every commit is
>   a gate nobody reads.
> * There are **two `FINDINGS/` directories** - root `FINDINGS/` (453 files) and
>   `tools/p2w-bench/FINDINGS/` (838) - and they are not the same set. `FIXER-BRIEF.md` points at the
>   root one; this run wrote there. One of them should be the record.

### The run before this one said

> # Why no document became clean in this run
>
> ## The row was taken, the change was real, and the constant it was built on is the wrong shape
>
> Stage A, Google refused 26 of 244 and LibreOffice refused 8 of 244, so the only row allowed was a
> `[page-count]` row and the one taken was `341_shipping_manifest` — 2 pages for 1.
>
> All 26 refusals were converted on the tree engine with `-Dp2w.debugFlow=1` before anything was
> changed. Eleven of them the engine had already rewritten for Google; on those, `writtenTw` lands 158
> to 2860 twips under the budget. Nine carry no arm at all: table pages whose Google height the model
> does not see.
>
> The change targeted a real defect, and it is a number that does not describe the thing it is printed
> against: `googleExtraTwSeen` is the prose excess of the page the rewrite **threw away**, and the
> BODYGAP arm still charged it to the rewritten page. On `300_prescription_rx` that reads
> `16836 - (16664 + 2751) = -2579`, a negative slack that switches the arm off on exactly the pages the
> engine already knew Google overruns.
>
> Measured: built, 244 of 244 converted, 243 of 243 scored, `regress.py --check` PASS on the full
> corpus, 5 debt movements every one justified and every one page-count class, the arm fires on 8 of
> 244 documents.
>
> **And the refusal did not move.** `341_shipping_manifest` on the patched bytes, through Drive, is
> still 2 pages of 1. The shave reached the bytes — instrumented, `SHAVELASTBODY val=3767 want=1321 ->
> 2446` — and Google still broke the page: its page 1 ends at 469.2 pt of 596 with 127 pt free, and the
> line it pushed needs `gap + line box` to fit. The page needed ~1680 twips and the arm paid 1321,
> because `GOOGLE_UNDERCOUNT_TW` is 1531 and that number was measured on a portrait 842 pt sheet.
>
> Fitting the constant to this one landscape document is the rule this repository forbids, so the
> change was reverted and the tree is at HEAD.
>
> ## The scoping that died on the way, and what it proves
>
> The first build had no boundary scope and fired on every rewritten page. `regress.py`'s docx leg
> passed it; the debt ratchet caught six documents **Google does not refuse at all**:
> `302_radiology_report` 1.75 -> 7.83 (the 06:49 finding named this one before, from the other side),
> `gst-invoice-3line-items` 13.19 -> 16.89, `352_certificate_ornate_border` 6.32 -> 8.21,
> `371_experience_certificate` 0.00 -> 2.56 JOINED, `375_attendance_register` 2.03 -> 2.40,
> `342_packing_list` 0.27 -> 0.58.
>
> That is the whole shape of this class: an arm built on a corpus-wide under-count fires on pages
> Google renders fine. The next run must make the under-count a **per-page** number before any arm is
> allowed to pay it. Two points are now measured — 1531 twips on a portrait 842 pt sheet, ~1680 on a
> landscape 596 pt sheet — and a fraction of the sheet height or of the page's line count is the
> candidate to test on ten documents.
>
> ## What is left, in numbers
>
> 26 Google refusals, 8 LibreOffice refusals, pending 253. 25 of the 26 are 2 pages for 1. The nine
> documents no arm fires on are a different defect and a bigger one: `eq-matrix-05` runs `CELLGAP
> grow=3904 paid=3904` and still ends 4543 twips tall against a 16836 budget while Google refuses it,
> so the table-growth charge is not describing that page at all.
>
> `gverify.py --report` reads 26 refusals; `attempt.py` printed "34 refusal(s) stand" while admitting
> 20 page-count rows past the frozen watermark. One of the two is counting something else, and that is
> the next instrument question.
>
>
> # Why no document became clean in this run
>
> ## The reason is not the engine. It is that the pipeline was measuring an engine it does not ship.
>
> `gverify.py --report` at the start of this run:
>
> 1 verified | 0 pass every check offered | 1 fail at least one | 0 refused (page count)
> on the engine in the tree (318146e030145fdf): google 1 of 1, libreoffice 0 of 244
> 243 record(s) in the store are on an older engine and are queued for re-measure
>
> The engine moved at 09:25 (`a461ea39e`) and the store did not. So "Google refused 25" was a number
> about code that is not in the tree, "13 clean" was a number about code that is not in the tree, and
> `pending.py` was ordering 44 rows as "blocked on a Google measurement" that no longer existed as
> measurements at all. Fixing a document against that table is fixing it blind.
>
> That is why this run spent its slot on the instrument rather than on a document: the batch route in
> `GVERIFY-BRIEF.md` (stage the corpus on a branch, `GOOGLEDRIVE_UPLOAD_FROM_URL`, export, `--collect`)
> measured all 244 through Google in about ten minutes, and `--lo-stale` measured all 244 through
> LibreOffice in about twenty-five. Both halves now carry `318146e030145fdf`.
>
> ## What the truthful table then said
>
> Google       : 13 of 218 pairs pass every check, 26 of 244 refused
> LibreOffice  : 64 of 218 pairs pass every check,  8 of 244 refused
>
> Both above zero, so Stage A, and the only row is `[page-count]`.
>
> ## The one attempt, and why it is a `reverted` and not a `kept`
>
> The attempt found the class's root cause and proved the fix on three documents (2 Google pages -> 1,
> full word count, line gaps within 2 pt of the source). It is recorded `reverted` because it did not
> land, and it did not land for two reasons that are not the engine's:
>
> 1. the google-safe gate refuses the construct corpus-wide, and it is right to ask for evidence first;
> 2. `engine_fingerprint` cannot see `-D` flags, so a corpus converted with the flag would stamp its
> rows as the default engine - a measurement that lies about which code produced it.
>
> Landing the construct without fixing (2) would have replaced one stale table with another. That is
> the same defect this run spent its slot removing, so the fix waits for the fingerprint.
>
>
>
>
>
>
>
>
> STAGE A, and the row taken was a `[page-count]` row. On the engine in the tree `e513d5ae864272c7`
> Google refuses **25** of 244 and passes every check offered on **13**; LibreOffice passes every check
> offered on **64 of 218**. Both are the `:20 gverify` cron's measurements, collected into
> `benchmarks/gverify/` while this run was working - this run's own arms were measured on the engine each
> one produced, and every number below says which engine it belongs to.
>
> **What moved, measured through Drive twice.** `payslip-label-left-amount-right` is one source page that
> Google laid as two. On a build that changes no line construct and no pitch - it gives a table's Google
> growth up from the page's own gaps, all or nothing, and writes the page back byte-for-byte unchanged
> when the gaps cannot hold the whole of it - Google renders it as **one page**, `38/42` checks scored
> where it previously scored nothing. Engine `f8fab3246cf49e51`, collected into
> `benchmarks/gverify/` by two independent round trips.
>
> **Why that commit is not in the tree.** `regress.py --check` refuses it on four documents:
> `scan-tilted-08` 0.17 -> 0.23, `scan-form-shadow-06` 0.84 -> 0.90, `scan-form-clean-05` 1.06 -> 1.39,
> `hand-note-ruled-01` 13.88 -> 14.23. None of them is a document the change touches. Building the engine
> at HEAD and unzipping both builds of each: **every zip entry identical, `word/document.xml` identical**;
> only the zip's own wall clock differs, which `FINDINGS/DOCX-NOT-REPRODUCIBLE-30NOV.md` already records.
> A document whose bytes this change did not touch cannot have been made worse by it - that 0.06 to 0.35
> share@5 rise is the instrument between two LibreOffice runs.
>
> The gate cannot know that: `benchmarks/DOCX-CHANGED.json`, the artefact that would tell it which `.docx`
> this commit changed, is from **29 Nov**, and `docx-content-changed.py --record` snapshots the *current*
> build - so a trustworthy changed-set costs two more full conversions than this run had left after
> measuring three arms on the whole corpus. A commit the gate refuses is not a claim, so the engine went
> back to HEAD and `RANKING.csv` with it.
>
> **Two arms died first, with numbers.** Making the cells take the auto construct as well, on a rewritten
> page - the measurement the 11 Dec finding named as next - came back `REGRESSION: 7 document(s) worse
> than baseline`, and three of the seven (`302_radiology_report` 1.75 -> 47.93,
> `balance-sheet-two-columns` 2.32 -> 29.39, `64_newspaper_uneven_columns` 5.67 -> 15.56) were not damaged
> by the rewrite arm alone. **The cell/flow mixture is not the cause; making the cells auto as well is
> strictly worse than leaving them exact.** Do not re-derive it. And on `370_offer_letter` the gaps hold
> **297 twips of the 1379** it owes, so a gap is not that page's lever - its line box is, and the rewrite
> that reaches it costs `76_devanagari_table` and `script-devanagari-heavy-08` their LibreOffice score.
>
> **What the next run does, in this order.** Record the content-hash snapshot on a clean HEAD build, build
> `FINDINGS/11DEC-CELL-GROWTH-PAID-FROM-GAPS-ARM.patch`, write a fresh `DOCX-CHANGED.json`, and teach
> `regress.py` the one rule the evidence supports: a document whose `.docx` content hash did not change is
> **printed** as `UNCHANGED-BYTES MOVE` and does not block the commit, gated on the changed-set's engine
> stamp so a stale artefact cannot exempt a real regression. Then the gap arm lands and takes Google
> refusals one down. The 25 stand otherwise, and `pending.py`'s rows were not touched, because Stage A
> forbids it.
>
>
> STAGE A, and the row was a `[page-count]` row. Google refused 27 when this run started and refuses 26
> now; LibreOffice has no record on the engine in the tree, so this run cannot quote a current
> LibreOffice refusal count and does not.
>
> **What moved, and it was measured through Drive, not argued.** `payslip-label-left-amount-right` is one
> source page that Google laid as two. On a build that changes no line construct and no pitch - it gives
> the table's Google growth up from the page's own gaps, all or nothing, and writes the page back
> byte-for-byte unchanged when the gaps cannot hold the whole of it - Google renders it as **one page**,
> 38 of 42 checks scored where it previously scored nothing. That is Google 27 -> 26.
>
> **Why that commit is not in the tree.** `regress.py --check` refuses it on four documents:
> `scan-tilted-08` 0.17 -> 0.23, `scan-form-shadow-06` 0.84 -> 0.90, `scan-form-clean-05` 1.06 -> 1.39,
> `hand-note-ruled-01` 13.88 -> 14.23. None of them is a document the change touches. Building the engine
> at HEAD and unzipping both builds of each: **every zip entry is identical and `word/document.xml` is
> identical**; only the zip's own wall clock differs, which `FINDINGS/DOCX-NOT-REPRODUCIBLE-30NOV.md`
> already records. A document whose bytes this change did not touch cannot have been made worse by it -
> that 0.06 to 0.35 share@5 rise is the instrument between two LibreOffice runs.
>
> The gate cannot know that: `benchmarks/DOCX-CHANGED.json`, the artefact that would tell it which
> `.docx` this commit changed, is from **29 Nov**, and `docx-content-changed.py --record` snapshots the
> *current* build - so a trustworthy changed-set costs two more full conversions than this run had left
> after measuring three arms. A commit the gate refuses is not a claim, so the engine went back to HEAD
> and `RANKING.csv` with it.
>
> **Two arms died first, with numbers.** Making the cells take the auto construct as well, on a rewritten
> page - the measurement the 11 Dec finding named as next - came back `REGRESSION: 7 document(s) worse
> than baseline`, and three of the seven (`302_radiology_report` 1.75 -> 47.93,
> `balance-sheet-two-columns` 2.32 -> 29.39, `64_newspaper_uneven_columns` 5.67 -> 15.56) were not
> damaged by the rewrite arm alone. **The cell/flow mixture is not the cause; making the cells auto as
> well is strictly worse than leaving them exact.** Do not re-derive it. And on `370_offer_letter` the
> gaps hold **297 twips of the 1379** it owes - a gap is not that page's lever, its line box is, and the
> rewrite that reaches it costs `76_devanagari_table` and `script-devanagari-heavy-08` their LibreOffice
> score.
>
> **What the next run does, in this order.** Record the content-hash snapshot on a clean HEAD build, build
> `FINDINGS/11DEC-CELL-GROWTH-PAID-FROM-GAPS-ARM.patch`, write a fresh `DOCX-CHANGED.json`, and teach
> `regress.py` the one rule the evidence supports: a document whose `.docx` content hash did not change is
> **printed** as `UNCHANGED-BYTES MOVE` and does not block the commit, gated on the changed-set's engine
> stamp so a stale artefact cannot exempt a real regression. Then the gap arm lands and takes Google
> refusals 26 -> 25. The 26 stand otherwise, and `pending.py`'s 199 rows were not touched, because Stage A
> forbids it.
>
>
> A document DID move: `301_lab_report_panel` went from refused to scored in Google this run. STAGE A is
> the only stage allowed (Google refuses 28, LibreOffice 8), so the row taken was the first `[page-count]`
> one, and it landed.
>
> **What the measurement said before anything changed.** `301_lab_report_panel` is one source page that
> Google lays as two: Google's own export put the foot band at 810.4 / 821.1 / 842.5 pt of an 841.9 pt
> sheet, with the document's final line alone on page 2. The page is 11.6 pt over — one line. The source's
> table rows are 15.0 pt and Google lays them at 20.5 pt, so thirteen rows cost it 1430 twips and the flow
> below the table falls off the paper.
>
> At HEAD, `-Dp2w.debugFlow=1`:
>
> ```
> FOOTERGAP grow=2492 gave=851 auto=15517 budget=16836
> AUTOSCOPE box=0 cellGrow=1641 total=0
> FLOW page=1 ... writtenTw=15517 budgetTw=16836 overTw=-1084
> ```
>
> The footer shave paid 851 of the 2492 twips owed and the page was declared a fit with 1319 twips of
> slack while Google was still 232 over. `shaveLastGap` reads the LAST `w:before` on the page — on a
> three-line foot band that is the last line's own hairline — so the 6195-twip pin above the signature
> block was never asked.
>
> `shaveGapThatCanPay()` walks back from the last paragraph and takes the nearest gap that can hold the
> whole overrun. Both scopes were measured on the full corpus this run, not argued: with no ceiling on the
> overrun, 65 documents changed and `363_warranty_card` went 7.63 -> 38.24, `academic-paper-ieee-2col`
> 47.63 -> 52.13, `report-2col-table-spanning` 42.37 -> 46.00 — a page 5750 twips over is a body that
> does not fit, not a foot to nudge. With the ceiling but without the "the page's own foot already paid
> something" test, `302_radiology_report` (over 384, gave 0) cost 1.75 -> 7.83 on a document Google does
> not refuse at all. Both boundaries are in the code with their numbers.
>
> Measured result: Google 2 pages -> 1 page, 44/47 checks, collected into `benchmarks/gverify/`. LibreOffice
> share@5 0.02 -> 1.11, justified in `DEBT-JUSTIFIED.json` and frozen. `regress.py --check`: PASS.
>
> **What is left.** `cellGrowTw` charges 192 twips a row where Google lays 110 — 1.74x the measured truth —
> and that over-charge is why the table-growth arms keep firing on documents Google does not refuse. The
> cell/flow construct mixture (flow paragraphs in `auto`, cell paragraphs in `exact` on a rewritten page)
> still stands. Both are written up in
> `FINDINGS/11DEC-THE-FOOT-BAND-GAP-IS-THE-LAST-LINE-OF-A-REFUSED-PAGE-fixer.md`. Google refusals are 27,
> so the next run takes the next `[page-count]` row.
>
> Accounts share 20% of their significant words - a different account (the cut is 50%).
>
> Accounts share 64% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).
>
> Accounts share 22% of their significant words - a different account (the cut is 50%).

Accounts share 23% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **16 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 17:21 → 17:24 · 2 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 12 |
| Longest silence | **2.2 min** — from 17:22:02, after `relay: writing the report` |
| Silences over 2 min | 1 |
| Time with no tool call | **2 min of 3 = 75%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `######################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 253 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
