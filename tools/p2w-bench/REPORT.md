# Fixer report - 2026-12-13 09:02

```
# P2W Fixer - Run Report

**13 Dec 2026 · slot 09:02 → running IST · 1h 11m**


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
| Self-check | **every field agrees with its second source** |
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
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 10:11 | **reverted** | 4/16 | scoped auto cell box (before'=before+line-1.18em, line=240 auto, cells only where the box fits the drawn pitch, rewritten pages only): Google refusals 16->12 measured through gpage.py on fresh bytes ( |

## Why nothing moved, in this run's own words

> # P2W Fixer - Run Report
>
> **13 Dec 2026 · slot claimed 09:02 IST · 1h 14m at the time of writing, still holding the slot**
>
> > One patch landed, and it is not on the engine. The engine arm this run built clears four Google
> > refusals and was refused by the gate on LibreOffice ink - measured, not argued.
>
> ## Stage and the two refusal counts that decide it
>
> **STAGE A.** Google refused **16**, LibreOffice refused **7**. Both above zero, so `[page-count]` was
> the only row kind taken. Both numbers are on the engine in the tree, `a8562a56bb5e7cb3`, 244 of 244.
>
> | | Google | LibreOffice |
> |:--|--:|--:|
> | pass every check offered | **13** | **66** |
> | fail at least one check | 215 | 162 |
> | refused (page count) | **16** | **7** |
>
> Google is quoted first and both are quoted: 50 documents LibreOffice calls fine and Google does not.
>
> ## Patches in hand, and what landed
>
> | arm | built | Google | LibreOffice | verdict |
> |:--|:--|:--|:--|:--|
> | scoped auto cell box (`before' = before + line - 1.18em`, `w:line="240" auto`, cells only where the box fits the drawn pitch, rewritten pages only) | yes, 244 converted, 243 scored | refusals **16 -> 12** on fresh bytes through `gpage.py` (price-list-right-aligned-amounts, price-list-2col-dense-right-aligned, bus-timetable-station-left-times-right, 363_warranty_card, all 2 -> 1) | **14 documents worse**, worst mutual-fund-statement 19.50 -> 34.80; two of the four Google wins cost ink (price-list-right 2.08 -> 14.10, price-list-2col-dense 2.66 -> 13.55) | **REFUSED by `regress.py --check`, not landed** - patch kept at `PATCHES/13DEC-SCOPED-AUTO-CELL-BOX-CLEARS-4-GOOGLE-COSTS-14-LO.patch` |
> | partial payment of the band gap (`min(gap, debt)`) | not built | - | - | **refuted by arithmetic on the tree's own debug numbers before an upload**: bus-timetable's band gap is 414 against a 6303 debt and the existing chain already pays 2482, so partial payment pays less; it also captures 25_signature_block_underscores_txtpos (272) and 301_lab_report_panel (115), the two documents the first form of the band arm regressed |
> | `round.py` run clock: a run's duration is its own first claim, and a dead claim is closed and named | yes, tests 14/14 plus the two existing suites | tools only - no document moves | tools only | **LANDED**, `4047e9e24`, pushed |
>
> The engine, the corpus cache and both verdict stores are back on `a8562a56bb5e7cb3` and
> `regress.py --check` PASSes on the full corpus: *"nothing got worse in both formats, and the table
> matches this engine."*
>
> ## Clean count
>
> | | |
> |---|---:|
> | **Documents clean in Google** | **13** of 244 |
> | **Documents clean in LibreOffice** | **66** of 228 scored |
>
> A run that lowered a refusal count has done the work that was asked for even if no document became
> clean. This run's arm lowered it to 12 on measured bytes and the gate would not take the trade, so
> the tree's number stays 16.
>
> ## Progress
>
> | | |
> |---|---:|
> | Google refusals cleared and available the moment the face's `r` exists | **4** |
> | Rows closed this run | **0** |
> | Attempts recorded | **2** (`00_page_count`: attempt 32, `reverted`, 4 of 16 moved) |
> | Pending queue | 237 rows, 216 closeable by a patch, 22 blocked on a Google measurement |
>
> ## What the arm's own failure proved
>
> LibreOffice on `price-list-right-aligned-amounts`, HEAD against the arm, same pod and same soffice:
> the row pitch is 15.6 pt in both, and the table sits 2 pt higher by row 35. The rows shrink by two
> twips each, so LibreOffice's natural line at `sz=16` is **187 twips - `r = 1.169`** - where the arm
> wrote `1.18 em = 189`. With `before' = before + line - r*size` the row lays `before + line` exactly in
> LibreOffice and Google still gains `(1.18 - r)*size`, which for Times is 1.6 twips a row instead of
> 33: 57 of the 61 pt of relief kept, no ink moved.
>
> That needs an `r` per face. The corpus's transformed cells carry Arial 10033, Times New Roman 5870,
> DejaVuSans 4938, Effra 1424, DejaVuSerif 708, Courier New 388, Noto-Serif 382 paragraphs, and
> `calibrate.py` has measured `r` for Arial / Courier New / Times / Helvetica / Liberation Serif only,
> Arial's size-dependent. **The next attempt is `probe-cellbox.py` in the shape of `probe-trheight.py`:
> one table, one row per (face, size), `lineRule="auto"`, read `r` off the row pitch in LibreOffice and
> in Google.**
>
> ## Two controls that remove the obvious explanation
>
> The same seven documents converted with `-Dp2w.keepauto=0` are **2, 2, 2, 2, 2, 2, 2** pages: the
> per-page rewrite neither causes nor cures these refusals. And every Google number above is
> `gpage.py`, which uploads under a unique stem and deletes its own copies - `refresh-google.py`
> resolves a stem with `fs[0]` and was proven on 13 Dec to hand back the first upload of a re-used name.
>
> ## What remains
>
> **16 Google refusals, 7 LibreOffice refusals.** 12 of the Google ones are reachable by no cell box
> this run could find: `eq-matrix-05` (its rewrite is abandoned), `330_cad_drawing_sheet` (band gap 0),
> `300_prescription_rx` (band gap 168 against a 1535 debt; page 2 holds one footer paragraph and page 1
> ends at 836.4 of 842), the two `Account_Opening_Form` exports and `Prakashan_Print_Fidelity_Handbook`
> (14 and 19 pages against 9 and 10), `59_landscape_mixed_portrait`, `401_trifold_brochure`,
> `itr-computation-with-slab-table`, `newsletter-3col-header-footer`,
> `newspaper-2col-fullwidth-headline`, `script-devanagari-heavy-08`.
>
> ## Residual defect in what this run landed
>
> `round.py` now keeps an occupancy's first stamp, but a claim made **before** the patch has no `first`
> key, and a `git pull` that brings another sandbox's `ROUND.json` moves `fixer_started` away from the
> local marker - both were true of this run, so `--heartbeat` reported *"no fixer claim held by this
> sandbox"* and `runclock.py` read 1 minute for a 71-minute run. Repaired by hand this run (marker and
> `fixer_started` set to the 09:02 claim, `runclock.py` now reads 71 min). The patch needs one more
> line: `_own` must accept the open `RUN.json` record this sandbox started even when the local marker
> and `ROUND.json` disagree, and `--heartbeat` must repair `fixer_started` from the marker's `first`.
> That is the next run's first job, and it is written here rather than left to be rediscovered.

### The run before this one said

> The slot was dead when this run opened: the :50 run claimed at 07:45:42, pushed its report at
> 07:52:10 and never released, and --claim-fixer still read "busy - last activity 28 min" because
> the claim stamp, not the last activity, was 28 min old. Force-released on the evidence (last beat
> 06:20, 113 min old; last tool event 07:52:08) and re-claimed at 08:14.
>
> After that: STAGE A, Google 16 refused and LibreOffice 7 refused, so the only row a run may take is
> [page-count]. No engine change was attempted, and that is the run's failure. What was done instead
> was the measurement the class was missing: refusal-map.py renders each refused document in both
> renderers and measures the lowest TEXT ink per page, and it separates the 16 into G-expands 10,
> tail-spill 2, equal 4. On 10 of them the arm that could fix the page never fires, because the
> rewrite's trigger reads the writer's own sum (6233 of a 11904 budget on eq-matrix-05) against a
> page Google lays at 1035.8 pt. On 401_trifold_brochure the surplus page holds 0.0 pt of text - an
> empty second sheet, which is a trailing-element defect and needs no render to diagnose.
>
> So nothing moved because the run spent its slot finding out which of the sixteen it could have
> moved, and then did not move one. The next run starts with the three named documents and the
> trigger, each with its number attached.

Accounts share 13% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **2.9 h ago** |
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
| Slot window | 09:02 → running · 1h 11m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 170 |
| Longest silence | **24.6 min** — from 09:02:41, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **36 min of 70 = 52%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **8 min** | `###` |
| fix - diagnose and change the engine | **3 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **55 min** | `#################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 10 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 199 to go`
- `score-slice: slice 1 starting, 159 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 237 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
