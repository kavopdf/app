**Stage C — two full-corpus Google measurements of the exact-line-box post-pass, both reverted: the flat 1.15 em floor gains 18 checks and costs 10 documents, the per-face floor gains 13 and costs 8.**

Stage C is open: Google refused 0 of 244, LibreOffice refused 0 of 244, Stage B snapshot CLEAR. Google clean **47 of 244** (primary), LibreOffice clean **81 of 244** (secondary) — both unchanged this run, because neither patch could land. Two patches in hand, both measured in Google on every document they touched, both refused on NO DOCUMENT GETS WORSE; no rows closed. Two sub-agents: one produced the face → Google line-box em table, the other overturned the premise that the 13–18 pt offsets are constant (they are a running sum, and the body paragraphs are `w:line=240 auto`, not exact). Full report follows.


**01 Jan 2027 · slot 16:04 → running IST · 59 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **47** |
| **Clean - every check offered, derived by truthnow.py** | **47** of 244 |
| Engine the count describes | 84eaae32edcc7944 |
| Age of that measurement | 349 min |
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
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries cons-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (120 h ago) |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 16:44 | **reverted** | 13/None | attempt 117 (1 Jan, this run): THE EXACT-LINE-BOX PASS AT CORPUS SCALE ON TODAY'S ENGINE. tools/p2w-bench/linebox.py enabled() P2W_LINEBOX default 0 -> 1, corpus rebuilt with the pass: 90 of 244 word/document.xml moved (5258 paragraphs). All 90 measured in GOOGLE through release p2w-att117-linebox-0 |
| 17:01 | **reverted** | 9/None | attempt 118 (1 Jan, this run): THE EXACT-LINE-BOX PASS WITH A PER-FACE FLOOR. Attempt 117 proved the pass costs 10 documents and that 5 of them are written in Indic faces whose Google box is 1.24-1.56 em, not the hard-coded 1.15. Change: tools/p2w-bench/linebox.py FACE_EM (15 faces, every number a G |

## Why nothing moved, in this run's own words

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

### The run before this one said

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

Accounts share 13% of their significant words - a different account (the cut is 50%).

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
| `face-01` | face line-box em table | 17:01 | - | - |
| `cons-01` | constant offset cause | 17:03 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 16:04 → running · 59 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 56 |
| Longest silence | **18.1 min** — from 16:07:43, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **48 min of 58 = 82%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `##` |
| build - compiling the engine | **3 min** | `#` |
| fix - diagnose and change the engine | **30 min** | `###########` |
| measure or build - a conversion, screen or compile writes no beacon | **18 min** | `#######` |
| record - attempt, handoff, class rows | **0 min** | `#` |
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
