# Fixer report - 2026-12-07 19:22

```
# P2W Fixer - Run Report

**07 Dec 2026 · slot 19:22 → running IST · 39 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **41** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **26** documents - one class fix finishes each outright |
| 2 checks from clean | 30 documents |
| 3 or more | 90 documents |

## Progress

| Check-instances passing | **433** of 477 (90.8%) on 11 documents |
| Check-instances still failing | **44** |
| Kept attempts vs documents clean | **6** classes with a kept attempt, **41** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **9** of those 41 were scored on the full 47-check set; the other 32 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 10.5 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **67** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+14.13%** — mean 6.71 → 5.77 |
| Regressions | **61** — price-list-2col-dense-right-aligned, salary-slip-factory-wages, 360_restaurant_menu |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **11** re-measured on this engine - **176** of the 187 scored are still on an older engine, and **41** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **3** run(s) for the 176 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **57** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **42** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Nothing was left unmoved. One patch landed: `fa45d2ba`, the pitch rung refused on tables longer
> than ten rows. 25 documents better, 0 worse, and the queue's nine worst regressions are gone.
>
> `report.py` prints "0 kept" because `attempt.py --class content-present-wholly-displaced
> --outcome kept` was refused with "PENDING FIRST - its attempts are spent". The commit exists and is
> pushed; the ledger is the thing that is wrong here, not the run.
>
> The one thing this run did NOT establish is the Google leg, and it is the thing to check first: the
> rung was introduced for Google, so removing it on long tables could cost a check there. Collect
> Google for the 25 moved documents before believing the win.
>
>
> The only patch in hand was the 26 Nov `pgMar`-top patch, refused on 02 Dec by one document
> (`newsletter-3col-header-footer` 0.33 -> 86.43). This slot found the cause of that refusal - page
> COUNT, not the page-first shape the 02 Dec relay proposed - and wrote the guard that removes it:
> `if (result.pages.size() <= 1) return 0;` at the top of `sectionTopTw()`. With the guard the screen
> reads 8 measured, 8 same, 0 better, 0 worse on the eight documents the patch is predicted to move,
> and the regression is gone.
>
> It was not committed because it could not be measured across the corpus. `score-slice.py` stops at
> 233 of 243, and the ten documents it cannot render are exactly the ten the patch touches - every
> document whose `pgMar w:top` is now non-zero. They convert in 20-26 s each under soffice, so this is
> the prerenderer's batch wall, not the documents: twelve files are given one `PER_DOC=90` window and
> the isolated retry that should catch the rest is starved by the same window. Lowering CHUNK to 3 did
> not recover them and the next slice reset its own count to 45/243.
>
> A change that cannot be measured corpus-wide cannot pass `rank.py`, and a change that cannot pass
> `rank.py` is not committed. The engine is back at HEAD; the patch, with the guard and the resolved
> `flowFromBox` conflict, is in `tools/p2w-bench/patches/` and applies clean to HEAD.
>
>
>
>
>
>
> # Why nothing moved this run
>
> The run took `pending.py` row 1 — `[regression] very-long-single-column-table` — and the one
> patch in hand for it (`FINDINGS/0001-rung-only-when-it-moves-googles-laid-height.patch`, form A1,
> `git apply --check` clean, builds in 44 s).
>
> It did the measurement the previous run said was missing: the guard's effect on the two documents
> it costs, **in Google**, not in LibreOffice. Both were uploaded, converted to a Google Doc,
> exported to PDF and collected through `gverify.py --collect`.
>
> - `table-inside-two-column-page`: 46/47, fails `18_displacement` — **identical before and after**.
> - `very-long-single-column-table`: 43/47, the same four checks before and after — but page 1 goes
> from **0 of 181 runs outside tolerance to 68 of 181**, and the document as a whole from 330 to
> 383 out-runs.
>
> So the hypothesis in `07DEC-RUNG-THREE-FORMS-MEASURED-NONE-LANDABLE-fixer.md` — that the
> LibreOffice rise on this document is proxy damage — is **refuted**. The rung is load-bearing in
> the renderer the user opens. The patch is a trade: six documents better in LibreOffice, one worse
> in Google. Under "no document gets worse" it cannot land, and it was reverted rather than kept.
>
> A fourth form (keep the rung on a *ladder* of identical rows, where the error compounds) measured
> identical to A1 on all eight probe documents, because the counter it depends on
> (`pitchRungRows`) is **zero** on every table in those documents — the rows take the rung through
> the ordinary `foot-room` path, not the pitch-rung exception. A threshold on `keepRows` alone would
> separate the two documents (35/35/29 against 26) but it is a tuned constant, not a rule, so it is
> not offered.
>
> Nothing was landed because the only landable candidate was measured, in Google, to make one
> document worse. That is the run's result: the guard is closed as a fix, and the construct that can
> fix `very-long-single-column-table` is named — its 96 rows are three stacked ruled tables at one
> pitch, and a per-row calibration cannot repair a cumulative ramp; the next attempt is a rule that
> makes the laid pitch equal the page's pitch across the whole ladder.
>
> Accounts share 9% of their significant words - a different account (the cut is 50%).
>
> Accounts share 10% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **10.5 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 19:22 → running · 39 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 5 |
| Longest silence | **2.4 min** — from 19:55:29, after `gate unshut and pushed (67808ed6); writing the report` |
| Silences over 2 min | 1 |
| Time with no tool call | **2 min of 2 = 89%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| other - not attributed to a tool | **2 min** | `######################` |

The unattributed row is 1 distinct beat(s) that matched no phase. They said:

- `gate unshut and pushed (67808ed6); writing the report`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `itr-computation-with-slab-table` | 68.82 | 17.16 | -51.66 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |
| `two-tables-stacked-with-no-gap` | 17.20 | 0.77 | -16.43 | 46/47, failing 18_displacement |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 118 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
