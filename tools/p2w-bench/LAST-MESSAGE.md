# P2W Fixer - 07 Dec 2026, relay slot

**07 Dec 2026 · slot 16:59 -> 18:09 IST · 1h 09m**

**Patches in hand: 1.** `patches/18-displacement-PGMAR-TOP-GUARDED-AGAINST-DOUBLING-26NOV.patch`,
refused on 02 Dec for `newsletter-3col-header-footer`.

**Patches landed in the engine: 0.** The guarded patch is committed as a file instead -
`patches/18-displacement-PGMAR-TOP-ONE-PAGE-GUARD-07DEC.patch`, 245 lines, applies clean to HEAD.

**.docx that became CLEAN this run: 0. .txt that became CLEAN this run: 0.**
**Attempts made: 1** - `regression:very-long-single-column-table`, recorded 5/5 and closed.

The 02 Dec relay refused that patch and named the fix as "guard pgMar on page-first shapes". The shape
is not the cause; the page COUNT is. Re-applied with `git apply --3way` (one conflict, resolved to
HEAD's `pIndentTw`), built, converted 244/244, and the regression reproduced exactly: **0.33 -> 86.43,
1 page in the PDF and 2 in the render.** The navy masthead band is anchored to a paragraph that no
longer fitted on page 1, so the band and the footer slid to a second sheet. `newsletter` is a dense
single-page sheet whose last line sits 18.3 pt above the foot of the paper.

The guard is one line at the top of `sectionTopTw()`: `if (result.pages.size() <= 1) return 0;` A
one-page document has no page top to recover - `w:before` is only dropped at the top of a page that
follows a hard break - so the margin is an identity there and only spends the page's slack. After it:
**8 measured, 8 same, 0 better, 0 worse** on the eight documents the patch is predicted to move, and
`bank-statement-5-pages.docx` renders in 26 s at 5 pages against 20 s and 5 pages with the margin
zeroed, so the margin is not a renderer hazard.

It did not land because it could not be measured corpus-wide: `score-slice.py` stops at 233 of 243 and
the ten documents it cannot render are exactly the ten whose `pgMar w:top` is now non-zero - the
documents the patch exists to fix. They convert in 20-26 s each, so this is the prerenderer's batch
wall, not the documents. `rank.py` refuses a partial table, so no stamped `RANKING.csv` could be
produced and the engine was reverted rather than committed unmeasured. **That instrument defect is why
this patch has now survived four slots without a corpus measurement, and it is the first thing the
next slot should fix.**

Note on the record: the watchdog released this run's fixer claim with `--force` at 18:09 and the round
file now carries its window, which is what the table below reports.

---

# Fixer report - 2026-12-07 16:59

```

**07 Dec 2026 · slot 16:59 → 18:09 IST · 1h 09m**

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

| Check-instances passing | **9651** of 10283 (93.9%) on 236 documents |
| Check-instances still failing | **632** |
| Kept attempts vs documents clean | **6** classes with a kept attempt, **64** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 64 were scored on the full 47-check set; the other 50 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - .txt age: measured 8.8 h ago vs nothing re-measures it on a schedule |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **51** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.96%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **64** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **38** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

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

### The run before this one said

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

Accounts share 9% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **8.8 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 16:59 → 18:09 · 1h 09m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 56 |
| Longest silence | **20.2 min** — from 17:17:35, after `score-slice: slice 1 starting, 10 to go` |
| Silences over 2 min | 5 |
| Time with no tool call | **44 min of 69 = 64%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 00m** | `###################` |
| other - not attributed to a tool | **5 min** | `##` |

The unattributed row is 8 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 57 to go`
- `score-slice: slice 1 starting, 42 to go`
- `score-slice: slice 1 starting, 22 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 | page count did not match |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | **CLEAN** 47/47 - not a regression |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 | **CLEAN** 42/42 - not a regression |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 67 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
