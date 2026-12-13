# P2W Fixer - Run Report

**13 Dec 2026 · slot 12:18 → running IST · 25 min**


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
| **Self-check** | **1 disagreement(s)** - subagents: 2 deployed vs no FINDINGS filename carries Band-gap branch , Refusal inventor - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 3 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-118.41%** — mean 6.71 → 14.66 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **228** re-measured on this engine - **0** of the 228 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **16** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `page-count:330_cad_drawing_sheet` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 12:32 | **reverted** | 0/30 | box-dependent line charge (PATCHES/13DEC-BOX-DEPENDENT...patch) measured in GOOGLE for the first time: 30 documents, HEAD vs variant, gpage.py unique names. Google refusals 16 -> 28 of 30. 041122 12-> |
| 12:37 | **reverted** | 0/2 | byte-level probe, two arms, rendered through gpage.py unique names on engine a8562a56bb5e7cb3: arm A (remove the one <w:trHeight w:val=4932 hRule=exact/> row height) STILL 2 Google pages; arm B (strip |
| 12:42 | **reverted** | 0/1 | 401 arm 3: engine change mergeTrailingAnchorParagraph (a trailing text-less page-relative-anchor paragraph merged into the paragraph above) built and rendered through gpage.py: 401_trifold_brochure ST |

## Why nothing moved, in this run's own words

> The page-count class was blocked by a claim, not by a measurement, and this run killed the claim.
>
> Three attempts on 13 Dec (05:57, 06:26, and the one before them) scored the box-dependent line charge
> on the LibreOffice/ink leg and reported it as nearly good: 85 documents better, LibreOffice refusals
> 7 → 3, 4 documents worse. Each time it was reverted for the 4, and each time the next run was told the
> missing piece was a discriminator for those 4.
>
> It was not a discriminator. Nobody had put the variant through Google. This run did: both builds, 30
> documents, `gpage.py` with a unique name per arm, and Google refuses **28 of 30** where HEAD refuses
> 16. Twelve documents that pass today the variant refuses. The reason is mechanical and now written
> down: the variant charges a hairline `w:line` 3 twips a line where the constant form charges 246, and
> Google lays a hairline line as a real line — so the page test stops firing, the rewrite arm stops
> running, and the pages it was rescuing overflow. LibreOffice honours the hairline, which is why the
> LO leg read the other way and why an arm that looked like 85 wins was 12 losses.
>
> That is the whole reason nothing moved: the class's best-looking arm was measured on the renderer the
> user does not open. Google is primary; the arm is dead.
>
> The same lesson cost the second half of the run. `401_trifold_brochure`'s empty surplus sheet was
> blamed on the pinned table row for a night of attempts. Two byte-level arms say otherwise: unpinning
> the row leaves 2 pages, stripping the 26 anchored drawings gives 1. Then the merge pass (built,
> rendered) left 2, and the bisect left 2 for every subset smaller than seven — so it is the anchor
> cluster's aggregate, which means the defect is in **how many shapes the engine emits**, not where it
> puts them. 26 hairline shapes at the top-left corner of a trifold with fold marks is a fragmentation
> defect, and no page-geometry arm can ever pay it.
>
> What this run leaves: the line charge closed with 30 documents of Google evidence, three store page
> counts corrected from a named render instead of retyped, a bisect that names the right mechanism for
> `401`, and no engine change in the tree that was not measured.

### The run before this one said

>
>
> The page-count class is blocked by one thing and this run measured it: **`googleExtraTw` is not a
> measurement of Google.** It drives every page-count arm (BODYGAP, EVENSHAVE, the pinned-cell
> rewrite, the auto page rewrite, and the pin-gap arm built today), and against the store's own renders
> it is ~100× too big on `54_two_column` (268 pt predicted, 2.5 pt of `worst_dy` measured) and 1.7×
> too big on `300_prescription_rx` (137.6 pt predicted, 82.3 pt measured on a real Google export this
> run). It is not one number, and the box-dependent form in the third row is the proof: it is right for
> 85 documents, wrong for 4, and no constant is both.
>
> The third arm is the closest the class has been — **85 documents better, LibreOffice refusals 7 → 3,
> no new refusal** — blocked by 4 documents that lose ink and, under the variant, fire **no arm at
> all** while each of them did at HEAD (`debugFlow`, all four). The writer cannot tell an arm that is
> helping from an arm that is harming; that is a per-document measurement
> (`benchmarks/gverify/*.json` `displacement.med_dy`) and the writer does not have it. Landing 85
> against 4 is a recorded decision on that table, not a patch, and this run did not take it.
>
> Second, the cause of `300_prescription_rx`'s +36.2 pt is located on the bytes, not guessed: the 26 pt
> `Rx` glyph the source draws **inside** the patient table's row is emitted as a block-level `Heading1`
> paragraph *after* the table on a `w:line="477"` auto box. It is the only document in the corpus that
> carries that construct.
>
>
> 1. The box-dependent charge, narrowed: it needs the 4 documents that lose, and the only honest
> discriminator is Google's measured growth per document. Patch and table are in `PATCHES/`.
> 2. `Prakashan_Print_Fidelity_Handbook` (10 source pages, Google renders 19, `share5` 68.53) needs a
> charge LARGER than the constant form, which no box formula produces. It is a table-row mechanism,
> and it is what stops the table-cell call sites moving.
> 3. The in-row text block — a run whose ink lies inside a table's row band must be a run in that row,
> not a paragraph after the table.
> 4. `regress-txt-gate.sh` FAILS at HEAD with no engine change in the tree: 3 rows regressed on a
> **population shrink** (t08 partners 18 → 17, 264 → 261) with both sides' verdicts `pass`, while
> `tools/commit-gate.sh`'s own txt leg says "no document worse than baseline". Nothing here touched
> the `.txt` path; re-recording a stale baseline without knowing which engine change invalidated it
> would hide a regression, so it was not re-recorded.
>
>
> `page-count:300_prescription_rx` — 3 attempts this run, 6 recorded overall, reset to open because
> this run located its cause on the bytes and produced a lever that improves 85 documents.
>
>
> 19f1e9acf  attempt 3: the box-dependent line charge improves 85 documents and takes LibreOffice refusals 7 -> 3, and loses 4
> a197653f6  attempt 2: the 1.18 em line charge is 25x Google's real growth - 37 better, 8 worse, reverted
> f04a2dfca  correction: the Google growth is measured, and the charge is not one number
> bfc4009f6  finding: the floor charge takes LibreOffice refusals 7 -> 5, and the 8 losses are not separable by arm
> 11a896aba  attempt: page-count:300_prescription_rx -> reverted (2 of 16); the pin-gap trigger is not a measurement
>
> `regress.py --check` PASS on the full corpus at HEAD after all three reverts; no engine change from
> this run.
>
>
> The page-count class is blocked by one thing and this run measured it: **`googleExtraTw` is not a
> measurement of Google.** It charges 1.18 em a line and it is the trigger of every page-count arm
> (BODYGAP, EVENSHAVE, the pinned-cell rewrite, the auto page rewrite, and the pin-gap arm built
> today). Against the store's own renders it is ~100× too big on `54_two_column` (268 pt predicted,
> 2.5 pt of `worst_dy` measured) and 1.7× too big on `300_prescription_rx` (137.6 pt predicted, 82.3 pt
> measured on a real Google export this run). It is not one number, so no constant fixes it: removing
> it improves 37 documents and takes LibreOffice refusals from 7 to 5, and costs 8 documents their ink.
> The 8 are not separable by which arm they depend on — `debugFlow` puts both arms on both sides of the
> loss, with and without a full payment — so "keep 1.18 em for the shave and the floor for the rewrite"
> is refuted before it was built.
>
> Second, the cause of `300_prescription_rx`'s +36.2 pt is located on the bytes, not guessed: the 26 pt
> `Rx` glyph the source draws **inside** the patient table's row is emitted as a block-level `Heading1`
> paragraph *after* the table on a `w:line="477"` auto box. It is the only document in the corpus that
> carries that construct, so it is a general rule with a population of one — not something a patch can
> be proven against in one run.
>
>
> 1. Calibrate `googleLineExcessTw` against `benchmarks/gverify/*.json`'s `displacement.med_dy` /
> `worst_dy`, which is Google's measured vertical growth on all 244 renders, and re-run the
> comparison this run built: `PATCHES/13DEC-GXFLOOR-SCORES.csv` plus the pre-render-then-patch-
> `p2w.conv` harness, which fits a 125-document before/after in one call.
> 2. Then the in-row text block — a run whose ink lies inside a table's row band must be a run in that
> row, not a paragraph after the table.
> 3. `regress-txt-gate.sh` FAILS at HEAD with no engine change in the tree: 3 rows regressed on a
> **population shrink** (t08 partners 18 → 17, 264 → 261) with both sides' verdicts `pass`.
> `tools/commit-gate.sh`'s own txt leg says "no document worse than baseline", so the two txt
> instruments disagree. Nothing here touched the `.txt` path; re-recording a stale baseline without
> knowing which engine change invalidated it would hide a regression, so it was not re-recorded.
>
>
> `page-count:300_prescription_rx` — 2 attempts this run, 5 recorded overall. The attempt limit marked
> it SKIPPED at the first recording; it is **reset to open** because this run found the cause on the
> bytes, which no previous attempt had.
>
>
> a197653f6  attempt 2: the 1.18 em line charge is 25x Google's real growth - 37 better, 8 worse, reverted
> f04a2dfca  correction: the Google growth is measured, and the charge is not one number
> bfc4009f6  finding: the floor charge takes LibreOffice refusals 7 -> 5, and the 8 losses are not separable by arm
> 11a896aba  attempt: page-count:300_prescription_rx -> reverted (2 of 16); the pin-gap trigger is not a measurement
>
> `regress.py --check` PASS on the full corpus at HEAD after both reverts; no engine change from this
> run. This run took about 50 minutes.
>
>
> The engine arm this run built is the scoped auto cell box: the auto line box inside table cells,
> only where it fits the pitch the page drew, and only on a page the rewrite already touched.
>
> It works in Google. Measured on fresh bytes through gpage.py (unique stems, its own copies deleted),
> four documents went from two pages to one: price-list-right-aligned-amounts,
> price-list-2col-dense-right-aligned, bus-timetable-station-left-times-right and 363_warranty_card.
>
> It does not work in LibreOffice. Full corpus, 243 of 244 converted and scored on the arm's engine:
> the table reports 14 documents worse, worst mutual-fund-statement 19.50 -> 34.80, and two of the
> four Google wins pay ink for their page.
>
> The cost was then measured rather than argued, twice. probe-cellbox.py (written this run) renders one
> table, one row per face and size, two lines a cell, in LibreOffice locally and in Google through
> Drive: the line a cell lays with lineRule="auto" is round(1.15 * size) to the point in BOTH
> renderers - 9.0 pt at 8 pt, where the arm wrote 1.18 em = 9.44. Rebuilt with 1.15 em, reconverted
> and re-scored: REGRESSION 9 documents worse, down from 14 and not to 0, worst mutual-fund-statement
> 19.50 -> 32.61. So the row height is necessary and not sufficient: the construct also moves the
> baseline inside the row, from before + 0.8 * line to before' + 0.8 * natural.
>
> A second arm was refuted before it cost an upload. The 05:00 finding proposed paying the band gap
> partially, min(gap, debt). The tree's own debug numbers say no: on bus-timetable the band gap is 414
> twips against a 6303 debt and the existing chain already pays 2482, so a partial payment pays less
> than the code it would replace; and the same clause captures 25_signature_block_underscores_txtpos
> (272) and 301_lab_report_panel (115), the two documents the first form of the band arm regressed.
>
> What did land is the run clock in round.py: a run's duration is measured from its own first claim,
> and a claim killed without a release is closed at its last beat and named on the timeline.

Accounts share 17% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **5.4 h ago** |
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
| Slot window | 12:18 → running · 25 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 37 |
| Longest silence | **13.3 min** — from 12:18:54, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **22 min of 24 = 93%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `##` |
| fix - diagnose and change the engine | **22 min** | `####################` |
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

## The stage this run worked, and the two numbers that decide it

**STAGE A** - Google refused and LibreOffice refused are both above zero, so `[page-count]` was the
only kind of row taken and no new class was opened.

`pagecount.py`, run on the tree engine `a8562a56bb5e7cb3`:

    Google refused 16, LibreOffice refused 7, refused by both 4, Google-only 12

Google is the primary renderer and it is the number that matters: **13 documents pass every check it
offers, 16 are refused**. LibreOffice, secondary, passes every check on **66** of 244 and refuses 7.
Where the two disagree Google wins, and this run's central result is exactly that disagreement: an
arm that cleared 4 LibreOffice refusals cost 12 Google ones.
