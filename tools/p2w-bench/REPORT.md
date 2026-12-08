# Fixer report - 2026-12-08 20:21

```
# P2W Fixer - Run Report

**08 Dec 2026 · slot 20:21 → running IST · 0 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **4** documents - one class fix finishes each outright |
| 2 checks from clean | 3 documents |
| 3 or more | 47 documents |

## Progress

| Check-instances passing | **2060** of 2322 (88.7%) on 54 documents |
| Check-instances still failing | **262** |
| Kept attempts vs documents clean | **9** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **68** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **+22.00%** — mean 6.71 → 5.24 |
| Regressions | **41** (a rise over 0.05 on share5) — salary-slip-factory-wages, 41_coloured_headings_white_bg, 365_recipe_card |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **54** re-measured on this engine - **0** of the 54 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 25 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **190** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **43** — improved, not fixed |
| Classes solved | 0 of 28 clear — 28 class(es) still have an OPEN document |
| The rotation says | `00_page_count` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Nothing landed in the engine because the queue is not what the list says it is.
>
> `pending.py` orders 276 rows. Cross-reading every one against its committed Google verdict: 228 are
> `page_count_refused` and are scored on nothing, 24 are scored and failing, none are scored and clean.
> A refused document has no check to pass and no share5 to move — it is not a failing document, it is an
> unscored one. Row 1, `10_stamp_as_image`, is one of the 228, and so is row 2, `eq-display-02`. Both
> attempts this slot died on that, not on their own hypotheses: the eq fold is root-caused and a one-line
> deletion is the test, but the document has no verdict to improve.
>
> So this run spent its slot finding out what the refusal actually is, and it is not the line box.
>
> Seven arms on `10_stamp_as_image`, each uploaded to Drive, converted to a Google Doc, exported as PDF and
> page-counted: HEAD is two pages; shaving the footer paragraph's space-before by 5, 15, 30 or 100 pt is
> still two pages; removing the trailing empty paragraph is still two pages; removing the footer paragraph
> is one page. The engine writes the page footer as a body paragraph whose distance to the foot of the sheet
> is `w:before="7027"` — 351.35 pt — and the body ends at 631.7 pt of an 842 pt sheet, so only 210.3 pt
> remains. LibreOffice lets a space-before that overflows the sheet overflow. Google moves the paragraph to
> the next page. That is the refusal, on this document, measured rather than argued.
>
> Two levers are refuted with numbers on the same document and must not be retried: `-Dp2w.lineRule=autoflow`
> leaves the Google page count at two and takes the LibreOffice share5 from 5.90 to 15.76; `-Dp2w.pitchinline=1`
> moves LibreOffice's own baselines by up to 70.3 pt. The line box is not this class's lever.
>
> The brief said `6fc88ecea` landed and moved zero of 243. It was reverted at 11:24 the same day, at
> `7fe79a039`, for costing 92 documents, and `ctx.autoPage` does not exist in `DocxWriter.java` today.
> `FIXER-BRIEF.md` now says so above the stale section, so the next run does not go looking for it.
>
> The fix is a real `w:footer` part or a framed paragraph — both stop the footer consuming body flow. The
> tree writes `sectPr` with no `footerReference` at all, so that is an engine change of real size and it
> needs the full-corpus gate. It did not fit this window, and a half-built footer part is worse than a
> written finding. That is the honest account of a run that landed one finding and no engine change.

## The txt

| | |
|:--|:--|
| Measured | **1.1 h ago** |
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
| Slot window | 20:21 → running · 0 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 4 |
| Silences over 2 min | 0 |
| Time with no tool call | **0 min of 0 = 0%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `itr-computation-with-slab-table` | 68.82 | 17.08 | -51.74 | page count did not match |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 | 39/42, failing 04_chars_missing, 17_matched_runs |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 | page count did not match |
| `75_merged_header_cell_three_columns` | 27.62 | 7.74 | -19.88 | page count did not match |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 277 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
