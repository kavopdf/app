# P2W Fixer - Run Report

**10 Dec 2026 · slot 19:20 → running IST · 1h 00m**

> No change was kept this run. The numbers below say what was tried.

## STAGE A, and the two numbers that decide it

**Stage A is the only work.** Both refusal counts are above zero, so the only row this run may take
is `[page-count]`, and it took one.

| | Google | LibreOffice |
|:--|--:|--:|
| Refused - the render drew the wrong number of pages | **52** of 244 | **9** of 244 |
| Pass every check offered, on the 192 documents both renderers scored | **10** | **50** |
| At the start of this run | 52 refused, 10 clean | 9 refused, 50 clean |
| At the end of this run | **52 refused, 10 clean** | **9 refused, 50 clean** |

Neither refusal count moved. Google is primary and the number that matters; it did not move,
because the change that closes refusals is not committed.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **10** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **36** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 114 documents |

## Progress

| Check-instances passing | **7682** of 8365 (91.8%) on 192 documents |
| Check-instances still failing | **683** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **10** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 10 were scored on the full 47-check set; the other 10 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **42** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.40%** — mean 6.71 → 14.66 |
| Regressions | **131** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **10** of the **192** re-measured on this engine - **0** of the 192 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 12 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **52** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

**One `[page-count]` attempt, built and measured end to end, and it is not landed.**

The foot-band paragraph left the body flow and became a real `word/footer1.xml`, with a
`w:footerReference` on the section and `w:footer` set to `pageHeight − footBottom`. A footer placed
by the section cannot overflow the sheet, and that is the mechanism: LibreOffice lets a space-before
that overflows overflow, and Google answers it with a page break. Measured in Google through Drive,
before and after on the same document:

| document | HEAD .docx | footer part | what moved |
|:--|:--|:--|:--|
| `08_two_overlapping_stamps` | 30/42, `01_page_count` FAIL | **34/42, PASS** | page count + `42_justification_edges` + `44_header_footer` + `55_orientation_mix` |
| `17_three_column_widths_txtpos` | 37/42, `01_page_count` FAIL | **40/42, PASS** | page count + `44_header_footer` + `55_orientation_mix` |
| `09_stamp_font_not_embedded` | — | 37/42, page count PASS | not refused |
| `302_radiology_report` | — | 39/42, page count PASS | not refused |
| `32_serif_nondefault_body` | — | 41/42, page count PASS | not refused |
| `47_grey_body_black_headings` | — | 41/42, page count PASS | not refused |
| `61_two_col_abstract_spanning` | — | 41/42, page count PASS | not refused |

**7 documents measured in Google: 2 refusals closed, 0 new refusals, 0 documents worse.** The change
touches 56 of 244 documents, 20 of them currently refused.

In LibreOffice, over the whole corpus on the new engine, 11 documents read worse against the
committed table — and **all 11 are byte-identical to HEAD's output** (`changed ∩ worse = ∅`; worst
`374_org_chart` 5.82 → 15.51 on unchanged bytes). Among the 56 documents the change actually
touches, none reads worse. That is the gate's own defect, and the finding records it: the committed
LibreOffice table was measured on another engine — `lo-leg : BLIND - 244 rows on other engines` — so
it cannot answer "did this document get worse" at the resolution this class needs.

Two guards were added during the run, each from a measured failure, and together they cut the blast
radius from 101 documents to 56 and removed 13 of the 14 LibreOffice regressions the first version
had: the body must not be emptied into the footer (`413_tagged_pdf_actualtext` 0.38 → 100.00), and
the line must land in the bottom 10 % of the sheet (`410_form_xform_reused` 0.00 → 44.32).

### Why it is not landed

    ENGINE CHANGED (docx): table measured on 807d2127417fe090, the tree is 2fc773b925a2da1b
    google-leg : BLIND - no Google result is newer than the engine source
    lo-leg     : BLIND - no LibreOffice result carries the engine in the tree
    15_stamp_on_scanned_page: w:before-any 4 now, the mark has 3 for this document
    REFUSED

and `rank.py --dry-run` refuses the same tree for a second reason: 8 documents carry a score that
predates their `.docx`, because this run's own corpus rebuilds rewrote those eight with identical
bytes — so `p2w.py` will not re-measure them and `rank.py`'s mtime test refuses. No number was
forged to get past it; the honest fix is a measurement, and the slot ended first.

**Patches in hand: 1, saved, not landed** — `PATCHES/10DEC-FOOTER-PART-56-DOCS-GOOGLE-MEASURED-GATE-REFUSED.patch`.
**Patches landed: 0. Rows closed: 0. Documents clean: 0.**

### What remains

Stage A is still open: 52 Google refusals, 9 LibreOffice refusals, 282 pending rows. The next run's
first job is not a document — it is to re-measure the LibreOffice leg once on one engine and
`--stamp` it, so 11 byte-identical documents stop being reported as regressions. That defect blocks
every page-count patch, not just this one. Then: apply the saved patch, convert 244, collect Google
for the 56 changed documents (7 measured, 49 not), and explain `15_stamp_on_scanned_page`.

## The txt

| | |
|:--|:--|
| Measured | **1.0 h ago** |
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
| Slot window | 19:20 → running · 1h 00m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 314 |
| Longest silence | **9.6 min** — from 19:20:42, after `stage A: reading the footer-before findings` |
| Silences over 2 min | 5 |
| Time with no tool call | **26 min of 57 = 45%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| build - compiling the engine | **6 min** | `##` |
| fix - diagnose and change the engine | **7 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **42 min** | `################` |
| other - not attributed to a tool | **0 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 123 to go`
- `score-slice: slice 1 starting, 3 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 273 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
