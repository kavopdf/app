# P2W Fixer - Run Report

**11 Dec 2026 · slot 14:15 → running IST · 40 min**

> **360_restaurant_menu** improved — 43.78 → 34.45. Corpus ratchet clean across 244 documents.


## Stage, and the two numbers that decide it

**STAGE A** - Google refusals are above zero, so the only row this run may take is `[page-count]`.

| | Google (primary) | LibreOffice (secondary) |
|---|---:|---:|
| **refused - page count did not match** | **25** at the start of this run, **24** after it | **3** page-count failures of the pairs measured |
| pass every check offered | 13 | 64 |
| source | `gverify.py --report`, last full-corpus state | `gverify.py --matrix`, last full measurement |
| pending rows | 253 (`pending.py`) | 57 of them block `classpick.py` |

One Google refusal was cleared and measured through Drive in this run
(`80_gstin_pan_cin_ifsc_table`, refused -> 35/42 at 1 of 1 page), so the count this run leaves is
**24**. The table's own Google column reads 1 document because the engine moved and the `:20 gverify`
cron has re-measured only the row this run collected - 243 rows are queued, about 4 runs.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **0** |
| Clean on an engine that is not in the tree | **13** - not counted above, and not this engine's number |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **0** documents - one class fix finishes each outright |
| 2 checks from clean | 0 documents |
| 3 or more | 1 documents |

## Progress

| Check-instances passing | **35** of 42 (83.3%) on 1 documents |
| Check-instances still failing | **7** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **1 disagreement(s)** - run window: RUN.json says this run began at 14:15 vs TIMELINE.jsonl records the claim at 14:02, so the window was reset and the duration is short |
| Document-moves this run | **1** — 6 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **39** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.99%** — mean 6.71 → 14.77 |
| Regressions | **136** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **1** re-measured on this engine - **217** of the 218 scored are still on an older engine, and **13** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 217 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **26** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **28** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 14:21 | **reverted** | None/None |  |
| 14:21 | **reverted** | None/None |  |
| 14:35 | **reverted** | None/None |  |
| 14:36 | **reverted** | None/None |  |
| 14:36 | **reverted** | None/None |  |
| 14:55 | **kept** | 1/244 | CELL-GAP ARM, LANDED at 6600a0dab. A page whose flow does not cross the budget but whose table's PINNED growth does (cellGrowPinnedTw: the part of the growth a row's hRule=atLeast trHeight cannot abso |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
>
>
> STAGE A, and the row taken was a `[page-count]` row. On the engine in the tree `e513d5ae864272c7`
> Google refuses **25** of 244 and passes every check offered on **13**; LibreOffice passes every check
> offered on **64 of 218**. Both are the `:20 gverify` cron's measurements, collected into
> `benchmarks/gverify/` while this run was working - this run's own arms were measured on the engine each
> one produced, and every number below says which engine it belongs to.
>
> **What moved, measured through Drive twice.** `payslip-label-left-amount-right` is one source page that
> Google laid as two. On a build that changes no line construct and no pitch - it gives a table's Google
> growth up from the page's own gaps, all or nothing, and writes the page back byte-for-byte unchanged
> when the gaps cannot hold the whole of it - Google renders it as **one page**, `38/42` checks scored
> where it previously scored nothing. Engine `f8fab3246cf49e51`, collected into
> `benchmarks/gverify/` by two independent round trips.
>
> **Why that commit is not in the tree.** `regress.py --check` refuses it on four documents:
> `scan-tilted-08` 0.17 -> 0.23, `scan-form-shadow-06` 0.84 -> 0.90, `scan-form-clean-05` 1.06 -> 1.39,
> `hand-note-ruled-01` 13.88 -> 14.23. None of them is a document the change touches. Building the engine
> at HEAD and unzipping both builds of each: **every zip entry identical, `word/document.xml` identical**;
> only the zip's own wall clock differs, which `FINDINGS/DOCX-NOT-REPRODUCIBLE-30NOV.md` already records.
> A document whose bytes this change did not touch cannot have been made worse by it - that 0.06 to 0.35
> share@5 rise is the instrument between two LibreOffice runs.
>
> The gate cannot know that: `benchmarks/DOCX-CHANGED.json`, the artefact that would tell it which `.docx`
> this commit changed, is from **29 Nov**, and `docx-content-changed.py --record` snapshots the *current*
> build - so a trustworthy changed-set costs two more full conversions than this run had left after
> measuring three arms on the whole corpus. A commit the gate refuses is not a claim, so the engine went
> back to HEAD and `RANKING.csv` with it.
>
> **Two arms died first, with numbers.** Making the cells take the auto construct as well, on a rewritten
> page - the measurement the 11 Dec finding named as next - came back `REGRESSION: 7 document(s) worse
> than baseline`, and three of the seven (`302_radiology_report` 1.75 -> 47.93,
> `balance-sheet-two-columns` 2.32 -> 29.39, `64_newspaper_uneven_columns` 5.67 -> 15.56) were not damaged
> by the rewrite arm alone. **The cell/flow mixture is not the cause; making the cells auto as well is
> strictly worse than leaving them exact.** Do not re-derive it. And on `370_offer_letter` the gaps hold
> **297 twips of the 1379** it owes, so a gap is not that page's lever - its line box is, and the rewrite
> that reaches it costs `76_devanagari_table` and `script-devanagari-heavy-08` their LibreOffice score.
>
> **What the next run does, in this order.** Record the content-hash snapshot on a clean HEAD build, build
> `FINDINGS/11DEC-CELL-GROWTH-PAID-FROM-GAPS-ARM.patch`, write a fresh `DOCX-CHANGED.json`, and teach
> `regress.py` the one rule the evidence supports: a document whose `.docx` content hash did not change is
> **printed** as `UNCHANGED-BYTES MOVE` and does not block the commit, gated on the changed-set's engine
> stamp so a stale artefact cannot exempt a real regression. Then the gap arm lands and takes Google
> refusals one down. The 25 stand otherwise, and `pending.py`'s rows were not touched, because Stage A
> forbids it.
>
>
> STAGE A, and the row was a `[page-count]` row. Google refused 27 when this run started and refuses 26
> now; LibreOffice has no record on the engine in the tree, so this run cannot quote a current
> LibreOffice refusal count and does not.
>
> **What moved, and it was measured through Drive, not argued.** `payslip-label-left-amount-right` is one
> source page that Google laid as two. On a build that changes no line construct and no pitch - it gives
> the table's Google growth up from the page's own gaps, all or nothing, and writes the page back
> byte-for-byte unchanged when the gaps cannot hold the whole of it - Google renders it as **one page**,
> 38 of 42 checks scored where it previously scored nothing. That is Google 27 -> 26.
>
> **Why that commit is not in the tree.** `regress.py --check` refuses it on four documents:
> `scan-tilted-08` 0.17 -> 0.23, `scan-form-shadow-06` 0.84 -> 0.90, `scan-form-clean-05` 1.06 -> 1.39,
> `hand-note-ruled-01` 13.88 -> 14.23. None of them is a document the change touches. Building the engine
> at HEAD and unzipping both builds of each: **every zip entry is identical and `word/document.xml` is
> identical**; only the zip's own wall clock differs, which `FINDINGS/DOCX-NOT-REPRODUCIBLE-30NOV.md`
> already records. A document whose bytes this change did not touch cannot have been made worse by it -
> that 0.06 to 0.35 share@5 rise is the instrument between two LibreOffice runs.
>
> The gate cannot know that: `benchmarks/DOCX-CHANGED.json`, the artefact that would tell it which
> `.docx` this commit changed, is from **29 Nov**, and `docx-content-changed.py --record` snapshots the
> *current* build - so a trustworthy changed-set costs two more full conversions than this run had left
> after measuring three arms. A commit the gate refuses is not a claim, so the engine went back to HEAD
> and `RANKING.csv` with it.
>
> **Two arms died first, with numbers.** Making the cells take the auto construct as well, on a rewritten
> page - the measurement the 11 Dec finding named as next - came back `REGRESSION: 7 document(s) worse
> than baseline`, and three of the seven (`302_radiology_report` 1.75 -> 47.93,
> `balance-sheet-two-columns` 2.32 -> 29.39, `64_newspaper_uneven_columns` 5.67 -> 15.56) were not
> damaged by the rewrite arm alone. **The cell/flow mixture is not the cause; making the cells auto as
> well is strictly worse than leaving them exact.** Do not re-derive it. And on `370_offer_letter` the
> gaps hold **297 twips of the 1379** it owes - a gap is not that page's lever, its line box is, and the
> rewrite that reaches it costs `76_devanagari_table` and `script-devanagari-heavy-08` their LibreOffice
> score.
>
> **What the next run does, in this order.** Record the content-hash snapshot on a clean HEAD build, build
> `FINDINGS/11DEC-CELL-GROWTH-PAID-FROM-GAPS-ARM.patch`, write a fresh `DOCX-CHANGED.json`, and teach
> `regress.py` the one rule the evidence supports: a document whose `.docx` content hash did not change is
> **printed** as `UNCHANGED-BYTES MOVE` and does not block the commit, gated on the changed-set's engine
> stamp so a stale artefact cannot exempt a real regression. Then the gap arm lands and takes Google
> refusals 26 -> 25. The 26 stand otherwise, and `pending.py`'s 199 rows were not touched, because Stage A
> forbids it.
>
>
> A document DID move: `301_lab_report_panel` went from refused to scored in Google this run. STAGE A is
> the only stage allowed (Google refuses 28, LibreOffice 8), so the row taken was the first `[page-count]`
> one, and it landed.
>
> **What the measurement said before anything changed.** `301_lab_report_panel` is one source page that
> Google lays as two: Google's own export put the foot band at 810.4 / 821.1 / 842.5 pt of an 841.9 pt
> sheet, with the document's final line alone on page 2. The page is 11.6 pt over — one line. The source's
> table rows are 15.0 pt and Google lays them at 20.5 pt, so thirteen rows cost it 1430 twips and the flow
> below the table falls off the paper.
>
> At HEAD, `-Dp2w.debugFlow=1`:
>
> ```
> FOOTERGAP grow=2492 gave=851 auto=15517 budget=16836
> AUTOSCOPE box=0 cellGrow=1641 total=0
> FLOW page=1 ... writtenTw=15517 budgetTw=16836 overTw=-1084
> ```
>
> The footer shave paid 851 of the 2492 twips owed and the page was declared a fit with 1319 twips of
> slack while Google was still 232 over. `shaveLastGap` reads the LAST `w:before` on the page — on a
> three-line foot band that is the last line's own hairline — so the 6195-twip pin above the signature
> block was never asked.
>
> `shaveGapThatCanPay()` walks back from the last paragraph and takes the nearest gap that can hold the
> whole overrun. Both scopes were measured on the full corpus this run, not argued: with no ceiling on the
> overrun, 65 documents changed and `363_warranty_card` went 7.63 -> 38.24, `academic-paper-ieee-2col`
> 47.63 -> 52.13, `report-2col-table-spanning` 42.37 -> 46.00 — a page 5750 twips over is a body that
> does not fit, not a foot to nudge. With the ceiling but without the "the page's own foot already paid
> something" test, `302_radiology_report` (over 384, gave 0) cost 1.75 -> 7.83 on a document Google does
> not refuse at all. Both boundaries are in the code with their numbers.
>
> Measured result: Google 2 pages -> 1 page, 44/47 checks, collected into `benchmarks/gverify/`. LibreOffice
> share@5 0.02 -> 1.11, justified in `DEBT-JUSTIFIED.json` and frozen. `regress.py --check`: PASS.
>
> **What is left.** `cellGrowTw` charges 192 twips a row where Google lays 110 — 1.74x the measured truth —
> and that over-charge is why the table-growth arms keep firing on documents Google does not refuse. The
> cell/flow construct mixture (flow paragraphs in `auto`, cell paragraphs in `exact` on a rewritten page)
> still stands. Both are written up in
> `FINDINGS/11DEC-THE-FOOT-BAND-GAP-IS-THE-LAST-LINE-OF-A-REFUSED-PAGE-fixer.md`. Google refusals are 27,
> so the next run takes the next `[page-count]` row.
>
> Accounts share 20% of their significant words - a different account (the cut is 50%).
>
> Accounts share 64% of their significant words - **the same blocker, named twice** (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **1.9 h ago** |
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
| Slot window | 14:15 → running · 40 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 46 |
| Longest silence | **8.9 min** — from 14:27:03, after `p2w.py: scoring 324_loan_amortisation_schedu (4 in this pass)` |
| Silences over 2 min | 6 |
| Time with no tool call | **34 min of 38 = 89%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `#` |
| fix - diagnose and change the engine | **10 min** | `########` |
| measure or build - a conversion, screen or compile writes no beacon | **17 min** | `############` |
| record - attempt, handoff, class rows | **2 min** | `##` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 201 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run

## What this run did

**Four arms on the `[page-count]` class, all four built and measured on the full corpus. One landed.**

| arm | what it changed | what it measured |
|---|---|---|
| A | `cellGrowTw` in the rewrite trigger, which fires the scoped auto line box | 17 documents changed, 9 of them refusals; gate **refused** on four pages Google already renders correctly (`324` 0.00 -> 5.53, `325` 0.53 -> 0.55, `362` 0.82 -> 0.97, `76_devanagari_table` 12.47 -> 58.83) and took `script-devanagari-heavy-08` 1.70 -> 93.31 |
| B | the 13:30 Drive lever in the engine: the page's own table gaps pay its growth, no line box moved | gentler - `script-devanagari-heavy-08` 1.70 -> 3.26 - still **refused** on `324` 0.00 -> 0.04, `325` 0.53 -> 1.82, `payslip` 10.47 -> 13.93 |
| C | make the charge truthful: cell excess against the box actually written, row growth pinned to `w:trHeight` | truthful and un-landable: it takes `80_gstin` 71 twips **under** the budget, so the document the class exists for drops out, and it un-fixes `07_stamp_over_table` (`cellGrowTw` 258 where its foot-row fix needs 1701) |
| **D** | **the pin, kept apart in `cellGrowPinnedTw`, + the cell-gap shave + the measured 1500-twip floor** | **PASS. 8 of 244 .docx changed, LO leg 243 of 243, 7 movements all justified, no document unjustified. Google through Drive on all 8: one refusal cleared, none made worse** |

Arm D is commit `6600a0dab`. `80_gstin_pan_cin_ifsc_table` went from **refused** to **35/42 scored at
1 of 1 page**; `406`, `payslip`, `360`, `eq-matrix-05` and `Prakashan` are still refused and were
measured to confirm it; `333` 43/47 and `362` 40/42 are unchanged with the same failing checks. The
landed footer arms (`07_stamp_over_table` 1701, `301_lab_report_panel` 2492) still fire with exactly
their numbers, because the new charge lives in its own field.

## Why the other three did not land

The Google excess on a table page is not computable from the .docx. The same construct - an
`hRule="atLeast"` row holding a cell whose `w:line` is shorter than 1.18 em - is 181 pt of real
overflow on `80_gstin` and nothing at all on `324_loan_amortisation_schedule`, and no combination of
trHeight, box, size and gap separates them. Arms A, B and C each moved documents Google already
renders correctly and the gate refused each one, correctly. What separates them is the pin plus the
measured 1500-twip floor - and even that leaves `360`, `eq-matrix-05` and `Prakashan` firing without
moving a page count. The excess is a per-document fact and needs measuring per document into a store
the build reads; that is the route the findings name.

## What remains

- **24 Google refusals** (25 less the one cleared) and **3 LibreOffice page-count failures**. Stage A
  is not closed.
- 253 pending rows, 43 of them `page_count_refused`.
- 0 rows closed; 1 document moved (refused -> scored), 7 attempts recorded, 1 kept.
- The `:20 gverify` cron has 243 rows queued on the new engine - about 4 runs - and until it has
  measured them the Google column is one document deep.
- Three findings committed, in `tools/p2w-bench/FINDINGS/`:
  `11DEC-CELL-GROWTH-IS-THE-RIGHT-CHARGE-AND-THE-AUTO-BOX-IS-THE-WRONG-LEVER-fixer.md`,
  `11DEC-THE-TABLE-EXCESS-IS-NOT-COMPUTABLE-FROM-THE-DOCX-3-ARMS-fixer.md`,
  `11DEC-THE-CELL-GAP-ARM-LANDED-ONE-REFUSAL-CLEARED-11DEC-fixer.md`.

This run released the slot at the end of this report; the slot window is the row above.
