# Fixer report - 2026-12-16 02:51

```
# P2W Fixer - Run Report

**16 Dec 2026 · slot 02:51 → running IST · 26 min**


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
| **Self-check** | **1 disagreement(s)** - gate snapshot: taken 2026-12-07 17:06 (202 h ago) vs the gate is answering with a snapshot older than two days |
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
| 03:16 | **reverted** | 0/None | row-height hRule=exact on the ordinary table path (the trPr written after the cells are built), four builds. BLANKET: CLIPS content in LibreOffice on 4 of the 9 Google refusals - eq-matrix-05 695->642 chars, Fillable 51615->51568, 041122 51501->51486, Prakashan 23426->23404 - while every page count  |
| 03:20 | **reverted** | 0/None | row-height hRule=exact on the ordinary table path (DocxWriter, the trPr written after the cells are built), four builds. BLANKET: CLIPS content in LibreOffice on 4 of the 9 Google refusals - eq-matrix-05 695->642 chars, Fillable 51615->51568, 041122 51501->51486, Prakashan 23426->23404. NARROWED (no |

## Why nothing moved, in this run's own words

> The arm this run took is the one the repository named as next, twice, and it is now closed.
>
> `w:trHeight hRule="exact"` on the ordinary table row path. The 12 Dec finding called it "the only one
> left that can clear a Google refusal without moving a LibreOffice baseline", and it is right about the
> LibreOffice leg: narrowed to four row guards, all nine of the Google-refused documents render in
> LibreOffice with the same page count and the same characters, and every one of their .docx changed.
>
> Google refuses all nine anyway and makes three of them worse - 041122 12 -> 14, Fillable 12 -> 14,
> Prakashan 12 -> 19. The reason is not tuning. A `cantSplit` row that cannot fit its content inside the
> declared height is not clipped by Google, it is moved whole to the next page. `atLeast` let the row grow
> and kept the page; `exact` forbids the growth and the row is pushed. LibreOffice never needs the growth
> because its cell paragraphs are all `exact`, so its page count does not move - which is why this arm
> looks clean on the renderer the user does not open and is broken on the one they do.
>
> And the declaration itself is quantised in Google: it lays a declared height at
> `(round(pt/0.75)+1)*0.75`, always the bucket above the declaration. So no declaration reproduces a drawn
> pitch that is not a multiple of 0.75 pt. `atLeast` drifts Google, `exact` pushes Google, the rung costs
> LibreOffice half a point a row. There is no third value of `w:hRule`, and the family is closed rather
> than parked.
>
> Before that, the blanket form of the same construct was measured and it clips: page counts do not move in
> LibreOffice, so a page-count-only check would have passed it, and four of the nine lose characters -
> eq-matrix-05 695 -> 642, Fillable 51615 -> 51568, 041122 51501 -> 51486, Prakashan 23426 -> 23404. That
> is the check this run added to its own instrument before it trusted anything: character counts off the
> LibreOffice render, not page counts.

### The run before this one said

> Three arms were built, converted across the whole corpus, measured before and after, and refused by
> regress.py. Each one was refused for the same reason, and that reason is the finding.
>
> 1. THE AUTOSLACK ARM. The guard at DocxWriter.java:2665 compared googleExtraTwSeen - a per-line sum,
> 2751 tw on 300_prescription_rx - against pageBudgetTw, the sheet height, 16836 tw. No page with
> fewer than ~213 flow lines can satisfy it, so the arm written for single-sheet pages was dead.
> Opened, it works: nine Google renders through Drive, 300_prescription_rx 2 -> 1 and
> price-list-right-aligned-amounts 2 -> 1, and 300's signature moved from y 778.9 to 711.0 against
> the source's 699.8. It also takes the three multi-sheet documents the wrong way, 041122 12 -> 14,
> Fillable 12 -> 14, Prakashan 12 -> 19. Narrowed to result.pages.size() == 1 the three multi-sheet
> documents come out byte-identical, but the arm still changes 20 of 244 docx and 8 of those rise on
> the LibreOffice share@5 leg - 302_radiology 0.00 -> 6.08, 374_org_chart 5.47 -> 15.16. It cannot
> be narrowed further: slack, extra and want all overlap between the 2 that clear and the 8 that
> worsen, so there is no threshold that is both general and safe.
>
> 2. THE AUTO-FLOOR UNITS ARM. spacing() floors w:line to beforeTw + lineTw and emits it with
> lineRule="auto", where the value is a 240ths-of-a-line multiple, not twips. On 300_prescription_rx
> that asked for 1.99 lines of a 26 pt face - 60.5 pt for a 23.85 pt pitch, 37 pt of the document's
> 79 pt overrun. Corrected to 240*(before+line)/box, it changes 77 of 244 docx and scores 36 better
> and 14 worse, with 46_chart_coloured_labels_body_text going 7.30 -> 57.66. The bug is real; the
> correction collapses the line where pitch/box is extreme, and the floor's honest answer there is
> the font's own line height.
>
> 3. THE PATTERN. Every arm that MOVES a page pays on the LibreOffice leg. So the three construct fixes
> found in section 4 of the finding are the shape that does not: a table column sized to the drawn
> text width with 1 pt of slack so the cell wraps in Google only (10.4 pt), two paragraphs holding a
> single space that emit a line in Google and none in LibreOffice (22 pt), and the units bug above,
> narrowed (37 pt). Applied together on the emitted .docx they take 300_prescription_rx from 2 pages
> to 1 through Drive, ink bottom 812.6 of 841.9, all 54 text lines within 10 pt of the source. None
> of the three moves a page, so none carries the cost that refused all three engine arms.
>
> That is why nothing landed: the two engine changes that could be built this run were trades, and the
> change that is not a trade was not built.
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
>
>
>
>
>
>
>
>
> A `w:before` shave is the only payer measured to move the Google page count on this class, and it
> costs the ink.
>
> Six of the nine Google refusals clear to their source page count with it — `script-devanagari-heavy-08`
> and `price-list-right-aligned-amounts` at 20 pt, `300_prescription_rx` and `330_cad_drawing_sheet` at
> 120 pt, `itr-computation-with-slab-table` and `eq-matrix-05` at 240 pt — and the three multi-sheet
> documents each lose exactly one surplus sheet, 12 → 11, and plateau there. Every one of those numbers
> is a Drive render taken this run with a unique tag per arm.
>
> Then the pixel leg: `measure_doc` head against arm on the same source gives share5 **1.69 → 47.36** on
> `script-devanagari-heavy-08`, **23.67 → 38.79** on `eq-matrix-05`, **7.08 → 12.94** on
> `330_cad_drawing_sheet`, **4.76 → 6.74** on `300_prescription_rx`, **2.08 → 4.53** on
> `price-list-right-aligned-amounts` — five of six worse, one 28x worse. The page count is bought with
> the placement, and OWNERSHIP §5 forbids that.
>
> It also cannot be scoped. `writtenTw` and `pageBudgetTw` were read off the engine for all 244
> documents this run: 52 sit within 500 tw of their budget and 45 of them are not refused, and seven
> clean documents sit nearer the paper than four of the refused ones. No headroom threshold separates a
> page Google breaks from one it does not, so any automatic dose would shave 45 documents that are
> correct today.
>
> Three arms died on the same controlled harness: stripping all 36 `wp:anchor` drawings from
> `eq-matrix-05` still renders 2 pages, `w:pgMar w:top` 82.5 → 0 still renders 2, and shaves of 30, 60
> and 150 pt still render 2.
>
> What landed is the measurement, not the fix: the finding, `SPILL-DOSE.json` (the dose table as data),
> and attempt 6 on `page-count:eq-matrix-05`. The stale `Google refused 15, LibreOffice refused 6` in
> `HANDOFF.md` and `HANDOFF.json` was corrected to the live 9 and 0 — it was written on 14 Dec and no
> tool had produced it since.
>
>
>
> Accounts share 3% of their significant words - a different account (the cut is 50%).
>
> Accounts share 21% of their significant words - a different account (the cut is 50%).

Accounts share 15% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **5.5 h ago** |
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
| Slot window | 02:51 → running · 26 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 46 |
| Longest silence | **6.7 min** — from 03:01:50, after `reading cell/row construct findings; picked the trHeight arm` |
| Silences over 2 min | 4 |
| Time with no tool call | **15 min of 25 = 61%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `####` |
| build - compiling the engine | **10 min** | `#########` |
| fix - diagnose and change the engine | **2 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `######` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 212 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 9, LibreOffice refused 0 - read live off gverify.py --report on engine 7cef7b3b4a2da27c, 244 of 244 measured. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
