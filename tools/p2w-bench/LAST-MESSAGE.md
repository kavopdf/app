# P2W Fixer - Run Report

**05 Dec 2026 · slot 07:50 → running IST · 0 min**

> No change was kept this run. The numbers below say what was tried.

## The two agents, and what they cost

Both were deployed in the first ten minutes and both landed, but on a scheduled run
`delegate_task` answers inside the turn and blocks it: **546 s and 797 s, 22.4 minutes
of the slot between them.** That is the measured price of the mandatory pair, and it is
why the run's own attempt stopped at a root cause rather than a build.

| agent | what it found |
|:--|:--|
| `46_text_crossing_rule` | Not a rule-position defect. All 13 crossing runs match 4 rules, each **0.65 pt** high — a constant, identical in the committed render, so cell placement does not move the rules at all. The render spends a 1.5 pt tolerance on two things the source does not have: Google exports a 0.30 pt shape as a 0.75 pt raster band that grows **upward**, and the substituted font's ascent is 0.763 → 0.891 em, raising the bbox top **1.02 pt** for the same baseline. The source's own headroom is 0.34 pt. **Mechanism: check 46 compares two numbers the renderer re-derives rather than carries, so any row whose source text top sits within ~0.8 pt of its rule is scored as a crossing.** It predicts a document with zero residual sag reports ~96 runs, not 13. |
| `59_shape_anchor` | The anchor is not the defect, and this refutes the code's own comment at `DocxWriter.java:5944` and `reduce-repro.py:85`. Google honours every attribute the writer emits — `wp:positionH/V relativeFrom="page"`, `wp:posOffset` in EMU, `wp:wrapNone` — and lays each drawing within **0.4 pt** of the declared offset, which equals the PDF's own coordinate to 0.8 pt. What it does instead is **rasterise** the anchored shape: the delta is a constant **−0.375 pt** per axis with the bitmap dilated **+0.75 pt**, centre preserved, identical across an 8.63 pt box and an 84.50 pt frame. **55 of the 236 scored documents fail 59**, and 173 anchored documents pass it (one with 2,653 anchors), so anchor presence is not the discriminator. |

Both findings are committed to `FINDINGS/` by the agents themselves.

## What this run's own attempt measured

`table-across-page-break-repeated-header`, probed in Google, is **42/47** — the same four failures
the store lists plus `60_text_column_right_edge` (source 2, render 0). Then all 468 text lines of the
source and of the Google export were matched with PyMuPDF: **460 matched**, median dy **−49.12 pt**,
worst **−52.17 pt**.

The shape is a whole-page shift, not a per-row drift. Page 1 is −2.87 pt. Page 2 moves **together**:
the page header goes 41.15 → **−9.32** (above the top edge of the page), the subtitle 61.83 → 10.88,
and every table row sits at **exactly −52.12 pt**. A 0.5 pt debit over 21 rows is 10.5 pt; the render
is out by 52, and it does not grow down the table.

That is the finding: **the LibreOffice shape and the Google shape are different defects on this
document**, and the page-2 block offset is the one the user's renderer shows. Root cause narrowed to
page 2's `w:pgMar w:top` / break, or the header's own space-before. Not built, because the slot's
minutes went to the two agents and to pod-prep.

**`ROW_RUNG_UNDER_TW = 0` was not re-run, and that is deliberate.** It is already measured on the full
corpus in Google — **4 better, 63 worse** — in `18prize-01-18-DISPLACEMENT-PRIZE-CENSUS-28NOV-agent.md`,
and closed in `18D-CENSUS-19-AND-THE-GAP-LAW-AGENT-28NOV.md`. Ten minutes of reading saved a
33-minute pass that could only have re-derived it.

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
| **Self-check** | **3 disagreement(s)** - .txt age: measured 13.5 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 07:50 vs TIMELINE.jsonl records the claim at 06:02, so the window was reset and the duration is short; subagents: 2 deployed vs no FINDINGS filename carries 6FVPWECFTV83GVP9, 5T0WWAKNGZ8TX9PP - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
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
| 07:50 | **lead** | 0/244 | Google probe of table-across-page-break-repeated-header: page 2 body is -52.12 pt flat (page header at y=-9.32, off the page); page 1 is -2.87. A constant block shift, not the -0.50 pt/row rung drift |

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

### The run before this one said

> **The `.docx` stamp is earned, and it was the named blocker of the last three runs.**
>
> `score-slice.py` was documented at ~43 minutes and measured **~15 documents a minute** on this pod:
> 243 documents in six slices, 33 minutes wall clock. Then:
>
> rank.py                          # 243 rows, 243 scored, "OK: no regressions against baseline"
> regress.py --stamp --only docx   # stamped docx to engine af10d2fa182a8c04
>
> `ENGINE CHANGED (docx)` is gone. That refusal had survived three runs because every one of them
> budgeted for 43 minutes it never had; the tool's own estimate was 2.8× pessimistic here.
>
> **The `t13_amount_columns` reflow works, and it is measured on the corpus, not a sample.**
>
> `TxtWriter`'s row loop now runs its forward separator rule and then takes a displaced figure's
> column back out of the labels *before* it, last first, each only as far as its own separator floor,
> applying a pull only when the whole deficit can be given. Independent measurement - my own
> `restamp_txt.py --run --force` over all 244, not the agent's sample:
>
> 2 documents newly clean, 0 newly failing, 242 unchanged
> 71_invoice_space_aligned_no_rules     no longer fails t13_amount_columns
> table-inside-two-column-page          no longer fails t13_amount_columns
>
> The gate's `txt : 3 REGRESSION(S)` is now `txt : 1 REGRESSION(S)`.
>
> **The cap is not why the third one fails.** The patch shipped with `PULL_MAX = 2`, justified by
> `t02_position`'s own tolerance, and its comment blames the cap for `price-list-2col-dense-right-aligned`
> (deficits 3, 4, 10). I set `PULL_MAX = 12`, recompiled, and reconverted all ten documents the change
> touches: `price-list` still fails `t13` with the same `source=4 txt=1`, byte-identical verdict. So the
> cap never binds on that document and the comment's explanation is wrong - the deficit is refused by
> `rowFloor`, not by `PULL_MAX`. The cap stays at 2, because raising it bought nothing and it is the only
> thing standing between the pull and `t02_position`.

Accounts share 11% of their significant words - a different account (the cut is 50%).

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

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `6FVPWECFTV83GVP9N314GQK4P5` | bus-timetable rule crossing | 07:50 | - | - |
| `5T0WWAKNGZ8TX9PPZ8ZA5ZB040` | anchored drawing position | 07:50 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 07:50 → running · 0 min |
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

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 111 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
