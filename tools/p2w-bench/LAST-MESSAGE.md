# P2W Fixer - Run Report

**08 Dec 2026 · slot 20:54 → 21:17 IST · 22 min**

> **ONE PATCH LANDED: `3f6f45a6d` — a table's negative top gap is now charged to its first row.**
> `71_invoice_space_aligned_no_rules` 12.53 → 6.56; 242 documents unchanged, **0 worse**, full corpus,
> `regress.py --check` PASS. **0 .docx and 0 .txt documents became CLEAN.** 3 attempts made, 1 kept.
> The two attempts that would have made two documents CLEAN were refused by the gate on
> `03_stamp_vertical_90deg` and `406_passport_mrz_page`.

## Patches in hand, and which one landed

| # | patch | outcome |
|--:|:--|:--|
| 1 | **table-top deficit** — a table whose measured top sits ABOVE the flow's cursor is charged that deficit to row 0, in `rowTopPagePt` and in `w:trHeight`, guarded to `!ctx.lastWasTable` | **LANDED**, `3f6f45a6d` |
| 2 | **rung condition** — `rowHeightTw > pitchTwHere` added to the `rungToPitch` relaxation at `DocxWriter.java:7177`, so the rung cannot fire on a declaration already at the page pitch | in hand, **refused** — 3 documents worse |
| 3 | patch 2 **on top of** patch 1 | in hand, **refused** — 2 documents CLEAN but 3 worse |

## Clean, this run

| | |
|---|---:|
| **.docx documents that became CLEAN** | **0** |
| **.txt documents that became CLEAN** | **0** |
| .docx better / worse / unchanged | **1 / 0 / 242** |
| .txt better / worse / unchanged | **0 / 0 / 244** — no line of this change reaches a `.txt` byte |
| attempts made | **3** (2 refused with a number, 1 kept) |

## The three arms, measured

| arm | 10_stamp_as_image | 41_coloured | 365_recipe | 71 | 03_stamp_vert | 406_passport |
|---|---:|---:|---:|---:|---:|---:|
| HEAD | 5.90 | 14.14 | 13.84 | 12.53 | 22.32 | 2.03 |
| 2 — rung condition | **0.00** | **0.00** | 0.02 | 30.02 | 34.05 | 3.45 |
| 3 — that + patch 1 | **0.00** | **0.00** | 0.02 | 26.43 | 34.05 | 3.45 |
| 1 — patch 1 alone (landed) | 5.90 | 14.14 | 13.84 | **6.56** | 22.32 | 2.03 |

Arm 2 makes two documents CLEAN and is refused on `03_stamp_vertical_90deg` (+11.73) and
`406_passport_mrz_page` (+1.42). **Those two are the stamp family's blockers, not
`10_stamp_as_image`.** Until they are repaired the rung cannot come out, and `71` stays at 6.56
because the rung's −0.5 pt/row ramp is what cancels the error patch 1 now removes.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **4** documents - one class fix finishes each outright |
| 2 checks from clean | 3 documents |
| 3 or more | 47 documents |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **10** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **1** — 1 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **68** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+22.37%** — mean 6.71 → 5.21 |
| Regressions | **41** (a rise over 0.05 on share5) — salary-slip-factory-wages, 41_coloured_headings_white_bg, 365_recipe_card |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **54** scored re-measured on this engine (a0b1b9d305c45a43) - every row was measured on `2603b0b2b3f1faaa` (54 of 54), newest 2026-12-08T14:13:40. **0** of the 54 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 54 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **190** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **43** — improved, not fixed |
| Classes solved | 0 of 28 clear — 28 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `18_displacement` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 21:15 | **kept** | 1/243 | table-top deficit: a table whose measured top is ABOVE the flow's cursor (negative spacer gap) is charged that deficit to row 0, in both rowTopPagePt and w:trHeight. 71_invoice_space_aligned_no_rules |

## Why this run's number is small, in its own words

`pending.py` row 1 is `regression:10_stamp_as_image`, and the bisect in
`FINDINGS/eq-dA-01-08DEC-10_STAMP_AS_IMAGE-BISECT.md` had already named the mechanism and the one-line
fix. I measured that fix and it works: `10_stamp_as_image` 5.90 → **0.00**, `41_coloured_headings_white_bg`
14.14 → **0.00**, `365_recipe_card` 13.84 → 0.02. Two documents CLEAN from one condition.

It is refused, and the refusal is not about the documents it fixes. Removing the rung exposes two
documents the rung was **accidentally** helping: `71_invoice_space_aligned_no_rules` (12.53 → 30.02) and
`03_stamp_vertical_90deg` (22.32 → 34.05). The bisect says their row-loop inputs are byte-identical to
`10_stamp_as_image`'s — there is no condition that separates them — and I confirmed that. `71` is helped
by the ramp because its table top is misplaced, so the ramp partly cancels a constant error.

That is what sent this run to `71`'s table top, and that is the patch that landed: the top was 1.50 pt
too low because a table's gap is written as a **spacer paragraph**, and a paragraph can only add space.
A negative gap cannot be written, so the table just continues the flow. Charging the deficit to row 0 —
the one row whose position the flow decides — takes `71` 12.53 → **6.56** with 242 documents unchanged
and none worse.

I then tried the two together, expecting the repaired top to survive the ramp's removal. It does not:
`71` lands at 26.43, still worse than HEAD, and `03` and `406` are untouched. **Arm 3 is the answer to
"why not both", and it is a number, not an opinion.**

### What the next run should not re-derive

* The rung cannot be removed while `03_stamp_vertical_90deg` and `406_passport_mrz_page` depend on it.
  Fix those two first; they are the price of two CLEAN documents.
* `measure1.py` and `p2w.py` disagree on `price-list-2col-dense-right-aligned` — 2.50 vs 6.67 — because
  `ConvertAll` passes an `OcrHook` and `ConvertOne` passes `null`. **The table is right; distrust
  `measure1.py` for a scored number.** Recorded in `FINDINGS/08DEC-TABLE-TOP-NEGATIVE-GAP-IS-ROW-0S-TO-PAY-fixer.md` §4.
* **The two blockers are not table-top deficits.** Instrumented after the patch landed:
  `03_stamp_vertical_90deg` takes the POSITIVE spacer path on both its tables (`spacerTw` 165 and 204)
  and measures **22.32 → 22.32**, unchanged to the digit. Same for `406_passport_mrz_page` (677, 122)
  and `10_stamp_as_image` (231). Their dependence on the rung is a different defect; on `03` it is
  ~8 pt at the foot of a 16-row table whose spacer (10.2 pt) is computed for a table that follows a
  table. **That spacer is the cheapest route to the two CLEAN documents arm 2 already produces.**
* `bash tools/p2w-bench/txt-gate/regress-txt-gate.sh` fails on `62_two_col_newsletter_pull_quote` and
  `magazine-2col-pullquote-spanning`. That is **not** this change: its `baseline.json` is from 6 Dec and
  `eeab1df6e` (7 Dec, *"magazine-2col now passes t16"*) moved the `.txt` engine after it. The baseline
  needs re-recording.

### The run before this one said

>
>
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
| Measured | **57 min ago** |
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
| Slot window | 20:54 → 21:17 · 22 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 114 |
| Longest silence | **7.8 min** — from 21:03:54, after `p2w.py: scoring 041122-Account_Opening_Form (12 in this pass)` |
| Silences over 2 min | 2 |
| Time with no tool call | **10 min of 22 = 48%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **2 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **16 min** | `#################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.08 | -51.74 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |
| `71_invoice_space_aligned_no_rules` | 26.88 | 6.56 | -20.32 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 277 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
