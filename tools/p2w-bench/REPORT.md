# Fixer report - 2026-12-14 00:08

```
# P2W Fixer - Run Report

**14 Dec 2026 · slot 00:08 → running IST · 1h 12m**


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
| **Self-check** | **5 disagreement(s)** - .txt age: measured 18.0 h ago vs nothing re-measures it on a schedule; restamped rows: 239 rows carry restamp_at vs those verdicts are inherited, not measured on the engine in the tree; oldest Google stamp: 2026-12-12T05:53:45 (38 h ago) vs the oldest verdict in the store is a day or more old |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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
| 01:08 | **reverted** | 0/None | body-gap arm with cellUnpaidTw in judgedSlackTw (the FIXER-BRIEF 13 Dec named next attempt). On eq-matrix-05 the branch is reached (slack 3829, cellUnpaid 3904, over 75, want 1606) and shaveLastBodyGa |
| 01:09 | **reverted** | 0/None | floor-unit arm: w:lineRule=exact when the floored advance is under one line (lineOut<240). 68 of 244 document.xml changed. Full-corpus LO leg: refusals 7->4 (78_mixed 2->1, legal-indian-court-03 3->2, |

## Why nothing moved, in this run's own words

> Both arms were built, converted, and measured on the full corpus, and both were refused by
> measurement rather than by opinion.
>
> The first was the arm `FIXER-BRIEF.md` names for today: include `cellUnpaidTw` in `judgedSlackTw`
> so the body-gap arm can fire on a page whose flow fits and whose table growth does not. It reaches
> its branch on `eq-matrix-05` — slack 3829, unpaid 3904, over 75, want 1606 — and `shaveLastBodyGap`
> returns 0, correctly. The page's last two `w:before` are 0, and all 54 of its in-table gaps, 5063
> twips in total, are the first paragraph in their cell, which `shaveTableGaps` skips because the
> renderer collapses a cell's first space-before. There is no gap on that page any arm can pay from,
> so the body-gap route to it is closed by structure, not by a threshold.
>
> The second was the floored line box written as `w:lineRule="exact"` when the advance is under one
> line. The 11 Dec relay reverted it for a reason it stated plainly: the LibreOffice leg of the full
> corpus had not been re-measured, and an engine change with a 99-document radius that three documents
> were measured on is not landable. That leg is now measured, 244 of 244, and the arm does what it was
> said to do — LibreOffice page-count refusals 7 to 4, no new ones, 23 documents gaining checks, no new
> `04_chars_missing`, no glyph lost. It also moves two documents' ink by 12 to 14 points:
> `46_chart_coloured_labels_body_text` 7.30 to 46.54 and `30_mixed_font_sizes_one_baseline_txtpos` 7.13
> to 20.75 on share5. The render says why, and it is not the reason anyone expected — on `30_mixed` the
> `exact` box is TALLER than the `auto` box it replaced, 20.0 pt to 22.6 pt, and every line below it
> moves 12.7 pt. The construct is not uniformly tighter in LibreOffice, so it is a trade and the gate
> refused it.
>
> Neither is a document fix, and neither was reported as one. What the run bought is the knowledge that
> one of these two roads ends, and the exact full-corpus price of the other before a third run pays it.

## The txt

| | |
|:--|:--|
| Measured | **18.0 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `00_pLibreOffice refusal root causes-01` | Which engine lever clears each of the 7 LibreOffice  | 01:10 | - | - |
| `00_pAccount form page surplus-01` | Is the 1 pt font-size carry the cause of the 12-Goog | 01:20 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 00:08 → running · 1h 12m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 178 |
| Longest silence | **26.4 min** — from 00:08:54, after `pending.py: reading the pending gate` |
| Silences over 2 min | 5 |
| Time with no tool call | **44 min of 72 = 61%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **4 min** | `#` |
| fix - diagnose and change the engine | **3 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 01m** | `###################` |
| record - attempt, handoff, class rows | **0 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 9 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 22 min, last heartbeat`
- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 207 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 237 item(s) you can close - run pending.py and take them in its order before the class below. READ FINDINGS/ATLEAST-IS-THE-CONSTRUCT-GOOGLE-HONOURS-AND-THE-GUARD-IS-THE-READERS-FACE-13DEC-fixer.md FIRST. STAGE A is still the only work: Google refused 16, LibreOffice refused 7. The construct is measured and does not need re-deriving - lineRule=atLeast with the drawn pitch as w:line clears SIX Google page-count refusals with no Google document worse and no LibreOffice page-count move on any of the 19 refused documents. It was refused only because its guard used the embedded font's descriptor instead of the line height the READER lays for the family in w:rFonts (Liberation Serif 1.277, Liberation Sans 1.164, DejaVu 1.164, Noto Serif Devanagari 1.555). Measure that per family, put the table in the guard at DocxWriter.spacing(), and re-run the 19 through gpage.py against a tree-HEAD control built with -Dp2w.lineRule=exact - that control is byte-identical to a clean-tree build and reproduced the store's Google page counts on 16 of 19. Patch: FINDINGS/patches/atleast-line-rule-13DEC-fixer.patch. SECOND: the cached corpus in /scratch/work/p2w/out is the corpus-v1 RELEASE build, not what a clean build of the tree emits (Prakashan document.xml md5 a332e480 vs 036d7312; Google page counts 12/12/13 vs 14/14/19 on the three 9/10-page forms). Decide which build the store must describe before quoting any corpus number, and note that corpus-convert --ensure re-downloads the release rather than compiling, so a stamp matching the tree does NOT mean the bytes do.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
