# P2W Fixer - Run Report

**11 Dec 2026 · slot 14:02 → running IST · 20 min**



## Stage, and the two numbers that decide it

**STAGE A** - Google refusals are above zero, so the only row this run may take is `[page-count]`.

| | Google (primary) | LibreOffice (secondary) |
|---|---:|---:|
| **refused - page count did not match** | **25** | **3** |
| pass every check offered | 13 | 64 |
| denominator | 242 verified, `gverify.py --report` | 218 pairs, `gverify.py --matrix` |
| pending rows | 253 (`pending.py`) | 57 of them block `classpick.py` |

The Google number decides the stage, and it fell from 60 on 10 Dec to 25 on the engine in the tree
before this run started. LibreOffice is quoted beside it because a document clean in LO and refused
in Google is broken, and the two are not the same measurement.

## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **33** documents - one class fix finishes each outright |
| 2 checks from clean | 35 documents |
| 3 or more | 136 documents |

## Progress

| Check-instances passing | **8667** of 9440 (91.8%) on 217 documents |
| Check-instances still failing | **773** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.82%** — mean 6.71 → 14.76 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **217** re-measured on this engine - **1** of the 218 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 1 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **26** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 14:21 | **reverted** | None/None |  |
| 14:21 | **reverted** | None/None |  |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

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
| Measured | **1.4 h ago** |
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
| Slot window | 14:02 → running · 20 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 140 |
| Longest silence | **3.0 min** — from 14:18:12, after `p2w.py: scoring Account_Opening_Form_Fillabl (2 in this pass)` |
| Silences over 2 min | 3 |
| Time with no tool call | **8 min of 19 = 43%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `####` |
| fix - diagnose and change the engine | **3 min** | `###` |
| measure or build - a conversion, screen or compile writes no beacon | **13 min** | `##############` |
| record - attempt, handoff, class rows | **1 min** | `#` |
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 253 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run


## What this run did - the one arm, and why it is not in the tree

The row taken was a `[page-count]` row, and the arm was the one the 13:30 finding asked for: **the
page's Google excess was charged zero when the page's content is a table**, because the rewrite
trigger at `DocxWriter.java:1807` read `googleExtraTw` while `table()` charges its growth to
`cellGrowTw` instead. Measured on `80_gstin_pan_cin_ifsc_table` with `-Dp2w.debugFlow`:

    writtenTw 12726   googleExtraTw 1906   cellGrowTw 4000   budget 16836

so the model called the page 205 pt short of an 842 pt sheet while Google laid 181 pt more ink than
the model did. `cellGrowTw` is that overrun to within 20 pt. Adding it to the trigger is right; the
lever it then pulled is not.

Built, converted 244 of 244, scored on the LibreOffice leg 243 of 243 (engine `afe8457f078769f8`),
compared against HEAD by `word/document.xml` bytes: **17 documents changed, 227 identical**, 9 of the
17 Google refusals. `regress.py --check` **REFUSED** it on four documents the change had no business
touching - every one a page Google already renders at the right count:

| document | share@5 before -> after | |
|---|---:|---|
| `324_loan_amortisation_schedule` | 0.00 -> 5.53 | joined the debt |
| `325_demat_holdings_statement` | 0.53 -> 0.55 | |
| `362_price_list_dense` | 0.82 -> 0.97 | |
| `76_devanagari_table` | 12.47 -> 58.83 | |
| `script-devanagari-heavy-08` | 1.70 -> 93.31 | justified page-count debt, still a wrecking |
| `360_restaurant_menu` | 43.78 -> 52.24 | justified page-count debt |

The scoped auto line box rewrites every line box on the page, so a page that already fits pays for a
defect it does not have. That is the trade the 08 Dec and 10 Dec arms paid for, paid once more with
numbers. **Reverted; the tree is at HEAD `e513d5ae864272c7` and the corpus is reconverted for it.**
Evidence: `tools/p2w-bench/FINDINGS/11DEC-CELL-GROWTH-IS-THE-RIGHT-CHARGE-AND-THE-AUTO-BOX-IS-THE-WRONG-LEVER-fixer.md`.

## Why nothing moved, in this run's own words

One arm, measured end to end on the full corpus, refuted by the gate. The charge is proven - a table
page's Google excess is `cellGrowTw`, not the flow term, and the flow term alone never crosses the
budget on these pages - but the lever the trigger pulls is the auto line box, and on a page that
already fits that lever costs more than the defect. The lever measured through Drive at 13:30 is a
different one: the page's own `w:before` gaps, all 94 of them halved, 2 pages -> 1, last ink at
669.5 pt of 842, with every line construct untouched. `shaveGapThatCanPay` cannot reach those gaps
today because it refuses any gap with `tableDepthAt() > 0` - and the table's own gaps are exactly
what pays here. That is the next arm: let a page whose overrun is its own cell growth pay that
growth out of its table gaps, in full or not at all, with no rewrite and no line construct.

## What remains

- 25 Google refusals and 3 LibreOffice page-count failures stand. Stage A is not closed.
- 253 pending rows, 43 of them `page_count_refused` - a refused document has no check to pass.
- 0 rows closed this run; 2 attempts recorded on `page-count` rows
  (`80_gstin_pan_cin_ifsc_table`, `370_offer_letter`), 0 kept.
- Patches in hand: none. The one arm was refuted by the full-corpus gate and reverted.
- The `:20 gverify` cron still has to re-measure the corpus on any engine that lands; this run's
  Google numbers are the store's, on `e513d5ae864272c7`, which is the tree.

This run released the slot at the end of this report; the slot window is the row above.
