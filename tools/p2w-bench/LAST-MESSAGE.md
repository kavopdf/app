# P2W Fixer - Run Report

**14 Dec 2026 · slot 10:59 → running IST · 48 min**

## Stage

**Stage A.** Both refusal counts are above zero, so page-count is the only kind of row this run could
take: **Google refused 15**, **LibreOffice refused 6**. No new class was started.

| | |
|---|---:|
| **Documents clean in Google** | **13** of 244 |
| Documents clean in LibreOffice | **66** clean, of the 229 pairs measured |
| Google refused (page count) | **15** |
| LibreOffice refused (page count) | **6** |
| Pending rows | **235** (was 236) |

## Three attempts, three measurements, nothing landed

**1. The guard-pinned 1.45 arm - REFUTED.** I took the arm the 13 Dec hand-off told the next run to
land and this run's predecessor left unmeasured (`PATCHES/auto-box-1.45-guard-pinned.patch`). It was
carried as "clears 2 Google and 1 LibreOffice refusal with nothing worse" - a number measured on
**Google page count** and **LibreOffice share@5**, never on the 42 checks. I measured that leg.

* Applied clean, built, **185 of 244** `word/document.xml` changed - the same 185 the 13 Dec relay
  recorded, so the arm reproduces.
* Google page count, all 244 rendered through Drive: **refused 15 → 13**
  (`363_warranty_card` 2→1, `59_landscape_mixed_portrait` 3→2), **0 documents** moved from correct
  to refused. Three got closer and stay refused: `041122` 14→12, `Fillable` 14→12, `Prakashan` 19→13.
* The 42-check Google leg, `gvbatch.py` over the same 244 exports diffed against the committed HEAD
  store: **73 documents worse, 13 better, 143 same** of the 229 comparable, driven by
  `23_line_pitch`, `18_displacement`, `59_shape_anchor`. **Clean count 13 → 0.**
* Control: four HEAD `document.xml` re-exported through Drive in this pod reproduced the committed
  store's `failed` lists **exactly on 3 of 3**. The rises are the arm, not the instrument.

Reverted. Landing it would have made 73 documents worse for two page counts.

**2. The `auto` cell-box probe - the row-charge arms charge nothing.** 25 rows, 5 faces × 5 sizes,
both renderers: **Google and LibreOffice lay the same row height inside a cell**, every disagreement
exactly the probe's own 1 pt quantisation. Google's `r` is 1.10-1.29 em, centred on 1.17 - so
`GOOGLE_LINE_EM = 1.18` is right for a cell, and `cellGrowTw` / `cellGrowPinnedTw` charge a debt that
does not exist.

**3. The `exact` cell-box probe - and this is the construct.** `probe-cellbox-exact.py`, written this
run. LibreOffice honours `w:lineRule="exact"` as a clamp (laid 1.00 / 1.30 / 1.30 / 1.70 / 1.90 /
2.40 pt for asks of 0.45-1.50 pt). **Google ignores it entirely: 12.25 pt at every one of the six
heights** - its own natural line for 10 pt Times New Roman. The engine charges a `w:line="9" exact`
box **0.45 pt**, so it under-counts every such row by **11.8 pt**. That is the row mechanism, and it
is now a number instead of three documents of support.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **32** documents - one class fix finishes each outright |
| 2 checks from clean | 42 documents |
| 3 or more | 142 documents |

## Progress

| Check-instances passing | **9157** of 9974 (91.8%) on 229 documents |
| Check-instances still failing | **817** |
| Kept attempts vs documents clean | **13** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **5 disagreement(s)** - restamped rows: 243 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (48 h ago) vs the oldest verdict in the store is a day or more old; gate snapshot: taken 2026-12-07 17:06 (163 h ago) vs the gate is answering with a snapshot older than two days |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-113.25%** — mean 6.71 → 14.32 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newspaper-2col-fullwidth-headline, script-tamil-01 |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **229** re-measured on this engine - **0** of the 229 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **15** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 11:42 | **reverted** | 2/244 | guard-pinned 1.45 (PATCHES/auto-box-1.45-guard-pinned.patch): Google page count 15->13 (363 2->1, 59 3->2) BUT the 42-check Google leg was never measured for this arm on 13 Dec and now is: 73 of 244 d |
| 11:45 | **reverted** | 0/244 | cell-box probe, both renderers, 25 rows x 5 faces x 5 sizes: Google and LibreOffice charge the SAME row height inside a cell (every disagreement exactly the probe's 1 pt quantisation), and Google's r |
| 11:46 | **reverted** | 0/244 | exact cell-box probe, both renderers: LibreOffice honours w:lineRule=exact as a clamp (laid 1.00/1.30/1.30/1.70/1.90/2.40 pt for asks 0.45-1.50 pt); GOOGLE IGNORES IT ENTIRELY and lays 12.25 pt at eve |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

## The txt

| | |
|:--|:--|
| Measured | **1.3 h ago** |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

Two, both Explore, both recorded with `round.py --agent`:

* **2-vs-1 overflow cause** - why 11 one-page sources render two pages: the page budget is the paper
  height minus 2 twips and the writer's height model is not the renderer's; Google lays the same XML
  1.18x-2.09x taller. Section page box exact, zero margins, trailing paragraph refuted.
* **page-count attempt inventory** - 126 history rows on the class: 113 reverted, 10 lead, 3 kept;
  25 approaches already disproven with their numbers; the levers and the 10 unmeasured gaps.

## Timing

| | |
|:--|:--|
| Slot window | 10:59 → 11:48 · 49 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 46 |
| Longest silence | **23.8 min** — from 11:18:35, after `rendering 244 docx through Drive on the guard-pinned build (chunk 1 of` |
| Silences over 2 min | 5 |
| Time with no tool call | **44 min of 49 = 90%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **5 min** | `##` |
| fix - diagnose and change the engine | **23 min** | `###########` |
| measure or build - a conversion, screen or compile writes no beacon | **15 min** | `#######` |
| record - attempt, handoff, class rows | **2 min** | `#` |


## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Patches in hand

| patch | state |
|---|---|
| `PATCHES/auto-box-1.45-guard-pinned.patch` | **REFUTED this run** - 73 worse for 2 page counts. Do not land. |
| `PATCHES/13DEC-SCOPED-AUTO-CELL-BOX-CLEARS-4-GOOGLE-COSTS-14-LO.patch` | unlanded, 4 Google cleared / 14 LO cost |
| `PATCHES/10DEC-FOOTER-PART-V5-20-REFUSALS-MEASURED-GATE-BLOCKED.patch` | unlanded, written against `dfddf5798`, never built on this tree |

**Nothing landed.** No engine commit, so no document changed. The slot's product is three measured
answers: one arm killed, one family of arms killed, and one construct sized.

## What remains

13 Google refusals, 6 LibreOffice refusals, then 235 pending rows, then Stage C. The next arm is
named and sized by attempt 3: charge the Google excess of an `exact` cell box at the renderer's
natural line instead of a hairline. It changes the writer's model on every dense table, so it needs
the same two-leg full-corpus measurement this slot spent on the box arm - and it now has the number
to size the charge with.

I also corrected the two instructions that told the next run to land the 1.45 patch (`BLOCKERS.md`),
so no later slot spends itself on a disproven arm.

## What I got wrong, and fixed

I wrote a per-check breakdown into the first finding before tabulating it, then caught it and
replaced the invented counts with a statement that the totals were not taken. The store the arm wrote
was restored to HEAD before those totals could be tabulated, so that finding carries the aggregate
(73 / 13 / 143) and the named worst movers, and no per-check total it did not measure.
