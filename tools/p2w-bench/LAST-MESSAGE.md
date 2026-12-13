# Fixer report - 2026-12-13 21:20

```
# P2W Fixer - Run Report

**13 Dec 2026 · slot 21:20 → 22:16 IST · 56 min**


## Patches in hand, and rows closed

| | |
|:--|:--|
| Patches in hand | **1** - the `columnPage()` row clamped to its drawn band; measured, refused by `google_safe`, reverted |
| Landed | **0** |
| Rows closed | **0** |
| Attempts | **1**, on the `[page-count]` row of `newspaper-2col-fullwidth-headline` |
| Worse | **0** - the corpus was re-converted on the tree engine after the revert |

The attempt met all five conditions - a change that differed from HEAD, built, measured before and
after on all 244 documents, compared against HEAD, and a line saying why it failed - and it failed
on the gate, not on the measurement. Every number, the mechanism and the three guards that were
tried are in `FINDINGS/13DEC-COLUMN-BAND-CLAMP-FIXES-ONE-SPREADS-ONE-REFUSED-relay.md`.
`attempt.py` would not write a ledger row for it: the row is not a name in
`benchmarks/DEFECT-CLASSES.md` (the classifier only sees the LibreOffice leg, where that document
is `none`/FIXED), and `00_page_count` is SKIPPED with 62 rows still in the queue.

The slot was taken from a dead run, not a quiet one: its heartbeat was 59.2 min old against a 45
min limit and `refs/heads/beacon-fixer` had last moved 68 min before this run started. Reason
recorded in `BLOCKERS.md`.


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
| **Self-check** | **5 disagreement(s)** - .txt age: measured 15.0 h ago vs nothing re-measures it on a schedule; restamped rows: 239 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (35 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.41%** — mean 6.71 → 14.66 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **228** re-measured on this engine - **0** of the 228 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **16** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

> **STAGE A, and the one lever measured was refused by the gate, not by the measurement.**
>
> The row taken was `[page-count]` on `newspaper-2col-fullwidth-headline`, refused on both renderers
> (Google 2 pages, LibreOffice 2 pages, source 1). The change clamped `columnPage()`'s row to the band
> the page actually drew instead of the tallest cell's own flow height, and it worked: newspaper
> 2 -> 1 page in LibreOffice on a full 244-document conversion. It also raised
> `w:before-after-pagebreak` from 8 to 9 on `Prakashan_Print_Fidelity_Handbook`, a `w:before` at a
> page top after a hard break, which Google drops (55.15 pt asked, 0.33 rendered). `google_safe.py
> --corpus --check` refused the tree and `regress.py --check` refused the commit with it, so
> `DocxWriter.java` was reverted and the corpus re-converted on the tree engine.
>
> Three narrower guards were each built and measured over all 244 documents - `subs.size() <= 2`,
> `subs.size() == 1`, and `rowTw > 1.5 * band` - and all three still spread that construct. The
> reason no guard separates them: `rowEndPt = rowEndPt + rowTw` feeds the NEXT band's cells
> (`ctx.afterTablePt = rowEndPt`), so clamping one row reflows a later row on the same page. The
> newspaper and Prakashan cases are not distinguished by band geometry.
>
> What the measurement did establish: the newspaper's row is 4595 tw taller than its band, and the
> cell's first paragraph carries `w:before="3821"` = 191.05 pt, which matches the anchored picture's
> band (source bbox 175.7 -> 340.1) to 0.05 pt. The picture is drawn absolutely AND its band is
> written again as paragraph spacing, so the band is charged twice. `w:cantSplit` was refuted by
> intervention: stripping every `w:cantSplit` from all four both-refused documents leaves every page
> count unchanged. The next attempt must fix the double charge in `cellTw`, not the row height.

## The txt

| | |
|:--|:--|
| Measured | **15.0 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_ppage-count band geometry: why four documents are refused on BOTH renderers-01` | completed | 21:53 | - | - |
| `00_pverify the lineRule=atLeast patch with a reader-line-height guard-01` | partial | 22:16 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 21:20 → 22:16 · 56 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 72 |
| Longest silence | **13.2 min** — from 22:03:23, after `heartbeat from a run that does not hold unclaimed: corpus-slice: 16 of` |
| Silences over 2 min | 6 |
| Time with no tool call | **48 min of 56 = 85%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `#` |
| build - compiling the engine | **9 min** | `####` |
| fix - diagnose and change the engine | **7 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **32 min** | `#############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 2 distinct beat(s) that matched no phase. They said:

- `fixer released (forced)`
- `relay: building engine + corpus`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 236 item(s) you can close - run pending.py and take them in its order before the class below. READ FINDINGS/ATLEAST-IS-THE-CONSTRUCT-GOOGLE-HONOURS-AND-THE-GUARD-IS-THE-READERS-FACE-13DEC-fixer.md FIRST. STAGE A is still the only work: Google refused 16, LibreOffice refused 7. The construct is measured and does not need re-deriving - lineRule=atLeast with the drawn pitch as w:line clears SIX Google page-count refusals with no Google document worse and no LibreOffice page-count move on any of the 19 refused documents. It was refused only because its guard used the embedded font's descriptor instead of the line height the READER lays for the family in w:rFonts (Liberation Serif 1.277, Liberation Sans 1.164, DejaVu 1.164, Noto Serif Devanagari 1.555). Measure that per family, put the table in the guard at DocxWriter.spacing(), and re-run the 19 through gpage.py against a tree-HEAD control built with -Dp2w.lineRule=exact - that control is byte-identical to a clean-tree build and reproduced the store's Google page counts on 16 of 19. Patch: FINDINGS/patches/atleast-line-rule-13DEC-fixer.patch. SECOND: the cached corpus in /scratch/work/p2w/out is the corpus-v1 RELEASE build, not what a clean build of the tree emits (Prakashan document.xml md5 a332e480 vs 036d7312; Google page counts 12/12/13 vs 14/14/19 on the three 9/10-page forms). Decide which build the store must describe before quoting any corpus number, and note that corpus-convert --ensure re-downloads the release rather than compiling, so a stamp matching the tree does NOT mean the bytes do.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
