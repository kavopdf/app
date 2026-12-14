# Fixer report - 2026-12-15 04:20

```
# P2W Fixer - Run Report

**15 Dec 2026 · slot 04:20 → 05:03 IST · 43 min**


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
| **Self-check** | **5 disagreement(s)** - restamped rows: 244 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (66 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (180 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 5 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-113.25%** — mean 6.71 → 14.32 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newspaper-2col-fullwidth-headline, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **229** re-measured on this engine - **0** of the 229 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **15** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:itr-computation-with-slab-table` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 04:40 | **reverted** | None/None | autoslack scope corrected to (written+googleExtra)>budget with the depth derived as the page's own debt: built, 244 converted, 34 of 244 differ from HEAD, full-corpus pixel measured on 221dfa9e2e13f84 |
| 04:40 | **reverted** | None/None | two forms of the same shave, both measured. (a) corrected scope + derived debt: this page unchanged 14.67->14.67 on the full corpus. (b) trailing-only form (shave only a gap with no ink after it, so d |
| 04:46 | **reverted** | 0/15 | spacer-split cumulative ledger made live (Ctx.spacerSplitTw read for the first time): 19 of 244 document.xml changed, 0 .txt; LibreOffice pixel leg 0 worse / 0 better on all 19 (share5 identical to 2d |
| 04:47 | **reverted** | 0/15 | spacer split OFF (SPACER_SPEND_FRAC=0, the pre-27-Nov w:line-only declaration) on the four refused table documents, measured through Drive with unique names: 041122 12->15, Fillable 12->16, Prakashan |
| 05:03 | **reverted** | 0/15 | hairline vertical anchor lift: lift an upright page-positioned anchored box back onto the sheet when it overhangs the foot by at most 2 pt. Aimed at 401_trifold_brochure p1, the one page of 41 the aud |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
> # Why nothing moved: the shave cannot pay a debt it creates itself
>
> Both arms this run were the same idea — take height out of a page Google spills — and both were
> measured on all 244, so the answer is not an opinion.
>
> **The debt is real and the model knows it.** `-Dp2w.debugFlow=1` on the tree says
> `300_prescription_rx exact=16002 google=18753 extra=2751 budget=16836`. The writer's own estimate
> already says Google will lay 1917 twips more than the sheet has. The arm that is supposed to pay
> that cannot, because its guard asks `googleExtraTwSeen > pageBudgetTw` — whether the excess alone
> beats the whole sheet — which is true on one document of 244 (`newsletter`, 19944 of 16836).
>
> **Fixing the guard works, and that is the problem.** With the scope corrected and the depth derived
> from the page's own debt, 34 documents change and the full-corpus measurement (243 scored on
> `221dfa9e2e13f840`) says: three documents worse — newsletter 6.31 → 90.37, 57_centred_title
> 8.46 → 91.92, 374_org_chart 5.47 → 15.16 — and the two refusals it was aimed at unchanged at
> 4.76 and 14.67. The shave moves the ink below the gap it empties, so the displacement IS the debt:
> 4110 twips on `300` is 205 pt of a line that has to land somewhere.
>
> **The ink-free form has nothing to pay with.** Restricting the shave to a gap with nothing drawn
> after it is free by construction and changes exactly one document, because no refused page has such
> a gap large enough. On `300` the biggest gap is `w:before="7754"` and there is a line after it; the
> only ink-free gap on the page is the hairline spacer at the end, whose value is 0.
>
> So there is no third form of this shave. What closes these pages has to be a change to the height
> model that does not move a mark — which is why the next step is the per-page audit, not another
> construct.
>
>
> # Why nothing moved: the row height was charging a line multiple as twips, and it closes no refusal
>
> `columnPage()` sets a column row's height to `flowTwOf(cell)`, and `flowTwOf` adds every `w:line` as
> **twips**. Under `lineRule="exact"` that is right; under `lineRule="auto"` a `w:line` of 240 means
> **one line**, and `spacing()` already solves `before` against that box. So every auto paragraph is
> declared 33 tw too tall at a 9 pt face.
>
> Measured on the source, not reasoned about: `newspaper-2col-fullwidth-headline` draws 9 pt lines at a
> 13.40 pt pitch (tops 364.23, 376.63, 389.03 ...), the cell writes 27 of them at
> `before="41" w:line="240" w:lineRule="auto"` = 14.05 pt, and the row comes out 11667 tw = 583.35 pt
> for a band the page drew 353.60 pt. The correction removes exactly the predicted 27 x 33 = 891 tw:
> 11667 -> 10776.
>
> On all 244, both renderers: LibreOffice refusals 6 -> 6 (no clear, no new). Google through gpage.py
> with a unique name per arm: newspaper 2 -> 2, 363_warranty_card 2 -> 2,
> Prakashan_Print_Fidelity_Handbook 19 -> 13 pages (source 10, still refused). Diffing every
> `w:trHeight` between a HEAD build and the arm build on the 18 documents refused on at least one
> renderer showed the arm touches only three of them; the other fifteen are byte-identical in their row
> heights, so no arm of this shape can close them. Zero refusals cleared on either renderer, so it was
> reverted rather than handed to the pixel leg.
>
> The rows that matter are `w:cantSplit` and taller than the band they describe: the newspaper's row is
> 538.80 pt after the correction against a 353.60 pt band, and the page has 22 pt of slack. The next arm
> on that document has to stop the row being taller than its band, and the last two attempts at that
> (clamp, and the floored box) each cost Google documents.
>
> The more valuable result is the instrument. `gh-to-drive.py` uploads a Doc named `<stem>`;
> `refresh-google.py` resolved each stem with `name = '<stem>.docx'` and took `fs[0]` - a name the
> writer has never written. So the Google leg scored whatever an older run had left under that name and
> stamped it with the engine in the tree: 244 uploaded, 98 exported, **74 of those 98 "refused" at 2
> pages for a 1-page source**, and three of them were byte-identical to HEAD and render 1 page through
> gpage.py. That number would have made this run revert a good patch or land a bad one. Fixed and
> proved: gh-to-drive records every id it creates in drive-manifest.json, refresh-google resolves
> through it (else the newest name match, never fs[0]), and the export through the resolved id renders
> 1 page for each of the three.
>
> Accounts share 11% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **3.7 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `page-01` | page-count-arms-triage:A - separate the 52 page-coun | 04:48 | - | - |
| `per--01` | per-page-audit-15:A - audit the 15 Google refusals p | 04:58 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 04:20 → 05:03 · 43 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 135 |
| Longest silence | **9.8 min** — from 04:48:56, after `pending.py: reading the pending gate` |
| Silences over 2 min | 4 |
| Time with no tool call | **24 min of 43 = 57%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **6 min** | `###` |
| fix - diagnose and change the engine | **13 min** | `#######` |
| measure or build - a conversion, screen or compile writes no beacon | **20 min** | `###########` |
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 232 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 15, LibreOffice refused 6 (corrected 14 Dec: the tool that owns both numbers, pagecount.py, says 15 and 6, and a 244-document Google page-count baseline measured the same 15). DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
