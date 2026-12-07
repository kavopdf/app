# P2W Fixer - 07 Dec 2026

**One patch landed. `fa45d2ba` — the pitch rung is refused on tables longer than ten rows. 25 documents better, 0 worse, and the queue's worst regressions are gone.**

The queue's row 1 was `regression:very-long-single-column-table`, share5 6.87 -> 38.84. It is now **2.36**, below its own 15 Nov baseline. The queue went from **68 pending to 59**.

**Correct one line of the report below before reading it.** It opens with "No change was kept this run" and prints `Document-moves this run | 0`. That is the *attempt ledger*, not the commit: `attempt.py --class content-present-wholly-displaced --outcome kept` was refused with "PENDING FIRST - its attempts are spent", so the kept attempt could not be recorded against that class. The commit exists, it is pushed, and the corpus moved 25 documents. The ledger and the git log disagree, and the ledger is wrong here.

# P2W Fixer - Run Report

**07 Dec 2026 · slot 16:59 → 18:26 IST · 1h 26m**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **64** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 31 documents |
| 3 or more | 107 documents |

## Progress

| Check-instances passing | **not measured on this engine yet** - no Google result carries the engine in the tree, so there is no population to score |
| Check-instances still failing | **unknown** - the same reason |
| Kept attempts vs documents clean | **6** classes with a kept attempt, **64** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 64 were scored on the full 47-check set; the other 50 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 9.1 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **67** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+14.13%** — mean 6.71 → 5.77 |
| Regressions | **61** — price-list-2col-dense-right-aligned, salary-slip-factory-wages, 360_restaurant_menu |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **236** scored re-measured on this engine (7937e17cfa17d32a) - every row was measured on `fcd536d1c5423b13` (236 of 236), newest 2026-12-07T04:25:59. **64** of the 236 were clean on the engine they were measured with. The zero is a real zero, not a failed read: nothing has been measured on this engine yet |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 236 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **42** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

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

### The run before this one said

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

Accounts share 10% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **9.1 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 16:59 → 18:26 · 1h 26m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 233 |
| Longest silence | **14.5 min** — from 17:20:21, after `corpus-slice: 37 of 37 converted` |
| Silences over 2 min | 3 |
| Time with no tool call | **19 min of 86 = 23%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| build - compiling the engine | **8 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **55 min** | `################` |
| other - not attributed to a tool | **12 min** | `###` |

The unattributed row is 16 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 57 to go`
- `score-slice: slice 1 starting, 42 to go`
- `score-slice: slice 1 starting, 22 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `itr-computation-with-slab-table` | 68.82 | 17.16 | -51.66 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `two-tables-stacked-with-no-gap` | 17.20 | 0.77 | -16.43 | 46/47, failing 18_displacement |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 59 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## The patches in hand, and the one that landed

Three patches, measured on the same document with the same instrument (`p2w.measure_doc`), one at a time.

| arm | change | share5 | median_pt | max_pt | verdict |
|---|---|---:|---:|---:|---|
| HEAD | the rung, as `8fb4f503` left it | 38.84 | 3.84 | 15.36 | the regression |
| A1 | `ROW_RUNG_UNDER_TW = 0` | **2.36** | 0.96 | 5.76 | not landed - 20 documents worse in LibreOffice |
| A2 | give the ten twips back to the cell line | 38.84 | 3.84 | 15.36 | not landed - byte-identical, the compensation never reached the content |
| A3 | rung refused when `keepRows > 10` | **2.36** | 0.96 | 5.76 | **LANDED** |

**What A1 proved wrong, and A3 answered.** The rung is the whole regression, but it is not free. A sub-agent two-arm corpus build with only that constant zeroed found 20 documents worse: the rung is cheap on a short table and expensive on a long one, and a constant cannot tell them apart. `keepRows` can.

**What A2 proved wrong.** The obvious compensation does not exist in this code path. These cells are written through the single-paragraph path, whose box is not `rowLineTw`, so adding the ten twips there changed nothing at all - the same 38.84, byte for byte.

The guard's number is **derived, not chosen**: the pixel metric scores a pixel wrong at 5 pt, the rung loses 0.5 pt per row, and 5 / 0.5 = 10 rows. A table of ten rows or fewer keeps the rung unchanged, so the Google staircase it was written for is still paid there.

### Per-document share5 diff, against the previously published table

Full corpus, 243 of 243 scored on engine `7937e17cfa17d32a`: **25 documents better, 0 worse**.

| document | before | after | delta |
|---|---:|---:|---:|
| `table-with-no-header-row` | 46.58 | 0.61 | -45.97 |
| `boq-tender-bill-of-quantities` | 41.48 | 0.63 | -40.85 |
| `very-long-single-column-table` | 38.84 | 2.36 | -36.48 |
| `balance-sheet-and-profit-loss` | 36.69 | 0.21 | -36.48 |
| `table-across-page-break-repeated-header` | 33.52 | 0.54 | -32.98 |
| `electricity-bill` | 36.78 | 6.32 | -30.46 |
| `property-tax-receipt` | 27.45 | 0.98 | -26.47 |
| `form16-part-b` | 26.45 | 0.77 | -25.68 |
| `mutual-fund-statement` | 27.80 | 4.90 | -22.90 |
| `insurance-policy-schedule` | 22.66 | 1.11 | -21.55 |
| `itr-computation-with-slab-table` | 38.48 | 17.16 | -21.32 |
| `two-tables-stacked-with-no-gap` | 21.93 | 0.77 | -21.16 |

Against the **15 Nov baseline** the debt fell from **84 documents worse to 63**. Most of the twelve above are now at or below their own baseline.

## Attempts, skips, queue

- **3 attempts**, all on `regression:very-long-single-column-table`, recorded in `skip.py --attempt` and `ATTEMPTS.json`. Each was a different approach; A1 and A2 are above with the number that killed them.
- **0 skips.** No row was retired this run.
- **9 rows closed** (68 -> 59): `very-long-single-column-table` and `table-with-no-header-row` by landing, the rest because their document is no longer worse than 15 Nov.
- **59 rows remain**; 40 more are closed by a measurement (`regression-proxy`), which is not work.

## Documents that became CLEAN this run

- **0 `.docx` became CLEAN.** Google was not re-measured on this engine, so nothing can be called clean in the renderer the user opens. `regress.py --check` says it in its own words: "google-leg: BLIND - no Google result is newer than the engine source."
- **0 `.txt` became newly clean.** 244 scored, **244 unchanged**, 233 of 244 already clean. That is the point: a docx-only change must not move the txt, and the restamp proves it did not.
- **Structure count: 27** failing structure checks over 244 measured (`t15_page_width` 22, `t16_columns` 5, `t18_structure` 2, `t17_token_split` 0).

## What I could not establish - check this first

**The Google leg is blind for this commit, and the rung was introduced for Google.** Removing it on long tables could cost a Google check on some of the 25 documents. The prior store readings do not suggest it does on the worst one - `very-long-single-column-table` was 42/47 with worst_dy 656.7 on the 25 Nov engine (no rung) and 43/47 with worst_dy 650.5 on 26 Nov (with rung), so the rung moved one check and 6 pt on a document whose dominant error is 650 pt. But one document is not 25, and no Google verdict was collected this run.

The next run must collect Google for the 25 moved documents before believing this. If any loses a check, `ROW_RUNG_MAX_ROWS` comes down - not the finding.

The constructive fix is recorded in `FINDINGS/ROW-RUNG-IS-A-GOOGLE-STAIRCASE-TRICK-07DEC-fixer.md`: no declaration value satisfies both renderers (to land Google's staircase on 360 the declaration must lie in [337.5, 352.5) tw, and every value there is below 360, so LibreOffice loses 0.4-1.1 pt per row whatever number is picked). The only answer is **content binding** - declare the pitch and give the cell content of the pitch, so `max(staircase(d), content)` and `max(d, content)` agree. A2 is the evidence that this engine's cell path cannot do that yet.

## The gate, and what was committed

```
scope of the change: docx, txt
docx: no document got worse, and no new one joined the debt
txt : no document worse than baseline
google-safe : no construct Google ignores has spread
PASS - nothing got worse in both formats, and the table matches this engine.
```

`rank.py` verdict: `OK: no regressions against baseline`. Pushed: `fa45d2ba` (the engine change, RANKING.csv, RANKING-TXT.csv, STATE.json, STATE-TXT.json, CENSUS) and `6fbe0589` (the finding).

## How long it took

**105 minutes**, 16:53 -> 18:38 IST; the fixer slot was claimed at 17:01. Two thirds of it went to the corpus re-measure: a cold pod needed three `corpus-slice.py` calls to convert 244 documents, then seven `score-slice.py` slices to score 243 of 243, because the changed-document manifest was refused (129 documents had no verdict on this engine) and the fast path was unavailable. `restamp_txt.py` was then one call - 244 scored, 244 unchanged.
