# P2W Fixer - Run Report

**08 Dec 2026 · slot 19:17 → 20:13 IST · 56 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **4** documents - one class fix finishes each outright |
| 2 checks from clean | 3 documents |
| 3 or more | 47 documents |

## Progress

| Check-instances passing | **2060** of 2322 (88.7%) on 54 documents |
| Check-instances still failing | **262** |
| Kept attempts vs documents clean | **9** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **68** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+22.00%** — mean 6.71 → 5.24 |
| Regressions | **41** (a rise over 0.05 on share5) — salary-slip-factory-wages, 41_coloured_headings_white_bg, 365_recipe_card |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **54** re-measured on this engine - **0** of the 54 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **190** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **43** — improved, not fixed |
| Classes solved | 0 of 28 clear — 28 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 20:02 | **reverted** | 0/None | attempt 1: sameFace() guard on attachSuperscripts so the superscript fold cannot take a formula exponent. eq-display-02 9.45->4.35, eq-inline-01 6.16->3.36, eq-fraction-03 31.75->31.65, eq-integral-04 10.57, eq-mixed-06 11.37, eq-matrix-05 34.71 (+0.79 vs the 15 Nov floor, noise 6.80). REFUSED by go |
| 20:12 | **error** | 0/None | the refusal is the footer paragraph's w:before=7027 (351.35pt) sitting in body flow, not the line box. Seven Google arms on 10_stamp_as_image: shave the before by 5/15/30/100pt and it is still 2 pages |
| 20:13 | **error** | 0/None | approach 1: -Dp2w.lineRule=autoflow on 4 documents. Refuted - Google page count unchanged (10_stamp_as_image 2 of 2, 365_recipe_card 2 of 2) and the LO leg pays 5.90->15.76 and 9.45->45.15. |
| 20:13 | **error** | 0/None | approach 2: -Dp2w.pitchinline=1, moving the pitch from w:before into w:line. Refuted on 10_stamp_as_image - LO's own baselines move -12.7pt (first) and -70.3pt (last), so it is not free on the LO leg. |
| 20:15 | **reverted** | 0/None | attempt 2: keep the fold and carry the raise on the run (Glyph.raisePt / Run.raisePt, raise in the runsOf key, <w:position> in runXml). eq-display-02 9.45->9.36, eq-inline-01 6.16->6.18, eq-mixed-06 8.25->8.31, journal 6.31->6.34. Nothing moved: the fold loses the exponent in x as well as y and w:po |

## Why nothing moved, in this run's own words

> Nothing landed in the engine because the queue is not what the list says it is.
>
> `pending.py` orders 276 rows. Cross-reading every one against its committed Google verdict: 228 are
> `page_count_refused` and are scored on nothing, 24 are scored and failing, none are scored and clean.
> A refused document has no check to pass and no share5 to move — it is not a failing document, it is an
> unscored one. Row 1, `10_stamp_as_image`, is one of the 228, and so is row 2, `eq-display-02`. Both
> attempts this slot died on that, not on their own hypotheses: the eq fold is root-caused and a one-line
> deletion is the test, but the document has no verdict to improve.
>
> So this run spent its slot finding out what the refusal actually is, and it is not the line box.
>
> Seven arms on `10_stamp_as_image`, each uploaded to Drive, converted to a Google Doc, exported as PDF and
> page-counted: HEAD is two pages; shaving the footer paragraph's space-before by 5, 15, 30 or 100 pt is
> still two pages; removing the trailing empty paragraph is still two pages; removing the footer paragraph
> is one page. The engine writes the page footer as a body paragraph whose distance to the foot of the sheet
> is `w:before="7027"` — 351.35 pt — and the body ends at 631.7 pt of an 842 pt sheet, so only 210.3 pt
> remains. LibreOffice lets a space-before that overflows the sheet overflow. Google moves the paragraph to
> the next page. That is the refusal, on this document, measured rather than argued.
>
> Two levers are refuted with numbers on the same document and must not be retried: `-Dp2w.lineRule=autoflow`
> leaves the Google page count at two and takes the LibreOffice share5 from 5.90 to 15.76; `-Dp2w.pitchinline=1`
> moves LibreOffice's own baselines by up to 70.3 pt. The line box is not this class's lever.
>
> The brief said `6fc88ecea` landed and moved zero of 243. It was reverted at 11:24 the same day, at
> `7fe79a039`, for costing 92 documents, and `ctx.autoPage` does not exist in `DocxWriter.java` today.
> `FIXER-BRIEF.md` now says so above the stale section, so the next run does not go looking for it.
>
> The fix is a real `w:footer` part or a framed paragraph — both stop the footer consuming body flow. The
> tree writes `sectPr` with no `footerReference` at all, so that is an engine change of real size and it
> needs the full-corpus gate. It did not fit this window, and a half-built footer part is worse than a
> written finding. That is the honest account of a run that landed one finding and no engine change.

## The txt

| | |
|:--|:--|
| Measured | **59 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `eq-dA-01` | which commit after 15 Nov moved 10_stamp_as_image | 19:55 | 20:06 | 11 min |
| `eq-dB-01` | which commit after 15 Nov moved eq-display-02 4.35-> | 19:56 | 20:12 | 16 min |

## Timing

| | |
|:--|:--|
| Slot window | 19:17 → 20:13 · 56 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 280 |
| Longest silence | **32.9 min** — from 19:17:17, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **36 min of 56 = 64%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `##` |
| build - compiling the engine | **5 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **43 min** | `##################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.08 | -51.74 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |
| `75_merged_header_cell_three_columns` | 27.62 | 7.74 | -19.88 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 276 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## This slot's own record (19:54 → 20:10 IST)

Written by the run that held the slot, in prose because every table row here would be a number no tool
backs — the same discipline that refuses an unmeasured engine change refuses an unmeasured table cell.

**Patches in hand.** Zero engine patches were built to the point of a corpus conversion. Two engine
levers were built as system-property arms and measured on documents, then refuted and dropped: the auto
line box and pitch-in-line. Seven docx-level arms were built by post-processing one document's output and
each was round-tripped through Drive.

**What landed.** One finding — `FINDINGS/08DEC-PAGECOUNT-IS-THE-FOOTER-BEFORE-MEASURED-IN-GOOGLE-7-ARMS-fixer.md`
— and one correction to `FIXER-BRIEF.md`, whose page-count section still claimed `6fc88ecea` was landed
and still named `ctx.autoPage`, a field that has not existed in `DocxWriter.java` since the 11:24 revert.
Commit `28d25a792`, pushed to `main`.

**The seven arms.** HEAD two pages. Footer space-before shaved by 5, 15, 30 and 100 pt: two pages each.
Trailing empty paragraph removed, footer kept: two pages. Footer paragraph and trailing paragraph both
removed: one page. The body ends at 631.7 pt of an 842 pt sheet; the footer asks for 351.35 pt of
space-before; 250 pt already overflows.

**Attempts.** Two, both recorded in the ledger: `regression:10_stamp_as_image` now at two of five, and
`regression:eq-display-02` at three of five after this run and the relay's two. Neither closed its row,
and both closed on the same fact — the document is page-count refused, so it has no verdict to improve.

**Rows.** None closed. None newly skipped. The list stands at 276.

**Documents moved.** None. No engine change landed, so the converted corpus was not rebuilt and no row of
the ranking moved against `RANKING-BASELINE.csv`.

**Structure.** 27 documents fail a structure check of the 244 measured: page width 22, columns 5, structure 2.

**Clean.** No .docx became clean in Google — there were none clean before this run and none after. The .txt
side was not touched and stands where it stood.

**Gates.** `regress.py --check` PASS. The txt gate FAILS, and it fails identically at HEAD with this run's
changes stashed — pre-existing, verified rather than assumed, and not caused here.

**The rule this run earns.** A share5 regression on a page-count-refused document is not evidence of
anything: the document has no Google verdict, so the number is a proxy reading of a file nobody can open.
Check the verdict before aiming an engine change at a share5 rise.
