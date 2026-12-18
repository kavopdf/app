# Fixer report - 2026-12-18 20:14

```
# P2W Fixer - Run Report

**18 Dec 2026 · slot 20:14 → 20:55 IST · 40 min**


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
| **Self-check** | **5 disagreement(s)** - gverify engines: 1 engine over the 32 row(s) that are not this tree's document vs 212 row(s) are the tree's document and were measured for it; gverify-lo engines: 1 engine over the 233 row(s) that are not this tree's document vs 11 row(s) are the tree's document and were measured for it; gate snapshot: taken 2026-12-07 17:06 (268 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.56%** — mean 6.71 → 13.94 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **241** re-measured on this engine - **0** of the 241 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **3** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 20:40 | **reverted** | 0/244 | ARM A, the BODY-SCOPED line charge (bodycharge.py: w:line := round(1.2207*max(2.25,size)*20), w:before := before - the difference, so the LibreOffice advance before+line is unchanged by construction). |
| 20:40 | **lead** | 2/244 | ARM B, ONE BUCKET UNDER EVERY RULED ROW (rowbucket.py: an atLeast w:trHeight is lowered by 15 tw where it still covers the cell's own sum of before+line, so Google's staircase lays the declaration). R |
| 20:46 | **reverted** | 0/244 | ARM C, the bucket SCOPED BY THE PAGE-OVERFLOW MODEL (rowbucket-page.py: split the body at w:br type=page, compute each declared page's Google laid height with the measured law before+1.2207*max(2.25,s |

## Why nothing moved, in this run's own words

> Stage A, and the stage did not move: Google refused 3 of 244, LibreOffice refused 0 of 244, and all
> three constructs measured today either buy nothing or buy something that cannot be separated from
> what it costs.
>
> **One bucket (0.75 pt) off every ruled row that still covers its cell takes the two forms from 12
> pages to 11**, measured against a control released and rendered in the same Drive pass that
> reproduced the store at 12 / 12 / 11. LibreOffice page counts do not move (9 / 9). So 59 pt of the
> deficit is accumulated row bucket - and the census of the two renders this run had already paid for
> refutes my own first reading of what is left. gpage.py keeps the PDF it exports, so the surplus
> sheets identify themselves: control, 12 pages, p10 is row 33, p11 is declared page 9's text plus 665
> anchors, p12 is the last carrier's 15; bucket arm, 11 pages, p9 is declared page 8 whole including
> row 33, **p10 is a BLANK SHEET - 0 words, 0 characters, 0 images** - and p11 carries declared page
> 9's text and **all 680 anchors on one sheet**. The anchor layer does not split because of a
> per-anchor charge; the bucket puts all 680 together. What the bucket bought back, a blank sheet took.
> 041122 is 11 pages of which 9 are real, and the next defect is that empty sheet, not the shape
> layer.
>
> **The bucket cannot be scoped, and that is arithmetic rather than another render.** The gain is
> cumulative: the blanket arm lowers 79 of 88 rows across every page and buys a page; the page-scoped
> arm lowers the 15 eligible rows of the one page that overflows and buys nothing - and at full dose
> on that page the output is byte-identical, because there are only 15 eligible rows there. A scope
> that touches every page is the blanket arm, which moves LibreOffice ink 0.75 pt a row, past the
> 5 pt tolerance from about row 8 down; that is what `ROW_RUNG_MAX_ROWS = 10` exists for, and it is
> why the blanket form is not landed.
>
> **The body-scoped line charge is refuted structurally.** It is the one construct in the family that
> cannot move the LibreOffice baseline (it writes the charge into `w:line` and takes it out of
> `w:before`, so `before + line` is unchanged), which is exactly why it was worth the round trip. It
> cannot reach these pages because the paragraphs that cost them declare `w:before = 0`: a carrier
> declares `before=0, line=1` and Google lays 2.7466 pt on it, so there is nothing to pay the charge
> out of and the guard skips it. Only 14, 15 and 30 paragraphs per document were eligible, and no page
> moved.
>
> **One instrument fact worth more than the three attempts.** A bare `ConvertAll` does not produce the
> document the store measured. The corpus path runs `_merge_carriers` and `_merge_baselines` as
> post-write passes, and the difference is 37 190 bytes of `document.xml` on `041122` (4 026 209
> against 3 989 019) starting exactly where the engine emits one carrier paragraph per anchored
> drawing instead of folding them. Both arms today were built from the corpus path's own bytes, which
> is why the control reproduced the store to the page. Any run that builds an arm with `ConvertAll` by
> hand is measuring a document nobody has ever rendered.
>
> **What remains.** Three refusals, unchanged in count. Two of them are one page closer, and their
> surplus is one blank sheet plus one page the bucket did not free; `Prakashan_Print_Fidelity_Handbook` (11 for 10) has no
> measured lever at all - its extra sheet is body flow and the body charge does not move it. The three
> tools stay in the tree with the measurements that justify them, and the family is closed with the
> arithmetic that closes it so the next run does not spend a slot re-deriving it.

## The txt

| | |
|:--|:--|
| Measured | **2026-12-18 15:22** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Overflow model audit` | Explore | 20:53 | - | not recorded |
| `Finding audit and probe plan` | Explore | 20:53 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 20:14 → 20:55 · 40 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 61 |
| Longest silence | **12.2 min** — from 20:15:17, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **35 min of 40 = 87%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `##` |
| build - compiling the engine | **2 min** | `#` |
| fix - diagnose and change the engine | **14 min** | `##########` |
| measure or build - a conversion, screen or compile writes no beacon | **12 min** | `########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 201 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A. Google refused 3 of 244, LibreOffice 0 of 244, all 244 current on 4c4ab5349244b4f2 - [page-count] is the only legal row and this paragraph supersedes the 'number is still 4' text that report.py was still printing. THE THREE: 041122-Account_Opening_Form and Account_Opening_Form_Fillable_filled (12 for 9) and Prakashan_Print_Fidelity_Handbook (11 for 10). MEASURED THIS RUN, WITH ITS CONTROL, IN ONE DRIVE PASS (releases bodycharge-18dec-relay / rowbucket-18dec-relay / rowbucketpage-18dec-relay, suffixes bc1 / rb1 / sp1): (1) the body-scoped line charge is REFUTED - 12/12/11 unchanged, because the paragraphs that cost these pages declare w:before=0 and there is nothing to pay the charge out of; (2) ONE BUCKET UNDER EVERY RULED ROW takes both forms 12 -> 11 and Prakashan 11 -> 11, LibreOffice page counts unchanged - it is the best measured arm on this class and it is NOT landed because blanket application moves LibreOffice ink 0.75 pt a row (past 5 pt tolerance from about row 8: the reason ROW_RUNG_MAX_ROWS=10 exists); (3) the page-scoped version of it buys nothing and at full dose is byte-identical, because the bucket's gain is CUMULATIVE across every page - do not rebuild the scope. THE NEW DEFECT, from the census of the two renders this run already paid for: in the bucket arm, 041122 p10 is a BLANK SHEET (0 words, 0 chars, 0 images) and p11 carries declared page 9's text and ALL 680 anchors on one sheet. So the anchor split is NOT a per-anchor charge - the bucket clears it - and the sheet that remains is empty. THE NEXT RUN'S FIRST JOB is that blank sheet: find the empty paragraph that carries the w:br type=page at the top of a page (the engine emits the break as its own paragraph) and measure whether attaching it as w:pageBreakBefore on the next paragraph, or folding it into the table's last row, removes it in Google - one release tag and one gpage.py call answers it. Second job: the bucket's LibreOffice cost is 0.75 pt a row, so a landing form must pay it out of something - measure whether the rows the engine declares are the page's own drawn pitch rounded UP to the 0.75 pt bucket, in which case the bucket lands the ink ON the pitch and the pixel leg gains instead of losing.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
