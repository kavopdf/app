# P2W Fixer - Run Report

**09 Dec 2026 · slot 14:55 → running IST · 1h 12m**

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
| Self-check | **every field agrees with its second source** |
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

## Why nothing moved, in this run's own words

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

### The run before this one said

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

Accounts share 12% of their significant words - a different account (the cut is 50%).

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
| Slot window | 14:55 → running · 1h 12m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 425 |
| Longest silence | **15.0 min** — from 15:26:30, after `corpus-slice: 16 of 16 converted` |
| Silences over 2 min | 4 |
| Time with no tool call | **31 min of 70 = 44%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **8 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **57 min** | `##################` |
| other - not attributed to a tool | **3 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `scoped pitch-in-line landed: 3/3 Google page counts recovered, running full corpus regression`
- `pitch-in-line scoped to non-first lines of overrunning pages; verifying Google + corpus`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 20.07 | -61.57 | page count did not match |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 302 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## What this run did, in numbers

| | |
|:--|:--|
| Patches in hand at start | **0** |
| Patches landed | **0** — the one patch built this run was reverted after its measurement |
| Attempts made | **1**, on `defect-group:page-count` (1 of 6 used) |
| Rows closed | **0** — no attempt landed, and one attempt is not proof that a row cannot close |
| Rows skipped | **0** |
| Pending rows remaining | **302** — 52 patchable, 224 blocked on a Google page-count measurement, 26 with no verdict |
| Documents moved | **0** — the tree is byte-identical to the engine it started on (`c0113d357b6d8add`) |
| docx on the Google leg, this run | **0 of 244** pass every check, with **190 refused** on page count — unchanged |
| Documents that BECAME clean this run | **0 docx** and **0 txt** — nothing landed |
| Structure | **244** documents measured, **28** failing a structural check — unchanged |
| share5 vs RANKING-BASELINE.csv | **82 down, 38 up, 123 unchanged** of 243 compared; share5 ≤ 1.0 on **147** now against **130** on the 15 Nov baseline |
| Slot window | 14:55 → 16:11 IST, **1h 16m** |

### The one attempt, and what it proved

`pitch-in-line`, scoped per page and gated on a predicted Google height. Built, 244/244 converted,
measured on both legs.

* **Google recovered 3 of 3** text-flow documents: `19_hanging_indent_txtpos` 2→1 page 41/42,
  `16_right_aligned_amounts_txtpos` 2→1 page 41/42, `mobile-bill` 2→1 page 45/47.
* **The LibreOffice leg fell 147 → 46** of 243 on the complete corpus.
* Cause: `w:line` exact with a tall box places the glyph at the bottom of the box, so every
  converted line moves down by the gap that left `w:before`. `before + line` is preserved; the
  baseline is not. Excluding the page's first line still measured 46 — the cost is per line.
* Reverted. Written up in `FINDINGS/09DEC-PITCH-IN-LINE-SCOPED-STILL-PAYS-THE-PIXEL-LEG-fixer.md`.
