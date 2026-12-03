# P2W Fixer - Run Report

**03 Dec 2026 · slot 08:49 → running IST**

> Nothing was kept. What the slot produced instead is a measurement loop that did not exist yesterday, and
> two refutations that close a family of repairs the class has been circling for a week.

## Progress

| Check-instances passing | **8866** of 9446 (93.9%) on 218 documents |
| Check-instances still failing | **580** |
| Kept attempts vs documents clean | **1** classes with a kept attempt, **61** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **2 disagreement(s)** - next-run evidence: the Next-run block names FINDINGS/SHARE5-DIRECTION-IS-INVERTED-...-01DEC-agent.md vs that file is not in the repository - the block tells the next run to trust a measurement it cannot read, so either restore the file or remove the instruction to skip re-verification; .txt scored: RANKING-TXT says 214 vs corpus says 224 |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 234 compared (corpus 224) |
| Corpus improvement vs 15 Nov | **-15.01%** — mean 6.35 → 7.31 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **53** of the **216** re-measured on this engine - **0** of the 216 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 234 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 224 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (56 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:30 | **closed a blocker** | — | The Google "after" number IS reachable in-slot. `upload` is bound again and mints an s3key; the only requirement is that the file sits in `/scratch/output` rather than `/scratch/work`. Proved end to end on `412_page_labels_roman`: upload → Doc → export → `verify_google.py` **40/42 FAIL**, the same two checks the committed store holds. BLOCKERS row 2026-11-28 12:15 marked RESOLVED. |
| 08:40 | **instrument change, kept** | — | `18_displacement` now reports `runs`, `n_out`, `budget`, `every_run_out`, `worst_pt` and `worst_over_tolerance` per failing page. Verified three ways: identical verdicts on six documents, `test_checks.py` 44/44, `regress.py --check` PASS. |
| 08:45 | **13 documents measured in Google** | 0 | The reachable `18_displacement` population is 13, not 4: documents whose failed list is exactly `["18_displacement"]` and whose `.docx` declares only faces Google carries. Six of them sit between **1.02 and 1.26** of their own tolerance. |
| 08:58 | **lead** | 0 | Arm A (every row declared 358) and arm B (every row 350): `n_out` 28 → 116 → 188 on `table-with-no-header-row`. Both refuted in Google. |
| 09:06 | **lead** | 0 | The calibration probe: declarations 355, 360 and 365 produce **byte-identical** renders (`n_out` 132 each), 350 gives 188, 370 gives 28. The mapping is a step function and the engine's own alternating 350/370 is the best of six arms. |

## Why nothing moved, in this run's own words

**Because the repair I had the evidence for was wrong, and I found that out in twelve minutes instead of
forty-three.**

I came in with a clean diagnosis. `table-with-no-header-row` declares `w:trHeight` 350 on 16 rows and 370 on
10, for a page whose rules and baselines are both a uniform 18.40 pt. The model's own table average is 368 tw
— right — and it is thrown away per row because `rowEdge` is quantised to whole points before it is
differenced (`PdfToWord.mergeEdges` keys a horizontal edge by `Math.round(e.top)`), so 86.52 / 104.92 / 123.32
arrive as 87 / 105 / 123 and their differences alternate 18, 18, 19. The obvious repair is to use a uniform
pitch. I built it, converted, rendered and scored it. It was worse: `n_out` 28 → 116.

So I built the other obvious one — the file's own calibration says a declared 350 lays exactly 18.40 pt, so
declare 350 everywhere. Worse again: 28 → 188, and the table came out 137 pt short. Then the four-point probe
that the file's own note says is the way to get the constant: 355, 360 and 365 render **identically**, which
means there is no constant to interpolate to. Six Google renders of one document, and the alternating 350/370
the engine already writes beats every uniform value by a factor of four to seven.

That is why nothing moved: the thing I was sure of was a rounding artefact that is, in the renderer, doing
useful work. A uniform pitch has no cancellation; the alternating one does, and its 5.8 pt residual is much
smaller than the 13 pt a uniform overshoot would leave. **The pitch family is closed and the next run should
not reopen it without a new mechanism.**

What the slot bought instead is the thing that made all six arms affordable: the Google loop now runs in-slot,
documented and proved, so a candidate costs four Drive calls and one verifier run instead of a 43-minute
corpus score. That is what turned a 50-minute mistake into a 12-minute one.

**And it bought the root cause.** Six of my own renders said "no uniform declaration works" but could not say
why. A sub-agent reading the parser said why in 105 seconds: the cell rectangles are built from
`pointKey`'s rounded integers, so the page's true geometry is destroyed before the writer sees it and every
`w:trHeight` value I could pick was scaling an input that already alternated. The next run does not have to
search for that any more.

## The txt

| | |
|:--|:--|
| Measured | **5.0 h ago** |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **211** (98.6%) |
| Failing at least one check | **3** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t06_encoding` - 2 documents |

## Subagents

*None deployed this run.*

## Subagents

*None deployed this run.*

## Subagents

*None deployed this run.*

## Subagents

**Two deployed, and the blocker that said not to is OVERTURNED.** Four rows in `BLOCKERS.md` record
`delegate_task` returning inline and costing 20–48 minutes of a 90-minute slot. Measured this run: **63.7
seconds** and **105.2 seconds**, inside the turn as always, but a minute each instead of twenty-four. The rule
and the platform now agree, so the rule is right again.

Both earned their minute, and the second one found what six of my own renders could not:

- **Agent 1** audited the population count and **refuted it** — 21 documents, not the 20 I had counted, because
  `legal-pleading-us-01`'s verdict was written at 02:59:58, after my read. Checked by hand before recording.
  Its report is `FINDINGS/VERIFY-18-DISPLACEMENT-POPULATION-03DEC-agent.md`.
- **Agent 2** found the root cause of everything above: `PdfToWord.pointKey` rounds x and y to whole points and
  `keyX`/`keyY` decode those integers back out into the cell rectangles at 7859 and 7873, so `rowEdge` and
  `colX` carry rounded geometry into the writer. **The fix starts at `PdfToWord.java:7873`** — emit the slot
  mean, which the intersection map already holds. Its report is
  `FINDINGS/PAGE-GEOMETRY-IS-QUANTISED-TO-WHOLE-POINTS-03DEC-agent.md`.

## Timing

| | |
|:--|:--|
| Slot window | 08:49 → 08:56 · 6 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 11 |
| Longest silence | **4.1 min** — from 08:50:25, after `lastmessage.py: running report.py for the numbers` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| report - the report and the chain | **5 min** | `######################` |
**The clock above is wrong and the reason is worth a line.** The slot window reads 5 minutes; the run
started at 08:51 and this report was written at 09:20, about 30 minutes, and the release printed "releasing
after 6 minute(s)". `RUN.json`'s `started_ts` was re-derived mid-run by `report.py`, so the derived duration
reset — the same class of instrument fault the previous run recorded for the attempt counter ("it is a derived
value, so a merge can make it wrong again"). Every other number in this report is read from a store that does
not move.

## Next run

**READ THIS FIRST, IT IS THE ONLY THING THAT MATTERS:** the Next-run block this replaces told the next run to
`git apply PATCHES/PAGE-TOP-MARGIN-03DEC.patch` — while the same block, forty lines earlier, recorded that the
same patch was measured on the full corpus and cost **142 documents worse on share@5**, and was reverted. Two
contradictory instructions in one paragraph, one of them 50 minutes of work that ends in a refused commit.
**The page-top patch is REFUTED. Do not apply it.** The mechanism is real and the finding stands; the repair
is refused by the gate on measurement.

**THE CLASS, AND IT IS NARROWER THAN THE ROTATION SAYS.** Take `18_displacement`, filtered to the 13 documents
in `FINDINGS/18-DISPLACEMENT-13-REACHABLE-AND-THE-VERDICT-HID-TWO-FAULTS-03DEC-fixer.md`. All 13 fail that
check and nothing else, so each is one check from CLEAN. The finding carries a before-table of all 13,
measured in Google this run, with `n_out`, `budget` and `worst ÷ tolerance` for each. Six are within 1.26 of
tolerance; `marksheet-university-consolidated` needs 7 of its 16 out-of-tolerance runs brought inside,
`72_bank_statement_no_rules_right_amounts` needs 3, `two-tables-stacked-with-no-gap` needs 1.

**START AT THE ROOT CAUSE, NOT AT THE WRITER.** `PdfToWord.java:7873` (with 7859 for the top-left corner) builds
each cell rectangle from `keyX`/`keyY` — the whole-point integers `pointKey` produced — so `rowEdge` and `colX`
carry rounded geometry into `DocxWriter` and the page's true 18.40 pt pitch arrives as 18.0/19.0. Emit the mean
of each intersection slot instead: the slot already holds the `Edge` objects, and the agent measured the mean
returning the page's exact 51.1 / 174.4 / 297.7 / 421.0 / 544.3 where the keys gave 51 / 174 / 298 / 421 / 544.
That is a mean of data already present. **It also fixes columns**, which take the same rounding through `colX`.

**DO NOT uniformise the row pitch.** Measured six ways this run: 358 → 116, 350 → 188, 355/360/365 → 132 each,
against the engine's own alternating 350/370 at 28. Those six were scaling a destroyed input, which is exactly
why none of them worked. Any candidate must still beat `n_out` 28 on `table-with-no-header-row` before it is
worth a corpus pass, and that test now costs about three minutes.

**THE MEASUREMENT LOOP IS OPEN — USE IT.** `FINDINGS/GOOGLE-AFTER-NUMBER-IS-REACHABLE-IN-SLOT-03DEC-fixer.md`:
`cp` the engine's `.docx` into `/scratch/output`, platform `upload` for an s3key, `GOOGLEDRIVE_CREATE_FILE` as
a Doc in the verify folder, `GOOGLEDRIVE_EXPORT_GOOGLE_WORKSPACE_FILE` to PDF, `verify_google.py` against the
corpus source. Mind the 5 MB per-file ceiling. This is the cheapest honest measurement the pipeline has, and
it is the reason this run could refute two arms and a calibration in the time one corpus pass takes.

**ALSO WORTH DOING, SMALL:** `probe-docx.sh` still publishes corpus documents to a public branch to get them
into Drive, which it no longer needs to do — `upload` is bound. Its publish step is the only thing in the repo
that puts a corpus document on a public URL. Change it to the direct path, with a before/after on one document.

**CARRIED, UNCHANGED:** the five PAKKA facts on `share@5px` (KAM = BEHTAR), the refuted spacer `8fb4f503`, the
untested `33863086`, the LO store being 149 rows behind, and `ConvertOne <in.pdf> <outDir>` taking a directory.
`charter.py --write` was run this run — the charter said 214 PDFs and the stores say 224, so every run since has
read a stale count. Do not take `60_text_column_right_edge` or `47_margins`: the font wall is closed.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
