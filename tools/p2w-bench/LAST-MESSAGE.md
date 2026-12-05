# P2W Fixer - Run Report

**05 Dec 2026 · slot 21:51 → running IST · 40 min**

> No change was kept this run. The numbers below say what was tried.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **71** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 32 documents |
| 3 or more | 99 documents |

## Progress

| Check-instances passing | **9671** of 10283 (94.0%) on 236 documents |
| Check-instances still failing | **612** |
| Kept attempts vs documents clean | **1** classes with a kept attempt, **71** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **14** of those 71 were scored on the full 47-check set; the other 57 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - .txt age: measured 10.1 h ago vs nothing re-measures it on a schedule; subagents: 1 deployed vs no FINDINGS filename carries TXT_paths-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       71 clean of 236 scored in Google;  219 clean of 236 in txt vs the stores say: ['today       71 clean of 236 scored in Google;  221 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 0 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **47** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-14.01%** — mean 6.71 → 7.65 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **71** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **34** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (94 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> The queue's first item was to land a patch that was already written and measured on a 30-document
> slice. Applied to HEAD and converted over all 244, that patch regresses 10 documents. The slice hid
> them because the ten are exactly the pages whose header or footer is a full-width line: the reorder
> classifies a line by its start x, so "Page 1" on 61_two_col_abstract_spanning and
> "VOL. 41, NO. 2, PP. 118-131, 2026" on journal-2col-with-footnotes get pulled out of the header and
> into the right column, and the row they belonged to comes apart.
>
> The guarded version fixes that - the page's two extreme baselines stay on the left - and takes the
> count from 10 to 8. It does not take it to 0. What is left is three named shapes with a number each:
> a three-column page (63 is right=24 left=21, 17 is right=20 left=22, and journal-2col is 14/60, so
> the count ratio does not separate them), a pleading whose left margin is line numbers (page 2,
> gutter=73, gutter-minX=25 pt against 224 pt on journal), and the t08 population drops that follow
> from a reorder separating a label from the value it was drawn against.
>
> Nothing was kept because the gate is the gate. What the run produced instead is the measurement the
> patch was missing, and the exact guard each remaining regression needs.
>
>
> The queue's first item is the 18_displacement family, worth 52.9 clean documents by `classpick.py --leverage` and
> carrying 25 documents that fail **nothing else**. The 04 Dec finding left exactly one construct open: a per-row
> ramp that tracks the running laid height against the page's own cumulative row edges. I built it.
>
> It fires on one document in five. Four of the five pitch-bound documents I converted - marksheet-university-
> consolidated (21 rows), 72_bank_statement_no_rules_right_amounts (18), 342_packing_list (5), bus-timetable-
> station-left-times-right (33) - came out **byte-identical** in their w:trHeight sequence, because the lower
> rung is refused by the row's own line box (`decl >= rowLineTw`) and a shorten-only construct cannot fire on a
> row whose text is already as tall as its pitch. On those tables the excess lives in the cell's `w:line`, not
> in `w:trHeight`.
>
> On the one document it moved, Google refused it outright: two-tables-stacked-with-no-gap went from **5 runs out
> of tolerance to 25**, budget 4, with the same engine and the same source PDF, both arms uploaded and exported
> through Drive in this slot. The control read 5/4, med_dy -1.2; the ramp read 25/4, med_dy -2.2.
>
> That last number is the finding. **The control's med_dy is already negative: the engine's rows on that document
> sit 1.2 pt too HIGH.** Every construct in this lineage - the 10-twip rung, the 5-twip excess charge, the ±100
> twip box arms, this ramp - is a shortening construct, and shortening a table that is already high can only move
> it further from the page. The 04 Dec finding's premise ("the ten tall rows are 0.58 pt each too tall") is true
> of `table-with-no-header-row` and is not a property of the class. The sign is per document and it is readable
> before anything is written: `writtenRowsTw` against the page's own table extent. That subtraction is the input
> every arm so far has been missing, and it is written down with its acceptance test in
> `FINDINGS/18-RAMP-IS-REFUTED-AND-THE-DRIFT-HAS-A-SIGN-05DEC-relay.md`.
>
> The engine is reverted and rebuilt to the tree's own code; the corpus and the published tables are untouched;
> `regress.py --check` PASS.
>
> Accounts share 11% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **10.1 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **221** (93.6%) |
| Failing at least one check | **15** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t07_symbol_counts` - 12 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `TXT_paths-01` | are the tick marks separate stroke paths inside the  | 22:31 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 21:51 → running · 40 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 10 |
| Longest silence | **24.4 min** — from 21:51:28, after `cloned, claimed fixer, reading master handoff` |
| Silences over 2 min | 2 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **39 min** | `######################` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `71_invoice_space_aligned_no_rules` | 26.88 | 14.32 | -12.56 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 110 item(s) you can close - run pending.py and take them in its order before the class below. gate: give GOOGLE-SAFE-MARK.json per-document carrier counts, then attribute the +51 w:drawing / +44 w:before-any / +9 w:spacing-letter that three PdfToWord commits (5f025c38, f4fc9555, 2f2def0e) added after the 04 Dec mark - no commit can pass until it is attributed or fixed

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

---

## What this run did

**Queue item worked: #1, LAND THE COLUMN FIX.** Outcome: it does not land, and that is now a measured
fact rather than a claim. 0 rows closed, 1 attempt, 1 skip re-recorded, 0 engine changes committed.

## The attempt, in numbers

The 184-line patch applies clean, the engine builds, all 244 documents convert. Because the shipped
`txt-gate/baseline.json` (committed 05 Dec 12:39) is stale for this pod - it reports 176 of 244
regressed on the UNPATCHED tree - the only valid comparison was patched-vs-HEAD built from the same
tree on the same pod. Both sides were converted and measured in full.

| | |
|---|---:|
| documents whose `.txt` changed | 11 of 244 |
| regressed on row integrity | 10 |
| improved on row integrity | 0 |
| gate verdict | FAIL |

The worst: `48_form_coloured_border_coloured_values` 19/19 rows intact -> 5/19,
`63_three_column_brochure` 10/16 -> 0/16, `17_three_column_widths_txtpos` 12/19 -> 7/19.

`-Dp2w.gdbg=1` on those eleven gives the discriminator: `aligned/rightLines` is 0.91-1.00 on all ten
that regress and 0.75 on `journal-2col`, the one the patch exists to fix. Every right line on a left
line's baseline is a row - a table row, a label/value pair, a running header.

Adding `if (aligned > 0.85f * rightLines) return natural;` and re-measuring the same eleven:
**7 of the 10 back to their HEAD row counts exactly**, and the intended fix holds -
`journal-2col-with-footnotes` indents go `9,9,9,9,9,57,9,57,9,57,9,57` -> all 9s.

Still worse: `annual-review-2col-uneven-columns` 26 -> 24, `newspaper-2col-fullwidth-headline`
22 -> 20, `journal-2col-with-footnotes` 45 -> 44. All three lose a FULL-WIDTH line that spans the
gutter (`JOURNAL OF DOCUMENT ENGINEERING VOL. 41...`, `KAVERI MILLS LIMITED CIN...`,
`VOL. CXII - No. 47 MUMBAI...`). A line that crosses the gutter belongs to neither column. That is the
sixth, independent defect and the next change: exclude spanning lines from both sides and emit them in
natural order. Until it is measured the patch does not land, and the gate is right to refuse it.

Full numbers: `FINDINGS/TXT-COLUMN-FIX-DOES-NOT-LAND-05DEC-agent.md`.

## The agent

One agent deployed on `TXT_DRAWN_MARKS` (queue #3) and landed its finding. Measured on
`391_survey_questionnaire_grid` page 1: 81 paths = **8 squares** (8.00x8.00, `re`, stroke, never
filled) + 16 stroke segments merging into **8 ticks** (5.40x5.00), each 3.85 pt above its row baseline.
All 8 squares ticked, 0 unticked. Fill does not separate a tick from a square - both are strokes; size,
no-rectangle, no-curve and not-closed do. A working patch emits 8 marks at columns
107, 84, 84, 107, 63, 95, 74, 63 - each its own tick's column on its own row. It also moved 7 other
`.txt` (`eq-fraction-03`, `eq-inline-01`, `eq-mixed-06`, `65_two_col_full_width_figure_caption`,
`318_court_summons_form`, `330_cad_drawing_sheet`, `382_architecture_diagram`) and the `.docx` diff was
not verified, so it is not landable as-is. Candidate at `/scratch/input/candidate.patch`.

## Corpus state, from the tools

| | |
|---|---:|
| documents clean in Google | 71 |
| 1 check from clean | 34 |
| documents failing the four structure checks | 37 |
| pending rows | 95 |
| skipped rows | 4, of which `TXT_COLUMN_REORDER` re-recorded tonight |

Stage 0, per-document share5 against `RANKING-BASELINE.csv` (`STAGE0-SHARE5-DIFF-05DEC.csv`, 243 rows):
**84 worse, 52 better, 107 same**. Worst single mover `table-with-no-header-row`, share5 0.61 -> 46.58.

## What the next run should do

1. Add the spanning-line exclusion to `pageOrderByColumn`, keep the `aligned > 0.85` rule, then land the
   patch. That is a sixth independent change and it has a measured cause for each of the three losses.
2. Re-record `txt-gate/baseline.json` from a clean HEAD build before any patch is judged against it -
   tonight it called 176 of 244 documents regressions that HEAD also has.
3. Then `TXT_DRAWN_MARKS`: verify the 7 collateral `.txt` and the `.docx` byte diff before landing.
