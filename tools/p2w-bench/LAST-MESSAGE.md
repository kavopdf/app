# P2W fixer - 09 Dec 2026, slot 19:59 -> running IST

**No document became clean this run. Refusals are still above zero, so this run was a
`[page-count]` run and nothing else. One patch was in hand; it flipped no check, so it was not
landed, and the tree went back to HEAD with `regress.py --check` PASS.**

## Patches in hand, and which one landed

| | |
|:--|:--|
| Patches in hand | **1** - relocate the page's shape-carrier paragraph from the end of the page to after its first paragraph |
| Landed | **0** |
| Built and measured in Google | **yes** - 3 refused documents, real Drive round-trip each |
| What it measured | `401_trifold_brochure` moved **21 images from sheet 2 to sheet 1**; `353_admit_card` and `36_embedded_subset_font` unchanged; **0 checks flipped, all three still 2 pages** |
| Why it did not land | it improves fidelity and closes no row; landing it would need a full-corpus ratchet on a change that no document's verdict rewards |

## Rows

| | |
|:--|:--|
| Rows closed | **0** |
| Attempts made | **1** - `defect-group:page-count`, attempt 4 of 6, recorded in ATTEMPTS.json |
| Rows skipped | **0** |
| Rows remaining | **283** pending (73 closeable by a patch, 184 blocked on a Google measurement, 27 with no verdict) |
| Documents that moved | **0** |

## The refusals - the number the user asked for

| | |
|:--|:--|
| **Refused, Google, engine in the tree** | **56** documents carry `page_count_refused` on `0ef903d28c9bf6dd` |
| **.docx documents that became CLEAN this run** | **0** |
| **.txt documents that became CLEAN this run** | **0** |
| .txt clean, unchanged by this run | **233** of 244 |
| Refused, whole store | **152** documents - 96 of them stamped on an older engine and not yet re-measured on this one |

What the 56 are: **55 of 56 are a one-page document that Google renders as two**, and **all 56
extra sheets carry exactly one drawing** - it is one object pushed onto a sheet of its own, not a
reflow. The 56th is `041122-Account_Opening_Form`, 9 pages rendering as 17 with 16 708 extra chars,
a different defect wearing the same status.

Two causes are named and neither is fixed. (1) `budgetTw` is the whole page height while
`foldTopGapIntoMargin` moves the first paragraph's `w:before` into `w:pgMar w:top` after the page is
written without taking it back off the budget - 350 twips on `353_admit_card`, 944 on
`36_embedded_subset_font`, so the guard permits content up to 47 pt past the paper's bottom edge.
That is arithmetic from the code, not a measurement. (2) `353_admit_card`'s Google-safe auto-page
rewrite lands 4 twips over budget, so the squeeze ladder discards it and emits the layout Google
refuses; keeping it is not sufficient either, because `36`, `320` and `07` keep it and still
render two pages.

Two patches already written down are **refuted** by this run's counts: `<wp:inline>` appears in
**0 of the 56** refused `.docx`, and no anchored object hangs off the page - the closest of the
26+70+11 anchors checked sits **310 EMU inside** the page box.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **6** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **14** documents - one class fix finishes each outright |
| 2 checks from clean | 8 documents |
| 3 or more | 38 documents |

## Progress

| Check-instances passing | **2641** of 2867 (92.1%) on 66 documents |
| Check-instances still failing | **226** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **6** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 6 were scored on the full 47-check set; the other 6 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **75** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+38.99%** — mean 6.71 → 4.10 |
| Regressions | **35** (a rise over 0.05 on share5) — salary-slip-factory-wages, 41_coloured_headings_white_bg, 365_recipe_card |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **6** of the **66** re-measured on this engine - **26** of the 92 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 26 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 27 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **152** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **48** — improved, not fixed |
| Classes solved | 0 of 29 clear — 29 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> Refusals read 56 on the engine in the tree, so HARD RULE 0 made this a `[page-count]` run and
> nothing else. One change was built and measured in Google; it flipped no check, so it was not
> landed, and the tree went back to HEAD (`regress.py --check` PASS).
>
> What the 56 are: 55 of them are a one-page document that Google renders as two, and every one of
> the 56 extra sheets carries exactly ONE drawing. It is not a reflow - it is one object pushed onto
> a sheet of its own.
>
> Three things were measured and two of them refute a patch that is already written down:
>
> * `FINDINGS/00_page-count-350-INLINE-PICTURE-CARRIES-THE-LINE` charges `<wp:inline>`. Counted on
>   all 56 refused `.docx`: zero contain `<wp:inline`. That patch cannot close this class.
> * "An anchor hangs off the paper" is false: on the 26+70+11 anchors of three refused documents the
>   closest object sits 310 EMU INSIDE the page box.
> * The carrier paragraph holding every anchored shape was appended at the end of the page, so a full
>   page pushed it - and everything anchored in it - onto sheet 2. Relocating it after the page's
>   first paragraph moved 21 images back onto sheet 1 of `401_trifold_brochure`. Both sheets still
>   exist, 353 and 36 were unchanged, and no check flipped on any of the three. A change that
>   improves fidelity and closes no row is a finding, not a fix, so it is not landed.
>
> Two causes are left named and not fixed:
>
> 1. `budgetTw` is the WHOLE page height, and `foldTopGapIntoMargin` moves the first paragraph's
>    `w:before` into `w:pgMar w:top` after the page is written without taking it back off the budget
>    (350 twips on 353_admit_card, 944 on 36_embedded_subset_font). The guard therefore permits
>    content `before` twips past the paper's bottom edge - 47 pt on 36, which is the one or two lines
>    the extra sheet holds. Arithmetic from the code, not yet a measurement: the test threw under
>    `-Dp2w.fitreserve` and the probe that followed scored the previous `.docx`, so it is not claimed.
> 2. `353_admit_card`'s Google-safe auto-page rewrite lands at 16 840 twips against a 16 836 budget -
>    four twips over - so the squeeze ladder discards it and emits the 15 841 layout Google refuses.
>    Four twips is the whole of that document's defect. But keeping the rewrite is not enough either:
>    36, 320 and 07 keep it and Google still answers with two pages.
>
> `041122-Account_Opening_Form` (9 pages -> 17, +16 708 chars) is a different defect wearing the same
> status and should be worked as its own row.

### The run before this one said

> The only work HARD RULE 0 permits while refusals are above zero is a `[page-count]` row, and
> refusals read 190 at the claim. This run took `defect-group:page-count` (19 items, attempt 2 of 6).
>
> The lever was the 08 Dec measurement that Google lays a 1.18 em line box whatever `w:line` says,
> so a page the writer measures as fitting renders as two sheets. I taught the existing EX-B page
> budget that excess and let its squeeze act on it. The LibreOffice leg came back clean - no
> document worse, the .txt half untouched - and the only gate refusal was a `w:before` rise on four
> documents that are all already `page_count_refused`.
>
> Google refuted it, measured on three of those documents through a real Drive round-trip:
>
> 71_invoice_space_aligned_no_rules   1 -> 2 pages, still refused
> 41_coloured_headings_white_bg       1 -> 2 pages, still refused
> 041122-Account_Opening_Form         9 -> 19 pages
>
> So the change was reverted. The reason is mechanical and it closes this direction: the squeeze
> scales `w:before` to bring the DECLARED height under the paper, but Google does not lay
> `w:before + w:line` - it lays its own 1.18 em box, which the squeeze never touches. The height
> that overflows is not the height the squeeze scales. A clean proxy and a broken page is exactly
> the trap HARD RULE 0 exists to catch, and here the proxy was clean and Google got worse.
>
> What is left, and the only direction the evidence supports, is the one the 08 Dec finding already
> named: DECLARE the box Google lays (`hairlinePt -> max(4, size * LINE_FACTOR)`, measured 36/42 ->
> 41/42 and page 2 -> 1 on 41_coloured_headings_white_bg), and build the guard that lets `fitPage`
> take the overrun before `anchorBox` does, so `marksheet-subject-left-marks-right` and
> `report-2col-table-spanning-both-columns` stop discharging their overflow as drawings. That guard
> is still unbuilt and is the next attempt.
>
>
>
>
> No patch was in hand, so this run spent its slot on the row that opens Google: the 190
> page-count refusals, which HARD RULE 0 makes the only work until they read zero.
>
> The lever is real and I measured it on the real renderer. `pitchinline` moves the whole pitch
> from `w:before` into `w:line`, and because Google does not implement `lineRule="exact"` it stops
> charging the gap on top of its own line height. Through a real Drive round-trip, three text-flow
> documents went from two pages and refused to one page and passing: 19_hanging_indent_txtpos
> 41/42, 16_right_aligned_amounts_txtpos 41/42, mobile-bill 45/47. That is the first Google page
> count this corpus has recovered in this run, and it reproduces the 08 Dec result exactly.
>
> Then I scoped it, because document-wide it costs the pixel leg (median -25.18, 08 Dec). The
> scoped build predicts Google's own height - GOOGLE_LINE_EM 1.18, the line box Google lays,
> accumulated per flow line against the hairline the engine wrote - and offers the transform only
> to a page whose written height plus that excess passes the paper. Pages that fit are untouched.
>
> It kept the Google win and still cost the pixels. Complete 244-document conversion: LibreOffice
> clean fell 147 to 46 of 243. The reason is not accumulation and not scoping: `w:line` with
> `lineRule="exact"` and a tall box places the glyph at the BOTTOM of the box, so moving the gap
> out of `w:before` moves every converted line down by that gap. `before + line` is preserved to
> the twip; the baseline is not. Excluding the page's first line, the only line whose baseline the
> engine models explicitly, still measured 46 - the cost is per line, not per page, which is why
> scoping cannot pay it down.
>
> So I reverted it. Nothing is committed except the measurement. That is the honest outcome: this
> line of attack is now closed at three scopes (document-wide, per-page, per-page-excluding-first-
> line), and the next run does not have to spend a slot discovering it again.
>
> The 110 refusals that are already pixel-clean need a construct that changes what GOOGLE lays
> while leaving the LIBREOFFICE baseline untouched. `w:line` cannot be that construct. The
> remaining candidate is the trailing block's `w:before` - the footer gap the 08 Dec finding
> measured at 5826 twips against a needed 1572 - because it moves one block instead of every line,
> so it cannot compound down the page.
>
>
> One patch was in hand and it works; it could not land, and the reason is not the patch.
>
> The patch removes the OCR paragraphs from a scanned page's .docx. Measured with a synthetic
> .ocr.json sidecar so ConvertAll's OCR hook actually fires: word/document.xml carries 3 <w:t> at HEAD
> and 0 with the change, and the 41-check LibreOffice suite goes 38/41 -> 41/41 on scan-receipt-07,
> hand-note-ruled-01 and hand-note-plain-02. share5 does not move at all (scan-tilted-08 is 0.23 with
> the OCR text in the docx and 0.23 without it), so the change cannot make a document worse on the
> metric the gate reads.
>
> The gate refuses it anyway, on four documents: scan-tilted-08 0.17 -> 0.23, scan-form-shadow-06
> 0.84 -> 0.90, hand-note-ruled-01 13.88 -> 14.23, scan-form-clean-05 1.06 -> 1.39. Those four numbers
> reproduce exactly with the patch REVERTED and the engine rebuilt from HEAD. So the committed
> RANKING.csv carries four rows that a build of this tree cannot write, and any run that re-measures
> the corpus is refused for regressions it did not cause. That is why this run landed no measurement
> and why the last several runs could not either.
>
> Ruled out, each by measurement: the OCR text (0.23 either way with a sidecar), the render cache (0.23
> on four fresh renders of four copies), and this patch (0.23 with it reverted). scan-tilted-08 reads
> 0.17 on seven of the last eight table commits and 0.23 on the two written by engine 8b03cf425af2.
>
> What landed instead is the finding, so the next run does not have to re-derive it.
>
>
>
> Accounts share 4% of their significant words - a different account (the cut is 50%).
>
> Accounts share 12% of their significant words - a different account (the cut is 50%).
>
> Accounts share 18% of their significant words - a different account (the cut is 50%).

Accounts share 17% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **1.8 h ago** |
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
| Slot window | 19:59 → running · 27 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 20 |
| Longest silence | **17.9 min** — from 20:03:55, after `corpus-slice: 1 of 1 converted` |
| Silences over 2 min | 2 |
| Time with no tool call | **22 min of 26 = 83%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `#####` |
| build - compiling the engine | **3 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **17 min** | `##############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 20.07 | -61.57 | page count did not match |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 283 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
