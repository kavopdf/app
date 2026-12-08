# P2W Fixer - Run Report

**08 Dec 2026 · slot 19:17 → 20:09 IST · 52 min**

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
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **68** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+22.00%** — mean 6.71 → 5.24 |
| Regressions | **41** (a rise over 0.05 on share5) — salary-slip-factory-wages, 41_coloured_headings_white_bg, 365_recipe_card |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **54** re-measured on this engine - **0** of the 54 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **190** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **43** — improved, not fixed |
| Classes solved | 0 of 28 clear — 28 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 20:02 | **reverted** | 0/None | attempt 1: sameFace() guard on attachSuperscripts so the superscript fold cannot take a formula exponent. eq-display-02 9.45->4.35, eq-inline-01 6.16->3.36, eq-fraction-03 31.75->31.65, eq-integral-04 10.57, eq-mixed-06 11.37, eq-matrix-05 34.71 (+0.79 vs the 15 Nov floor, noise 6.80). REFUSED by go |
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

### The run before this one said

> # Why nothing moved: the eq family
>
> Row 2 of `pending.py`, `regression:eq-display-02` (share5 4.35 -> 9.45). The commit is `5f025c38`
> (04 Dec): `attachSuperscripts()` at `PdfToWord.java:4220` folds a raised run into the line it
> decorates. A `Line` carries one baseline and a `Run` carried no vertical offset, so an exponent is
> folded onto the baseline and re-flowed: `E = mc²` reaches the .docx as `E = mc 2`.
>
> **Attempt 1** - do not fold an exponent (`sameFace()` guard on the fold, because a marker annotates a
> line in the line's own face and an exponent is set in the formula's face). Restores the construct:
> eq-display-02 9.45 -> 4.35 and eq-inline-01 6.16 -> 3.36, both exactly their 15 Nov value; nothing in
> the corpus above noise (eq-matrix-05 +0.79 against a noise floor of 6.80); journal-2col byte-identical.
> **Refused by `google_safe.py`, not by the LO leg:** unfolding puts the line back inside a floating text
> box (w:drawing 12 -> 29, wp:anchor 12 -> 29 on eq-display-02) and Google drops a floating drawing. The
> refusal is correct - on the leg the user opens, the exponent would stop being text.
>
> **Attempt 2** - keep the fold, carry the raise on the run: `Glyph.raisePt`/`Run.raisePt`, the raise in
> the `runsOf()` key so the folded exponent becomes its own run, `<w:position>` before `w:sz` in
> `runXml()`. eq-display-02 9.45 -> 9.36, eq-inline-01 6.16 -> 6.18, eq-mixed-06 8.25 -> 8.31. **Nothing
> moved.** The fold loses the exponent in x as well as in y; `w:position` raises a baseline, it does not
> place a run.
>
> **Next:** give the folded run its drawn x - a tab stop or `w:ptab` inside the folded line, or an
> inline (`wp:inline`) drawing instead of a floating one, which Google keeps. Both patches are on
> `relay/eq-fold-08dec`; neither is on main.
>
> **Also learned:** `5f025c38` landed because the gate tests `delta > 6.80` in absolute points. A
> doubling from 4.35 to 9.45 is +5.10 and eq-inline-01's 3.36 -> 6.16 is +2.80, so both were invisible
> to the ratchet by construction - on exactly the documents closest to being fixed.
>
>
> # Why nothing moved: the eq family
>
> Row 2 of `pending.py`, `regression:eq-display-02` (share5 4.35 -> 9.45). The commit is `5f025c38`
> (04 Dec): `attachSuperscripts()` at `PdfToWord.java:4220` folds a raised run into the line it
> decorates. A `Line` carries one baseline and a `Run` carried no vertical offset, so an exponent is
> folded onto the baseline and re-flowed: `E = mc²` reaches the .docx as `E = mc 2`.
>
> **Attempt 1** - do not fold an exponent (`sameFace()` guard on the fold, because a marker annotates a
> line in the line's own face and an exponent is set in the formula's face). Restores the construct:
> eq-display-02 9.45 -> 4.35 and eq-inline-01 6.16 -> 3.36, both exactly their 15 Nov value; nothing in
> the corpus above noise (eq-matrix-05 +0.79 against a noise floor of 6.80); journal-2col byte-identical.
> **Refused by `google_safe.py`, not by the LO leg:** unfolding puts the line back inside a floating text
> box (w:drawing 12 -> 29, wp:anchor 12 -> 29 on eq-display-02) and Google drops a floating drawing. The
> refusal is correct - on the leg the user opens, the exponent would stop being text.
>
> **Attempt 2** - keep the fold, carry the raise on the run: `Glyph.raisePt`/`Run.raisePt`, the raise in
> the `runsOf()` key so the folded exponent becomes its own run, `<w:position>` before `w:sz` in
> `runXml()`. eq-display-02 9.45 -> 9.36, eq-inline-01 6.16 -> 6.18, eq-mixed-06 8.25 -> 8.31. **Nothing
> moved.** The fold loses the exponent in x as well as in y; `w:position` raises a baseline, it does not
> place a run.
>
> **Next:** give the folded run its drawn x - a tab stop or `w:ptab` inside the folded line, or an
> inline (`wp:inline`) drawing instead of a floating one, which Google keeps. Both patches are on
> `relay/eq-fold-08dec`; neither is on main.
>
> **Also learned:** `5f025c38` landed because the gate tests `delta > 6.80` in absolute points. A
> doubling from 4.35 to 9.45 is +5.10 and eq-inline-01's 3.36 -> 6.16 is +2.80, so both were invisible
> to the ratchet by construction - on exactly the documents closest to being fixed.
>
>
>
>
> One engine change landed (`cc0e28669`) and 46 documents moved — 41 better, 5 worse. What follows is the diagnosis behind it, because the number that matters is not the 41: it is that `regression:35_four_typefaces_one_page` and `regression:33_sans_nondefault_body` both read the 15 Nov baseline row exactly again, and that the construct which damaged them was found by bisecting the ranking table rather than by reading code.
>
> **The blame.** `benchmarks/RANKING.csv` carries `35_four_typefaces_one_page` at 2.19 continuously from 15 Nov (`1cd2ac341`) through 26 Nov (`6582e6a764`), and at 9.10 from 27 Nov (`560986db89`, "corpus: re-measure all 213 documents"). Two engine commits sit between those tables. `8fb4f5035` leaves the row at 2.19. `338630864` — "a single-line cell is written at its row's height, because Google lays the cell" — takes it to 9.10. `6fc88ecea` and `7fe79a039` (the auto-page line box and its revert) do not touch it: both leave it at 9.10. The `.txt` leg never moved; it reads 9/9 at both ends.
>
> **Why the construct is right in general and wrong here.** `338630864` raises a one-line cell's `w:before` to `rowHeight − box` whenever the shortfall is under a quarter of the row, because Google does not honour `w:trHeight` as a floor — it lays the row at the cell's own content height, so a cell written short ramps the table. That is real: it took `362_price_list_dense` and `16_right_aligned_amounts_txtpos` from 41/42 to 42/42 on live Google. On `35_four_typefaces_one_page` the row is 380 tw, the cell is placed at before 294 with a 12-tw hairline box, and the shortfall is 74 tw — 3.7 pt of slack above and below text the page *did* place at its measured baseline. Filling it moved that text 3.7 pt off the baseline the page drew, and the document read 9.10.
>
> **Why the obvious bounds fail.** The quarter-of-the-row bound cannot separate the two cases: 362 is 32 tw short of 168 (19.0 %) and 35 is 74 tw short of 380 (19.5 %). The share of the row is the same. So is `rowParts`, and so is the box size. What separates them is the **absolute** shortfall, and it separates all six documents that carry the raise with a clean gap — fill at 32, 38, 54, 54 tw; leave at 74, 83 tw. Any bound in (54, 74] splits the same six; 48 was tried first and is too low (it also drops `marksheet-subject-left` and `326_itr_computation` at 54 tw, deepening two already-frozen debt rows by 6.09 and 1.43 for nothing), and 64 keeps those two but loses the whole price-list family — 24 better against 48's 41.
>
> **The five that rose, named.** `68_journal_wide_table_spanning` 5.29 → 12.09 (baseline 12.83, still below it) and `eq-matrix-05` 25.79 → 25.80 (baseline 33.92, below it) are inside their own baseline. The other three — `marksheet-subject-left-marks-right` 10.71 → 16.80, `326_itr_computation` 2.38 → 3.81, `370_offer_letter` 7.63 → 8.58 — are frozen debt that the patch deepens. The ratchet recorded all three JUSTIFIED and the gate passed, but the cost is real and is written down rather than left to be discovered.
>
> **What is not claimed.** Google is blind on this engine: no Drive round-trip was possible, so no document is called clean and none of the 41 improvements has a Google verdict. And the txt gate fails on two documents for a reason this patch cannot cause — the `.txt` output is byte-identical at HEAD and at the patched tree, which I checked by rebuilding HEAD's engine and re-converting both documents rather than by trusting `scope.py`. The gate's baseline is stale against the tree's `txt_engine`.
>
>
>
>
>
>
>
>
>
>
> ## What this run did
>
> **One engine revert landed: `7fe79a039` — *engine: revert the auto-page construct - it cost 92 documents, not zero*.**
>
> `6fc88ecea`, committed this morning at 09:10 UTC, rewrote a page in the auto line construct whenever its geometric test predicted a Google-side overrun. It claimed **"share5 moved: 0 of 243"** and **"regress.py --check: PASS"**. Both are false on the tree it landed in. Measured with every document rebuilt (`--force`, 244 converted / 243 scored): **92 documents worse** than the published table, 14 better, and **34 worse than the 15 Nov baseline**. After the revert: **1 worse** (justified, and not this diff), **2 better**.
>
> Same pod, same source, one document at a time, three engines:
>
> | document | at `df05af71e` | at `6fc88ecea` | now |
> |---|---:|---:|---:|
> | `12_stamp_across_page_break` | 0.04 | 77.34 | **0.04** |
> | `78_mixed_english_devanagari_line` | 1.73 | 77.60 | **1.73** |
> | `70_magazine_drop_cap_photo_caption` | 1.16 | 74.03 | **1.16** |
> | `365_recipe_card` | 13.84 | 14.75 | **13.84** |
>
> A 21.6 pt rigid shift: the auto construct lays every flow line at `LINE_FACTOR` instead of the hairline, so a page rewritten for an overrun LibreOffice never had drops two lines and takes the rest of the document with it.
>
>
> The docx fingerprint does move for a `DocxWriter.java` change, so the fingerprint was not the hole. The hole is the staleness test: `p2w` compares each `.docx` mtime against the **compiled class**, and the class the previous run had already built was newer than the `.docx` it was about to describe. The corpus was never reconverted, so 121 rewritten documents were scored on output written by the engine before them — a `DocxWriter` change measured that way reports zero movement by construction.
>
> The same trap caught this run twice: two corpus runs came back in 50 s claiming `243/243` on a tree that had converted nothing. What works, and is now in the commit message: touch the engine, rebuild, `--force`, then confirm that a document the change *should* move actually moved before believing a zero.
>
>
> | # | Patch | Verdict |
> |---|---|---|
> | A | `rungRepairs()` must test the **declaration** (`rowHeightTw > pitchTw`), not Google's staircase, so the 0.5 pt row rung stops firing where the row already equals the pitch | **Built and measured, refused.** `365_recipe_card` 14.75 → **4.63** on that document alone, but the corpus put **92 documents worse** — measured on top of `6fc88ecea`, which was itself costing 92. Not attributable, not landed, and not disproved: it needs one clean measurement on today's base |
> | B | Revert `6fc88ecea`'s auto-page construct | **LANDED** — `7fe79a039` |
>
>
> | | |
> |---|---|
> | Rows closed on `pending.py` | **0** — 259 still open; this run restored documents to the scores the table already claimed, it did not close a pending row |
> | Attempts | **2** — A on `regression:365_recipe_card`, B on `00_page_count` (kept) |
> | Skipped | **0** new; the 13 already-skipped rows stay skipped |
> | Documents moved | **92** back to their published score, **1** worse, **2** better |
> | `.docx` documents that became CLEAN | **0** |
> | `.txt` documents that became CLEAN | **0** — no `.txt` byte changed; md5-identical between `6fc88ecea` and this tree on two of the documents the txt gate names |
> | Clean (share5 ≤ 1.0) | **127** of 243 — unchanged, because the revert restores what the table already claimed |
> | Structure count | **27 failing** of 244 measured — `t15_page_width` 22, `t16_columns` 5, `t18_structure` 2 |
> | Gaps vs `RANKING-BASELINE.csv` (15 Nov) | **64 worse · 68 better · 111 unchanged** of 243 |
> | `regress-txt-gate.sh` | **FAILS identically at HEAD, before and after this commit** — the `.txt` output is byte-identical, so this commit cannot have caused it |
> | `regress.py --check` | **PASS** — nothing worse in either format, table matches this engine |
>
>
> `Prakashan_Print_Fidelity_Handbook` 85.40 → 100.00. It is not this diff: it measures 100.00 on `6fc88ecea`, on its parent `df05af71e` and on this tree. Every engine this pod builds renders **11 pages for a 10-page source** and the tail cascades. 85.40 was a measurement of output this pod does not reproduce; the document is 98.19 in the 15 Nov baseline already. The reason is written into `DEBT-JUSTIFIED.json` rather than left blank.
>
>
> The construct was right for Google: `19_hanging_indent_txtpos` went 2 pages refused → **42/42**, `41_coloured_headings` 36/42 → **41/42**. Its **discriminator** is wrong — it fires on pages whose predicted Google overrun never turns a page. That is the next attempt: same construct, a test that only rewrites a page that actually spills, measured on today's clean base. Patch A waits on the same base, where `365_recipe_card` has 13.84 to give back.
>
> Accounts share 12% of their significant words - a different account (the cut is 50%).
>
> Accounts share 77% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 18% of their significant words - a different account (the cut is 50%).
>
> Accounts share 12% of their significant words - a different account (the cut is 50%).
>
> Accounts share 27% of their significant words - a different account (the cut is 50%).

Accounts share 14% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **57 min ago** |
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
| Slot window | 19:17 → 20:09 · 52 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 254 |
| Longest silence | **32.9 min** — from 19:17:17, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **36 min of 52 = 69%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **5 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **43 min** | `###################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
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
