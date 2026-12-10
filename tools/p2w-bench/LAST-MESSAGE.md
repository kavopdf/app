# Fixer report - 2026-12-10 17:20

```
# P2W Fixer - Run Report

**10 Dec 2026 · slot 17:20 → running IST · 16 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **10** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 111 documents |

## Progress

| Check-instances passing | **7478** of 8145 (91.8%) on 187 documents |
| Check-instances still failing | **667** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 10 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 1 deployed vs no FINDINGS filename carries Explcompleted-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **42** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.40%** — mean 6.71 → 14.66 |
| Regressions | **131** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **10** of the **187** re-measured on this engine - **0** of the 187 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 12 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **57** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 17:32 | **reverted** | None/None | Six arms measured on the .docx bytes of 76_devanagari_table through a real Drive round trip: the surplus sheet carries the running footer alone and the page body already ends at 830 of 842 pt. Footer |

## Why nothing moved, in this run's own words

> **STAGE A.** Google refused 57 of 244 and LibreOffice refused 0 of 244, so refusals were the only
> work this run and nothing else ran. The row taken was a `[page-count]` row, which is the only kind
> Stage A allows.
>
> The `[page-count]` row told every run that "the scoped auto line box closes this class where the
> document-wide construct could not". That sentence was measured on the bytes, on the document it was
> first measured on, and it is false.
>
> `76_devanagari_table` renders 1 source page as 2. The surplus sheet carries the running footer and
> nothing else - 44 characters - and page 1's text already ends at 830.0 of 842.0 pt. Six arms, each a
> single edit to `word/document.xml`, through a real Drive round trip: footer gap 517 -> 360, -> 117,
> -> 0 all leave 2 pages; a real auto line box on the footer leaves 2 pages; footer gap 0 with a real
> auto line box leaves 2 pages; taking 400 twips out of the last BODY gap leaves 2 pages; taking 600
> twips out of the last body gap gives 1 page. The footer's gap is inert and the body's last gap is the
> payer.
>
> `370_offer_letter` refuses the same arm: its last two gaps are 297 and 607 twips, so there is no 600
> twips to give, and Google lays its table 1.37x taller. The class splits.
>
> The number that matters more than the arms is the writer's own sum at the moment the ladder decides:
> `76_devanagari_table` written=12447 budget=16836 extra=3458, and `370_offer_letter` written=11929
> budget=16836 extra=4585. The model believes both pages have 931 and 322 twips of slack and writes
> them with no rewrite, no squeeze and no shave. Google overflows both. The measured truth sits between
> the -400 arm and the -600 arm, so the height the page is judged against under-counts Google by
> 700-930 twips. That under-count, not how the page is written, is the arm the next run should take,
> and it is now written into the `[page-count]` row itself.
>
> Nothing was carried into the engine, so there is no corpus regression number for these arms and none
> is claimed. The engine is byte-identical to the claim.
>
> One thing that was found and not fixed: `txt-gate/regress-txt-gate.sh` prints GATE FAILED on a clean
> HEAD, on three fillable-form documents, and every reason is a population that shrank rather than a
> verdict that flipped. Proven pre-existing by stashing to a clean tree and re-running the same gate,
> and `restamp_txt.py --report` reads 244 unchanged, so a re-stamp does not fix it. It is item 6 in
> BLOCKERS.md.

### The run before this one said

> Both arms clear Google refusals and both destroy LibreOffice layout, and the gate is
> `no document gets worse` on the full corpus.
>
> A (the 13:58 cell-budget patch) clears 2 of 6 sampled refusals in Google through a real Drive round
> trip and moves 5 documents the wrong way on the LO leg, one by 35.83 points.
> B (A plus the table growth in the rewrite trigger) clears 4 of 6 and moves 14 the wrong way, worst
> 80_gstin_pan_cin_ifsc_table 5.41 -> 84.88 and 76_devanagari_table 8.10 -> 63.28.
>
> The reason is located, not guessed: the rewrite re-emits a page that ends inside a table, and those
> rows come back differently in LibreOffice. The guard that would make B landable is a rewrite guard of
> the same shape as the 10 Dec shave guard, and it has to be measured on all 244.

Accounts share 12% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **15 min ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Explcompleted-01` | what distinguishes the 57 page-count refusals: all a | 17:37 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 17:20 → running · 16 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 29 |
| Longest silence | **11.2 min** — from 17:21:06, after `STAGE A: page-count row 36_embedded_subset_font (Google 57 refused)` |
| Silences over 2 min | 2 |
| Time with no tool call | **14 min of 16 = 83%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `##` |
| fix - diagnose and change the engine | **11 min** | `###############` |
| record - attempt, handoff, class rows | **3 min** | `#####` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 277 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
