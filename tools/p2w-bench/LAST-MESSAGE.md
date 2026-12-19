# P2W Fixer - Run Report

**19 Dec 2026 · slot 06:16 → 07:03 IST · 46 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **49** documents - one class fix finishes each outright |
| 2 checks from clean | 44 documents |
| 3 or more | 135 documents |

## Progress

| Check-instances passing | **9693** of 10498 (92.3%) on 241 documents |
| Check-instances still failing | **805** |
| Kept attempts vs documents clean | **14** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - .txt age: measured 15.7 h ago vs nothing re-measures it on a schedule; gverify engines: 1 engine over the 24 row(s) that are not this tree's document vs 220 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it |
| Document-moves this run | **0** — 5 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.56%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **241** re-measured on this engine - **0** of the 241 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **3** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:041122-Account_Opening_Form` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 06:24 | **reverted** | 0/244 | PAGE-FIT ARMS, all docx-level, all measured through Google (probe-docx.sh). Baseline reproduced: 041122 12 pages vs source 9. (1) MARGIN-DROP alone (the 37 duplicated 1 pt right-margin paragraphs, 7 c |
| 06:30 | **reverted** | 0/244 | ENGINE IMPLEMENTATION of the page fit (fitPageTables post-pass: split the body at page breaks, sum laidTw over tables and before+line over paragraphs against a 16398 tw budget, shave the slack rows). |
| 06:30 | **reverted** | 0/244 | TWIN REPRODUCTION of the docx recipe, run automatically (19DEC-pagefit.py) on Account_Opening_Form_Fillable_filled: margin drop 37 paras, 93 rows diffused, 2651 tw shaved over the segments whose table |
| 07:00 | **lead** | 1/None | LAST-SHEET SPACER FLOOR (not landed: the docx table is not measured on this engine). A page must leave 240 tw (12 pt) below its own last ink; if not, the page's last table spacer gives up exactly the |
| 07:01 | **lead** | 1/None | Same arm as page-count:041122-Account_Opening_Form - last-sheet spacer floor 240 tw. 1819 -> 1668, Google 12 -> 11, LO 9 -> 9, still refused at 11 for 9. Not landed: the docx table is not measured on |

## Why nothing moved, in this run's own words

> The two refused Account Opening Forms each end their last sheet on a table spacer that spends 90.95 pt
> of w:before on a page whose own lowest ink already sits 4.45 pt from the paper's edge. Google lays
> that spend, needs one more line box for the inkless carrier under the table, and answers with a 12th
> sheet carrying no ink at all.
>
> This run measured the smallest general change that removes that sheet, and it works: a page must leave
> 240 tw (12 pt - one line box at 10 pt x Google's 1.18 em) below its own lowest ink, and the page's LAST
> table spacer gives up exactly the shortfall. On the corpus-path build the only bytes that move are that
> spacer's w:before, 1819 -> 1668 (151 tw = 7.55 pt), 3 bytes per document. Google renders 11 pages
> instead of 12 on BOTH forms; LibreOffice stays at 9 on both. The blast radius over all 244 documents,
> by word/document.xml hash against the baseline stamp, is 2 - the two forms and nothing else.
>
> The scope that buys that radius is the LAST sheet. Without it the same arm fired on interior pages of
> the same document (page 3 of 9 paid 156 tw for no sheet at all), because the ink test alone cannot tell
> a full page from a page whose absolute-positioned drawings reach the bottom. An interior page absorbs a
> pushed block; the last page cannot, which is the whole defect.
>
> It is not landed, and the gate is right to refuse it: regress.py --check reads "table measured on
> 4c4ab5349244b4f2, the tree is 76ea28c21e01ef34". RANKING.csv needs a full re-score - p2w.py --status
> read measured 0/243, about nine score-slice.py calls - and this slot did not have them. It would also
> have cleared no refusal: both documents still render 11 pages for a 9-page source. The patch is kept at
> PATCHES/spacer-last-sheet-floor-19DEC.patch with the finding beside it.
>
> The second finding is the more valuable one and it is not a page-count defect at all. Prakashan loses
> 60% of its text in Google's import, and the reason is now measured: Google imports ZERO of the
> document's 349 anchored text boxes - 10,183 of its 19,211 non-space characters, 100% lost - and redraws
> them as 315 bitmap strips. Not clipped, not inside the images: dropped, text layer and all. Its page
> count is downstream of that, and no page-count arm on it can be right until it is addressed.
>
> Two instrument facts cost this run time and are worth the next one's: a hand-run `java ConvertAll` is
> not the corpus path (no .ocr.json sidecar -> a document.xml 38 KB larger for the same PDF, which
> measured 14 Google pages for an arm whose corpus-path build measures 11), and grestamp.py - the
> carry-forward OWNERSHIP 4b prescribes - is called by nothing, though it works: --prove then --stamp,
> after which regress.py --check read "google-leg: all 244 results carry the engine in the tree".

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 15:22** - 15.7 h old; nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `spacer-code` |  | - | - | not recorded |
| `prakashan-text` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 06:16 → 07:03 · 46 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 45 |
| Longest silence | **29.6 min** — from 06:31:00, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **34 min of 37 = 94%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| fix - diagnose and change the engine | **29 min** | `##################` |
| record - attempt, handoff, class rows | **4 min** | `##` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 201 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 4c4ab5349244b4f2 - [page-count] is the only legal row. THE THREE: 041122-Account_Opening_Form (12 for 9), Account_Opening_Form_Fillable_filled (12 for 9), Prakashan_Print_Fidelity_Handbook (11 for 10). MEASURED 19 Dec relay, on the shipped bytes, Google numbers from Google's own export: (1) w:cantSplit IS INERT - stripped from all 88 rows: Google 12 unchanged and the export's text identical page by page on all 12, LibreOffice 9 unchanged. The recorded arm reading 'cantSplit OFF -> 11/12/11, LO 8/8/10' DOES NOT REPRODUCE; do not build on it. (2) THE BLANK LAST PAGE IS A TRAILING SPACER, and the '~2 pt collapse' claim is WRONG: -40 twips (2 pt) leaves Google at 12 with p12 still empty; -120 twips (6 pt) gives 12 -> 11 on BOTH forms with LibreOffice 9 -> 9 and no other page moving (p11 ink 789.6 -> 783.6, exactly the 6 pt). The shortfall is between 2 and 6 pt, above 18_displacement's clamp(0.35*size,1.5,4.5), so the rule must be measured on the other 41 checks and on the full corpus - that is the next arm, and it is worth one page on two documents, never 9. (3) PRAKASHAN IS NOT A PAGE-COUNT ROW: Google's import of our .docx carries 11,693 of its 29,331 characters (60% text loss) and 480 images in place of 1,280 drawings. Do not arm on its page count until that loss is explained; the test is to export the same file with the media parts removed and compare the surviving character count. (4) STILL TRUE from earlier runs: the break-run charge is refuted; the anchor charge buys 11 and costs 8 documents a check; font family names are not the wrap count; nine explicit page breaks lock Prakashan at 10 in LibreOffice. FINDING: FINDINGS/THE-BLANK-LAST-PAGE-IS-A-SPACER-AND-THE-SEGMENTS-ARE-THE-REAL-DEBT-19DEC-relay.md

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## Stage, and the patch in hand

**STAGE A** — Google refused **3 of 244**, LibreOffice refused **0 of 244**, so page-count was the only
legal row and the only row this run took. Google clean **13 of 244**, LibreOffice clean **68 of 244**.

**1 patch written, measured on both renderers, 0 landed.** `PATCHES/spacer-last-sheet-floor-19DEC.patch`:
the last sheet's table spacer gives up the shortfall to a 240 tw (12 pt) line box. w:before 1819 -> 1668
(3 bytes per document), Google 12 -> 11 on both forms, LibreOffice 9 -> 9, radius **2 of 244**. Not
landed because the docx table is not measured on the patched engine, and it clears no refusal.

Rows closed: **0**. Attempts: **2**, both `lead` — `page-count:041122-Account_Opening_Form` (attempt 28)
and `page-count:Account_Opening_Form_Fillable_filled` (attempt 8).
