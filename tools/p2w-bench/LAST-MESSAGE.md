# P2W Fixer - Run Report

**04 Dec 2026 · slot 14:24 → running IST · 1h 07m**

> No change was kept this run. The numbers below say what was tried.

## The headline: the gap above a table is delivered at 0.78, and fixing it makes a document clean

`two-tables-stacked-with-no-gap` fails one check, `18_displacement`, on five runs: the whole header row
at `dy -2.95`. It is not the cell placement and it is not the row pitch. The `.docx` asks for the 12.00 pt
gap between the heading and the table's top rule with an empty spacer paragraph declaring 12.35 pt, and
Google delivers **9.62 pt** - ratio **0.779**, read off the source's and the render's own rules and
baselines, not off the engine's model:

| | source PDF | Google render |
|:--|--:|--:|
| heading baseline | 74.52 | 74.88 |
| table's top rule | 86.52 | 84.50 |
| header row baseline | 97.12 | 94.22 |

Every block under such a spacer sits high by `0.221 x gap`, which is 2.38 pt here and is the whole of the
header row's failure. One edit - the spacer's **total** scaled by `1/0.765 = 1.307`, the 70/30
before/line split untouched - was predicted at `dy -0.55` before the render was taken, measured at
**-0.50**, and the document went **46/47 -> 47/47 PASS**. `18_displacement` is 119 documents at HEAD,
**24 of them failing nothing else**.

The change is **not committed**: `before + line` must then be 30.7 % larger than the gap the page drew,
so LibreOffice lays every spacer 30.7 % taller, and `regress.py --check` measures `share5` in LibreOffice.
Landing it needs convert -> `score-slice.py` to DONE -> `rank.py` -> `regress.py --stamp` -> `--check`,
about 47 minutes, and this slot had 60 when the mechanism was pinned. The spec and the artefact are in
`FINDINGS/18-DISPLACEMENT-GAP-ABOVE-A-TABLE-DELIVERED-AT-0-78-ONE-DOC-47-47-04DEC-fixer.md`.

### Four candidates refuted with numbers, so the next run does not spend its slot on them

| candidate | measurement | verdict |
|:--|:--|:--|
| gate the cell deficit raise on `!cellPlaced` | instrumented engine, all 24 solo documents: **0 cells of 1753 changed**, NO CHANGE 24/24; their deficits are 88-160 tw against a 350 tw row, so the quarter-of-the-row guard already excludes them | **REFUTED** |
| the engine's cell baseline is the defect | engine baseline = a page baseline within 0.1 pt on **1655 of 1753 cells (94.4 %)** | **not the defect** |
| declare the page's own row pitch (368 tw for 18.4 pt) | **45/47**; `23_line_pitch` 18.4 vs **19.9**; header -2.95 -> -2.90. The render's own rules read 84.5, 104.5, 123.5, 143.5 - Google lays **19.0/20.0 alternating**, `(round(D/0.75)+1)*0.75`, so 18.4 pt is unreachable | **REFUTED** |
| lift the cell's line box above its type (90 -> 200 tw) | header `dy` **-2.95 -> -4.29**; the two probes solve to `baseline = before + 0.56 x box`, not 0.8 | **REFUTED** |
| spend the whole gap into `w:before` (`before = total-1, line = 1`) | `two-tables` **47/47**, but `mobile-bill` **46/47** and `electricity-bill` **46/47** - both 47/47 today | **REFUTED**, costs two clean documents |

### The agents

The root-cause agent returned a 2-line patch gating the deficit raise on `!cellPlaced`, ceiling about 12
documents. Its causal story does not hold - it says the raise forces a mid-row cell to the row's foot, but
on the isolating document the raise cannot fire at all, and the instrument confirms 0 cells change. The
premise was checked against the emitted XML before any code was written, which is the only reason this
slot did not go on a patch that moves nothing. The txt agent found three mechanisms behind
`t01_word_accuracy`, not one: 7 reference-side duplicates the engine is right to collapse, 5 font CMap
gaps, 1 missing symbol.

**Six Google probes**, each uploaded, converted, exported, scored and then trashed by exact file id -
12 ids, 12 trashed, nothing else touched.

### The slot, and a correction

Claimed at 15:00. A second fixer run claimed the slot at 15:23 while this one was measuring, and by the
time the findings were ready `origin/main` carried engine `89263eab` and a 228-document corpus against
the `ffc0602ac3221d26` and 244 this run measured on. The findings were committed on their own; this report
was regenerated on the current tree, so its numbers are the tree's and not the ones this run measured
against. The slot was **not** released, because this run does not hold it.

### What the next run should do

1. **Land the spacer total.** `SPACER_DELIVERY = 0.765`: declare `spacerTw / 0.765` and keep the 70/30
   split so `before + line` stays `declaredTw`; keep `ctx.flowTw` charging the page's own gap. Then run
   the full cycle, because the one open question is whether LibreOffice tolerates gaps 30.7 % taller.
2. **Do not re-try the four refuted candidates.** The numbers are in the findings file.
3. **Row 0 is the row a spacer breaks**, and it is the one row whose own `w:trHeight` can never move it.
   When a solo document's `out_runs` are all one row at one `dy`, look above the table, not at the row.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **54** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **33** documents - one class fix finishes each outright |
| 2 checks from clean | 27 documents |
| 3 or more | 73 documents |

## Progress

| Check-instances passing | **9650** of 10283 (93.8%) on 236 documents |
| Check-instances still failing | **633** |
| Kept attempts vs documents clean | **7** classes with a kept attempt, **54** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **11** of those 54 were scored on the full 47-check set; the other 43 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 9.8 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 14:24 vs TIMELINE.jsonl records the claim at 13:55, so the window was reset and the duration is short |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.44%** — mean 6.71 → 7.62 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **68** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (69 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 14:59 | **lead** | 0/12 | 12 documents that had no Google verdict on this engine were measured: 4 came back 47/47 (electricity-bill +20.5 share5, mobile-bill, invoice-line-items-qty-rate-amount, insurance-policy-schedule) and |

## Why nothing moved, in this run's own words

> Nothing moved in the store because the one change that works was measured on a hand-edited probe, not on
> committed engine code, and the store only admits a verdict measured on the engine in the tree.
>
> The change works. `two-tables-stacked-with-no-gap` declares its 12.00 pt gap above the table as 12.35 pt
> in an empty spacer paragraph and Google delivers 9.62 pt of it - ratio 0.779, read off the source's and
> the render's own rules and baselines, not off the engine's model. Scaling the declaration by 1.307 with
> the 70/30 before/line split untouched put the header row from `dy -2.95` to `-0.50` against a prediction
> of -0.55 made before the render was taken, and the document went 46/47 -> 47/47 PASS.
>
> It was not committed because `before + line` must then be 30.7 % larger than the gap the page drew, so
> LibreOffice lays every spacer 30.7 % taller - and `regress.py --check` measures `share5` in LibreOffice.
> Landing it needs convert -> `score-slice.py` to DONE -> `rank.py` -> `regress.py --stamp` -> `--check`,
> which is about 47 minutes, and this slot had 60 when the mechanism was pinned. Starting a 47-minute
> re-measure with no slack to write the report would have risked ending the run with a refused gate and no
> record of the measurement, which is worse than a recorded lead.
>
> The alternative - spending the whole gap into `w:before` so both renderers agree - was measured and
> refused: it takes `two-tables` to 47/47 but drops `mobile-bill` and `electricity-bill` to 46/47, and both
> are 47/47 today.

## The txt

| | |
|:--|:--|
| Measured | **9.8 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `tablExplore-01` | which engine commit caused the 68 share5 regressions | 14:52 | - | - |
| `rungExplore-01` | what separates the rows the rung helps from the ones | 14:52 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 14:24 → running · 1h 07m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 28 |
| Longest silence | **32.1 min** — from 14:59:20, after `classrow.py: refreshing the class file` |
| Silences over 2 min | 3 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **7 min** | `###` |
| report - the report and the chain | **40 min** | `#################` |
| other - not attributed to a tool | **3 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `gverify classify stage: lo-stale 40 then matrix`
- `relay: collecting 8 google probes`
- `18_displacement -> lead`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 69 item(s) you can close - run pending.py and take them in its order before the class below. land the 18-displacement cellBaseY-rowTopPagePt lead (FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md) - it is a bounded change on the single-paragraph cell path with two falsifiers named

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
