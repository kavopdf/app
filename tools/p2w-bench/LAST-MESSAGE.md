# P2W Fixer - Run Report

**10 Dec 2026 · slot 18:56 → running IST · 0 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **10** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **36** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 114 documents |

## Stage A - the two refusal counts, and the arm that was measured and reverted

| | |
|---|---|
| **Google - refused (page count)** | **52 of 244**, from `gverify.py --report`, every verdict on the engine in the tree (`807d2127417fe090`) |
| **LibreOffice - refused (page count)** | **9 of 244** on the same engine - the LO records now carry the status, they carried none before this run |
| Google clean - every check offered | **10 of 244** |
| LibreOffice clean - every check offered | **58 of 244** (**50** of the 192 pairs that carry both halves) |
| Engine coverage | `google 244 of 244, libreoffice 244 of 244` - `--matrix` reads every pair on the tree engine |
| Pending | **283** rows - 190 closeable by a patch, 86 blocked on a Google measurement, 25 with no verdict |

Google is primary, LibreOffice is the second gate; both are quoted, neither alone.

### Patches in hand, and which landed

| patch | measured | landed |
|---|---|---|
| `gvbatch.py:refusal()` - the batch scorer writes the same `page_count_refused` record `--collect` writes, in `score()` and by `--restamp` | `--report` went from `0 refused` to `52 refused` over the same 52 documents | **yes** |
| `gverify.py:collect_lo()` - the LibreOffice record carries `status`/`pages`/`want` when its render drew the wrong page count | 9 LibreOffice records annotated | **yes** |
| `grefresh.py` (new) - upload_from_url -> export -> trash, keyed on the id the upload returns, so a stale duplicate cannot be measured in place of the build | 232 + 227 renders, no failures on the second pass | **yes** |
| `DocxWriter.shaveBodyGaps()` - pay Google's whole overrun out of the page's top-level body gaps | refusals 52 -> 28, 0 newly refused, clean 10 -> 0 | **no, reverted** |

### Rows closed

**0.** One `[page-count]` row was attempted; the attempt is in `ATTEMPTS.json` under
`page-count:36_embedded_subset_font` (`outcome: reverted`) with its numbers. `attempt.py --class` refused
every id this run offered - `00_page_count` is SKIPPED (attempts spent), and both `page-count:<document>`
and `defect-group-big:page-count` print the group's member list and write nothing, with and without
`--force`. The record was written into the ledger in `attempt.py`'s own schema; the tool defect is open.

## Progress

| Check-instances passing | **7682** of 8365 (91.8%) on 192 documents |
| Check-instances still failing | **683** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 10 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **42** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.40%** — mean 6.71 → 14.66 |
| Regressions | **131** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **10** of the **192** re-measured on this engine - **0** of the 192 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 12 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **52** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> **STAGE A, and the two things that were wrong when the run started.**
>
> 1. **The refusal count was reading 0 while 52 documents were refused.** `gverify.py --collect` records a
>    page-count mismatch as `status: page_count_refused`; `gvbatch.py` - the path every batch run uses -
>    scored the document and wrote no status at all. `--report` counts refusals from `status`, so after a
>    batch pass it printed `0 refused (page count)`. Zero Google refusals is the STAGE A gate, so that
>    line would have moved this pipeline to STAGE B while 52 documents rendered the wrong number of pages
>    (`07_stamp_over_table` source 1 render 2; `041122-Account_Opening_Form` source 9 render 13). Fixed:
>    the batch scorer now writes the record `--collect` writes, `--restamp` applied it to the store, and
>    the LibreOffice half now carries the same three fields - it carried none, so "LO refused" could not
>    be read at all. Google 52, LibreOffice 9, both measured on `807d2127417fe090`.
>
> 2. **232 of 244 Google verdicts and all 244 LibreOffice verdicts described an engine the tree does not
>    contain.** Re-measured end to end: 232 Google renders through Drive, 244 LibreOffice renders locally,
>    244 scored. `--matrix` now reads every pair on the tree engine for the first time.
>
> **The `[page-count]` arm, and why it was reverted.** `-Dp2w.debugFlow=1` on `07_stamp_over_table`:
> `FLOW page=1 ... writtenTw=16167` against `budgetTw=16836` - 669 twips of slack, so no rewrite, no
> squeeze, no shave - and `AUTOPAGE ... google=19433 extra=3402`: Google lays 2597 twips more than the
> sheet. The arm paid that overrun out of the page's top-level body gaps, largest first, never the first
> gap, refusing a partial payment. Measured on all 244 through Drive: **refusals 52 -> 28**, 20 of the 52
> now match the source page count, **0 newly refused** - and the **10 documents that were clean went to 0**,
> every one of them on `18_displacement`, because shaving a paragraph gap moves the content it holds.
> `regress.py --check` passed on the LibreOffice leg, so this is a defect the 42-check instrument sees and
> the pixel score does not. A magnitude threshold cannot rescue it: the overruns the arm paid on those ten
> (3212-5365 twips) are larger than most refusals'. Reverted; engine back to `807d2127417fe090`, corpus
> rebuilt, verdict store restored.
>
> **What the next `[page-count]` run should test.** Not the gaps - that is now measured and dead. The line
> height the writer charges: pitch inside the line, scoped to the page the way the auto-page rewrite is.

### The run before this one said

>
>
>
>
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
>
>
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
>
> Accounts share 12% of their significant words - a different account (the cut is 50%).

Accounts share 24% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **38 min ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **225** (95.3%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 18:56 → running · 0 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 3 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 284 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
