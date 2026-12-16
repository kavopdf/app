# Fixer report - 2026-12-16 17:59

```
# P2W Fixer - Run Report

**16 Dec 2026 · slot 17:59 → running IST · 46 min**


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
| **Self-check** | **4 disagreement(s)** - gverify engines: 2 engines: 7cef7b3b4a2da27c=236, 19282927258e6ed6=8 vs a store must hold one engine, or every count is a sum across builds; gverify-lo engines: 2 engines: 7cef7b3b4a2da27c=236, 19282927258e6ed6=8 vs a store must hold one engine, or every count is a sum across builds; gate snapshot: taken 2026-12-07 17:06 (218 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 18:40 | **reverted** | 0/244 | NEGATIVE w:before (behind -Dp2w.autoNeg=1): a floored fragment written as w:line=240 auto with w:before=drawn-240 gives LibreOffice pitch=before+line=drawn and Google pitch=before+1.18em=drawn, so bot |
| 18:40 | **reverted** | 0/244 | THE FLOOR WRITES A TWIP COUNT INTO A 240THS FIELD (behind -Dp2w.floorUnit=1, min-bounded by the twip reading). lineOut=round(240*pitchTw/natTw), natTw=AUTO_LINE_EM*size*20. MEASURED LibreOffice on 300 |

## Why nothing moved, in this run's own words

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
>   exact with a hairline   LibreOffice 0.65 pt, Google a full line        (HEAD, the defect)
>   auto with a small line  LibreOffice clamps at half a line, Google tiny  (the floor family, refuted)
>   auto + negative before  LibreOffice breaks the page                    (refuted here, 1 sheet -> 30)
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

### The run before this one said

> Nothing moved because the one arm this run could build attacks the right construct with the wrong
> payer, and the measurement says so in a way no constant can fix.
>
> The construct is real and it is proven: with `googleExtraTwSeen` paid out of a page's last non-zero
> gap at reserve 800, `price-list-right-aligned-amounts` renders **1 page in Google for a 1-page
> source**, and the control built from the same tree renders **2** - both measured through Drive this
> run, unique names, same route. That is a fourth document on which the clamp works.
>
> What refuses it is the blast radius: **97 of 244 documents change, 92 of them not refused in Google
> at all**, and narrowing the arm to the pages the engine's own charge already puts over the paper still
> changes 93. A reserve taken against the paper fires on every page within it of the paper - that is the
> family of arms the brief already records as refuted, and it is why this one was reverted instead of
> landed.
>
> The diagnosis is not "the constant is wrong". It is that **`googleExtraTwSeen` is a charge, not a
> verdict**: it puts 93 documents over the paper on at least one page while only 9 are refused, so no
> threshold on it separates the page that Google breaks from the page it lays correctly. The next arm
> has to build the signal that does - the one gap that crosses the sheet bottom, on the page whose flow
> is what makes it cross - and then pay from that gap alone.
>
> The other half of the run is why this diagnosis was even possible: the slot opened on a pod with no
> built corpus, and both reports read `0 clean` over a store holding 13 clean rows that were
> byte-identical to the build. Two minutes of `corpus-convert.py --ensure` turned `8 verified | 0 clean |
> 0 refused` into `244 verified | 13 clean | 9 refused`, and the patch that landed this run makes both
> reports say "the corpus is not built" instead of printing a zero.

Accounts share 15% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **3.3 h ago** |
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
| Slot window | 17:59 → running · 46 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 42 |
| Longest silence | **24.3 min** — from 18:08:49, after `corpus-slice: 10 of 184 converted` |
| Silences over 2 min | 4 |
| Time with no tool call | **38 min of 44 = 87%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| build - compiling the engine | **2 min** | `#` |
| fix - diagnose and change the engine | **5 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **29 min** | `###############` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **3 min** | `##` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `STAGE A: measuring Google line pitch vs declared on eq-matrix-05`
- `floorUnit arm: LO 800.6 vs source 800.9, Google 2 pages 1 line over; running corpus regression`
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 159 item(s) you can close - run pending.py and take them in its order before the class below. STAGE A is still the only work: Google refused 9, LibreOffice refused 0 - read live off gverify.py --report on engine 7cef7b3b4a2da27c, 244 of 244 measured. The 15 / 6 that stood here until now was written 14 Dec and no tool produced it after that. A w:before SHAVE CLEARS 6 OF THE 9 to their source page count (15 Dec, Drive, unique tag per arm): script-devanagari-heavy-08 and price-list-right-aligned-amounts at 20 pt, 300_prescription_rx and 330_cad_drawing_sheet at 120 pt, itr-computation-with-slab-table and eq-matrix-05 at 240 pt; 041122 / Fillable / Prakashan each lose one surplus sheet 12 -> 11 and plateau. REFUTED ON THE PIXEL LEG - share5 1.69 -> 47.36 on script-devanagari-heavy-08, 23.67 -> 38.79 on eq-matrix-05, five of six worse. Do not re-run it unchanged; see FINDINGS/15DEC-W-BEFORE-SHAVE-CLEARS-6-OF-9-GOOGLE-REFUSALS-WITH-THE-DOSE-TABLE-fixer.md and SPILL-DOSE.json. THE UNTRIED ARM WITH NO PIXEL COST: 300_prescription_rx at 60 pt had a second sheet with NO text block on it - a counter, not a sheet. gverify.py --report already flags such a page as EMPTY. NO MODEL-SIDE SCOPE EXISTS FOR A DOSED SHAVE: 52 of 244 documents sit within 500 tw of their budget and 45 of them are not refused. DO NOT RE-MEASURE OR RE-BUILD THE atLeast ARM - IT IS REFUTED ON THE FULL CORPUS. Measured 14 Dec on 243 documents against a clean-HEAD control build (patch FINDINGS/patches/atleast-reader-face-guard-13DEC-fixer.patch, applied, engine rebuilt, 244 converted, 243 scored; then app/ reverted, rebuilt, 244 converted, 243 scored again on the same pod): 81 documents WORSE on share5 and 24 better, 138 unchanged. The Indic families still take the absolute declaration (script-devanagari-heavy-08 1.69->47.62, script-kannada-05 8.47->50.81, script-telugu-03 3.67->42.70, script-bengali-02 2.84->40.34, script-malayalam-06 5.29->34.38), and so do Latin documents nowhere near an Indic face (electricity-bill 28.83->41.67, mobile-bill 29.56->41.26, purchase-order 18.44->29.14, mutual-fund-statement 19.50->32.61), so the reader-face table does not gate the construct and moving its constant is not the fix. The arm's Google half is real (6 refusals cleared, 0 Google document worse, 13 Dec) and its LO half costs 81 documents: that is a trade, not a patch. THE NEXT ATTEMPT IS TO SCOPE IT TO THE PAGES THE ENGINE'S OWN MODEL SAYS OVERFLOW, the way the landed 6fc88ecea scoped the auto line box (ctx.autoPage / googleLineExcessTw, 121 of 244 carrying it, share5 moved 0 of 243). Read FINDINGS/THE-ATLEAST-READER-FACE-ARM-COSTS-81-DOCUMENTS-MEASURED-ON-A-CLEAN-HEAD-CONTROL-14DEC-fixer.md before touching this class. CONTROL TABLE IS FREE: a clean build of HEAD reproduces benchmarks/RANKING.csv byte-identically on all 243 rows (only STATE.json ran_at moved, verdict 'OK: no regressions against baseline'), so the committed table IS the clean-HEAD control and only the arm needs measuring. A full leg costs 91 s to convert at -j 4 plus about 20 min to score 243 at ~5 s a document. FIXED THIS RUN: p2w.py's soffice retry re-entered itself with no depth cap, so a truncated .docx retried every 1 s until the deadline and spent two whole measurement budgets on one file (0 documents measured in two passes of --budget 210). It is now depth-capped at one, as its own comment always said; a document that survives both attempts is logged as unrendered. A conversion killed at the 300 s call limit leaves truncated .docx behind - check zip validity before trusting a corpus build.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
