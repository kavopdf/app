# P2W Fixer - Run Report

**01 Jan 2027 · slot 13:56 → 14:28 IST · 32 min**


## Stage, and the numbers that decide it

| | |
|---|---:|
| Stage | **C** — Google refused 0 of 244, LibreOffice refused 0 of 244, gate snapshot CLEAR (0 frozen rows open) |
| Google clean | **47** of 244 |
| LibreOffice clean | **81** of 244 |
| Patches in hand this run | 1 (attempt 115, `DocxWriter.flowFromBox`) — **landed: 0**, reverted |
| Rows closed | 0 |
| Attempts | 1 — attempt 115 on `18_displacement`, reverted, 11 documents moved, 0 gained, 0 lost |
| What remains | 197 documents fail at least one check; 45 fail only `18_displacement` |
| Run time | 13:52 → 14:29 IST (about 37 minutes) |


## Clean count

| | |
|---|---:|
| **Documents clean in Google (every applicable check)** | **47** |
| **Clean - every check offered, derived by truthnow.py** | **47** of 244 |
| Engine the count describes | 84eaae32edcc7944 |
| Age of that measurement | 196 min |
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
| Self-check | **every field agrees with its second source** |
| Restamp proof | 19 restamped row(s): 19 carry the word/document.xml this tree builds, so each verdict is true of this engine by the byte proof OWNERSHIP.md 4b allows |
| Queued for re-measure | oldest Google verdict 2026-12-27T11:38:06 (117 h ago) |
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
| 14:21 | **reverted** | 0/244 | attempt 115 (1 Jan, this run): THE HEADING STYLE IS NOT THE TRIGGER OF THE PAGE-START w:before LOSS. Measured on 417_rotate180_and_mirrored's own bytes: its two pages carry identical spacing (before 1227/787/347/347, line 13 exact) and the page-2 title sits exactly 61.35 pt (1227 tw) above the page- |

## Why nothing moved, in this run's own words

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

*No subagent was recorded this run.* If one worked, it was not recorded with handoff.py --agent-add, so the next run cannot see it and this row cannot count it.

## Timing

| | |
|:--|:--|
| Slot window | 13:56 → 14:28 · 32 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 59 |
| Longest silence | **13.1 min** — from 14:07:52, after `Stage C: 334 auto-pass instrumented; levers 107/111 refuted; next 417` |
| Silences over 2 min | 3 |
| Time with no tool call | **22 min of 31 = 72%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **11 min** | `##########` |
| build - compiling the engine | **1 min** | `#` |
| fix - diagnose and change the engine | **13 min** | `###########` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.01 | -89.03 | **CLEAN** 42/42 - not a regression |
| `one-page-rotated-180-degrees` | 81.64 | 20.68 | -60.96 | 42/47, failing 18_displacement, 43_within_10pt_x |
| `checkbox-acroform-08` | 59.75 | 0.00 | -59.75 | **CLEAN** 42/42 - not a regression |
| `601_fillable_admission_form` | 52.39 | 0.61 | -51.78 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |

## Next run

**Live stage now: C - new document fixing.** Google refused 0, LibreOffice refused 0 of 244, snapshot CLEAR, pending 106 (deferred, not blocking). Read from the store by this report, not from HANDOFF.

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. Stage C: 18_displacement. Attempt 115 refuted the heading-style hypothesis (dropping pStyle at a page start changed nothing in Google on 417/412/416/602). Next: find the post-pass that inlines the page-break carrier into the last text paragraph of a page (ConvertOne emits a separate carrier, the corpus build does not), stop it, and measure 417/412/416/602 in Google - the page-start w:before loss on 417 is exactly 61.35 pt = 1227 tw.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
