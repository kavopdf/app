**Stage C - 18_displacement: attempt 119 (the auto spacer line widened to hairline-shape documents) built, 28 documents measured in Google, 0 checks gained and 3 documents lost one - reverted. Two sub-agent readings closed the top-gap lead (42 of 45 solo-18 documents carry w:before=0) and named the block shift as the pre-table exact spacer (+11.1 pt predicted against +13.0 measured). Google clean 47 of 244, LibreOffice 81 of 244, refused 0 / 0, snapshot CLEAR.**

# P2W Fixer - Run Report

**01 Jan 2027 · slot 17:19 → running IST · 52 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **47** |
| **Clean - every check offered, derived by truthnow.py** | **47** of 244 |
| Engine the count describes | 84eaae32edcc7944 |
| Age of that measurement | 418 min |
| Clean across **all** engines | **47** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **81** on the engine in the tree, **81** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **45** documents - one class fix finishes each outright |
| 2 checks from clean | 50 documents |
| 3 or more | 102 documents |

## Progress

| Check-instances passing | **9924** of 10639 (93.3%) on 244 documents |
| Check-instances still failing | **715** |
| Kept attempts vs documents clean | **57** classes with a kept attempt, **47** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **47** of those 47 were scored on the check code in the tree (sha1:7f52ee3e2); the other 0 carry a verdict from an older check code |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries 18_dA-topgap-01, 18_dB-blockshift - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (121 h ago) |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-112.41%** — mean 6.71 → 14.26 |
| Regressions | **148** (a rise over 0.05 on share5) — legal-indian-court-03, script-tamil-01, product-catalogue-code-left-price-right |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **47** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Moved but still open | **22** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 18:10 | **reverted** | 0/28 | attempt 119 (1 Jan, this run): THE AUTO SPACER LINE FOR A HAIRLINE-SHAPE DOCUMENT. Attempt 114's scope was 'no w:drawing and no w:pict' (16 of 244); the fold arm already runs on 29 more documents whose shapes are all hairlines (hasTextBoxShape false), and it pays Google's exact-line FLOOR: before =  |

## Why nothing moved, in this run's own words

> This run made **one attempt** on 18_displacement (attempt 119) and reverted it, because it moved
> three documents the wrong way and none the right way.
>
> **Attempt 119 - the auto spacer line for a hairline-shape document.** Attempt 114 landed the spacer
> auto line (`before = spacerTw - 27`, `line = 27 auto`) on documents with no `w:drawing` at all
> (16 of 244). The fold arm already runs on 29 more documents whose shapes are all hairlines, and it
> pays Google's exact-line floor: `before = spacerTw - 1` plus an exact hairline charged
> `max(2.65 pt, 2.29 x declared)` = `spacerTw + 1.65 pt`, where the auto form lays `spacerTw - 1.05 pt`
> and is LO-neutral by construction. Change: `spacerAutoOk` drops the `!contains(w:drawing) &&
> !contains(w:pict)` clause. Built (engine `00ffaae32d26f2cc`), 244/244 reconverted, **28 of 244
> `word/document.xml` moved**, all 28 measured in Google (release
> `p2w-att119-spacerauto-hairline-01jan`, suffix `att119`, 28/28 scored, 0 refused): **0 checks gained,
> 3 documents lost a check** - `boq-tender-bill-of-quantities` 59_shape_anchor,
> `bus-timetable-station-left-times-right` 46_text_crossing_rule, `two-tables-stacked-with-no-gap`
> 59_shape_anchor. Google clean 47 -> 47. Reverted; engine, corpus and both stores back on HEAD
> (84eaae32edcc7944), `regress.py --check` PASS.
>
> What it refuted: the 2.65 pt exact-line floor is **not** what those 28 documents were failing. The
> pre-table spacer construct is real (it predicts the block shift) but removing its floor clears
> nothing and costs 59_shape_anchor on two documents.
>
> Two sub-agent readings were taken before the attempt and closed two leads with numbers:
>
> 1. **The handoff's lead - "make Google honour the page-top w:before" - cannot clear any of the 45
>    solo-18 documents.** The page's first paragraph carries **w:before = 0 in 42 of 45**; the three
>    non-zero ones (417 61.35 pt, balance-sheet-and-profit-loss 38.85 pt, landscape page 2 44.0 pt)
>    have med_dy of +2.3 / -11.9 / +6.3, nowhere near their gap. The first block is always a w:p
>    direct child of w:body, never a table. 11 of the 45 are block-shifted, 15 drift, 19 other.
> 2. **The block shift is the pre-table spacer paragraph written `w:lineRule="exact"`** (Google lays
>    it at max(2.65 pt, 2.29 x declared)): predicted +11.1 pt against med_dy +13.0 on
>    balance-sheet-two-columns-of-figures; 342_packing_list first row +11.28 predicted +10.1. On
>    annual-review-2col-uneven-columns (no spacer above the table, med_dy -4.2) the term is the
>    writer's baseline-in-line-box assumption: predicted -4.16 against -4.2 measured.
>
> No document became clean this run. Google clean 47 of 244, LibreOffice clean 81 of 244, refused
> 0 and 0 on both renderers, Stage B snapshot CLEAR.

### The run before this one said

> This run made **no attempt** on 18_displacement, and that is the honest result: both candidate
> constructs were refuted by measurement before a build was spent on them.
>
> 1. **The handoff's lead - "make Google honour the page-top w:before" - cannot clear any of the 45
> solo-18 documents.** A census of all 45 (sub-agent A, `FINDINGS/01JAN-TOP-GAP-IS-NOT-THE-OFFSET-ON-THE-45-SOLO-DOCS-01JAN-agent.md`)
> read the built .docx: the page's first paragraph carries **w:before = 0 in 42 of 45**. The three
> non-zero ones (417 61.35 pt, balance-sheet-and-profit-loss 38.85 pt, landscape page 2 44.0 pt)
> have med_dy of +2.3 / -11.9 / +6.3, nowhere near their gap. The first block is always a w:p
> direct child of w:body, never a table. So there is no top gap to honour on these documents.
>
> 2. **The 11 block-shifted solo-18 documents are not a page-top effect at all** (sub-agent B,
> `FINDINGS/01JAN-BLOCK-SHIFT-IS-THE-PRE-TABLE-EXACT-SPACER-01JAN-agent.md`): the displacement
> starts at the first table, and the construct is the engine's **pre-table spacer paragraph written
> w:lineRule="exact"**, which Google lays at max(2.65 pt, 2.29 x declared). Predicted +11.1 pt
> against med_dy +13.0 on balance-sheet-two-columns-of-figures; 342_packing_list first row +11.28
> predicted +10.1. On annual-review-2col-uneven-columns (no spacer above the table, med_dy -4.2)
> the term is the writer's baseline-in-line-box assumption (1.138 em) against Google's
> box_bottom - descent: predicted -4.16 against -4.2 measured.
>
> 3. **The construct already exists and already cannot land.** Attempt 112 built it (spacer auto line,
> before = spacerTw - 27); attempt 114 landed it scoped to zero-drawing documents (2 of 244 moved,
> 362_price_list_dense became clean, Google 46 -> 47). Attempt 112 on all 131 spacer documents lost
> 59_shape_anchor on 21 documents. Two prior sub-agents proved no docx-visible predicate widens it:
> drawing-count admits 6 losers for every N > 0, the 59-subject predicate also fails, and this run's
> check of the anchor-reference predicate is dead too - **every drawing in all 45 solo-18 documents
> is positionV relativeFrom="page"**, so there is no "moves with the paragraph" group to admit.
> The 45 documents use only Arial, DejaVuSans, Times New Roman, DejaVuSerif, Courier New and
> DejaVuSansMono - all already in autoBoxFaceEm except DejaVuSerif, which attempt 113 refused for
> LibreOffice debt - so there is no face-table gain either.
>
> No document became clean. Google clean 47 of 244, LibreOffice clean 81 of 244, refused 0 and 0,
> Stage B snapshot CLEAR.
>
>
>
>
> This run made two full-corpus Google measurements of ONE construct, the exact-line-box post-pass
> (`tools/p2w-bench/linebox.py`), and reverted both because each made documents worse.
>
> Attempt 117 (flat 1.15 em floor): 90 of 244 documents rewritten, all 90 rendered in Google -
> 18 documents gained a check, 10 lost one, Google clean 47 -> 48.
> Attempt 118 (per-face floor from measured Google boxes, unmeasured faces skipped): 108 of 244
> rewritten, all 108 in Google - 13 gained, 8 lost, clean 47 -> 48.
>
> Neither can land: NO DOCUMENT GETS WORSE. The losses are spread over five different checks
> (59_shape_anchor, 23_line_pitch, 47_margins, 34a_span_size_match, 25_invisible_text,
> 60_text_column_right_edge, 14_filled_shapes), so no single scope predicate removes them.
>
> What the second attempt refuted: the Indic losses are NOT the em value. 76_devanagari_table and
> script-telugu-03 lose the same check at their own measured 1.3040 / 1.3520 floors as they did at
> 1.15. What it cleared: three of attempt 117's ten losers stop moving entirely.
>
> Two sub-agents, both used for a reading this run could not do from the corpus alone:
> A produced the authoritative face -> Google line-box em table (15 measured faces, with the two
> contradictions the record contains: Arial 1.1499 vs 1.200, DejaVuSerif 1.2002 vs 1.2000, and
> Google's substitutions - DejaVuSans->Verdana 1.2153, NotoSerif->ArialMT 1.2000, CMR10->OldStandardTT 1.2360).
> B read 342_packing_list, 303_discharge_summary and balance-sheet-two-columns-of-figures and
> overturned the premise the run started with: the "constant whole-page offset" is NOT constant - it
> is a running sum, +0.62 to +1.01 pt per 8.5 pt body paragraph on 303, and the body paragraphs are
> written `w:line="240" w:lineRule="auto"`, not exact, so the pitch is not in the file at all for
> them. The linebox pass therefore never touches them; it only touches table cells and spacers.
>
> Next attempt: read `59_shape_anchor`'s own detail on 404_sudoku_grid before and after, and the
> `w:line=240 auto` body drift on 303 - the two things these two measurements point at.
>
>
> This run made one attempt (116) on `18_displacement` and reverted it, because the change was
> measured to move nothing.
>
> The attempt found the post-pass attempt 115 left unidentified: `merge-baseline-paragraphs.py`
> (`_merge_baselines`) folded the engine's one-twip page-break carrier paragraph into the previous
> text paragraph (its `_collapsed_line` / `_continues` gates pass for the carrier: `line=1 < 0.5×24`,
> `before+line=1 < 0.75×24`), so the engine's separate `<w:p>…<w:br w:type="page"/></w:p>` became a
> run inside the last text paragraph. Raw `ConvertAll` output of 417 carries the separate carrier; the
> corpus build has it inline; 7 of 244 documents are affected.
>
> Change: `_has_page_break(p)` added, a break paragraph is a barrier like an anchor (never merged,
> nothing merged into it). 244/244 reconverted, 7 of 244 `word/document.xml` moved, all 7 measured in
> Google (release `p2w-att116-breakcarrier-01jan`, suffix `att116`, 7/7 scored) and in LibreOffice
> (`gverify.py --lo`, 7/7): **Google clean 47 → 47, LO clean 81 → 81, 0 gained, 0 lost, 0 refused** —
> every failed-check list identical document by document; 417 still 41/42 failing 18_displacement.
>
> So the inlined carrier is NOT why the paragraph after a break loses its `w:before` in Google.
> Reverted: merge-baseline-paragraphs.py, the corpus and both stores restored to HEAD; regress PASS.
>
> What the two sub-agents added: the separator is that the page-start paragraph is a direct child of
> `w:body` (20 documents have a body-level page-start paragraph with `w:before>0`, all 20 fail
> `18_displacement` in Google, 7 of the 20 pass it in LibreOffice; 2 of the 20 fail only this check —
> 417 and balance-sheet-and-profit-loss). That is the next attempt's lead.
>
>
> Attempt 115 tested one hypothesis and refuted it. The lead was real and measured: on
> `417_rotate180_and_mirrored` the two pages of `word/document.xml` carry identical spacing
> (`w:before` 1227 / 787 / 347 / 347, `w:line` 13 `exact`) and differ only in `w:ind`, yet the page-2
> title renders exactly 61.35 pt (1227 tw, the whole of its `w:before`) above the page-1 title, for all
> four lines of the page. The same shape appears on `412_page_labels_roman` (4 page starts, dy -48.81),
> `416_many_tiny_pages` (299), `602_bookmarked_annual_report` (2) and
> `57_centred_title_page_left_body_pages` (-58.4), and the clean control `legal-pleading-us-01` keeps
> its page-2 `w:before` of 1296.
>
> The hypothesis drawn from that was the heading style: every one of those page-start paragraphs is a
> `w:pStyle HeadingN` paragraph. The change wrote a page-start heading without `w:pStyle` (keeping
> `w:outlineLvl`). 11 of 244 `word/document.xml` moved and all 11 were measured in Google: 0 gained a
> check, 0 lost one, 0 became clean, and `417`'s three numbers (worst 51.5, n_out 8, med 2.3) did not
> move at all. So the heading style is not the trigger.
>
> What the refutation leaves, measured: the corpus build inlines the page-break carrier into the last
> text paragraph of the page (`ConvertOne` emits a separate one-twip carrier paragraph; the corpus
> build emits the `<w:br w:type="page"/>` as a run inside the last text paragraph), and the only clean
> two-page document keeps a separate carrier. The post-pass that inlines it was not identified. That
> is the next attempt: find it, stop it, and measure 417/412/416/602 in Google.
>
> No document became clean this run. Google 47 of 244, LibreOffice 81 of 244, refused 0/0.
>
> Accounts share 20% of their significant words - a different account (the cut is 50%).
>
> Accounts share 13% of their significant words - a different account (the cut is 50%).
>
> Accounts share 18% of their significant words - a different account (the cut is 50%).

Accounts share 29% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2027-01-01 12:21** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **243** (99.6%) |
| Failing at least one check | **1** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 1 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-topgap-01` | does the page-top w:before on the page's first parag | 17:54 | 17:54 | not recorded |
| `18_dB-blockshift-01` | what vertical quantity before the first text line ac | 17:54 | 17:55 | 1 min |

## Timing

| | |
|:--|:--|
| Slot window | 17:19 → running · 52 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 63 |
| Longest silence | **24.0 min** — from 17:24:31, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **42 min of 51 = 82%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **13 min** | `######` |
| fix - diagnose and change the engine | **10 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **24 min** | `###########` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 108 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. Stage C, 18_displacement. 115 and 116 refuted the break/heading side. The lead now: Google drops the w:before of a paragraph that starts a page AND is a direct child of w:body. Corpus-wide (244 docs): 20 documents have a body-level page-start paragraph with w:before>0 and ALL 20 fail 18_displacement in Google; 7 of the 20 pass in LO (so Google-only); 2 of the 20 fail ONLY 18_displacement (417_rotate180_and_mirrored, balance-sheet-and-profit-loss). 168 other docs fail 18 for other reasons. Next attempt: make Google honour the top-of-page offset - carry it in a zero-text spacer paragraph (w:line=before, exact) with the page-start paragraph's w:before=0, or a borderless 1-cell table - then measure the 20 in Google.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
