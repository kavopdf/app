# Fixer report - 2026-12-10 03:54

```
# P2W Fixer - Run Report

**10 Dec 2026 · slot 03:54 → running IST · 37 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **10** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **24** documents - one class fix finishes each outright |
| 2 checks from clean | 14 documents |
| 3 or more | 75 documents |

## Progress

| Check-instances passing | **4823** of 5280 (91.3%) on 123 documents |
| Check-instances still failing | **457** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 10 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **75** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+38.99%** — mean 6.71 → 4.10 |
| Regressions | **35** (a rise over 0.05 on share5) — salary-slip-factory-wages, 41_coloured_headings_white_bg, 365_recipe_card |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **10** of the **123** re-measured on this engine - **0** of the 123 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 27 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **121** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **48** — improved, not fixed |
| Classes solved | 0 of 33 clear — 33 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |
| Committed | **11** files in 1 commit(s) from `a4c7bf9` — ...GOOGLE-AND-THE-GATE-CANNOT-LET-IT-LAND-fixer.md, ...IP-RESERVE-FIXES-GOOGLE-PAGE-COUNT-8-OF-8.patch, ATTEMPTS.json, HANDOFF.json, HANDOFF.md, ROUND.json, RUN-HISTORY.json, RUN-LOG.md, RUN.json, TIMELINE.jsonl, TRACE.m |

## Why nothing moved, in this run's own words

> Hard rule 0 held the whole run on `[page-count]`: `gverify.py --report` printed **121 refused**, so
> no other kind of row was touched. The class was censused from `benchmarks/gverify/*.json`
> `extra_pages` before anything was built: 113 of the 121 are one surplus sheet, 84 of those carry 25
> words or fewer, and on two documents opened by hand the surplus sheet is **only the running footer**
> (page 1's text ends at 481.5 pt of 842). The engine places that footer with one large `w:before` at
> the bottom of the body - 7194 twips on `16_right_aligned_amounts_txtpos` - and Google lays
> `w:before` exactly, so the footer lands where the engine meant it and the page is 4-97 twips over
> the paper.
>
> Three attempts, each a change in the tree, a built engine, a Google round trip and a full-corpus
> LibreOffice measurement.
>
> 1. **Keep the rewrite, reserve 96 tw - refuted.** The shortest-page ladder discards a page's own
>    Google-safe rewrite because `f = budget/needTw` is computed from the flow *before* the rewrite,
>    so the first candidate is the ORIGINAL layout and the original is shorter. Measured on
>    `353_admit_card`: `AUTOPAGE exact=15841 google=19438 extra=3597 budget=16836 auto=16840` and the
>    document emitted 15841. Keeping the rewrite emits 16740. Google still 2 pages, 39/47.
>
> 2. **Keep the rewrite, 400-twip reserve on a rewritten page that overruns the paper - fixes Google,
>    wrecks LibreOffice.** Swept on a real Drive round trip: 0/96/160 tw still 2 pages, 176 tw is the
>    first that fits, 400 and 800 give the same page. Then 8 documents of the class: **7 stop being
>    refused** (`353_admit_card` 2->1 pages 39/47->41/47, `electricity-bill` 44->46,
>    `insurance-policy-schedule` 44->46, `marksheet-university-consolidated` 42->45,
>    `invoice-line-items-qty-rate-amount` 42->45, `salary-slip-factory-wages`, `55_sidebar_box_beside_body`)
>    and **not one loses a check**. Scope is exact and provable: converting the corpus twice and
>    hashing the unpacked `.docx` entries gives 40 documents whose bytes changed and **all 40 are
>    already `page_count_refused`; zero documents Google measures today change by a byte.** It cannot
>    land because LibreOffice share5 goes 0.00 -> 27.54 on `55_sidebar_box_beside_body`, 1.11 -> 9.71
>    on `insurance-policy-schedule`, 0.66 -> 24.33 on `invoice-line-items-qty-rate-amount`, and
>    `rank.py` prints `REGRESSION: 42 document(s) worse than baseline` and refuses to publish.
>
> 3. **The footer pays the page's own overrun and nothing else - refuted.** 0 of 6 documents fixed and
>    3 of 6 lost a check, because Google breaks these pages *before* the footer gap: the body's own
>    accumulated line excess (3597 twips on `353_admit_card`) already crosses the paper, so moving the
>    footer up cannot prevent a break that already happened above it.
>
> So nothing moved, and the reason is not the engine. `regress.py` allows a LibreOffice regression only
> when Google improved on the same document, and both `google_failed_committed()` and
> `google_failed_now()` skip `page_count_refused`. A document that leaves the refused class therefore
> has no `g_before` entry, the allowance can never fire, and its LibreOffice regression is
> unconditional. **A refused document becoming a document with a page the reader can open is the one
> transition the gate cannot score as an improvement** - which is why 121 refusals have survived every
> lever for three days. The rule that would close it loosens a guard, so it is written up in FINDINGS
> and not committed here.
>
> Found while measuring: `benchmarks/RANKING.csv` publishes `legal-indian-court-03` at 0.01 and
> `measure1.py` on the tree's own engine returns 94.04 (max 751.68 pt). Its `.docx` is byte-identical
> between HEAD and the patched build, so the table is stale - `rank.py` re-measuring the tree at HEAD
> reports 42 documents worse than the baseline they are compared against, and `install-gate.sh` passes
> because it checks a stamp, not a re-measurement.

### The run before this one said

> The only patch in hand was `09DEC-THE-LADDER-KEEPS-THE-REWRITE.patch`, saved by the previous run
> unmeasured. Hard Rule 1 made applying it the job. I applied it, rebuilt the engine, reconverted all
> 244 documents with the rebuilt binary and re-scored all 243 non-exempt documents. It is a regression
> at corpus scale: 125 documents worse, 6 better, 45 documents lost their share5 <= 1.0 status and none
> gained it. The 300-twip reserve that makes `353_admit_card` fit on one page in Google is the same
> reserve that squeezes the pitch of the other 55 scored documents - it moves 55 documents Google does
> not refuse, which is exactly what `regress.py --check` exists to refuse. `rank.py` independently
> returns `REGRESSION: 59 document(s) worse than baseline`. The patch is therefore reverted, not
> committed, and the 46-line diff stays in FINDINGS as a `.patch` with its full measured table beside it.
> No document became clean in Google: 10 clean and 121 refused, both unchanged.

Accounts share 12% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **3.0 h ago** |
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
| Slot window | 03:54 → running · 37 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 136 |
| Longest silence | **20.9 min** — from 03:54:42, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **25 min of 37 = 69%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **35 min** | `#####################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 117 to go`
- `score-slice: slice 1 starting, 9 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `one-page-rotated-180-degrees` | 81.64 | 20.07 | -61.57 | page count did not match |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 286 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.

## Patches in hand, and what landed

| patch | state |
|:--|:--|
| `10DEC-KEEPAUTO-AND-A-400TWIP-RESERVE-FIXES-GOOGLE-PAGE-COUNT-8-OF-8.patch` | **measured, saved, NOT applied** — the commit gate refuses it |

One patch in hand, zero engine patches landed. The patch, the finding and the full measurement are
committed, so the next run re-measures instead of re-deriving.

## The eight documents, in Google

| document | before | after |
|:--|:--|:--|
| `353_admit_card` | 2 pages, 39/47 | **1 page, 41/47** |
| `electricity-bill` | 2 pages, 44/47 | **1 page, 46/47** |
| `insurance-policy-schedule` | 2 pages, 44/47 | **1 page, 46/47** |
| `marksheet-university-consolidated` | 2 pages, 42/47 | **1 page, 45/47** |
| `invoice-line-items-qty-rate-amount` | 2 pages, 42/47 | **1 page, 45/47** |
| `salary-slip-factory-wages` | 2 pages, 45/47 | **1 page, 45/47** |
| `55_sidebar_box_beside_body` | 2 pages, 40/42 | **1 page, 40/42** |
| `mutual-fund-statement` | 4 pages | 3 pages, 40/47 |

## Rows and counts

| | |
|:--|:--|
| rows closed | 1 — `defect-group:page-count`, 6 of 6 attempts, now skipped |
| attempts made | 3, all on `defect-group:page-count` |
| rows skipped | 6 tracked by the skip rule (was 5) |
| pending rows | 286 (was 287) |
| documents moved | 0 clean; refusals 121 -> 121 |
| structure | 28 failing constructs, 244 measured |
| share5 diff vs RANKING-BASELINE.csv | none — the table is untouched by this run |
| .docx clean this run | 0 |
| .txt clean this run | 0 |

## What the next run must do

1. Get a decision on the gate rule above. Until refused -> measured is scoreable as an improvement,
   no page-count fix can land whatever it measures in Google. The patch is saved and ready.
2. Then land it and re-score: `score-slice.py` + `rank.py` + `regress.py --stamp` on the patched
   engine, and fix the stale baseline at the same time or the publisher will refuse every table.
3. `googleExtraTw` does not count table-cell lines — only the two flow-line write sites accumulate
   `googleLineExcessTw`. That is why the table-shaped documents in the class did not move.
