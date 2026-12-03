# P2W Fixer - Run Report

**03 Dec 2026 · slot 09:23 → running IST · 17 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **9629** of 10291 (93.6%) on 238 documents |
| Check-instances still failing | **662** |
| Kept attempts vs documents clean | **1** classes with a kept attempt, **62** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; next-run evidence: the Next-run block names FINDINGS/SHARE5-DIRECTION-IS-INVERTED-...-01DEC-agent.md vs that file is not in the repository - the block tells the next run to trust a measurement it cannot read, so either restore the file or remove the instruction to skip re-verification; .txt scored: RANKING-TXT says 236 vs corpus says 244 |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.68%** — mean 6.71 → 7.63 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **54** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (56 still open), not a new class |
| Findings vs landing | **83** finding(s) on this class and **0** documents moved - writing is cheaper than landing, and nothing else says so |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 09:39 | **reverted** | 0/244 | slot-mean geometry patch (PdfToWord slotX/slotY at the cell emit, 7873) built and measured in Google on table-with-no-header-row: control n_out 12/215, patched n_out 100/215, same instrument (dy.py ov |

## Why nothing moved, in this run's own words

> **Because the repair the last run told me to build is now measured, in Google, and it is eight times worse.**
>
> I came in with the previous run's instruction: start at the root cause, not at the writer. `PdfToWord.java:7873`
> builds each cell rectangle from `keyX`/`keyY` — whole-point integers — so a page drawn at a uniform 18.40 pt
> pitch reaches the writer as 18/19, and the writer's `w:trHeight` alternates 350/370. Emit the slot mean instead,
> the slot already holds the unrounded `Edge` objects, and the page's true geometry comes back.
>
> I built exactly that. Three edits, one function, both axes — and it does what it says: the emitted docx goes
> from `350,350,370,350,370,...` to `358` on all 26 rows. 368 twips is the page's own 18.40 pt; `DocxWriter`
> then subtracts `ROW_RUNG_UNDER_TW` (10) and writes 358.
>
> Then I measured both arms in Google Docs, same four steps, same instrument:
>
>     control, HEAD            n_out  12 of 215    med dy +0.09    FIT +0.93 + 0.01022·y
>     slot mean applied        n_out 100 of 215    med dy +2.25    FIT +3.86 + 0.01795·y
>
> Eight times worse, and `verify_google.py` scores both `41/42 FAIL` — the binary check cannot tell them apart.
> The alternating 350/370 is not an artefact. It is the compensation `DocxWriter.java:6557` documents in its own
> comment: Google lays a declared `w:trHeight` about 1.5x the declaration's own change. Uniformising the pitch
> removes the compensation and hands Google a value 0.5 pt short of the page, 26 times.
>
> So the previous run was right for the reason it could not see, and its root-cause instruction was wrong in the
> direction it pointed. That is worth more than an attempt that half-worked: **the pitch family stays closed, and
> now it is closed from the parser end as well as the writer end.** The patch is kept at
> `PATCHES/SLOT-MEAN-GEOMETRY-03DEC-REFUTED.patch` so nobody rebuilds it.
>
> **What the control bought.** The control arm is `n_out 12` against a page budget of **11** — one run over, on
> 215. And the residual is not a pitch at all: `FIT dy = +0.93 + 0.01022·y`, top of page −1.36, bottom +3.52.
> The table starts 1.36 pt high and ends 3.52 pt low: **1.2 % too tall over its 26 rows, first row short, last row
> long.** A mean cannot fix a distribution, which is exactly why every uniform arm — six of the last run's, mine
> now — lands worse. The lever is the shape of the 26 declarations or the table's top edge. That is the next
> attempt and it is written down in the finding, not in a memory.
>
> **Two instrument faults found on the way, both real.** `verify_google.py --json` returns
> `detail["18_displacement"] == null` on this document with and without `--docx`, although commit `da43e56f`
> added the per-page `runs / n_out / budget / worst_pt` block at lines 6107-6120 — so the number the previous
> report is built on is not readable from the committed instrument on this document, and I measured both arms
> with `dy.py` instead of trusting the 28 in that report. And the corpus Drive folder holds **four** files named
> `table-with-no-header-row` (25, 27, 27, 30 Nov); `refresh-google.py` keys on name, so "213 names, 213 files"
> is not "213 documents".

### The run before this one said

> **Because the repair I had the evidence for was wrong, and I found that out in twelve minutes instead of
> forty-three.**
>
> I came in with a clean diagnosis. `table-with-no-header-row` declares `w:trHeight` 350 on 16 rows and 370 on
> 10, for a page whose rules and baselines are both a uniform 18.40 pt. The model's own table average is 368 tw
> — right — and it is thrown away per row because `rowEdge` is quantised to whole points before it is
> differenced (`PdfToWord.mergeEdges` keys a horizontal edge by `Math.round(e.top)`), so 86.52 / 104.92 / 123.32
> arrive as 87 / 105 / 123 and their differences alternate 18, 18, 19. The obvious repair is to use a uniform
> pitch. I built it, converted, rendered and scored it. It was worse: `n_out` 28 → 116.
>
> So I built the other obvious one — the file's own calibration says a declared 350 lays exactly 18.40 pt, so
> declare 350 everywhere. Worse again: 28 → 188, and the table came out 137 pt short. Then the four-point probe
> that the file's own note says is the way to get the constant: 355, 360 and 365 render **identically**, which
> means there is no constant to interpolate to. Six Google renders of one document, and the alternating 350/370
> the engine already writes beats every uniform value by a factor of four to seven.
>
> That is why nothing moved: the thing I was sure of was a rounding artefact that is, in the renderer, doing
> useful work. A uniform pitch has no cancellation; the alternating one does, and its 5.8 pt residual is much
> smaller than the 13 pt a uniform overshoot would leave. **The pitch family is closed and the next run should
> not reopen it without a new mechanism.**
>
> What the slot bought instead is the thing that made all six arms affordable: the Google loop now runs in-slot,
> documented and proved, so a candidate costs four Drive calls and one verifier run instead of a 43-minute
> corpus score. That is what turned a 50-minute mistake into a 12-minute one.
>
> **And it bought the root cause.** Six of my own renders said "no uniform declaration works" but could not say
> why. A sub-agent reading the parser said why in 105 seconds: the cell rectangles are built from
> `pointKey`'s rounded integers, so the page's true geometry is destroyed before the writer sees it and every
> `w:trHeight` value I could pick was scaling an input that already alternated. The next run does not have to
> search for that any more.

Accounts share 20% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **17 min ago** |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 09:23 → running · 17 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 24 |
| Longest silence | **7.3 min** — from 09:23:32, after `gaps.py: reading the timeline` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `##` |
| build - compiling the engine | **1 min** | `##` |
| measure or build - a conversion, screen or compile writes no beacon | **10 min** | `#############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **2 min** | `###` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `relay: two agents back; slot-mean patch refuted on twips, going to Google`
- `relay: slot-mean patch applied, building`
- `relay: slot mean refuted in Google (12 -> 100), writing it up`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

**THE GENERATED NEXT-RUN BLOCK WAS REPLACED THIS RUN, AND THAT IS THE FINDING.** The block report.py
assembled from history began *"APPLY THE PAGE-TOP PATCH FIRST - it is measured twice and costs ~50 min to
land"* — the exact patch the 08:49 report measured across the corpus, found cost **142 documents worse on
share@5**, and reverted. A report that tells the next run to apply a refuted patch is worse than no report.
The generator concatenates every past note; nobody prunes it.

**THE PITCH FAMILY IS CLOSED FROM BOTH ENDS. Do not reopen it.** The writer end was closed 03 Dec by six
uniform arms. The parser end was closed this run: the slot-mean patch
(`PATCHES/SLOT-MEAN-GEOMETRY-03DEC-REFUTED.patch`) gives the writer the page's true 18.40 pt pitch and the
document goes **n_out 12 → 100** in Google. Alternating 350/370 is the compensation for Google's ~1.5x
response to a declared height (`DocxWriter.java:6557`), not an artefact of the quantisation.

**THE REAL LEVER ON `table-with-no-header-row` IS A SHAPE, AND IT IS ONE RUN OVER.** Control arm:
`n_out 12` of 215 against a page budget of **11**. `FIT dy = +0.93 + 0.01022·y`, rms 0.30 pt, top of page
−1.36, bottom +3.52 — the table is **1.2 % too tall over its 26 rows, first row short, last row long**.
A mean cannot fix a distribution. Take the *shape* of the 26 `w:trHeight` declarations (or the table's own
top edge) as the next attempt, and test it with `dy.py` on two Google renders before any corpus pass:
`upload` → `GOOGLEDRIVE_CREATE_FILE` as a Doc → export PDF → `python3 tools/p2w-bench/dy.py src render --docx docx`.
That loop cost 4 minutes an arm this run and killed the change before it reached the corpus.

**INSTRUMENT FAULTS, BOTH MEASURED:** `verify_google.py --json` returns `detail["18_displacement"] == null`
on this document with and without `--docx` even though `da43e56f` added the block at lines 6107-6120 — use
`dy.py`, which reads the same matcher. And the corpus Drive folder holds **four** files named
`table-with-no-header-row`; `refresh-google.py` keys on name, so "213 names, 213 files" is not "213 documents".

**CARRIED:** the three FINDINGS files the 08:49 Next-run block names are still not in the repository
(`SHARE5-DIRECTION-IS-INVERTED`, `GOOGLE-AFTER-NUMBER-IS-REACHABLE-IN-SLOT`, `PAGE-GEOMETRY-IS-QUANTISED`).
Either restore them or stop citing them. The five PAKKA facts on `share@5px`, the refuted spacer `8fb4f503`,
the untested `33863086`, and `ConvertOne <in.pdf> <outDir>` taking a directory all stand unchanged.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
