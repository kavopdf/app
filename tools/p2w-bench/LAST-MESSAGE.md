# P2W Fixer - Run Report

**09 Dec 2026 · slot 16:58 → running IST · 20 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **4** documents - one class fix finishes each outright |
| 2 checks from clean | 4 documents |
| 3 or more | 46 documents |

## Progress

| Check-instances passing | **2065** of 2322 (88.9%) on 54 documents |
| Check-instances still failing | **257** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - run window: RUN.json says this run began at 16:58 vs TIMELINE.jsonl records the claim at 16:22, so the window was reset and the duration is short |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **75** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+38.99%** — mean 6.71 → 4.10 |
| Regressions | **35** (a rise over 0.05 on share5) — salary-slip-factory-wages, 41_coloured_headings_white_bg, 365_recipe_card |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **0** of the **54** re-measured on this engine - **0** of the 54 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 27 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **190** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **48** — improved, not fixed |
| Classes solved | 0 of 27 clear — 27 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |
| Committed | **10** files in 1 commit(s) from `120a1b5` — ...AGE-COUNT-google-line-excess-budget-09DEC.patch, ...GE-COUNT-IT-DOES-NOT-SCALE-GOOGLES-BOX-agent.md, ATTEMPTS.json, LAST-MESSAGE.md, REPORT.md, ROUND.json, RUN-LOG.md, RUN.json, TIMELINE.jsonl, TRACE.md |

## Why nothing moved, in this run's own words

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
>     71_invoice_space_aligned_no_rules   1 -> 2 pages, still refused
>     41_coloured_headings_white_bg       1 -> 2 pages, still refused
>     041122-Account_Opening_Form         9 -> 19 pages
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

### The run before this one said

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

Accounts share 18% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **3 min ago** |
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
| Slot window | 16:58 → running · 20 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 105 |
| Longest silence | **5.4 min** — from 17:06:20, after `p2w.py: scoring Account_Opening_Form_Fillabl (4 in this pass)` |
| Silences over 2 min | 3 |
| Time with no tool call | **10 min of 18 = 57%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `###` |
| build - compiling the engine | **4 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **13 min** | `###############` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 20.07 | -61.57 | page count did not match |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 304 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## What this run did, in numbers

| | |
|---|---|
| Patches in hand at the start | **1** — the 08 Dec hairline direction, unbuilt |
| Patches built and measured this run | **1** — `patches/PAGE-COUNT-google-line-excess-budget-09DEC.patch` |
| Patches that landed | **0** — refuted in Google, reverted; kept as a refuted reference |
| Rows closed | **0** |
| Attempts made | **1** — attempt 2 of 6 on `defect-group:page-count` |
| Rows skipped | **0** — no row was skipped this run |
| Rows still pending | **305** — of which **224** blocked on a page-count refusal and **52** closeable by a patch |
| Documents moved (proxy) | **0** |
| Documents moved (Google) | **0** |
| Structure | **28** documents failing at least one check, **244** measured |
| share5 against `RANKING-BASELINE.csv` | **112** of 243 documents differ from the 15 Nov baseline — all inherited, **0** moved this run; mean 6.71 → 4.10 |
| `.docx` became clean, Google | **0** — and **190** documents are refused on page count, the number this run was told to move |
| `.txt` became clean | **0** — the .txt half is unchanged (233 clean / 11 failing) |
| Slot window | **16:58 → 17:24 IST · 26 min** |

## The verdict on the one idea

**Squeeze the declared page height with Google's 1.18 em box — REFUTED.** It is clean on the
LibreOffice proxy and wrong in Google on all three documents measured, one of them badly
(9 pages → 19). The squeeze scales `w:before`; Google lays its own line box and never reads it, so
the height that overflows is not the height the squeeze can shorten. The patch stays in
`patches/` marked refuted, and the reasoning is in
`FINDINGS/09DEC-SQUEEZE-CANNOT-FIX-GOOGLE-PAGE-COUNT-IT-DOES-NOT-SCALE-GOOGLES-BOX-agent.md`.

**Refusals did not move: 190 before, 190 after.** The work that was asked for is not done, and the
honest statement is that this run narrowed the page-count problem rather than solved it: two of the
three candidate mechanisms are now measured and excluded (`pitch-in-line` costs the pixel leg 147 →
46; squeeze cannot scale Google's box). The third — declaring the box Google lays, with a guard that
lets `fitPage` take the overrun before `anchorBox` does — is unbuilt and is the next attempt.
