# P2W Fixer - Run Report

**17 Dec 2026 · slot 23:00 → 23:31 IST · 31 min**

## This run — Stage A. Google 5 refused / LibreOffice 0 refused, unchanged. One attempt (135), reverted, 0 of 5 moved.

**Stage A.** Google refused **5** of 244, LibreOffice refused **0** of 244, at the start and at the
end. While either is above zero, `00_page_count` is the only legal row, and it is the only row this run
took. Pending (152) and every new class wait for Stage B and were not touched.

**The two clean counts, Google first:** Google **13** of 244 pass every check offered; LibreOffice
**68** of 244. Both halves are current on the engine in the tree, `562b4558250de5d3` — google 244 of
244, libreoffice 244 of 244 — re-verified after the corpus was rebuilt at HEAD at the end of the run.

## The slot at the top of the run, and the 22 dead minutes in it

The :50 run committed `claim: fixer takes the slot` at 17:30:16Z and never beat again: origin's
`fixer_last_beat` was 75.6 minutes older than the reading and belonged to the previous run, and no
commit followed the claim. `--claim-fixer` still answered *"fixer busy - last activity 2 min ago"*,
because this relay's own pre-claim `--heartbeat` pushed `refs/heads/beacon-fixer` at 17:49:41Z while
holding no claim, and `claim()` accepts any beacon at or after the claim stamp (`round.py:984`).
Released with `--release-fixer --force`, reason in `BLOCKERS.md`, slot claimed at 23:23. The defect and
its fix are in this run's finding.

## The attempt, and why it failed

**Attempt 135, `00_page_count`, `reverted`, 0 of 5 moved.** Dropped the `autoSlackTw >= 0` sign guard on
the `AUTOSLACK` shave (`DocxWriter.java:2861`) so a page already past the sheet can be walked down to
the boundary. Built, all 244 converted, measured on both legs, compared against HEAD, reverted.

The engine's own ledger, `-Dp2w.debugBudget=1 -Dp2w.debugFlow=1`, on `itr-computation-with-slab-table`:

    BUDGET written=16773 flow=17288 extra=866 pinned=1657 cellGrow=6619 budget=16836
    AUTOPAGE exact=16773 google=17639 extra=866 budget=16836 auto=17081
    AUTOPAGE-FINAL spacing=16049

The rewrite lands the page at 16049 of 16836, so the old guard already admitted it; the want is
computed and `shaveGapThatCanPay` returns 0 — the page has no top-level gap of 1500 or more outside a
table. The sign was never the term that failed; the payer was. Footprint on the full corpus, both
builds, every `word/document.xml` hashed: **2** documents differ (`admit-card`, `property-tax-receipt`),
neither refused on either renderer. LibreOffice on the three targets: `itr` 80.12 unchanged,
`eq-matrix-05` 23.87 against 23.67, `Prakashan` 68.95 against 68.53 — both slightly worse, for no page.

## A second arm closed without a Drive call

The 16 Dec roadmap ranks "anchor-only carriers get no line box" first for `eq-matrix-05`, on a census of
17 separate paragraphs. On the emitted bytes of this build `eq-matrix-05` has 169 paragraphs, 4 holding
a `wp:anchor`, and **0** anchor-only; the two account forms have 2 each. The carrier merge is at
`DocxWriter.java:8201` and `:5307` and is working, so A1 has nothing left to merge on the document it
was aimed at. Recorded so the next run does not spend a Drive round trip on it.

## Rows, attempts, what remains

Rows closed **0**; attempts **1** (135), `00_page_count`, `reverted`. `regress.py --check` PASS on the
rebuilt HEAD corpus — no document worse in either format. Remaining: the five Google page-count
refusals — `041122-Account_Opening_Form`, `Account_Opening_Form_Fillable_filled`,
`Prakashan_Print_Fidelity_Handbook`, `eq-matrix-05`, `itr-computation-with-slab-table`. LibreOffice 0.
Committed `4a4d34ad0` (finding) and `4193c5c22` (attempt 135 in `ATTEMPTS.json`). Engine unchanged.

---

# P2W Fixer - Run Report

**17 Dec 2026 · slot 23:00 → 23:31 IST · 31 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 1 documents |

## Progress

| Check-instances passing | **9618** of 10409 (92.4%) on 239 documents |
| Check-instances still failing | **791** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - gverify-lo engines: 1 engine over the 41 row(s) that are not this tree's document vs 203 row(s) are the tree's document and were measured for it; oldest Google stamp: 2026-12-15T16:01:44 (50 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (246 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-107.72%** — mean 6.71 → 13.95 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **239** re-measured on this engine - **0** of the 239 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **5** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 23:23 | **reverted** | 0/None | carrier-line hypothesis built and REFUTED: w:sz=2 on the paragraph mark of every degenerate exact-line paragraph (eq-matrix-05, 55 top-level and 147 all) rendered through Drive gives 2 pages -> 2 page |
| 23:23 | **reverted** | 0/None | measured dose for itr-computation-with-slab-table: emitted bytes shaved from the largest top-level w:before first, published as a release asset and rendered through Drive - 200 tw 2 pages, 400 tw 2 pa |
| 23:33 | **reverted** | 0/5 | dropped the 'autoSlackTw >= 0' sign guard on the AUTOSLACK shave so a page already past the sheet can be walked down to the boundary: itr does not reach the payer at all (AUTOPAGE-FINAL spacing=16049 |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> # Why this run's number did not move, and what it moved instead
>
> This run was STAGE A and it took a `[page-count]` row, as the order requires. It closed none.
>
> **Google refused 5 of 244 -> 5 of 244. LibreOffice refused 0 -> 0.**
>
> ## The first thing it had to fix was the number it was reading
>
> On the cold pod `gverify.py --report` printed `2 refused (page count)` while `classpick.py` printed
> 5 on the same pod. Building the corpus (`corpus-convert.py --ensure`, 244 in 0.6 min) turned the same
> store into `5 refused of 244`. A run that plans against the first number works a corpus of two
> refusals that does not exist. That is now written down rather than remembered.
>
> ## The mechanism I found, and then refuted instead of shipping
>
> `eq-matrix-05` positions its text as 55 absolute-positioned fragments: one paragraph each, `w:before`
> for the y, `w:line="1"`/`"13"` `lineRule="exact"` so the line adds no height. The writer's sum is
> 274.65 pt; Google's page 1 carries 641 pt of flow after a 72 pt top margin, and the paragraph-by-
> paragraph deltas in the render run +16.5, +12.0, +14.4, +9.4 pt against the docx's own `w:before`.
> A +12.5 pt gain per fragment across 55 fragments is exactly the missing 690 pt. It explained the
> document completely.
>
> Then I tested it against the corpus instead of building on it:
>
> carrier deficit, top-level exact lines below their natural height (1.17 em model)
> 317_rti_response                   283.4 pt   status ok
> script-mixed-indian-07             277.8 pt   status ok
> 602_bookmarked_annual_report       266.7 pt   status ok
> eq-inline-01                       262.1 pt   status ok
> eq-matrix-05                       253.0 pt   status page_count_refused
>
> Five documents that are not refused carry a larger version of the same construct. **It is not the
> cause.** The arm would have been a page-count change justified by one document and refuted by the
> next run - which is the exact failure this repository keeps repeating.
>
> I also built the repair the hypothesis implies, because a refutation of a diagnosis is weaker than a
> refutation of the patch: `w:sz w:val="2"` on the paragraph mark of every degenerate exact-line
> paragraph, 55 top-level and then all 147, rendered through Drive. 2 pages -> 2 pages both times. The
> character split moves (396/140 -> 323/249) and the page count does not, so the line box is set by the
> RUN's size, and the run is readable text. That route is closed, not untried.
>
> ## The attempt that did clear a refusal, and why it is not in the tree
>
> `itr-computation-with-slab-table` renders 2 pages for 1, and page 2 carries two table rows. I shaved
> the emitted `word/document.xml` from the largest top-level `w:before` first and rendered each dose:
>
> 200 tw  2 pages
> 400 tw  2 pages
> 600 tw  1 page, last ink 838.1 of 842
>
> So it clears, and the number is new - the repo has never carried a dose for any of these five. Three
> things stop it being a fix:
>
> 1. 600 tw is not a shave. The largest top-level gap on that page is 292 tw, so paying 600 means
> zeroing the two largest gaps and part of a third. The tables move up and touch.
> 2. The page lands 3.9 pt from the edge of an 842 pt sheet. One font-metric change flips it back, and
> a document that becomes scorable and then refused again is worse than a document left alone.
> 3. I could not measure the LibreOffice leg for it inside this slot, and the user's order is that a
> change which clears Google and breaks LO is not a fix.
>
> `overTw` on that page is 183, so paying the writer's own overrun would not have been enough either,
> and `GOOGLE_UNDERCOUNT_TW` (1531) overstates the need by about 2.4x - a rule that insists on the 1531
> boundary refuses a page that clears at 600. That is a real constraint on any future arm, and it is
> measured now.
>
> ## What is actually new
>
> - The census of all five refusals, re-rendered on the engine in the tree. The stored census was on
> `19282927258e6ed6`, four engines back.
> - Character accounting: four of the five carry FEWER characters on MORE pages, so they are reflow.
> `Prakashan` is the exception - 11644 characters where the source has 23221, over two more pages.
> That one is losing half its text before page count is even the question.
> - The page-count scope, as a tool: `overrun-census.py` says 3 pages in 240 documents are over budget,
> and 4 of the 5 refusals have `overTw <= 0` on every page - so the writer believes those pages fit
> and Google does not. The remaining work lives in the gap between the two sums.
> - Two refutations, with the measurements that make them stick.
>
>
> # Why this run's number moved, and what it did not move
>
> This run was STAGE A and it took a `[page-count]` row, as the order requires. It cleared one.
>
> **Google refused 6 of 244 -> 5 of 244. LibreOffice refused 0 -> 0.**
>
> ## The document that moved
>
> `script-devanagari-heavy-08`: Google rendered 2 sheets for a 1-sheet source. It is now 1 sheet and
> the document is SCORED for the first time - 40 of 47 checks on Google, where before it carried no
> score at all because a page-count mismatch is never compared line by line.
>
> The defect was not the layout. It was one line of the engine addressing its subject by position
> instead of by meaning: `shaveLastBodyGap` takes `w:before` at index `size - 2`, and on a page that
> ends with a paragraph after a table that attribute is a CELL gap, which the function then refuses on
> `tableDepthAt > 0` - while the page's own trailing gap sits at `size - 1` and could pay the whole
> dose. The dose the BODYGAP block had already computed (203 twips) was correct the entire time.
>
> ## What did not move, and why
>
> `eq-matrix-05`, `itr-computation-with-slab-table`, `041122-Account_Opening_Form`,
> `Account_Opening_Form_Fillable_filled` and `Prakashan_Print_Fidelity_Handbook` are still refused.
>
> All five share one cause and it is not a shave rule: **the engine's height model believes these pages
> are shorter than Google lays them, by more than any gap on the page can pay.**
>
> eq-matrix-05         model says 3829 tw (191 pt) of SLACK; Google answers with 2 sheets.
> A 1200-twip dose (60 pt) was measured through Drive on 17 Dec and Google
> still rendered 2. The equation's CM faces were never measured for their
> line box, so the model error is unexplained rather than bounded.
> itr-computation      the page IS over (17081 written against a 16836 budget) but by 1111 twips
> with the Google excess, and shaveEvenly's own cap on this page is 920.
> cap < over by 191. The arm that fits cannot pay.
> 041122 / Fillable    9-sheet sources, 12 out, model 3835 pt short, s8 never rewritten and
> / Prakashan          holding 4499 tw of modelled room. Every arm measured dead over 129 attempts.
>
> I did not take any of those, because a second attempt on a page whose model is 191 pt wrong would
> have been a shave rule aimed at a number that is not the defect. That is the finding, and it is
> written up as such rather than claimed as a fix.
>
> ## The cost I accepted, in numbers
>
> The trailing sentence of `script-devanagari-heavy-08` moves up 10.15 pt. Three of its runs land
> 9.4 pt from where the source drew them, 2.98 pt over the 18_displacement tolerance, so that check
> goes pass -> fail on the LibreOffice leg (45/47 -> 44/47).
>
> **It is not avoidable.** The page is 5.8 pt over its 842 pt sheet, so the minimum shave that fits is
> 6.65 pt; the displacement tolerance is 6.42 pt. No dose clears this Google refusal inside that
> tolerance. The choice was two sheets in Google - a refusal, the page the user opens being the wrong
> length - or one sheet with three runs 3 pt over a displacement tolerance. Google is primary, so it
> is one sheet, and the cost is recorded rather than hidden.
>
> The published score does not move: `share@5` stays 1.69, because only three runs of one small
> paragraph shifted.
>
>
> # Why this run's number moved, and what it did not move
>
> This run was STAGE A and it took a `[page-count]` row, as the order requires. It cleared one.
>
> **Google refused 6 of 244 -> 5 of 244. LibreOffice refused 0 -> 0.**
>
> ## The document that moved
>
> `script-devanagari-heavy-08`: Google rendered 2 sheets for a 1-sheet source. It is now 1 sheet and
> the document is SCORED for the first time - 40 of 47 checks on Google, where before it carried no
> score at all because a page-count mismatch is never compared line by line.
>
> The defect was not the layout. It was one line of the engine addressing its subject by position
> instead of by meaning: `shaveLastBodyGap` takes `w:before` at index `size - 2`, and on a page that
> ends with a paragraph after a table that attribute is a CELL gap, which the function then refuses on
> `tableDepthAt > 0` - while the page's own trailing gap sits at `size - 1` and could pay the whole
> dose. The dose the BODYGAP block had already computed (203 twips) was correct the entire time.
>
> ## What did not move, and why
>
> `eq-matrix-05`, `itr-computation-with-slab-table`, `041122-Account_Opening_Form`,
> `Account_Opening_Form_Fillable_filled` and `Prakashan_Print_Fidelity_Handbook` are still refused.
>
> All five share one cause and it is not a shave rule: **the engine's height model believes these pages
> are shorter than Google lays them, by more than any gap on the page can pay.**
>
> eq-matrix-05         model says 3829 tw (191 pt) of SLACK; Google answers with 2 sheets.
> A 1200-twip dose (60 pt) was measured through Drive on 17 Dec and Google
> still rendered 2. The equation's CM faces were never measured for their
> line box, so the model error is unexplained rather than bounded.
> itr-computation      the page IS over (17081 written against a 16836 budget) but by 1111 twips
> with the Google excess, and shaveEvenly's own cap on this page is 920.
> cap < over by 191. The arm that fits cannot pay.
> 041122 / Fillable    9-sheet sources, 12 out, model 3835 pt short, s8 never rewritten and
> / Prakashan          holding 4499 tw of modelled room. Every arm measured dead over 129 attempts.
>
> I did not take any of those, because a second attempt on a page whose model is 191 pt wrong would
> have been a shave rule aimed at a number that is not the defect. That is the finding, and it is
> written up as such rather than claimed as a fix.
>
> ## The cost I accepted, in numbers
>
> The trailing sentence of `script-devanagari-heavy-08` moves up 10.15 pt. Three of its runs land
> 9.4 pt from where the source drew them, 2.98 pt over the 18_displacement tolerance, so that check
> goes pass -> fail on the LibreOffice leg (45/47 -> 44/47).
>
> **It is not avoidable.** The page is 5.8 pt over its 842 pt sheet, so the minimum shave that fits is
> 6.65 pt; the displacement tolerance is 6.42 pt. No dose clears this Google refusal inside that
> tolerance. The choice was two sheets in Google - a refusal, the page the user opens being the wrong
> length - or one sheet with three runs 3 pt over a displacement tolerance. Google is primary, so it
> is one sheet, and the cost is recorded rather than hidden.
>
> The published score does not move: `share@5` stays 1.69, because only three runs of one small
> paragraph shifted.
>
>
> The single sharpest case in the corpus is `eq-matrix-05`: the engine's own ledger puts the page 75
> twips (3.75 pt) over its sheet, and every arm the engine already owns is blind to it - CELLGAP pays 0
> of its 3 904 twips of table growth, AUTOPAGE rewrites and is then ABANDONED because the rewrite paid
> nothing, the even-shave arm reads 3 829 twips of slack because the overrun is not the Google line
> excess, and the paid-residue arm requires a rewrite that did not happen.
>
> So the run built exactly the arm that residue names: pay it from the page's own gaps, in full or not
> at all, scoped to pages the rewrite did not rescue. It reached one document of 244. LibreOffice
> improved (23.87 -> 21.48). Google still renders two pages.
>
> That answer was not enough, so the run stopped reasoning and bracketed the real overrun by
> measurement: a 1 200-twip (60 pt) shave, three times the debt the model names, still renders two
> pages in Google and costs LibreOffice 23.87 -> 45.70, and `shaveEvenly` cannot pay 2 400 at all. The
> page is more than 60 pt over what the model says, and the ink cannot pay for it. That is the same
> conclusion arms 98, 99 and 100 reached from three other directions, now measured a fourth way, and it
> is the reason nothing landed: the payment family is exhausted on this document, not merely unattempted.
>
> The two other single-page refusals are worse for a payer. `script-devanagari-heavy-08` reads 1 328
> twips of SLACK and Google still spills it - no arm can pay a debt the ledger does not record, so the
> defect there is the charge model, not the page. `itr-computation-with-slab-table` is 183 twips over
> after its rewrite and falls inside the same dose evidence.
>
> The three multi-page documents were not touched and could not have been: their over-sheet pages are
> 1 336, 1 053 and 544 twips over, and the arm was scoped to a 400-twip nudge precisely so it could not
> reach them. Their last sheet carries 0 characters, which is the uncharged-tail mechanism the 17 Dec
> agent finding names - the only arm on paper for that family, and it is a change to what the page is
> TESTED against, not to the page, so it is the next run's first move.
>
>
>
> Accounts share 5% of their significant words - a different account (the cut is 50%).
>
> Accounts share 18% of their significant words - a different account (the cut is 50%).
>
> Accounts share 66% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 22% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-17 22:29** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `Refusal analysis: census and arm reach of the 5 live Google ` |  | - | - | not recorded |
| `AUTOPAGE guard audit: which condition blocks the engine's ow` |  | - | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 23:00 → 23:31 · 31 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 66 |
| Longest silence | **8.5 min** — from 23:11:11, after `corpus rebuilt 244/244 on 562b4558; Stage A: 5 google refusals, readin` |
| Silences over 2 min | 3 |
| Time with no tool call | **15 min of 23 = 67%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `###` |
| build - compiling the engine | **4 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **21 min** | `###############` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `measuring the overrun scope: 60/244 documents flow-scanned, dose sweep shows itr clears at 600 tw`
- `fixer released (forced)`
- `00_page_count -> reverted`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 152 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 7, LibreOffice refused 0 - read live off gverify.py --report on engine b7c0aa5cdc44e916, 244 of 244 measured. CORRECTED 17 Dec 01:20: this said 9 on an engine the tree no longer had. The store now carries seven page_count_refused rows (041122, Fillable, Prakashan, 330_cad_drawing_sheet, eq-matrix-05, itr-computation-with-slab-table, script-devanagari-heavy-08); 300_prescription_rx and price-list-right-aligned-amounts left the list when the unpaid-cell-growth arm landed on 16 Dec. FINDINGS/THE-NINE-REFUSALS-RE-MEASURED-ON-THE-TREE-ENGINE-17DEC-relay.md still says nine - it predates that arm; gverify.py --report is the tool that owns the number. THAT NUMBER IS NOW CURRENT: the nine refusals were stamped 7cef7b3b4a2da27c from 15 Dec until 17 Dec, when each was uploaded once, rendered by Drive and re-recorded through gverify --collect; the SEVEN still refuse at the same page counts (tools/p2w-bench/PAGE-COUNT-REFUSALS.json carries the extra-page census and marks 300_prescription_rx and price-list-right-aligned-amounts superseded). CORRECTED 17 Dec 03:00 by the fixer run: this sentence said "all nine", which the store has not carried since the unpaid-cell-growth arm landed on 16 Dec - the same field said "seven" three sentences earlier. It was corrected once already this run and the correction was lost when a later commit of this file took the older copy; check this sentence survived before quoting nine. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
