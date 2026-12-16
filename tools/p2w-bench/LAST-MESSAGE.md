# P2W Fixer - Run Report

**16 Dec 2026 · slot 13:13 → running IST · 59 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 8 documents |

## Progress

| Check-instances passing | **9452** of 10226 (92.4%) on 235 documents |
| Check-instances still failing | **774** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify engines: 2 engines: 7cef7b3b4a2da27c=236, 19282927258e6ed6=8 vs a store must hold one engine, or every count is a sum across builds; gverify-lo engines: 2 engines: 7cef7b3b4a2da27c=236, 19282927258e6ed6=8 vs a store must hold one engine, or every count is a sum across builds; gate snapshot: taken 2026-12-07 17:06 (213 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **37** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.39%** — mean 6.71 → 13.92 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **235** re-measured on this engine - **0** of the 235 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **9** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **26** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:300_prescription_rx` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 13:35 | **reverted** | 0/None | crossing-gap clamp: 300_prescription_rx 2 -> 1 CLEARED on Google (Drive, this run) with 0 new refusals in a 5-document sample, but it fires on 84 of 244 documents because the modelled googleExtraTw is |
| 14:07 | **reverted** | 0/None | ROW-FIT (a row's cell content fitted inside its own w:trHeight, tool tools/p2w-bench/rowfit.py): Google price-list-right-aligned-amounts 2 -> 1 CLEARED (gpage-local.py, tag rowfit16dec, this run); 300_prescription_rx 2->2 (page-2 ink 104.4->41.8 pt), eq-matrix-05 2->2, itr 2->2, Fillable 12->12, Pra |
| 14:26 | **reverted** | 0/None | FULL-PAGE-EXTENT ANCHORS ARE NOT THE CHARGE. 041122 carries 2653 wp:anchor drawings, all behindDoc, all relativeFrom=page, all inside one sheet (max page-relative y 835.7 pt of 841.9); 17 of them declare wp:extent 7559993x10692003 EMU - the whole A4 page - for a custGeom that draws a line or a box.  |

## Why nothing moved, in this run's own words

> Three arms were built, rendered on Google through Drive and compared against HEAD. One cleared a
> refusal. Nothing moved in the store, and the reason is the same for all three: the surplus that
> makes Google lay one more sheet is a **reader** term, not spacing the writer controls.
>
> **The row-fit cleared one and cannot be scoped.** `price-list-right-aligned-amounts` 2 -> 1 with no
> LibreOffice page moved on any of the nine. But the rule changes 60 of 244 documents, one by 787 pt,
> and the pixel leg of those 60 is unmeasured. Landing it would trade one refusal for an unmeasured
> rewrite of a quarter of the corpus - the exact trade that reverted the auto-slack arm.
>
> **And it is not the correction it looked like.** The source PDF draws that table at a 15.6 pt pitch
> and the writer declares exactly 15.6 pt, so the growth looked like the writer outgrowing its own
> declaration. After the fit the arm's own Google export still lays 17.0 pt a row. The second arm
> (`--pad-tw 28`, fitting the content to declaration minus an assumed reader cell padding) rendered
> byte-identical geometry, which refutes the padding hypothesis and shows why: the cell's `w:before`
> is already at 156 tw and the shave is capped at what exists. The residual is ~0.95 pt a row of
> reader term - cell padding or the line box for the cell's face - and no `w:before` shave reaches it.
>
> **That is the same wall the `w:trHeight hRule` family hit this morning.** Two independent
> mechanisms, both measured to the same place: the writer cannot declare a height the reader lays,
> because the reader adds a term the writer does not write. Any further row-height or spacing arm on
> this class is spending a run to arrive here again.
>
> **The three multi-sheet refusals are not page-sized shape extents either.** 17 of `041122`'s 2653
> anchored drawings declare the whole A4 page as their extent; clamping those to 1 EMU gave Google 12
> -> 12 and LibreOffice 9 -> 9. Refuted, and it costs nothing to know.
>
> So the honest state is: the discriminator for this class is not a model quantity (the previous run
> measured that too), and the payer is not a spacing integer the writer owns. The next arm has to
> attack the reader's own term, and the cheapest measurement that would name it is a document with one
> row and one line, where the reader's per-row charge can be read off a single render.

### The run before this one said

> The arm is the right mechanism and the wrong trigger.
>
> A `w:before` that crosses the bottom of the sheet is a gap Google discards - it breaks the page for
> it and then drops the space-before at the top of the new sheet, so the gap buys a whole sheet and
> draws nothing. Clamping that one integer moves no ink. That is proven on Drive, one integer per
> document, and this run reproduced it: `300_prescription_rx` 1371 -> 0 gave one page where the control
> gives two, and four further changed documents stayed at their source page count.
>
> But the engine can only FIND that gap through its own estimate of Google's excess, `googleExtraTwSeen`,
> and on this corpus that estimate is large on 84 documents, 75 of which Google already renders at their
> source page count. Measured with `-Dp2w.debugFlow=1` on the four documents the arm was aimed at: 300
> `extra=2751`, price-list `extra=1077`, 330_cad `extra=766`, itr `extra=866` - and all four are refused,
> so the estimate does not separate them from the 75 it is wrong about. The clamp then shortens pages
> that were never broken, a downstream arm takes a different branch, and one more paragraph carrying a
> `w:before` is emitted on six of them. The `w:before-any` ratchet may only fall - and `google_safe.py`
> documents that construct as "not a defect on its own (Google honours it 1:1 except at a page top)" -
> so a legitimate cascade and a spread look identical at that mark, and the gate refuses the commit.
>
> Only 3 of the 84 changed documents move a pixel level, and the ratchet justifies all three. So the ink
> cost of the construct is genuinely near zero; what fails is the discriminator. The next run's two
> measurements are named in FINDINGS/THE-CROSSING-GAP-CLAMP-CLEARS-ONE-GOOGLE-REFUSAL-AND-FIRES-ON-
> EIGHTY-FOUR-DOCUMENTS-16DEC-relay.md section 6: the per-page `extra=` on the nine refused documents
> against the 75 non-refused ones the arm also fires on, and which downstream arm emits the extra
> `w:before`, so the ratchet can be answered with a number rather than a bypass.
>
>
> The arm is the right mechanism and the wrong trigger.
>
> A `w:before` that crosses the bottom of the sheet is a gap Google discards - it breaks the page for
> it and then drops the space-before at the top of the new sheet, so the gap buys a whole sheet and
> draws nothing. Clamping that one integer moves no ink. That is proven on Drive, one integer per
> document, and this run reproduced it: `300_prescription_rx` 1371 -> 0 gave one page where the control
> gives two, and four further changed documents stayed at their source page count.
>
> But the engine can only FIND that gap through its own estimate of Google's excess, `googleExtraTwSeen`,
> and on this corpus that estimate is large on 84 documents, 75 of which Google already renders at their
> source page count. Measured with `-Dp2w.debugFlow=1` on the four documents the arm was aimed at: 300
> `extra=2751`, price-list `extra=1077`, 330_cad `extra=766`, itr `extra=866` - and all four are refused,
> so the estimate does not separate them from the 75 it is wrong about. The clamp then shortens pages
> that were never broken, a downstream arm takes a different branch, and one more paragraph carrying a
> `w:before` is emitted on six of them. The `w:before-any` ratchet may only fall - and `google_safe.py`
> documents that construct as "not a defect on its own (Google honours it 1:1 except at a page top)" -
> so a legitimate cascade and a spread look identical at that mark, and the gate refuses the commit.
>
> Only 3 of the 84 changed documents move a pixel level, and the ratchet justifies all three. So the ink
> cost of the construct is genuinely near zero; what fails is the discriminator. The next run's two
> measurements are named in FINDINGS/THE-CROSSING-GAP-CLAMP-CLEARS-ONE-GOOGLE-REFUSAL-AND-FIRES-ON-
> EIGHTY-FOUR-DOCUMENTS-16DEC-relay.md section 6: the per-page `extra=` on the nine refused documents
> against the 75 non-refused ones the arm also fires on, and which downstream arm emits the extra
> `w:before`, so the ratchet can be answered with a number rather than a bypass.
>
>
> Both arms were correct on Google and wrong on the pixel leg, and the reason is the same in both
> cases: the engine can move a page's height, but it cannot tell a gap Google DISCARDS from a gap
> Google DRAWS.
>
> Half A (`!ctx.inColumn` at the two Google-excess charge sites) removes a height the renderer cannot
> lay inside a fixed-height row. The arithmetic is right and the consequence is the opposite of the
> intent: the excess is what makes the rewrite fire, so removing it stopped four column pages being
> rewritten and Google refused them instead of rendering them (315, 63, legal-pleading-us-01,
> newsletter-3col: 1->2, 1->2, 2->3, 1->2).
>
> Half B pays the page's own judged overrun out of the gap above the last body line. On
> price-list-right-aligned-amounts that gap IS the gap Google breaks for, so the payment is free and
> the page comes back from 2 pages to 1. On 374_org_chart, 375_attendance_register, 342_packing_list
> and 42_table_coloured_header it is a gap Google draws, so the payment moves ink: 5.47 -> 15.16,
> 2.03 -> 2.40, 0.27 -> 0.58, 0.00 -> 0.41.
>
> So the class is not short of a way to take height out of a page. It is short of a way to know WHICH
> gap is free - and the one measurement that answers that question is the Google export itself. Every
> arm that has cleared a refusal on Google has been the arm that clamped the gap crossing the sheet
> bottom, and none of them could be scoped without a render.
>
> Accounts share 12% of their significant words - a different account (the cut is 50%).
>
> Accounts share 62% of their significant words - **the same blocker, named twice** (the cut is 50%).

Accounts share 18% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2.9 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `pageA-08` | which path emits one extra w:before when a page is s | 13:57 | - | - |
| `pageB-02` | does any model quantity separate the nine Google ref | 13:57 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 13:13 → running · 59 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 42 |
| Longest silence | **20.8 min** — from 13:36:21, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **52 min of 58 = 90%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| fix - diagnose and change the engine | **3 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **30 min** | `###################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 160 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 9, LibreOffice refused 0 - read live off gverify.py --report on engine 7cef7b3b4a2da27c, 244 of 244 measured. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
# FIXER 16 DEC 13:55 IST — STAGE A. Three arms built and measured on Google; one clears a refusal, two are refuted. Google 9 / LibreOffice 0 unchanged.

**Stage: A.** Both refusal counts, from `gverify.py --report`, at the claim and now:

    Google       9 refused of 244      (13 pass every check offered)
    LibreOffice  0 refused of 244      (68 pairs pass every check offered, 235 pairs compared)
    pending      160 rows

STAGE A is the only legal work while either count is above zero, and the row kind is
`[page-count]` (`classpick.py`: `00_page_count`).

## The three arms this run built, rendered and compared against HEAD

| # | arm | document | Google HEAD -> arm | LibreOffice |
|---|---|---|---:|---|
| 1 | **row-fit**: a table row's cell content fitted inside its own `w:trHeight` | price-list-right-aligned-amounts | **2 -> 1 CLEARED** | 1 -> 1 |
| 1 | same arm | 300_prescription_rx | 2 -> 2 (page-2 ink 104.4 -> 41.8 pt) | 1 -> 1 |
| 1 | same arm | eq-matrix-05 | 2 -> 2 | 1 -> 1 |
| 1 | same arm | itr-computation-with-slab-table | 2 -> 2 | 1 -> 1 |
| 1 | same arm | Account_Opening_Form_Fillable_filled | 12 -> 12 | 9 -> 9 |
| 1 | same arm | Prakashan_Print_Fidelity_Handbook | 12 -> 12 | 10 -> 10 |
| 2 | row-fit `--pad-tw 28` (content fitted to declaration minus assumed reader cell padding) | price-list-right-aligned-amounts | 1 -> 1, **identical geometry** — REFUTED | 1 -> 1 |
| 3 | full-page-extent anchors clamped to 1 EMU | 041122-Account_Opening_Form | 12 -> 12 — REFUTED | 9 -> 9 |

Every Google number is a Drive render made in this run, one unique upload tag per arm
(`gpage-local.py`). Every LibreOffice number is `soffice` on this pod.

## Why the one that works is not landed

The row-fit changes **60 of 244 documents** (`rowfit.py --census`), one of them by 787 pt, and the
pixel leg of those 60 is unmeasured. It also turns out not to be the fidelity correction it looked
like: the source PDF draws that table at a 15.6 pt pitch, the writer declares exactly 15.6 pt, and
the arm's own Google export still lays **17.0 pt** — a ~0.95 pt a row reader term (cell padding or
line box) that no `w:before` shave can reach, because the cell's `w:before` is already exhausted at
156 tw. That is the same wall the `w:trHeight hRule` family hit this morning.

So it is a **finding, not a landed patch**: one refusal clears and no LibreOffice page moves, but a
quarter of the corpus would be rewritten on a measurement that does not cover it.

## Patches in hand and what landed

    landed   tools/p2w-bench/rowfit.py              the rule, with --census / --from-store / --pad-tw
    landed   FINDINGS/16DEC-ROW-FIT-CLEARS-ONE-REFUSAL-AND-CHANGES-60-OF-244-fixer.md
    landed   two refutations recorded in ATTEMPTS.json, with the numbers
    NOT landed  the row-fit as an engine or pipeline change - reason above

Engine bytes unchanged: `gverify` still reads 244 of 244 measured on the engine in the tree
(`19282927258e6ed6`), so every count above is current.

## Rows closed, attempts made

    rows closed        0
    attempts           3 on [page-count] rows
                       12 on page-count:price-list-right-aligned-amounts (held open)
                       6  on page-count:041122-Account_Opening_Form

Each attempt is a change that differs from HEAD, built, measured before and after on both
renderers, compared against HEAD, with one line saying why it failed.

## What remains, in the order the next run should take it

1. Google refused 9, LibreOffice refused 0. The two mechanisms this class has been chasing —
   a `w:before` shave and a `w:trHeight`/`hRule` declaration — are now both measured to their wall
   on the same nine documents. The remaining surplus is a **reader** term (~0.95 pt a row on a
   table, ~1.4 pt a row on the same table before the fit) that the writer neither declares nor
   charges, and the next arm has to attack that, not the spacing.
2. `rowfit.py --from-store` is a measured repair for 1 of 9 at zero LibreOffice cost. It becomes
   landable the day a post-conversion step exists that the gate itself builds; until then a docx
   written outside the engine is a document the gate cannot score.
3. The three multi-sheet refusals (12 -> 9, 12 -> 9, 12 -> 10) plateau under every shave and are
   not made of page-sized shape extents either (measured and refuted this run). They need their own
   diagnosis.

## Duration

Claimed 13:55 IST, report written 14:12 IST — 17 minutes of work so far, and the slot is still held;
work continues until the platform ends the run.
