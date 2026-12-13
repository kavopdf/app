# FIXER RUN — 13 DEC 2026

**slot 18:55 -> running IST**

**STAGE A. Google refused 16, LibreOffice refused 7. Both above zero, so `[page-count]` is the only row kind in scope and nothing else ran.**

| | refused (page count) | pass every check offered |
|---|---:|---:|
| **Google (primary)** | **16** | **13** |
| LibreOffice (secondary) | **7** | **66** |

Google is the number that matters and it is quoted first. Neither refusal count moved this run.

**Landed: one commit, `d9559962e` — a FINDING, not an engine change.** Gate output for it: `PASS - nothing got worse in both formats, and the table matches this engine.` Pushed to main.

**In hand, measured, NOT landed:** one scoped arm on the per-page rewrite's abandon test (`DocxWriter.java:2416`), behind `-Dp2w.abandonJudged`, default off. The rewrite fires on `eq-matrix-05` (`8447 + 4560 + 3904 = 16911` against `16836`, 75 twips over) and is discarded because `8324 <= 8447` — two sums that under-count Google by different amounts (316 on the auto page, 4560 on the exact page). Judged honestly the rewrite pays 4367 twips and takes the page from 75 over to 4292 under. Measured on the full corpus against a clean HEAD clone built in this run: default output byte-identical on **244 of 244**, the arm changes **1 of 244**. Refused on its own LibreOffice leg — `share@5` 23.87 -> 30.52 — and on the fact that the debt justification allowing that rise expires the moment the arm succeeds.

**Rows closed: zero.** One attempt recorded on `page-count:eq-matrix-05` (reverted, 0/244), the fifth of five, so the row is now skipped until `skip.py --reset`.

**Run length: 65 minutes of wall clock**, claimed 18:55 IST and released near 20:00 IST. `runclock.py` reports `claimed 14:05 / elapsed 1 min`, the restamp understatement already recorded in `FINDINGS/RUN-WINDOW-RESETS-AND-THE-RUN-LOOKS-SHORT-11DEC-agent.md`.

---

# Fixer report - 2026-12-13 18:55

```
# P2W Fixer - Run Report

**13 Dec 2026 · slot 18:55 → running IST · 42 min**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 41 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9117** of 9932 (91.8%) on 228 documents |
| Check-instances still failing | **815** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 12.3 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.41%** — mean 6.71 → 14.66 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **228** re-measured on this engine - **0** of the 228 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **16** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:eq-matrix-05` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 19:35 | **reverted** | 0/244 | abandon test compares two differently-biased raw sums; scoped judged-height arm kept the rewrite on 1 of 244 (eq-matrix-05) but LO share5 23.87->30.52, so not landed |

## Why nothing moved, in this run's own words

> The row I took was page-count:eq-matrix-05, and the arm I built for it was refused by its own
> LibreOffice measurement, not by a lack of time.
>
> The diagnosis was exact. eq-matrix-05 is 1 page in the source and 2 in Google, and the per-page
> rewrite DOES fire on it - 8447 + 4560 + 3904 = 16911 against a 16836-twip sheet, 75 twips over -
> and is then thrown away by the abandon test at DocxWriter.java:2416 because 8324 <= 8447. Those two
> numbers are both sums that under-count Google, and they under-count it by different amounts: the
> auto page by 316 twips (autoBoxDeficitTw - spacingTw reads the auto construct's w:line="240" as a
> flat 12 pt whatever the type), the exact page by its whole 4560-twip flow excess. Judged with the
> term the engine already computes for each page, the rewrite pays 4367 twips and takes the page from
> 75 over the paper to 4292 under it.
>
> So I built the arm that compares judged heights instead of raw sums, scoped three ways: only when
> autoScopeTw > 0 (the auto page carries a term the raw sum cannot see, so the raw comparison is
> invalid on it at all), only when the auto page is under the paper by the judged model, and only when
> the page it replaces was over it. Measured on the full corpus against a clean HEAD clone built in
> this run: default output byte-identical on 244 of 244, the arm changes exactly 1 of 244.
>
> It did not land, and the reason is a number, not a judgement. On the LibreOffice leg it takes
> eq-matrix-05 from share@5 23.87 to 30.52 (max_pt 40.80 to 75.84). regress.py would pass that raise -
> its own rule justifies a share@5 rise on a Google-refused document, "page-count class: Google renders
> N pages for M - judged there". But that justification expires the moment the arm succeeds: once
> Google renders 1 page the document is no longer refused, the rise becomes unjustified, and the next
> run's gate refuses the very commit that fixed it. A change whose debt justification is destroyed by
> its own success is not a change that can be landed, so I recorded it as a measured, reverted attempt
> and wrote the mechanism down instead.
>
> Two things were established on the way that the next run should not have to rediscover. The band-gap
> bucket is exhausted - cb833d054 landed and took Google refusals 20 to 16, and both unmerged branches
> are refuted, one by its own 2-document regression and one by regress.py on four LibreOffice rises,
> and that one is less than what main already carries. And /scratch/work/p2w/out is not a HEAD
> baseline: it differs from a clean HEAD build on 47 of 244 bodies, so any run diffing a candidate
> against it is measuring two engines, which is how this run nearly mistook a 47-document difference
> for its own.
>
> The next attempt is named and unmeasured: the body-gap arm at DocxWriter.java:2471 computes its
> judged slack without cellUnpaidTw, so on eq-matrix-05 it reads 16836 - 13007 = 3829 twips of slack
> on a page that is 75 twips over, wants 1531 - 3829 = -2298, and never fires. Including that term and
> letting the slack go negative lets shaveLastBodyGap pay the overrun out of one gap instead of
> re-laying every line box - the mechanism the engine already trusts, on one w:before instead of 172
> paragraphs. That is a smaller blast radius than the arm I measured, and it must be measured on both
> legs before it lands.

## The txt

| | |
|:--|:--|
| Measured | **12.3 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 18:55 → running · 42 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 37 |
| Longest silence | **25.9 min** — from 19:02:38, after `engine built, measuring eq-matrix-05 page budget` |
| Silences over 2 min | 3 |
| Time with no tool call | **36 min of 41 = 88%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **3 min** | `##` |
| fix - diagnose and change the engine | **3 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **33 min** | `#################` |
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 238 item(s) you can close - run pending.py and take them in its order before the class below. READ FINDINGS/ATLEAST-IS-THE-CONSTRUCT-GOOGLE-HONOURS-AND-THE-GUARD-IS-THE-READERS-FACE-13DEC-fixer.md FIRST. STAGE A is still the only work: Google refused 16, LibreOffice refused 7. The construct is measured and does not need re-deriving - lineRule=atLeast with the drawn pitch as w:line clears SIX Google page-count refusals with no Google document worse and no LibreOffice page-count move on any of the 19 refused documents. It was refused only because its guard used the embedded font's descriptor instead of the line height the READER lays for the family in w:rFonts (Liberation Serif 1.277, Liberation Sans 1.164, DejaVu 1.164, Noto Serif Devanagari 1.555). Measure that per family, put the table in the guard at DocxWriter.spacing(), and re-run the 19 through gpage.py against a tree-HEAD control built with -Dp2w.lineRule=exact - that control is byte-identical to a clean-tree build and reproduced the store's Google page counts on 16 of 19. Patch: FINDINGS/patches/atleast-line-rule-13DEC-fixer.patch. SECOND: the cached corpus in /scratch/work/p2w/out is the corpus-v1 RELEASE build, not what a clean build of the tree emits (Prakashan document.xml md5 a332e480 vs 036d7312; Google page counts 12/12/13 vs 14/14/19 on the three 9/10-page forms). Decide which build the store must describe before quoting any corpus number, and note that corpus-convert --ensure re-downloads the release rather than compiling, so a stamp matching the tree does NOT mean the bytes do.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
