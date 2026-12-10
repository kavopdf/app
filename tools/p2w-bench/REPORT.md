# Fixer report - 2026-12-10 21:59

```
# P2W Fixer - Run Report

**10 Dec 2026 · slot 21:59 → running IST · 38 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **10** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **36** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 114 documents |

## Progress

| Check-instances passing | **7682** of 8365 (91.8%) on 192 documents |
| Check-instances still failing | **683** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 10 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - kept change: 1 code commit(s) in this window, first: report 10dec fixer: stage A final - two ledger d vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change |
| Document-moves this run | **0** — 7 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **42** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.40%** — mean 6.71 → 14.66 |
| Regressions | **131** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **10** of the **192** re-measured on this engine - **0** of the 192 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 12 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **52** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 22:29 | **reverted** | None/None | footer-part arm on the document the relay proved it on: LibreOffice share5 4.05 -> 4.05 identical, Google refused -> 1 page at 36/42. Closes the refusal, but built over the corpus the same transform f |
| 22:29 | **reverted** | None/None | arm 1 - anchors refuted: stripped all 18 wp:anchor runs (relativeFrom=page, behindDoc=1, wrapNone) from the docx bytes; Google still 2 pages of 1. The last run's named lever is not the charge. |
| 22:29 | **reverted** | None/None | arm 2 - row floor refuted: removed the 9 w:trHeight hRule=atLeast 350 rows; Google still 2 pages. The row height is not the charge. |
| 22:29 | **reverted** | None/None | arm 3 - second foot pre-gap zeroed (kept the first 6078, zeroed the rest); Google still 2 pages. Each foot line is independently bottom-anchored, so removing one gap does not stack them. |
| 22:29 | **reverted** | None/None | arm 4 - foot band moved into a real word/footer1.xml with footerReference and w:footer=pageHeight-pageInkBottomPt; Google still 2 pages (page 2 empty except the repeated foot), so the residual here is |
| 22:33 | **reverted** | None/None | arm 5 - scope guard refuted: apply the footer part only when ctx.flowTw >= ctx.budgetTw. Built, 244 converted, 0 of 244 carry a footer part - shaveToFit has already brought flowTw to the budget on eve |
| 22:35 | **reverted** | None/None | arm 6 - cell-gap fold: 64 cell paragraphs carry before=278 line=12 exact; fold to before=0 line=290 exact. LibreOffice share5 4.05 -> 6.21, so not layout-neutral; the Google number could not be taken |

## Why nothing moved, in this run's own words

> No document moved because every arm that closed a refusal also broke others, and the gate is right
> to refuse that.
>
> The one arm with a real Google close — the foot band as a `word/footer1.xml` part — took
> `01_stamp_rotated_15deg_upright` from refused to 1 page at 36/42 with LibreOffice unchanged at 4.05.
> Built over the corpus it fires on 114 of 244 documents and costs 17: `63_three_column_brochure`
> 0.00 -> 93.83, `393_spectrum_peak_table` 0.01 -> 25.37, `07_stamp_over_table` 2.70 -> 79.16. It is
> saved as a patch with those numbers, not landed.
>
> The three arms that came before it were refuted on the bytes in Google, one Drive round trip each on
> `07_stamp_over_table`: stripping all 18 anchored page-relative drawings leaves 2 pages, removing the
> 9 `atLeast` row heights leaves 2 pages, zeroing the second foot pre-gap leaves 2 pages. The last
> run's named lever — what Google charges for an anchored drawing — is not the charge.
>
> What the bytes do say: page 1's text ends at 569.2 pt of an 842 pt sheet and page 2 carries only the
> two foot lines, each a body paragraph with its own `w:before="6078"` (303.9 pt of a 16838-tw sheet).
> 6078 tw below a body ending at 569 pt is 873 pt on an 842 pt sheet — the first line is already off
> the paper. The next attempt must set the section's bottom margin to the footer's own height when it
> takes the foot out, or scope the transform to documents where body plus band still fits, and measure
> that guard on the full corpus rather than on the one document it was proved on.
>
> The run did land one thing: the ledger now admits a `page-count` row while a refusal stands, so the
> row HARD RULE 0 orders can be recorded. Before it, 42 of the 52 refused documents could not have an
> attempt written down at all.

## The txt

| | |
|:--|:--|
| Measured | **17 min ago** |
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
| Slot window | 21:59 → running · 38 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 155 |
| Longest silence | **8.0 min** — from 22:07:28, after `ledger fix committed (b51e73f61); now censusing the 52 Google refusals` |
| Silences over 2 min | 4 |
| Time with no tool call | **21 min of 36 = 60%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `####` |
| measure or build - a conversion, screen or compile writes no beacon | **26 min** | `##################` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 287 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
