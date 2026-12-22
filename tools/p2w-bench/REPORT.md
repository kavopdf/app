# Fixer report - 2026-12-22 14:58

```
# P2W Fixer - Run Report

**22 Dec 2026 · slot 14:58 → running IST · 29 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **21** |
| Clean across **all** engines | **21** of 244 - the tree-engine number above plus 0 row(s) still carrying an older engine |
| **Documents clean in LibreOffice** | **70** on the engine in the tree, **70** across all engines, 0 refused |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **47** documents - one class fix finishes each outright |
| 2 checks from clean | 49 documents |
| 3 or more | 127 documents |

## Progress

| Check-instances passing | **9785** of 10637 (92.0%) on 244 documents |
| Check-instances still failing | **852** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Restamp proof | 154 restamped row(s): 154 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-18T08:55:19 (97 h ago); gate watermark: 21 of 68 frozen row(s) still open (taken 2026-12-07 17:06) |
| Document-moves this run | **0** — 5 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **33** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-122.60%** — mean 6.71 → 14.95 |
| Regressions | **143** (a rise over 0.05 on share5) — legal-indian-court-03, product-catalogue-code-left-price-right, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **21** of the **244** re-measured on this engine - **0** of the 244 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 10 of the 243 compared - a renderer the user does not open |
| Moved but still open | **23** — improved, not fixed |
| Classes solved | 0 of 38 clear — 38 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `open:form16-part-b` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 15:08 | **reverted** | None/None |  |
| 15:08 | **reverted** | 0/1 | behindDoc="1"->"0" on the 349 text-bearing floating text boxes (DocxWriter.anchorShape:8684), one character, built and measured in BOTH renderers: Google export 10 pages / 11,693 chars BEFORE and 10 pages / 11,693 chars AFTER (identical to the character); LibreOffice 23,430 -> 23,424 chars, 10 pages |
| 15:13 | **reverted** | None/None |  |
| 15:19 | **reverted** | None/None |  |
| 15:19 | **reverted** | 0/1 | diagnosis, no change kept: the running foot lands 134.8 pt high on both pages (source 811.4, ours 676.6 of a 841.9 pt sheet). -Dp2w.traceLines says the writer placed it at y=816.38 with before=6580; the bytes carry before=3882 w:line=240 auto; a probe at flowRow's spacing() call prints squeeze=1.000 |

## Why nothing moved, in this run's own words

> # Why nothing moved, in this run's own words
>
> Nothing moved because both rows I took were at their third and last attempt, and the arms I brought
> were refuted by measurement rather than by reading — which is the right outcome for a run that cannot
> land a change, but it means the clean counts did not move.
>
> **Row 1, `Prakashan_Print_Fidelity_Handbook`.** The 19 Dec finding named the construct: 349 floating
> text boxes carrying 12,023 characters, and Google's import drops their text. The arm I tested was the
> z-order reading of it — behind the text versus in front of it — because that is the one part of the
> finding nobody had measured, and because it is one character. Google's export came back identical to
> the character: 10 pages, 11,693 characters, both legs. So the loss is the construct, not its stacking
> order, and `allowOverlap`, `layoutInCell` and `relativeFrom` fall with it.
>
> That measurement made the attribution the valuable part, so I took it: `-Dp2w.debugAnchorSite=1` says
> 361 of the document's 402 anchored boxes come from one call site, the `ctx.positioned` cascade in
> `para()`, not from any gap rule. Seven zero-gap anchors switch the page to positioned and 361 follow.
> That is why every earlier attempt framed as "the gap is too wide" was aimed at the wrong 7 boxes.
>
> Then I measured the obvious next arm — turn the cascade off — and it failed in the opposite direction:
> Google goes from 10 pages to 19 and the characters come back (11,693 → 15,972). Nine extra pages is a
> page-count refusal, which STAGE A says must stay at zero. So the cascade is not the accident that
> loses the text; it is what keeps Google at the source's page count. Both ways out of that row are now
> measured dead, and that is worth more to the next run than a patch would have been.
>
> **Row 2, `374_org_chart`.** This one looked tractable and was not. Our render visibly collides — the
> name line sits 5.64 pt under the title where the source has 11.38 pt — because a 6.5 pt run is written
> in a 9-twip exact line box inside a 100-twip row, so nothing grows the row and the glyphs overflow
> upward. The repair floors the box at the run's natural height and grows the row to match. It works:
> the collision is gone and the LibreOffice render is clean. And Google's 18_displacement gets worse —
> 16 runs out of tolerance become 20, med_dy 8.6 → 12.3 — because the real 68 pt error on that page is
> the table growing in Google, and growing the rows adds to it.
>
> So the run's honest summary is: two mechanisms named precisely, four arms refuted with numbers in
> both renderers, no document made worse, and nothing landed. The lesson the next run should take is in
> `HANDOFF.md` — on a table, declare the row height Google honours instead of growing the rows to fit
> the text, and probe the foot's 68 pt against the top row's 2.6 pt before touching any line box.

### The run before this one said

> # Why nothing moved, in this run's own words
>
> Nothing moved because both rows I took were at their third and last attempt, and the arms I brought
> were refuted by measurement rather than by reading — which is the right outcome for a run that cannot
> land a change, but it means the clean counts did not move.
>
> **Row 1, `Prakashan_Print_Fidelity_Handbook`.** The 19 Dec finding named the construct: 349 floating
> text boxes carrying 12,023 characters, and Google's import drops their text. The arm I tested was the
> z-order reading of it — behind the text versus in front of it — because that is the one part of the
> finding nobody had measured, and because it is one character. Google's export came back identical to
> the character: 10 pages, 11,693 characters, both legs. So the loss is the construct, not its stacking
> order, and `allowOverlap`, `layoutInCell` and `relativeFrom` fall with it.
>
> That measurement made the attribution the valuable part, so I took it: `-Dp2w.debugAnchorSite=1` says
> 361 of the document's 402 anchored boxes come from one call site, the `ctx.positioned` cascade in
> `para()`, not from any gap rule. Seven zero-gap anchors switch the page to positioned and 361 follow.
> That is why every earlier attempt framed as "the gap is too wide" was aimed at the wrong 7 boxes.
>
> Then I measured the obvious next arm — turn the cascade off — and it failed in the opposite direction:
> Google goes from 10 pages to 19 and the characters come back (11,693 → 15,972). Nine extra pages is a
> page-count refusal, which STAGE A says must stay at zero. So the cascade is not the accident that
> loses the text; it is what keeps Google at the source's page count. Both ways out of that row are now
> measured dead, and that is worth more to the next run than a patch would have been.
>
> **Row 2, `374_org_chart`.** This one looked tractable and was not. Our render visibly collides — the
> name line sits 5.64 pt under the title where the source has 11.38 pt — because a 6.5 pt run is written
> in a 9-twip exact line box inside a 100-twip row, so nothing grows the row and the glyphs overflow
> upward. The repair floors the box at the run's natural height and grows the row to match. It works:
> the collision is gone and the LibreOffice render is clean. And Google's 18_displacement gets worse —
> 16 runs out of tolerance become 20, med_dy 8.6 → 12.3 — because the real 68 pt error on that page is
> the table growing in Google, and growing the rows adds to it.
>
> So the run's honest summary is: two mechanisms named precisely, four arms refuted with numbers in
> both renderers, no document made worse, and nothing landed. The lesson the next run should take is in
> `HANDOFF.md` — on a table, declare the row height Google honours instead of growing the rows to fit
> the text, and probe the foot's 68 pt against the top row's 2.6 pt before touching any line box.
>
>
> # Why nothing moved, in this run's own words
>
> Nothing moved because both rows I took were at their third and last attempt, and the arms I brought
> were refuted by measurement rather than by reading — which is the right outcome for a run that cannot
> land a change, but it means the clean counts did not move.
>
> **Row 1, `Prakashan_Print_Fidelity_Handbook`.** The 19 Dec finding named the construct: 349 floating
> text boxes carrying 12,023 characters, and Google's import drops their text. The arm I tested was the
> z-order reading of it — behind the text versus in front of it — because that is the one part of the
> finding nobody had measured, and because it is one character. Google's export came back identical to
> the character: 10 pages, 11,693 characters, both legs. So the loss is the construct, not its stacking
> order, and `allowOverlap`, `layoutInCell` and `relativeFrom` fall with it.
>
> That measurement made the attribution the valuable part, so I took it: `-Dp2w.debugAnchorSite=1` says
> 361 of the document's 402 anchored boxes come from one call site, the `ctx.positioned` cascade in
> `para()`, not from any gap rule. Seven zero-gap anchors switch the page to positioned and 361 follow.
> That is why every earlier attempt framed as "the gap is too wide" was aimed at the wrong 7 boxes.
>
> Then I measured the obvious next arm — turn the cascade off — and it failed in the opposite direction:
> Google goes from 10 pages to 19 and the characters come back (11,693 → 15,972). Nine extra pages is a
> page-count refusal, which STAGE A says must stay at zero. So the cascade is not the accident that
> loses the text; it is what keeps Google at the source's page count. Both ways out of that row are now
> measured dead, and that is worth more to the next run than a patch would have been.
>
> **Row 2, `374_org_chart`.** This one looked tractable and was not. Our render visibly collides — the
> name line sits 5.64 pt under the title where the source has 11.38 pt — because a 6.5 pt run is written
> in a 9-twip exact line box inside a 100-twip row, so nothing grows the row and the glyphs overflow
> upward. The repair floors the box at the run's natural height and grows the row to match. It works:
> the collision is gone and the LibreOffice render is clean. And Google's 18_displacement gets worse —
> 16 runs out of tolerance become 20, med_dy 8.6 → 12.3 — because the real 68 pt error on that page is
> the table growing in Google, and growing the rows adds to it.
>
> So the run's honest summary is: two mechanisms named precisely, four arms refuted with numbers in
> both renderers, no document made worse, and nothing landed. The lesson the next run should take is in
> `HANDOFF.md` — on a table, declare the row height Google honours instead of growing the rows to fit
> the text, and probe the foot's 68 pt against the top row's 2.6 pt before touching any line box.
>
>
> # Why nothing moved, in this run's own words
>
> Nothing moved because both rows I took were at their third and last attempt, and the arms I brought
> were refuted by measurement rather than by reading — which is the right outcome for a run that cannot
> land a change, but it means the clean counts did not move.
>
> **Row 1, `Prakashan_Print_Fidelity_Handbook`.** The 19 Dec finding named the construct: 349 floating
> text boxes carrying 12,023 characters, and Google's import drops their text. The arm I tested was the
> z-order reading of it — behind the text versus in front of it — because that is the one part of the
> finding nobody had measured, and because it is one character. Google's export came back identical to
> the character: 10 pages, 11,693 characters, both legs. So the loss is the construct, not its stacking
> order, and `allowOverlap`, `layoutInCell` and `relativeFrom` fall with it.
>
> That measurement made the attribution the valuable part, so I took it: `-Dp2w.debugAnchorSite=1` says
> 361 of the document's 402 anchored boxes come from one call site, the `ctx.positioned` cascade in
> `para()`, not from any gap rule. Seven zero-gap anchors switch the page to positioned and 361 follow.
> That is why every earlier attempt framed as "the gap is too wide" was aimed at the wrong 7 boxes.
>
> Then I measured the obvious next arm — turn the cascade off — and it failed in the opposite direction:
> Google goes from 10 pages to 19 and the characters come back (11,693 → 15,972). Nine extra pages is a
> page-count refusal, which STAGE A says must stay at zero. So the cascade is not the accident that
> loses the text; it is what keeps Google at the source's page count. Both ways out of that row are now
> measured dead, and that is worth more to the next run than a patch would have been.
>
> **Row 2, `374_org_chart`.** This one looked tractable and was not. Our render visibly collides — the
> name line sits 5.64 pt under the title where the source has 11.38 pt — because a 6.5 pt run is written
> in a 9-twip exact line box inside a 100-twip row, so nothing grows the row and the glyphs overflow
> upward. The repair floors the box at the run's natural height and grows the row to match. It works:
> the collision is gone and the LibreOffice render is clean. And Google's 18_displacement gets worse —
> 16 runs out of tolerance become 20, med_dy 8.6 → 12.3 — because the real 68 pt error on that page is
> the table growing in Google, and growing the rows adds to it.
>
> So the run's honest summary is: two mechanisms named precisely, four arms refuted with numbers in
> both renderers, no document made worse, and nothing landed. The lesson the next run should take is in
> `HANDOFF.md` — on a table, declare the row height Google honours instead of growing the rows to fit
> the text, and probe the foot's 68 pt against the top row's 2.6 pt before touching any line box.
>
>
> # Why nothing moved, in this run's own words
>
> The table of attempts is not a diagnosis, so here is the diagnosis.
>
> **Nothing moved because the row-1 hypothesis was wrong, and it took the whole corpus to prove it.**
>
> Row 1 is a 0.01 share5 regression on `52_one_cm_margin_wide_body`. The commit that moved it
> (`4ea28cc4c`, 11 Dec) put the page into the `autoPage` rewrite, which re-expresses every
> paragraph's pitch as `w:line="240" w:lineRule="auto"` and removes `AUTO_LINE_EM * size` from
> `w:before`. The source's own comment says the box removed must equal the advance the reader puts
> back, and that `AUTO_LINE_EM * size` is only 240 twips near 10.4 pt. So the obvious repair is: make
> the box 240.
>
> On that one document it is a perfect repair — share5 0.01 → 0.00, share1 31.04 → 1.37, median
> 1.44 → 0.96, which are the document's own pre-regression numbers to the digit.
>
> On the corpus it is a catastrophe: 145 documents worse, 34 better, 63 unchanged. The worst is
> `48_form_coloured_border_coloured_values` 0.00 → 100.00.
>
> The reason is a single misreading, and it is in the source as a comment: `w:lineRule="auto"` does
> not mean 12 pt. It means the reader's own single line height for the face it substitutes — `r*size`,
> which is exactly what `AUTO_LINE_EM` is an estimate of. A constant 240-twip box is exact only where
> `r*size = 12 pt`. At 12 pt body text the box removed is 12 pt and the reader puts back 13.8 pt, so
> every line on every rewritten page grows 1.8 pt and the error accumulates. 145 documents carry body
> text above ~10.4 pt. The one document the attempt was aimed at sits at the size where the constant
> happens to be right.
>
> **What that costs and what it buys.** It cost ~35 minutes of the run (patch, build, corpus
> conversion, 243-document measurement). It buys the next run a ruled-out branch and a named cause:
> the residual on this document is *not* the size of the box, and the comment at
> `DocxWriter.java:373-382` that says "at 240 the identity `before + line/20` is exact for every size"
> is false for the branch it sits in and should be corrected before anyone reasons from it again.
>
> **Why the attempt was affordable at all — and what changes for the next run.** The full-corpus
> measurement is the price of landing anything, and it did not fit a run: `p2w.py` measures one
> document at a time at ~19 s each, so 243 documents are ~77 minutes against a 300 s command cap.
> Measured this run: 14 documents in 260 s sequentially, 114 in 245 s across three processes. So
> `measure-parallel.py` landed, validated on 12 documents drawn at random from `RANKING.csv` with
> their cached renders deleted (12 of 12 to the digit). The check that used to end a run as
> "measured one document, could not afford the corpus, committed nothing" now costs about eight
> minutes. That is the difference between attempts that can be falsified and attempts that are
> argued.
>
> **What is NOT the reason nothing moved.** It was not a missing credential, a dead slot, a refusal,
> or a gate. Stage A is finished — refusals are 0 on both renderers — the slot was free and was
> claimed cleanly, and `regress.py --check` passes. The pipeline was healthy; the idea was wrong.
>
>
>
>
>
>
>
>
> Accounts share 5% of their significant words - a different account (the cut is 50%).
>
> Accounts share 15% of their significant words - a different account (the cut is 50%).
>
> Accounts share 55% of their significant words - **the same blocker, named twice** (the cut is 50%).
>
> Accounts share 54% of their significant words - **the same blocker, named twice** (the cut is 50%).

Accounts share 54% of their significant words - **the same blocker, named twice** (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2026-12-22 10:28** |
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
| Slot window | 14:58 → running · 29 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 53 |
| Longest silence | **7.2 min** — from 15:00:57, after `STAGE B row 1 Prakashan: building engine to measure Google before/afte` |
| Silences over 2 min | 5 |
| Time with no tool call | **17 min of 28 = 62%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **13 min** | `#############` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `#######` |
| record - attempt, handoff, class rows | **1 min** | `##` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: B - the pending list.** Google refused 0, LibreOffice refused 0 of 244, pending 183. Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST (181). THE LEAD THAT CLOSED THIS RUN: FINDINGS/22DEC-FORM16-PART-B-THE-FOOT-LANDS-135PT-HIGH-AND-THE-TRACE-DOES-NOT-DESCRIBE-THE-BYTES-22DEC-fixer.md. The running foot on form16-part-b lands 134.8 pt high and the cause is now measured to the twip: -Dp2w.debugFlow prints FOOTERGAP grow=2560 gave=2560 (page 1) and grow=2400 gave=2400 (page 2); shaveLastGap subtracts that growth from the foot's w:before (6580-2560=4020, 4020+9-147=3882 = the bytes exactly; page 2: 6348-2400=3948, +9-147=3810 = the bytes exactly). The table's growth charge is paid out of the foot's gap, and the renderer does not grow the table, so the foot loses 128 pt it did not owe - 44_header_footer fails in BOTH renderers on this document. FIRST THING TO FIX: the -Dp2w.shaveExcess=1 arm I wrote did not reach the value the shave reads (its own print still said grow=2560), so the arm is UNTESTED not refuted - find why the property does not land before re-testing. The question the arm answers: is the 2560 tw charge real in Google, when AUTOPAGE google=18501 is only 2172 tw above exact? If the charge is over-stated by 388 tw, bound the shave by the measured excess and measure the foot's y and page count in both renderers. 44_header_footer is 30 documents and this is very likely its mechanism. Two other rows were exhausted this run with measured refutations: Prakashan (behindDoc inert in Google, 11,693 chars both legs; 361/402 anchors are the ctx.positioned cascade; pagepos=0 buys 4,279 chars and costs 9 pages) and 374_org_chart (row-growth removes a visible collision and makes 18_displacement worse, 16 -> 20 runs out).

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
