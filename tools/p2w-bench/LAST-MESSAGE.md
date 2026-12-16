# P2W Fixer - Run Report

**16 Dec 2026 · slot 06:02 → 07:04 IST · 1h 01m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 47 documents |
| 3 or more | 128 documents |

## Progress

| Check-instances passing | **9452** of 10226 (92.4%) on 235 documents |
| Check-instances still failing | **774** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - .txt age: measured 9.3 h ago vs nothing re-measures it on a schedule; gate snapshot: taken 2026-12-07 17:06 (206 h ago) vs the gate is answering with a snapshot older than two days; subagents: 2 deployed vs no FINDINGS filename carries pageA-07, pageB-04 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.34%** — mean 6.71 → 13.92 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **235** re-measured on this engine - **0** of the 235 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **9** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:02 | **reverted** | None/None |  |

## Why nothing moved, in this run's own words

> Stage A: the only legal row is [page-count], and I took the six single-sheet Google refusals.
>
> Nothing moved because the construct that fixes two of them cannot be aimed at them from inside the
> writer. Four arms were built and measured on Drive this run, control first in the same session:
>
> 1. Undoing foldTopGapIntoMargin (w:top=0, the gap restored as the first paragraph's w:before).
>    Hypothesis: Google suppresses space-before at the top of a page, so the fold trades a free gap for
>    a charged margin. MEASURED 0 of 6 cleared. Google charges it either way. That also closes the
>    "build the smaller top margin" arm the previous finding's §5 asked for: the smaller margin only
>    works because it is less room, and less room moves ink.
>
> 2. The judged-overrun shave: pay (writtenTw + googleExtraTwSeen) - pageBudgetTw out of the last
>    top-level footer-scale w:before that can hold the whole of it. MEASURED price-list-right-aligned-
>    amounts 2 -> 1 and 300_prescription_rx 2 -> 1. The construct is real; it is the relay's construct
>    reached from the engine instead of by hand.
>
> 3. It could not be scoped. On 244 bodies the same gate changed 47 documents and only 3 of them were
>    refusals, moving ink by up to 9409 tw on 44 clean ones. The reason is a fact about the instrument:
>    the AUTOPAGE line's "google = exact + extra" identity holds on the nine refusals and fails
>    everywhere else - 305_vaccination_certificate reports 17474 against a 16836 sheet and renders ONE
>    page, 361_product_catalogue_grid 21650 and one page, 62_two_col_newsletter_pull_quote 23196 and one
>    page. googleExtraTwSeen over-counts by up to 6360 tw, so any gate written on the judged height
>    crossing the sheet fires on pages that are not broken. Three narrowings were measured and each
>    failed: a near-full-slack guard took 47 to 42, a one-line-excess floor removed two documents but
>    not 62, and a column exclusion (hasColumnBands) removes 62 AND price-list, which is the only
>    document the arm clears.
>
> 4. The pixel-safe form through shaveLastBodyGap shrank the blast radius to 7 of 244, cleared price-
>    list 2 -> 1 and held every other page count - and regress.py still refused it, because
>    62_two_col_newsletter_pull_quote went 0 -> 1 failing checks (its gap is a column gap) and
>    11_stamp_with_signature_image went 5 -> 6 until the flowTw/writtenTw bookkeeping was removed.
>
> So the answer to "why did nothing move" is: the engine can now produce the bytes that clear two
> refusals, and it cannot tell which pages need them. The three documents in (3) are the calibration set
> for the number that would let it.

## The txt

| | |
|:--|:--|
| Measured | **9.3 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pageA-07` | does the source PDF last-ink y predict the Google pa | 07:03 | - | - |
| `pageB-04` | which line-box constructs make googleExtraTw over-co | 07:03 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 06:02 → 07:04 · 1h 01m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 79 |
| Longest silence | **20.0 min** — from 06:19:20, after `last-body-gap judged shave: price-list 2->1 on Google, 6 others unchan` |
| Silences over 2 min | 5 |
| Time with no tool call | **50 min of 61 = 81%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **9 min** | `###` |
| build - compiling the engine | **11 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **36 min** | `##############` |
| other - not attributed to a tool | **3 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `arm: AUTOSLACK gated on the judged overrun (written+extra>budget), not extra>budget`
- `last-body-gap judged shave: price-list 2->1 on Google, 6 others unchanged; stamping verdicts`
- `fixer released (forced)`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 209 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 9, LibreOffice refused 0 - read live off gverify.py --report on engine 7cef7b3b4a2da27c, 244 of 244 measured. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## What was tried, and what it measured

Every page count below is a live Google Docs render taken **this run** through `gpage.py`, control and
arm each under their own Drive name with the asset's `docx_content_sha256` recorded, and each arm
published as a release so the count is attributable to the bytes that produced it.

| arm | evidence | outcome |
|:--|:--|:--|
| control, tree build of the six single-sheet refusals | `p2w-unfold-ctl-16dec-fixer` | 2 / 2 / 2 / 2 / 2 / 2 - reproduces the store's nine refusals |
| undo `foldTopGapIntoMargin` (`w:top`=0, gap back on paragraph 1) | `p2w-unfold-arm-16dec-fixer` | **0 of 6 cleared** - the fold is not the cause |
| judged-overrun shave, `shaveGapThatCanPay` | `p2w-judged-16dec-fixer` | **`price-list-right-aligned-amounts` 2 -> 1, `300_prescription_rx` 2 -> 1** |
| `330_cad_drawing_sheet` dose sweep | `p2w-caddose-16dec-fixer` | 1000 -> 2, 1500 -> 2, **1900 -> 1**; its model reports 608 |
| same payment through `shaveLastBodyGap` | `p2w-lastgap-ctl-16dec-fixer`, `p2w-lastgap-arm-16dec-fixer` | `price-list` 2 -> 1, six others' page counts held - **refused by `regress.py`** |
| `!ctx.inColumn` on both `googleExtraTw` charge sites | engine `df613ed43f1a90a6`, `grestamp.py --prove` | **5 documents changed, every one a column document, 0 of them refusals** - correct, and it buys no page count |

**Patches in hand: 0. Landed: 0.** The engine is reverted to `7cef7b3b4a2da27c`, the corpus is
rebuilt on it, `benchmarks/gverify/` and `benchmarks/gverify-lo/` are restored to HEAD so the store
describes the engine in the tree, and `regress.py --check` reads **PASS** on the full corpus.

**Stage and the two numbers that decide it:** Stage A. **Google refused 9 of 244, LibreOffice refused
0 of 244.** Google clean **13** of 244; LibreOffice clean **68** of the 235 pairs both renderers were
measured on. Google is primary and it is the 13 that decides.

**Rows closed: 0.** Attempts recorded: 5 arms. `page-count:price-list-right-aligned-amounts`,
`page-count:330_cad_drawing_sheet`, `page-count:itr-computation-with-slab-table` and
`page-count:361_product_catalogue_grid` each +1; `00_page_count` recorded twice as `reverted`.

**Two agents, and the fact they produced.** The source PDF's last-ink y does **not** predict the
Google break - every threshold on it scores 9 of 12, the same as the constant answer, and so do
`writtenTw` and `exact+extra` (`FINDINGS/LASTINK-PREDICTOR-16DEC-agent.md`). The excess is
construct-dependent, not height-dependent: the two largest per-line excesses in the sample are both
ONE page in Google. `FINDINGS/THE-IN-COLUMN-CHARGE-IS-THE-OVERCOUNT-16DEC-agent.md` names the
construct - both charge sites can fire on a cell of the fixed-geometry columns table, whose height is
declared `hRule="exact"`, and the file's own comment at `:1831-1839` forbids that charge in the
page-break test for exactly the failure this run measured from the other side.

**What remains:** the nine Google refusals. Two of them now have a construct that clears them, and the
in-column fix is the one change that could make that construct aimable - the document that refused it,
`62_two_col_newsletter_pull_quote`, is a column document. That combination was built and the slot ran
out of memory before it was measured; nothing about it is claimed.

**Documents made worse: 0.** Nothing deleted. The five releases this run published are evidence and
stay.

**How long the run took:** claimed 06:02 IST, released 07:03 - **61 minutes**, the number `round.py --release-fixer` printed.
