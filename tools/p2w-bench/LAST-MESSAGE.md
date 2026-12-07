
# P2W Fixer - Run Report

**07 Dec 2026 · slot 19:22 → 20:04 IST · 41 min**

> One change was kept this run: `67808ed6`, the construct mark corrected so the commit gate opens
> again. No renderer code changed, so no document moved. The numbers below say what was tried.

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

## What this run did

**The patch in hand was the commit gate itself, and it landed: `67808ed6`.**

`regress.py --check` on a tree with **no diff of its own** answered **REFUSED**. Both share5 legs passed
- `docx: no document got worse`, `txt: no document worse than baseline` - and the only refusal was the
construct ratchet in `GOOGLE-SAFE-MARK.json`, on three per-document `w:before-any` entries:

| document | mark said | this tree says |
|---|---:|---:|
| 312_affidavit_stamp_paper | 53 | 80 |
| 66_two_col_footnotes_bottom | 31 | 38 |
| legal-lineno-table-04 | 57 | 80 |

That is why it was the first work of the run: **no patch of any kind could have been committed in that
state**, so every other row on the queue was unreachable until it was cleared.

**The obvious explanation was tested and refuted.** `fa45d2ba` is the only engine commit after the 03:55
re-base, so its parent `b9443952` - engine `fcd536d1c5423b13`, the engine the mark itself names - was
rebuilt from that commit's own sources into a separate `out-pre/` and the three documents were
re-converted alone from their source PDFs with `ConvertOne`: **80 / 38 / 80**, the same as HEAD
`7937e17cfa17d32a` and the same as the corpus `out/` the gate reads. Three independent builds agree, so
the mark's numbers cannot be reproduced by the engine it claims and were left by a mixed store.

It survived the 03:54 re-base for a structural reason: **that re-base re-converted only the six
documents that had RISEN above the mark, so it could only correct entries that were too LOW.** Entries
that were too HIGH were never re-measured, and "the mark may only fall" made them unreachable forever.
The corpus was wedged, and the previous run's report read the refusal as belonging to the tree.

Corrected with the census taken first, so the correction is bounded and not a convenience: **3 pairs
rise (+59 instances), 26 pairs fall (-700), 952 unchanged, carrier count unchanged at 244 documents,
`w:before-any` instance total FALLS 23521 -> 22878.** Re-stamped through the tool's own sanctioned path
(`--mark --reason`, the reason stored under `rebase` beside the numbers it replaced). `regress.py
--check` after: **PASS**. The ratchet is not weakened - any further per-document rise still refuses.

**The second attempt was measured and refuted.** `18disp_rank1.py` moved `DocxWriter`'s table-cell
fallback placement from foot-of-row to clamped-to-top-of-row, built it, and ran it over the 18
solo-`18_displacement` documents through the instrumented engine copy (`-Dp2w.rank1=A/B`): **18 of 18
NO CHANGE**, median and worst `|dy|` identical on every document. Source side: the engine's cell baseline
matches a page baseline within 0.1 pt on **1133 of 1219 cells (92.9%)**, so the placement is already the
page's own. The fallback construct is not what that class fails on. Written into
`FINDINGS/gate-refused-at-head-three-mark-entries-other-engine-1900-fix.md`; the class stays skipped,
because a refutation is not a reason to reset a skip.

**No renderer code was touched, so no document moved and no document became clean.** 0 `.docx` and
0 `.txt` became CLEAN this run. The value is the unshut gate: the queue is reachable again.

## The numbers the run is judged on

| | |
|:--|:--|
| Patches in hand at the start | 1 - the construct mark, and it was not visible as a patch until the gate was read |
| Patches landed | **1** - `67808ed6`, gate PASS |
| Patches in hand at the end | 0 |
| Rows closed by a code change | **0** |
| Rows closed by a measurement | 0 - the 30 `regression-proxy` rows were already closed when the run began |
| Attempts made | **2** - `GATE-SAFE-MARK` (kept, landed) and `18_displacement` rank-1 (refuted, 18/18 no change) |
| Skipped | **1** - `18_displacement`, which proved that moving the table-cell fallback placement moves nothing on any of its 18 solo documents |
| Rows remaining | **118** at the end against 59 at the claim - the queue GREW, because the `:20 gverify` slot re-measured 68 documents through Google and 57 of them were refused for the wrong page count |
| Documents moved (share5) | **0** |
| Structure count | **27 failing of 244 measured** (`STRUCTURE-LAST.json`: t15_page_width 22, t16_columns 5, t17_token_split 0, t18_structure 2) |
| `.docx` became CLEAN | **0** |
| `.txt` became CLEAN | **0** |

### Per-document share5 against `RANKING-BASELINE.csv`

243 documents compared: **72 better, 108 the same, 63 worse**; mean 6.71 -> 5.77, **+14.13%**. The eight
worst, unchanged by this run because this run changed no renderer code:

| document | 15 Nov | now | delta |
|:--|--:|--:|--:|
| price-list-2col-dense-right-aligned | 2.69 | 27.89 | +25.20 |
| salary-slip-factory-wages | 18.09 | 35.15 | +17.06 |
| 360_restaurant_menu | 34.43 | 50.18 | +15.75 |
| 41_coloured_headings_white_bg | 0.00 | 14.14 | +14.14 |
| 365_recipe_card | 0.02 | 13.84 | +13.82 |
| bus-timetable-station-left-times-right | 0.27 | 11.40 | +11.13 |
| price-list-right-aligned-amounts | 1.79 | 12.37 | +10.58 |
| marksheet-university-consolidated | 16.78 | 27.14 | +10.36 |

Three of those eight - price-list-2col-dense-right-aligned, salary-slip-factory-wages and
360_restaurant_menu - are already listed below as `regression-proxy` rows whose Google verdict lost no
check, so the rise is the LibreOffice proxy and not the renderer the user opens.

## How long the run took

**41 minutes on the slot's own clock, 19:22 -> 20:04 IST.** The claim was taken at 18:50; the
`round.py --heartbeat` at 19:22 refreshed the claim and reset the window, and `report.py` reads the
refresh. Wall clock from the first tool call to release was 76 minutes.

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
| Slot window | 19:22 → 20:04 · 41 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 10 |
| Longest silence | **6.1 min** — from 19:57:55, after `pending.py: reading the pending gate` |
| Silences over 2 min | 2 |
| Time with no tool call | **8 min of 9 = 89%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#######` |
| other - not attributed to a tool | **2 min** | `###############` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `gate unshut and pushed (67808ed6); writing the report`
- `fixer released (forced)`
- `dead claim cleared by force release`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | **CLEAN** 42/42 - not a regression |
| `itr-computation-with-slab-table` | 68.82 | 17.16 | -51.66 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 40/42, failing 04_chars_missing, 17_matched_runs |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |
| `two-tables-stacked-with-no-gap` | 17.20 | 0.77 | -16.43 | 46/47, failing 18_displacement |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 117 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*