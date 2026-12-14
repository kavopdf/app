# P2W Fixer - Run Report

**14 Dec 2026 · slot 18:59 → 20:09 IST · 1h 10m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 42 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9157** of 9974 (91.8%) on 229 documents |
| Check-instances still failing | **817** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **6 disagreement(s)** - .txt age: measured 9.6 h ago vs nothing re-measures it on a schedule; restamped rows: 240 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (57 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 9 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-113.25%** — mean 6.71 → 14.32 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newspaper-2col-fullwidth-headline, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **229** re-measured on this engine - **0** of the 229 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **15** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:Prakashan_Print_Fidelity_Handbook` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:16 | **reverted** | 0/None | anchor-line term (-Dp2w.anchorLine=1, PATCHES/14DEC-ANCHOR-LINE-TERM-EXACT-NOT-MODELLED-GATED-OFF.patch): built, converted 244, document.xml changed on 10 documents, none of them refused; this page's |
| 19:16 | **reverted** | 0/None | anchor-line term (-Dp2w.anchorLine=1): ANCHORLINE=307 tw against exact=16215/google=17148/budget=16836 - the page owes 933 tw in Google and 307 tw of it is the anchor line; the change did not alter th |
| 19:17 | **reverted** | 0/None | anchor-line term: ANCHORLINE on this page is 248-307 tw against a 766 tw Google excess; not enough, bytes unchanged. Separately: foot-part transform traced and declines here at guard 5 (bottomTw 5238 |
| 19:42 | **lead** | 1/None | cell box on a rewritten page: Google 3 pages -> 2, 40/42, 01_page_count PASS through Drive. LO share@5 0.01 -> 14.67, so the lead is a trade until the floor case is excluded. |
| 19:42 | **lead** | 1/None | cell box on a rewritten page (PATCHES/14DEC-AUTO-CELL-ON-REWRITE-...): Google refused 1->2 becomes 40/42 with 01_page_count PASS, measured through Drive on the arm's bytes. Lead: the arm is not landed |
| 19:42 | **lead** | 1/None | cell box on a rewritten page: Google refused 1->2 becomes 39/42 with 01_page_count PASS through Drive; LO share@5 2.08 -> 15.46 on the same bytes. |
| 19:43 | **lead** | 1/None | cell box on a rewritten page: Google 12 -> 11 pages for a 9-page source (one sheet back, still refused), 22/47. |
| 19:43 | **lead** | 1/None | cell box on a rewritten page: Google 13 -> 11 pages for a 10-page source (two sheets back, still refused), 27/47. |
| 19:43 | **reverted** | 0/None | cell box on a rewritten page: still 2 pages for 1 (40/47) through Drive. Page carries 2 drawings and 4 tables; the rewrite is not the page's problem. |

## Why nothing moved, in this run's own words

> # Why nothing moved, in this run's own words
>
> Both refusal counts were above zero, so `[page-count]` was the only row kind and Stage A was the only
> work. Three arms were carried to a built engine and a full conversion each, and each was refuted or
> blocked by a measurement rather than by an opinion.
>
> 1. The exact anchor-line term changes 10 of 244 documents and none of them is refused; on its own
>    proof document the term is 248 twips against 5671 twips of model slack, so it cannot move a page
>    count.
> 2. The foot-part transform in the tree is not the remaining mechanism: 13 of the 15 refused documents
>    never reach the guard that decides, and the one that fires is refused for a different reason.
> 3. The cell box on a page the rewrite already chose is the right mechanism - it closes 5 of the 15
>    refusals through Drive - and it is not landable, because on the whole corpus the same bytes cost
>    the LibreOffice leg: `rank.py` printed `do not commit - the table got worse`, `price-list-right
>    -aligned-amounts 2.08 -> 15.46` among seven rows.
>
> So the trade is real and measured, and the run refused to make it. The next arm is that same change
> narrowed to the paragraphs whose pitch can hold the box (`before + line >= AUTO_LINE_EM * size`) -
> the only case where LibreOffice is provably untouched.
>
> 4. The narrowing this run proposed for arm 3 was tried in the same slot and refuted in the same slot:
>    the pitch test takes the blast radius from 122 documents to 121, and the model's own Google excess
>    does not separate the documents the arm helps from the documents it costs (electricity-bill 1279,
>    Google correct; bus-timetable 1299, refused). The only signal that separates them is a Google
>    render, which a writer cannot have.

### The run before this one said

> # Why nothing moved, in this run's own words
>
> Both refusal counts were above zero, so `[page-count]` was the only row kind and Stage A was the only
> work. Three arms were carried to a built engine and a full conversion each, and each was refuted or
> blocked by a measurement rather than by an opinion.
>
> 1. The exact anchor-line term changes 10 of 244 documents and none of them is refused; on its own
> proof document the term is 248 twips against 5671 twips of model slack, so it cannot move a page
> count.
> 2. The foot-part transform in the tree is not the remaining mechanism: 13 of the 15 refused documents
> never reach the guard that decides, and the one that fires is refused for a different reason.
> 3. The cell box on a page the rewrite already chose is the right mechanism - it closes 5 of the 15
> refusals through Drive - and it is not landable, because on the whole corpus the same bytes cost
> the LibreOffice leg: `rank.py` printed `do not commit - the table got worse`, `price-list-right
> -aligned-amounts 2.08 -> 15.46` among seven rows.
>
> So the trade is real and measured, and the run refused to make it. The next arm is that same change
> narrowed to the paragraphs whose pitch can hold the box (`before + line >= AUTO_LINE_EM * size`) -
> the only case where LibreOffice is provably untouched.
>
> 4. The narrowing this run proposed for arm 3 was tried in the same slot and refuted in the same slot:
> the pitch test takes the blast radius from 122 documents to 121, and the model's own Google excess
> does not separate the documents the arm helps from the documents it costs (electricity-bill 1279,
> Google correct; bus-timetable 1299, refused). The only signal that separates them is a Google
> render, which a writer cannot have.
>
>
> # Why nothing moved, in this run's own words
>
> Both refusal counts were above zero, so `[page-count]` was the only row kind and Stage A was the only
> work. Three arms were carried to a built engine and a full conversion each, and each was refuted or
> blocked by a measurement rather than by an opinion.
>
> 1. The exact anchor-line term changes 10 of 244 documents and none of them is refused; on its own
> proof document the term is 248 twips against 5671 twips of model slack, so it cannot move a page
> count.
> 2. The foot-part transform in the tree is not the remaining mechanism: 13 of the 15 refused documents
> never reach the guard that decides, and the one that fires is refused for a different reason.
> 3. The cell box on a page the rewrite already chose is the right mechanism - it closes 5 of the 15
> refusals through Drive - and it is not landable, because on the whole corpus the same bytes cost
> the LibreOffice leg: `rank.py` printed `do not commit - the table got worse`, `price-list-right
> -aligned-amounts 2.08 -> 15.46` among seven rows.
>
> So the trade is real and measured, and the run refused to make it. The next arm is that same change
> narrowed to the paragraphs whose pitch can hold the box (`before + line >= AUTO_LINE_EM * size`) -
> the only case where LibreOffice is provably untouched.
>
> 4. The narrowing this run proposed for arm 3 was tried in the same slot and refuted in the same slot:
> the pitch test takes the blast radius from 122 documents to 121, and the model's own Google excess
> does not separate the documents the arm helps from the documents it costs (electricity-bill 1279,
> Google correct; bus-timetable 1299, refused). The only signal that separates them is a Google
> render, which a writer cannot have.
>
>
> # Why nothing moved, in this run's own words
>
> Both refusal counts were above zero, so `[page-count]` was the only row kind and Stage A was the only
> work. Three arms were carried to a built engine and a full conversion each, and each was refuted or
> blocked by a measurement rather than by an opinion.
>
> 1. The exact anchor-line term changes 10 of 244 documents and none of them is refused; on its own
> proof document the term is 248 twips against 5671 twips of model slack, so it cannot move a page
> count.
> 2. The foot-part transform in the tree is not the remaining mechanism: 13 of the 15 refused documents
> never reach the guard that decides, and the one that fires is refused for a different reason.
> 3. The cell box on a page the rewrite already chose is the right mechanism - it closes 5 of the 15
> refusals through Drive - and it is not landable, because on the whole corpus the same bytes cost
> the LibreOffice leg: `rank.py` printed `do not commit - the table got worse`, `price-list-right
> -aligned-amounts 2.08 -> 15.46` among seven rows.
>
> So the trade is real and measured, and the run refused to make it. The next arm is that same change
> narrowed to the paragraphs whose pitch can hold the box (`before + line >= AUTO_LINE_EM * size`) -
> the only case where LibreOffice is provably untouched.
>
> 4. The narrowing this run proposed for arm 3 was tried in the same slot and refuted in the same slot:
> the pitch test takes the blast radius from 122 documents to 121, and the model's own Google excess
> does not separate the documents the arm helps from the documents it costs (electricity-bill 1279,
> Google correct; bus-timetable 1299, refused). The only signal that separates them is a Google
> render, which a writer cannot have.
>
>
> # Why nothing moved, in this run's own words
>
> Both refusal counts were above zero, so `[page-count]` was the only row kind and Stage A was the only
> work. Three arms were carried to a built engine and a full conversion each, and each was refuted or
> blocked by a measurement rather than by an opinion.
>
> 1. The exact anchor-line term changes 10 of 244 documents and none of them is refused; on its own
> proof document the term is 248 twips against 5671 twips of model slack, so it cannot move a page
> count.
> 2. The foot-part transform in the tree is not the remaining mechanism: 13 of the 15 refused documents
> never reach the guard that decides, and the one that fires is refused for a different reason.
> 3. The cell box on a page the rewrite already chose is the right mechanism - it closes 5 of the 15
> refusals through Drive - and it is not landable, because on the whole corpus the same bytes cost
> the LibreOffice leg: `rank.py` printed `do not commit - the table got worse`, `price-list-right
> -aligned-amounts 2.08 -> 15.46` among seven rows.
>
> So the trade is real and measured, and the run refused to make it. The next arm is that same change
> narrowed to the paragraphs whose pitch can hold the box (`before + line >= AUTO_LINE_EM * size`) -
> the only case where LibreOffice is provably untouched.
>
> 4. The narrowing this run proposed for arm 3 was tried in the same slot and refuted in the same slot:
> the pitch test takes the blast radius from 122 documents to 121, and the model's own Google excess
> does not separate the documents the arm helps from the documents it costs (electricity-bill 1279,
> Google correct; bus-timetable 1299, refused). The only signal that separates them is a Google
> render, which a writer cannot have.
>
>
> # Why nothing moved, in this run's own words
>
> Both refusal counts were above zero, so `[page-count]` was the only row kind and Stage A was the only
> work. Three arms were carried to a built engine and a full conversion each, and each was refuted or
> blocked by a measurement rather than by an opinion.
>
> 1. The exact anchor-line term changes 10 of 244 documents and none of them is refused; on its own
> proof document the term is 248 twips against 5671 twips of model slack, so it cannot move a page
> count.
> 2. The foot-part transform in the tree is not the remaining mechanism: 13 of the 15 refused documents
> never reach the guard that decides, and the one that fires is refused for a different reason.
> 3. The cell box on a page the rewrite already chose is the right mechanism - it closes 5 of the 15
> refusals through Drive - and it is not landable, because on the whole corpus the same bytes cost
> the LibreOffice leg: `rank.py` printed `do not commit - the table got worse`, `price-list-right
> -aligned-amounts 2.08 -> 15.46` among seven rows.
>
> So the trade is real and measured, and the run refused to make it. The next arm is that same change
> narrowed to the paragraphs whose pitch can hold the box (`before + line >= AUTO_LINE_EM * size`) -
> the only case where LibreOffice is provably untouched.
>
>
> Stage A, both refusal counts above zero, so `[page-count]` was the only row kind and the `atLeast`
> lead was the only open lead on it - the 07:55 run closed with that one instruction and nothing else.
> It was measured, and it is refuted:
>
> | document | HEAD | arm as published | family table only | table + auto restore |
> |:--|--:|--:|--:|--:|
> | `gst-invoice-horizontal-rules-only` | 0.38 | 30.40 | 0.53 | 0.53 |
> | `316_contract_with_schedules` | 2.60 | 14.97 | 14.97 | 2.60 |
> | `script-devanagari-heavy-08` | 1.69 | 12.10 | 12.10 | 47.04 |
> | `script-kannada-05` | 8.47 | 5.97 | 5.97 | 50.81 |
>
> The lead is real and it is per-family: `gst-invoice` goes 30.40 to 0.53 with the lead removed, which
> is the arm's largest regression and the 07:55 run's named blocker, removed by two lines. But no
> combination passes. `316_contract` takes no atLeast line at all - its cost is one attribute,
> `w:pgMar w:top` 987 to 1040, from the auto path's first-line correction that the same 13 Dec capture
> switched on - and the quantity that moves the Indic pair is that correction, not the lead. The two
> families disagree about it and no constant separates them. Two patches are saved, neither landed:
> `PATCHES/atleast-lead-per-family-ONLY-14DEC-relay.patch` and
> `PATCHES/atleast-lead-per-family-AND-AUTO-PATH-RESTORED-14DEC-relay.patch`. The full write-up,
> including the correction to its own first version, is
> `FINDINGS/PAGE-COUNT-THE-PER-FAMILY-LEAD-MEASURED-AND-THE-53-TWIP-MARGIN-THAT-IS-NOT-THE-LEAD-14DEC-relay.md`.
>
> The sub-agent measured the three documents that are three pages over in Google rather than one, and
> found the source has no surplus pages at all: the writer lays source page seven as two, driven by
> table rows declared `atLeast` that the reader lays far taller than drawn. It is in
> `FINDINGS/PAGE-COUNT-THE-THREE-BIG-SURPLUSES-MEASURED-agent.md`.
>
>
> Accounts share 11% of their significant words - a different account (the cut is 50%).
>
> Accounts share 50% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 59% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 59% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 59% of their significant words - **the same blocker, named twice** (the cut is 50%).

Accounts share 59% of their significant words - **the same blocker, named twice** (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **9.6 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pagemodel-undercharge-01` | why does the writer judge 401_trifold_brochure at 62 | 20:07 | 20:07 | not recorded |
| `pageharness-fidelity-01` | what makes ConvertOne and corpus-convert.py produce  | 20:07 | 20:07 | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 18:59 → 20:09 · 1h 10m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 241 |
| Longest silence | **23.4 min** — from 19:43:58, after `classrow.py: refreshing the class file` |
| Silences over 2 min | 5 |
| Time with no tool call | **46 min of 70 = 66%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **9 min** | `###` |
| build - compiling the engine | **5 min** | `##` |
| fix - diagnose and change the engine | **16 min** | `######` |
| measure or build - a conversion, screen or compile writes no beacon | **27 min** | `#########` |
| record - attempt, handoff, class rows | **2 min** | `#` |
| other - not attributed to a tool | **3 min** | `#` |

The unattributed row is 15 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 11 min, last heartbeat`
- `page-count:bus-timetable-station-left-times-right -> reverted`
- `page-count:price-list-2col-dense-right-aligned -> reverted`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 230 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 15, LibreOffice refused 6 (corrected 14 Dec: the tool that owns both numbers, pagecount.py, says 15 and 6, and a 244-document Google page-count baseline measured the same 15). DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## Stage, refusals, and what is in hand

**STAGE A.** Google refused **15** of 244 and LibreOffice refused **6** of 244 - both above zero, so
`[page-count]` was the only row and no new class was opened. Google is primary: 13 of 244 pass every
check offered; LibreOffice: 66 pairs pass every check offered, on the documents that carry both
renderers' numbers.

**Patches landed: none.** Three are in hand, all measured, all in `PATCHES/`:

* `14DEC-AUTO-CELL-ON-REWRITE-CLOSES-5-REFUSALS-COSTS-7-LO.patch` - the per-page rewrite re-lays a
  page's flow paragraphs and leaves every table cell at `lineRule="exact"`, which Google does not
  implement; on a page whose content IS a table that is the whole page. Laid in the auto construct on
  pages the rewrite already chose, it closes **5 of the 15 refusals** through Drive:
  `bus-timetable-station-left-times-right` 35/42 refused 1→2 becomes **41/42 PASS**,
  `price-list-2col-dense-right-aligned` **40/42 PASS**, `363_warranty_card` **39/42 PASS**,
  `59_landscape_mixed_portrait` 3→2 **40/42 PASS**, `price-list-right-aligned-amounts` **39/42 PASS**;
  `Prakashan_Print_Fidelity_Handbook` 13→11 and `Account_Opening_Form_Fillable_filled` 12→11 lose a
  sheet without clearing. Not landed: the whole-corpus LibreOffice leg refuses it - `rank.py` printed
  `do not commit - the table got worse`, `price-list-right-aligned-amounts 2.08 -> 15.46`,
  `electricity-bill 28.83 -> 44.26`, `mobile-bill 29.56 -> 44.44`, `mutual-fund-statement 19.50 -> 34.17`,
  `property-tax-receipt 32.49 -> 44.40`, `invoice-line-items-qty-rate-amount 11.52 -> 23.44`,
  `64_newspaper_uneven_columns_ad_boxes 5.67 -> 17.57`.
* `14DEC-AUTO-CELL-PITCH-NARROWED-121-OF-244-NO-SEPARATION.patch` - the narrowing, tried and refuted
  in this slot: it takes the blast radius from 122 documents to **121**, and the model's Google excess
  does not separate the winners from the losers (`electricity-bill` 1279, Google correct;
  `bus-timetable` 1299, refused). No engine-side number separates them, so the arm cannot be scoped by
  the writer at all.
* `14DEC-ANCHOR-LINE-TERM-…patch` - changes 10 of 244 and none of them is refused; inert here.

## The two agents, and what they settled

* `pagemodel-undercharge-01` answered why the writer judges `401_trifold_brochure` at 6233 tw of a
  11904 tw sheet while Google calls the sheet full: the missing **5673 twips are a full-sheet
  page-relative anchored panel** (a filled rectangle 0,0 → 280.6,595.4 pt, `wp:extent cy` = 11906
  twips) that the model never charges because it is placed, not flowed. The arm is `anchorFloorTw` -
  charge `max(0, anchorBottomTw - writtenTw)` in the page test, 0 on any page without page-relative
  anchors. `FINDINGS/401-MODEL-UNDERCHARGE-IS-THE-FULL-SHEET-PANEL-14DEC-agent.md`.
* `pageharness-fidelity-01` refuted this run's own guess that the 6-document `ConvertOne` /
  `corpus-convert.py` difference is a JVM state leak: with the harnesses doing the same work the two
  agree on 244 of 244, and the difference is `corpus-convert.py:712` calling `_merge_carriers()` plus
  `ConvertAll.java:152` calling `ReadingOrder.apply`. The merge is measured elsewhere to change a
  Google page count, and the shipped app takes the `ConvertOne` path - so the corpus `.docx` the store
  measures is the merged document and the phone writes an unmerged one. Corrected in the anchor
  finding, written up in `FINDINGS/CONVERTALL-STATE-LEAK-6-DOCUMENTS-14DEC-agent.md`.

## What remains, and the next arm

15 Google refusals and 6 LibreOffice refusals; 234 pending rows, 54 blocking. The next arm should not
re-measure the cell box - it is a trade with no in-engine scope. It should implement `anchorFloorTw`
for `401_trifold_brochure` and the pages like it, which is now specified to file and line.

## How long the run took

Claimed 18:59 IST, released 20:19 IST - 80 minutes.
