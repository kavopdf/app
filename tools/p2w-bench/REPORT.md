# Fixer report - 2026-12-13 12:57

```
# P2W Fixer - Run Report

**13 Dec 2026 · slot 12:57 → running IST · 42 min**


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
| **Self-check** | **2 disagreement(s)** - .txt age: measured 6.3 h ago vs nothing re-measures it on a schedule; subagents: 2 deployed vs no FINDINGS filename carries lineA-01, plusA-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 5 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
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

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 13:04 | **reverted** | None/None | tab-at-drawn-x fragment merge: Google 2->1 pages (CLEARED) but LO share5 25.48->42.20, a document made worse - reverted |
| 13:17 | **reverted** | None/None | single-sheet cell box with advance>=box guard: LO 1->2 pages (a new LO refusal), 47 auto cell paragraphs vs 13 - reverted |
| 13:17 | **reverted** | None/None | single-sheet flow-auto (ONE_SHEET_AUTO, cells excluded): Google 2->1 pages CLEARED but LO share5 0.90->87.53 - worse, reverted |
| 13:38 | **reverted** | None/None | auto line box with the MEASURED latin em (1.20) instead of 1.15: LO share5 25.48->39.65 - still worse, reverted |
| 13:38 | **reverted** | None/None | auto line box with the MEASURED devanagari em (1.555) instead of 1.15: LO share5 0.90->6.85, better than 87.53 but still a rise - reverted |

## Why nothing moved, in this run's own words

> Three arms were built and measured on the refusal class and none of them can land, and the reason is
> the same each time: this class cannot be bought without a document getting worse somewhere.
>
> The class is a PITCH overrun, not a line split. Four of the one-page-to-two refusals were rendered
> through Drive and measured line by line: every one draws the same number of lines as the source and
> lays them 2.9 to 6.0 pt further apart. So the fragment merge that this run built first was aimed at
> the wrong mechanism - and the measurement said so plainly, because it reached exactly one of the
> sixteen.
>
> The lever that does address a pitch overrun is the automatic line box, which moves the pitch out of
> `w:before` into `w:line` so Google lays its own box instead of its own box plus the whole pitch. Three
> scopings were measured. The unscoped flag clears 2 of 5 in Google and takes 300_prescription_rx from 1
> page to 2 on the LibreOffice render - a new refusal. Scoped to single-sheet documents and flow lines
> only, it is LibreOffice page-count free on all 19 refused documents and clears 1 of 12 in Google, but
> share@5px rises on 3 of 19 and the document it clears is the document it destroys:
> script-devanagari-heavy-08 goes 0.90 -> 87.53. Adding the cell box back with a guard that only applies
> it where the leading has room for it makes it worse, not better: 47 of 300's 56 paragraphs became auto
> where 13 had, and the page still went to 2.
>
> Google is primary, but primary does not license a document getting worse. Every version of this lever
> trades one renderer for the other, so the engine is back at HEAD and the gate passes on the tree.
>
> What the next run inherits is the number nobody has measured: Google's actual line box for the
> substituted face on one of these documents, taken directly. AUTO_LINE_EM is 1.15 em and
> GOOGLE_LINE_EM is 1.18 em, and the deltas measured here imply Google is laying 1.35 em or more. Both
> constants are corpus-wide, and script-devanagari-heavy-08 says the box is not one number across
> scripts.

## The txt

| | |
|:--|:--|
| Measured | **6.3 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **244** of 244 |
| Clean - every applicable check passes | **233** (95.5%) |
| Failing at least one check | **11** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 6 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `lineA-01` | Google's real line advance per face - r is 1.555 on  | 13:38 | - | - |
| `plusA-01` | byte bisection of the 9/10-page forms - the group is | 13:38 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 12:57 → running · 42 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 30 |
| Longest silence | **19.4 min** — from 13:17:37, after `two auto-line-box attempts recorded and reverted, finding written` |
| Silences over 2 min | 3 |
| Time with no tool call | **38 min of 41 = 92%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **36 min** | `####################` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `fixer: dead claim cleared by a new claim - ran 39 min, found dead, no beat`
- `attempt 3/5 on page-count:eq-matrix-05 recorded, finding written, engine reverted`
- `writing the report`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 238 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
