# P2W Fixer - Run Report

**12 Dec 2026 · slot 22:31 → running IST · 37 min**

## Which stage, and the two numbers that decide it

**STAGE A.** Both refusal counts are above zero, so no other row may be taken and `[page-count]` is
the only kind.

| | refused (page count) | pass every check offered |
|:--|--:|--:|
| **Google (primary)** | **20** of 244 | **13** |
| **LibreOffice (secondary)** | **7** of 244 | **66** |

Both read on engine `30b5fab92ee3657c`, the engine in the tree, with 244 of 244 documents measured on
both legs (`gverify.py --report`, `gverify.py --matrix`, `pagecount.py`: Google refused 20, LibreOffice
refused 7, refused by both 4, Google-only 16). The LibreOffice pass count is over the 224 documents
both renderers scored; it is the secondary gate and is never quoted alone.

## Rows closed, attempts, and on which row

**Rows closed: 0. Attempts: 1.** The row is `page-count:390_wide_data_appendix` - row 236 in
`pending.py`'s order, the first page-count row with zero attempts - now 1 of 5 via `skip.py --attempt`.

**Patches in hand: one, built and measured, reverted. Nothing landed.** The tree is
`30b5fab92ee3657c`, unchanged, and rebuilt from it after the revert.

The patch clamped a positioning gap after a table so the line stayed on the sheet under the writer's
own Google height model (`flowTw + cellGrowTw + beforeTw + lineTw <= budgetTw`). It builds; it does
not fire, because `ctx.cellGrowTw` is zero at that paragraph - the page is already an auto page and
the rewrite zeroes it at `DocxWriter.java:2181`. Measured, not reasoned: the emitted gap is still
`w:before="5153"`, byte for byte HEAD's.

What the attempt established is in `FINDINGS/PAGECOUNT-390-THE-SURPLUS-SHEET-CARRIES-THE-TWO-FOOTNOTES-12DEC-fixer.md`:
the surplus sheet carries the page's last two lines at the source's own y, page 1 is 60 percent full
(lowest ink 360.4 pt of 595.3), and the cell hairline `w:before="202" w:line="7" w:lineRule="exact"`
on 19 rows is what lays Google's table about 73 pt below the model and pushes a 257.65 pt positioning
gap past the foot.

## What remains

- Stage A unchanged: **20 Google refusals, 7 LibreOffice refusals.** This run did not lower either.
- 17 of the 20 Google refusals are **+1 page and 16 of those are one-page sources**; 3 are large drift
  (`041122-Account_Opening_Form` 9->14, `Account_Opening_Form_Fillable_filled` 9->14,
  `Prakashan_Print_Fidelity_Handbook` 10->19).
- Five arms on this class are now measured and refuted: the document-wide auto box, the page-scoped
  auto box, the cell line box, the pitch-in-`w:line` construct, and this run's after-table gap clamp.
- One temporary Google Doc from the live measurement is left in the corpus folder -
  `gv_390_wide_data_appendix` - not deleted, because OWNERSHIP 5 forbids deleting a file in the
  user's Drive.



## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 39 documents |
| 3 or more | 140 documents |

## Progress

| Check-instances passing | **8946** of 9749 (91.8%) on 224 documents |
| Check-instances still failing | **803** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 10.8 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.01%** — mean 6.71 → 14.64 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **224** re-measured on this engine - **0** of the 224 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **20** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:08 | **reverted** | None/None |  |

## Why nothing moved, in this run's own words

> The refusal count did not move because the one row this run was given - `page-count:390_wide_data_appendix`, the first page-count row with zero attempts - was measured end to end, live through Drive, and the arm its own guidance points at cannot reach it.
>
> 1. **What the surplus sheet carries, measured not inferred.** The document was put through Drive
>    (upload -> `GOOGLEDRIVE_CREATE_FILE` as `application/vnd.google-apps.document` -> export PDF).
>    Google draws 2 pages. Page 2 carries 188 characters: the page's last two lines, `Units: ...` and
>    `Below detection limit ...`, at y 544.7 and 556.7 - exactly the source's own y. Page 1's lowest
>    ink is 360.4 pt of a 595.3 pt sheet. **The sheet is 60 percent full and the document is refused
>    anyway**, so this is not a page that overflows by a hair and it is not a footer, a trailing empty
>    paragraph or a stray break.
>
> 2. **The mechanism, in the writer's own numbers.** `-Dp2w.debugBudget=1` gives
>    `written=11227 flow=11227 extra=727 pinned=1311 cellGrow=2280 budget=11904`. The model ends the
>    page at 561.35 pt and is right. Every cell paragraph is `w:before="202" w:line="7"
>    w:lineRule="exact"`; LibreOffice honours `exact` and the row holds at its `w:trHeight
>    w:val="260" hRule="atLeast"`, Google does not implement `exact` and charges its own line box on
>    top of `before`, so 19 rows lay about 73 pt lower and the 257.65 pt positioning gap after the
>    table - spent in full because `inFootBand()` is true - runs past the foot of the sheet.
>
> 3. **The arm, built and measured, and why it cannot fire.** The row's guidance says the next arm is
>    to correct the height the page is judged against, not to rewrite the page. The patch: in
>    `flowFromBox`'s `afterTablePt` branch, clamp the positioning gap so
>    `flowTw + cellGrowTw + beforeTw + lineTw <= budgetTw`. It compiles and builds. It does not fire:
>    the emitted gap is still `w:before="5153"`, byte for byte HEAD's, because `ctx.cellGrowTw` is
>    zero at that paragraph - the page is already an auto page and the rewrite zeroes `cellGrowTw` at
>    `DocxWriter.java:2181` before writing it again. The 2280 twips belong to the first, measuring
>    pass and are gone by placement time. Reverted and rebuilt; the tree is exactly as measured.
>
> No engine change was committed, and that was verified rather than assumed: the verdict is stamped
> per engine, so any engine commit resets all 244 Google verdicts to unmeasured at once, and
> OWNERSHIP 4b forbids landing a change that leaves the tree unmeasured. The tree is left exactly as
> it was measured: 244 of 244 on `30b5fab92ee3657c`.
>
> The finding is written up in
> `FINDINGS/PAGECOUNT-390-THE-SURPLUS-SHEET-CARRIES-THE-TWO-FOOTNOTES-12DEC-fixer.md`, including the
> one arm this leaves - carry the Google cell excess across the page rewrite in a field that `:2181`
> does not reset - so the next run does not have to find it again.

## The txt

| | |
|:--|:--|
| Measured | **10.8 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 22:31 → running · 37 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 37 |
| Longest silence | **7.0 min** — from 22:55:31, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **12 min of 15 = 82%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `#########` |
| build - compiling the engine | **2 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `##########` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 241 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
