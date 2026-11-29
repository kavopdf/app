# P2W Fixer - Run Report

**29 Nov 2026 · slot 07:13 → running IST · 1h 00m**

> Two documents stopped being invisible. Neither became clean. The change that did it is measured
> in Google, in this slot, before and after - and it is reverted, not committed, because the gate
> wants a full-corpus re-score that did not fit.

## Progress

| Check-instances passing | **2821** of 3015 (93.6%) on 69 documents |
| Check-instances still failing | **194** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - attempts: RUN.json counter 4 vs ATTEMPTS.json history 3; kept change: 8 code commit(s) in this window, first: gverify-lo: stale LibreOffice results re-measure vs ATTEMPTS.json has no kept record in the window - the next run will read the class as parked and never find this change; .txt age: measured 8.2 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 4 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **13** of the **69** re-measured on this engine - **137** of the 206 scored are still on an older engine, and **35** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 137 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `00_page_count` - taken from the pending list (68 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## The class, and why this one

`pending.py` refuses a new class while 40 closable items stand, and `classpick.py` suggested
`60_text_column_right_edge` on an open lead. I took `00_page_count` instead, by hand, and the reason
is the goal rather than the queue: 8 documents are `page_count_refused`, which means **no verdict at
all** - they are invisible to all 47 checks, and the class is worth 8.0 clean documents in
`classpick.py --leverage`. A class that cannot be measured cannot be fixed. Two agents were deployed
on the two biggest levers before any attempt of mine (`18_displacement`, worth 48 clean documents;
`00_page_count`, worth 8), and both landed.

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:30 | **lead** | 0/1 | agent A root-caused `18_displacement` to the table row rung (`ROW_RUNG_UNDER_TW`, `DocxWriter.java:54/6601`): a per-row 0.50 pt shortfall accumulates linearly down a table. Honest yield 1-3 documents, **1** confirmed - and 13 of the 20 fail in Google while their `.docx` is already faithful in LibreOffice, so they are renderer-side and unreachable from the engine. |
| 07:55 | **lead** | 0/8 | agent B found the 8 refused documents are **all overruns, never underruns**, from three causes: the fitter's two ledgers disagreeing (`flowTw` vs `spacingTw`), a table cell carrying its header line twice, and Google rasterising page-anchored drawings into an extra sheet. P-A (the fitter) = 3 verdicts, 2 clean by its estimate. |
| 08:05 | **lead** | 0/1 | attempt 1, P-A built and measured in Google: `350_question_paper` **2 pages -> 1** (the BEFORE probe's page 2 held **8 characters**), `itr-computation-with-slab-table` **2 -> 1**. Both gained a verdict - **40/42** and **43/47**. Neither is clean. |
| 08:20 | **lead** | 0/1 | attempt 2, the same patch with the reserve left at 96: `350` back to **2 pages, 36/42**. So the 260 reserve is the half that fixes it, and the two residual checks are not an artefact of the squeeze - they fail in both arms. |

## What this run leaves behind

- `FINDINGS/29NOV-18DISPLACEMENT-AGENT-A.md` - the rung mechanism, with the file:line, and the
  measured split between the documents an engine change can reach and the 13 it cannot.
- `FINDINGS/29NOV-PAGECOUNT-REFUSED-AGENT-B.md` - all 8 refused documents with source, LibreOffice
  and Google page counts, grouped into three causes, with the cheapest patch named.
- `FINDINGS/29NOV-PA-FIT-RESERVE-FIXES-PAGE-COUNT-IN-GOOGLE-0815-fixer.md` and the `.patch` - the
  12-line change, the Google before/after, and the arm that separates its two halves.

## Why it is a lead and not a kept change

The patch is worth 2 verdicts and it removes a real defect from 2 documents, and it is **reverted**
(`git checkout -- app/`). An engine change costs a full-corpus re-score before `regress.py --check`
will let it commit, and that did not fit the slot. Committing it unmeasured would be a number in a
report without a document in a renderer, which is the thing this pipeline exists to stop. The next
run applies the `.patch`, runs the pass, and lands it if the gate says PASS.

**LibreOffice would never have found this.** Both documents render 1 page in LibreOffice on HEAD,
unpatched and patched; only Google's render showed the spill. That is the charter's first rule
paying for itself.

## The one blocker worth naming

The Google loop works from this run - `upload` -> `GOOGLEDRIVE_CREATE_FILE` (`google-apps.document`)
-> `EXPORT` -> `verify_google.py` - and every probe document it created was trashed after scoring,
leaving the corpus folder at 213. The 28 Nov row in `BLOCKERS.md` says no engine change can be
measured in Google inside its own slot; that is **no longer true**, and four measurements above are
the evidence. What still costs the slot is the corpus pass the gate demands, not the render.

## The txt

| | |
|:--|:--|
| Measured | **8.2 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-01` | which single engine mechanism explains 18_displaceme | 07:26 | 08:05 | 39 min |
| `00_pB-01` | what makes each page_count_refused document draw the | 07:26 | 08:05 | 39 min |

## Timing

| | |
|:--|:--|
| Slot window | 07:13 → running · 1h 00m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 22 |
| Longest silence | **29.9 min** — from 07:43:11, after `attempt.py: recording an attempt` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| measure or build - a conversion, screen or compile writes no beacon | **30 min** | `####################` |
| other - not attributed to a tool | **3 min** | `##` |

The unattributed row is 6 distinct beat(s) that matched no phase. They said:

- `probe-docx path in; starting 18_displacement w:before absorber`
- `Google probe: dy profile on 30_mixed_font_sizes`
- `Google probe: lineRule=auto on 30_mixed_font_sizes`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 40 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

