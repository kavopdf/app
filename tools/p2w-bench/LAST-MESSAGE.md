```
# P2W Fixer - Run Report

**05 Dec 2026 · slot 07:53 → running IST · 0 min**

> No change was kept this run. The numbers below say what was tried.

## What this run found

Three attempts, none kept, and the third one is the useful one: the mechanism is proven in Google.

### The two agents — deployed in the first ten minutes, both landed, 22.4 minutes of the slot

On a scheduled run `delegate_task` answers inside the turn and blocks it: **546 s and 797 s**. That is
the measured price of the pair, and it is why the run's own work stopped at a proof rather than a build.

| agent | what it found |
|:--|:--|
| `46_text_crossing_rule` | **Not a rule-position defect.** All 13 crossing runs match 4 rules, each **0.65 pt** high — a constant, identical in the committed render, so cell placement does not move the rules at all. The render spends the 1.5 pt tolerance on two things the source does not have: Google exports a 0.30 pt shape as a 0.75 pt raster band that grows **upward**, and the substituted font's ascent is 0.763 → 0.891 em, raising the bbox top **1.02 pt** for the same baseline. The source's own headroom is 0.34 pt. **Check 46 compares two numbers the renderer re-derives rather than carries**, so any row whose source text top sits within ~0.8 pt of its rule is scored as a crossing — and a document with zero residual sag would report ~96 runs, not 13. |
| `59_shape_anchor` | **The anchor is not the defect**, refuting the code's own comment at `DocxWriter.java:5944` and `reduce-repro.py:85`. Google honours every attribute the writer emits — `wp:positionH/V relativeFrom="page"`, `wp:posOffset` in EMU, `wp:wrapNone` — and lays each drawing within **0.4 pt** of the declared offset, which equals the PDF's own coordinate to 0.8 pt. What it does instead is **rasterise** the shape: a constant **−0.375 pt** per axis with the bitmap dilated **+0.75 pt**, centre preserved, identical on an 8.63 pt box and an 84.50 pt frame. **55 of the 236 scored documents fail 59**; 173 anchored documents pass it, one with 2,653 anchors, so anchor presence is not the discriminator. |

Both findings were committed to `FINDINGS/` by the agents themselves.

### Attempt 1-2 — the document is not a row-rung defect, and the LibreOffice shape is the wrong shape

`table-across-page-break-repeated-header`, probed in Google: **42/47**. All 468 text lines of the source
and of the Google export matched with PyMuPDF, **460 matched**: median dy **−49.12 pt**, worst **−52.17**.

Page 1 is −2.87 pt. Page 2 moves **together** — the page header 41.15 → **−9.32** (above the top edge of
the page), the subtitle 61.83 → 10.88, and every table row at **exactly −52.12 pt**. A 0.5 pt debit over
21 rows is 10.5 pt; the render is out by 52, and it does not grow down the table.

**The LibreOffice finding that named `ROW_RUNG_UNDER_TW` measured a different defect from the one the
user's renderer shows.** And `ROW_RUNG_UNDER_TW = 0` is already measured on the full corpus in Google —
**4 better, 63 worse** — so it was read, not re-run.

### Attempt 3 — the mechanism, and the one-edit version of the fix refused in Google

The writer puts the page's top offset in `w:spacing w:before` on the first paragraph of each page, with
`w:pgMar w:top="0"` and no header part at all. Page 1's header and page 2's header both declare
**983 tw = 49.15 pt**. Google suppresses space-before at the top of a page.

One edit — `w:pgMar w:top="983"` — built, converted and probed:

| page | header y, tree | header y, `top=983` | source |
|:--|--:|--:|--:|
| 1 | 41.54 | **88.98** | 41.15 |
| 2 | **−9.32** | **39.83** | 41.15 |
| 3 | −7.61 | **39.83** | 41.15 |

Pages 2+ were short by exactly the margin (39.83 − (−9.32) = **49.15 pt**) and page 1 honoured **both**
(88.98 − 41.54 = 47.44 pt). So the fix is **two** edits: the margin, **and** page 1's own `w:before`
reduced by the same amount. The one-edit version is refused with Google numbers — `01_page_count`
**3 → 4**, `17_matched_runs` **230 → 115**, `44_header_footer` 16 → **8**, `47_margins` 0 → **0**.

The engine was reverted; `app/` is clean. The full corpus pass this needs is the next run's first job.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **6477** of 6854 (94.5%) on 157 documents |
| Check-instances still failing | **377** |
| Kept attempts vs documents clean | **8** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - .txt age: measured 13.5 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 07:53 vs TIMELINE.jsonl records the claim at 06:02, so the window was reset and the duration is short |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **47** of the **157** re-measured on this engine - **79** of the 236 scored are still on an older engine, and **24** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **2** run(s) for the 79 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (94 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 07:51 | **lead** | 0/244 | Mechanism proven from the docx XML: page-1 and page-2 header paragraphs both declare w:before=983 (49.15 pt) while w:pgMar w:top=0 and there is no header part; Google suppresses space-before at the to |
| 07:53 | **lead** | 0/244 | pgMar w:top=983 probe, Google before/after on table-across-page-break-repeated-header: pages 2/3/4 header y goes -9.32 -> 39.83 (source 41.15, within 0.4 pt) and page 1 goes 41.54 -> 88.98 (margin plu |

## Why nothing moved, in this run's own words

> The rung was already refuted, and the real defect is not the rung.
>
> `ROW_RUNG_UNDER_TW = 0` was the plan on arrival: the 05DEC finding root-caused
> `table-across-page-break-repeated-header` to a 0.5 pt-per-row debit on that one line, and its own
> LibreOffice build with the constant zeroed reproduced the pre-regression build `8fb4f503~1` exactly
> (+0.51 flat, residual 0.91). That is the strongest safety story available for a change to that line.
>
> It is already measured, and it fails: `FINDINGS/18prize-01-18-DISPLACEMENT-PRIZE-CENSUS-28NOV-agent.md`
> ran `ROW_RUNG_UNDER_TW = 0` on the full corpus **in Google** — 4 better, 63 worse,
> `price-list-2col-dense-right-aligned` 2.69 -> 27.89 — and `18D-CENSUS-19-AND-THE-GAP-LAW-AGENT-28NOV.md`
> and `61rank-02-SIXTY-ONE-LOSSES-RANKED-BY-CHECK-28NOV-agent.md` record it closed. Reading that first
> cost ten minutes and saved the slot a 33-minute corpus pass that could only have re-derived 4/63.
>
> Then the document itself was probed in Google, and it is not a rung defect at all. Page 2's whole body
> sits **-52.12 pt flat** on every row — page header, subtitle and table together, the header landing at
> y = -9.32, above the top edge of the page. Page 1 is -2.87. A 0.5 pt debit over 21 rows is 10.5 pt;
> the render is out by 52, and it does not grow down the table. LibreOffice showed the drift shape and
> Google shows a block shift, which is the one thing the proxy cannot be trusted for.
>
> So the honest position is: the mechanism is now measured on the renderer the user opens, and it points
> at page 2's margin or its break, not at the row loop. No fix was built because there were not the
> minutes — see the cost line in the report — and a guess at the margin without a build would have been
> an unmeasured change, which the charter puts in FINDINGS/ anyway.

## The txt

| | |
|:--|:--|
| Measured | **13.5 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **219** (92.8%) |
| Failing at least one check | **17** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 07:53 → running · 0 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 8 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |

## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 109 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
