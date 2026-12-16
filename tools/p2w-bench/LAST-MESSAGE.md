# P2W Fixer - Run Report

**16 Dec 2026 · slot 20:57 → running IST · 31 min**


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
| **Self-check** | **5 disagreement(s)** - .txt age: measured 6.0 h ago vs nothing re-measures it on a schedule; gverify engines: 2 engines: 7cef7b3b4a2da27c=236, 19282927258e6ed6=8 vs a store must hold one engine, or every count is a sum across builds; gverify-lo engines: 2 engines: 7cef7b3b4a2da27c=236, 19282927258e6ed6=8 vs a store must hold one engine, or every count is a sum across builds |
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
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 21:18 | **reverted** | 0/15 | THE EMPTY-CELL MARK SIZE - BUILT, CONVERTED, AND MEASURED ON GOOGLE, AND THE PAGE COUNT DID NOT MOVE ON ANY OF 15 DOCUMENTS. The construct: a mark-only <w:p> in a table cell declaring w:line="1" w:lin |

## Why nothing moved, in this run's own words

> Nothing moved because the arm this run built was aimed at a bucket that is not the payer, and the
> measurement that says so is the one the run took: on `Account_Opening_Form_Fillable_filled`, 194
> mark-only table-cell paragraphs had their inherited 10 pt mark cut to 1 pt, LibreOffice's page count
> held at 9 on all 25 affected documents, and Google's page count held at 12 on all 15 documents put in
> front of it - nine refused plus six controls. Zero closed, zero added.
>
> The bucket was nominated by both of this run's sub-agent reports on the nine refused documents, from
> the arithmetic 184 empty paragraphs x 11.8 pt = 2035 pt = 2.42 sheets on 041122. That arithmetic is
> wrong and it is wrong for a reason that generalises: a table row is as tall as its tallest cell, not
> the sum of its cells, so summing per-paragraph height over every cell of a row counts a row's height
> once per cell in it. Any run that prices a bucket by summing over cell paragraphs will overstate it by
> the row count.
>
> The arm was not a no-op on layout - 300_prescription_rx page 1 ink bottom moved 837.9 to 797.9, 40 pt
> of Google flow height recovered from three paragraphs, against a footer spill of 41.8 pt - so the
> construct is real and worth 40 pt on a document that is now 2.3 pt from closing. It is reverted only
> because it lands no page, and landing it would have put 32 unmeasured documents in front of Google on
> the strength of six controls.
>
> What the run did land is the instrument that makes the next arm aimable. `gprofile.py` prints the y of
> the lowest ink on every page of the Google export against the source. `gpage-local.py` reports one
> number and every arm on this row for two weeks was chosen from it: the line-box re-parameterisation,
> the floored line, the auto construct, the crossing-gap clamp, the negative w:before. All five moved the
> total; none was aimed at a page. The profile shows the nine refusals are not one defect. Four are a
> 41.8 to 83.6 pt orphan pushed onto a second page. eq-matrix-05 is not: its source is half a sheet at
> 496.8 pt and Google lays 1006 pt of it, twice the height, which is Google's charge on 38 paragraphs
> written w:line="13" exact - 0.65 pt in LibreOffice, a full line in Google. And
> price-list-right-aligned-amounts is not a height problem at all: page 1 ended at 740.8 with 101.2 pt
> free and Google pushed a 60.5 pt block anyway, which is what a row carrying a w:trHeight above its
> drawn content does. That is the next arm and it is cheap.

### The run before this one said

>
>
>
>
> Nothing moved because the two arms that could serve BOTH renderers were measured and neither can be
> landed, and the reason is a property of the construct rather than a constant to tune.
>
> The construct is now located beyond argument. On eq-matrix-05, same bytes, three renders: the source
> draws its last baseline at 494.2 pt, LibreOffice lays the same document at 494.2 pt, and Google lays it
> at 752.8 pt with a second sheet. LibreOffice reproduces the source to 0.0 pt, so the writer's placement
> is right and the 258.6 pt is Google's charge on the 38 paragraphs written w:line="13" exact - 0.65 pt in
> LibreOffice, a full line in Google, which does not implement exact.
>
> There are only three ways to write a sub-line paragraph, and this run measured the third:
>
> exact with a hairline   LibreOffice 0.65 pt, Google a full line        (HEAD, the defect)
> auto with a small line  LibreOffice clamps at half a line, Google tiny  (the floor family, refuted)
> auto + negative before  LibreOffice breaks the page                    (refuted here, 1 sheet -> 30)
>
> The third was the one shape that gives both readers the drawn pitch with no ink moving in either. It is
> unavailable: a paragraph carrying a negative w:before starts a new sheet in LibreOffice, 108 of them and
> 30 sheets where HEAD has 1. So the fragment cannot be a paragraph of its own, and every remaining fix is
> a merge rather than an attribute - the writer has to append the fragment's runs to the paragraph above
> with a tab stop at the fragment's own left indent. That is a writer change, not a property, and it is
> the only unmeasured arm left in this class that can serve both renderers.
>
> The second arm - the floor writing a twip count into a field that means 240ths of a line - is correct
> and it is measured: it takes 300_prescription_rx's header from 218.0 pt back to 181.7 against the
> source's 181.5, its page last ink from 836.9 to 800.6 against the source's 800.9, and on Google it
> takes page 2 from two footer lines to one, page 1 ending at 837.9 of 842. It is 24 pt from clearing a
> refusal and it does not clear one, and flipping it to default-on changes the engine fingerprint, which
> makes 244 documents owe a Google re-measurement that this slot cannot pay for. Landing it anyway is the
> one thing OWNERSHIP.md 4b forbids.
>
> So: no refusal cleared, no engine change landed, and the two attempts are the evidence. What did land
> is the localisation, the refutation, and a tool that stops a two-build comparison from being answered
> with one build's render - which is how the first table in this run read 36 better and 14 worse and the
> right answer was 9 and 2.

Accounts share 20% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **6.0 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 20:57 → running · 31 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 37 |
| Longest silence | **17.2 min** — from 20:58:21, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **24 min of 30 = 79%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **4 min** | `####` |
| fix - diagnose and change the engine | **3 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **17 min** | `#############` |
| record - attempt, handoff, class rows | **4 min** | `###` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 158 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 9, LibreOffice refused 0 - read live off gverify.py --report on engine 7cef7b3b4a2da27c, 244 of 244 measured. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## Stage A, the two refusal counts that decide it

| | |
|---|---|
| **Google refused (page count)** | **9** of 244 — Google is primary |
| **LibreOffice refused (page count)** | **0** of 244 — secondary, and quoted beside the Google number, never alone |

Read live this run from `gverify.py --report` on the engine in the tree, `19282927258e6ed6`, 244 of
244 measured. Stage A holds: while Google refuses 9, the only legal row is `00_page_count`. Stage B
(`pending.py`: 158 rows) and Stage C (243 of 244 clean on both renderers) are both blocked behind
those nine and were not touched. **Rows closed this run: 0. Patches landed: none — the one arm was
measured and reverted. Run length: 20:58 → 22:2x IST.**

**What the run did land, and it is the reason to read it:** `tools/p2w-bench/gprofile.py`. The row has
been worked for two weeks from a single number, the page count, and every arm was chosen from it. The
profile prints the y of the lowest ink on every page of the Google export against the source, and on
the nine refused documents it separates two defects that were one before: four are a 41.8–83.6 pt
orphan pushed onto a second page (`300_prescription_rx` is 2.3 pt from closing), `eq-matrix-05` is
twice the source's height and needs a different search, and `price-list-right-aligned-amounts` pushed
a 60.5 pt block off a page that had **101.2 pt free** — a should-have-fitted, which is a row carrying a
`w:trHeight` above its drawn content, and that is the cheapest next arm on this row.
