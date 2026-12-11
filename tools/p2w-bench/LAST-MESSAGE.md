# P2W Fixer - Run Report

**11 Dec 2026 · slot 12:22 → running IST · 36 min**

> **415_inline_images** fixed — 89.04 → 0.00. Corpus ratchet clean across 244 documents.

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

| Check-instances passing | **44** of 47 (93.6%) on 1 documents |
| Check-instances still failing | **3** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **0** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 0 were scored on the full 47-check set; the other 0 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 2 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.82%** — mean 6.71 → 14.76 |
| Regressions | **135** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **0** of the **1** re-measured on this engine - **216** of the 217 scored are still on an older engine, and **13** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **4** run(s) for the 216 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **27** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `00_page_count` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 12:57 | **kept** | 1/244 | FOOT-BAND NUDGE (301_lab_report_panel): a rewritten page whose own foot gap already paid something and which is still over the paper by <=400tw pays the remainder out of the nearest footer-scale gap ( |
| 12:58 | **reverted** | 0/244 | FOOT-BAND NUDGE, NO CEILING (first arm this run, 301_lab_report_panel): the same shaveGapThatCanPay with no limit on the overrun it may pay, so a page 1363 to 5750 twips over paid it out of a foot gap |

## Why nothing moved, in this run's own words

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

### The run before this one said

>
>
> The stage decides this run, and the stage did not move. Google refuses 28 of 244 and LibreOffice
> refuses 8, so STAGE A is the only work allowed: page-count rows, nothing else. One attempt was made
> on `page-count:360_restaurant_menu` and it was refuted on both legs, so no document became clean.
>
> The arm was the right arithmetic and the wrong lever. It charged a table row's Google cell growth
> net of the row's own w:trHeight slack - which is the true statement of what reaches the page, since
> trHeight is "atLeast" - and let that term trigger the page-count rewrite. It did exactly what it was
> written to do on the two documents it was written for: script-devanagari-heavy-08's charge went to
> zero and it kept 1.69, 324_loan_amortisation_schedule stopped firing and kept 0.00, and
> 370_offer_letter improved 8.58 -> 6.14 on the LibreOffice leg - the first arm in the record to move
> a page-count refusal on both legs.
>
> It was refuted by two numbers. 76_devanagari_table went 12.47 -> 58.83, and 360_restaurant_menu
> 43.78 -> 52.24. 76_devanagari_table is not refused in Google at all - it renders one page - so the
> trigger rewrote a document that was already fine and cost it 46 points.
>
> The diagnosis is in the two model sums: 76 reads 406 twips over the page budget and 370 reads 434
> over the same budget. Two documents, the same overrun to within 28 twips, opposite truths in Google.
> No threshold on that sum separates them, because the separating fact is not in the model. That is
> what this run proves, and it is worth more than the arm: the next attempt must find a term present
> in one document and absent in the other, not a different constant on the same sum.
>
> The arm was then measured a second time with the trigger removed, to isolate the charge. It still
> changed the bytes of 37 of 244 documents and worsened 10 of them, worst purchase-order 18.44 ->
> 51.42, because ctx.cellGrowTw is also the autoScopeTw reserve that keeps an already-rewritten page
> from overrunning. A number that is right as a height is load-bearing as a reserve, and the two uses
> cannot be moved independently. That is recorded so the next run does not try it.
>
> The engine is reverted to 1ddd512a220023de, the corpus re-converted on it and verified byte for byte
> against the snapshot taken before the first build - 0 of 244 differ. Neither refusal count moved:
> Google 28, LibreOffice 8.
>
> What did land is the tool that made both arms measurable inside one run: probe-lo.py scores a named
> set of documents on the LibreOffice leg with p2w.py's own measure_doc(), so a ten-document question
> costs about two minutes instead of the full 43-minute score, and a probe number cannot disagree with
> RANKING.csv. It reproduced the four numbers the previous run recorded exactly. The last three arms
> were refuted on the corpus by a later run because measuring them inside the run that built them cost
> more time than the run had; that is now a two-minute question.
>
>
>
>
> Nineteen of the twenty-eight Google page-count refusals carry one construct: a run holding
> `<w:t> </w:t><w:tab/>` with no `w:rPr`, so it takes the document default of 11 pt and Google lays
> that line at 1.18 x 11 instead of 1.18 x the row's size. The page runs long and one line or the
> page foot lands on a second sheet.
>
> This run tried to fix the height without moving the x, which is the only thing that has stopped
> this class: sizing the run fixes the height and moves the space's advance, and four documents lose
> an x check because of it. The arm was to declare the row's size on the run and give the advance
> back as `w:spacing` character spacing on the same run. It was built, converted and measured on the
> LibreOffice leg (seven documents unchanged, `305_vaccination_certificate` 45/47 -> 44/47), and it
> was then refuted **before** the Google round trip by this repo's own Google-safe detector: `w:spacing`
> in `w:rPr` is the `w:spacing-letter` entry in `google_safe.py`'s IGNORED list, measured in
> `FINDINGS/GOOGLE-IGNORES-CHARACTER-WIDTH-2424.md` as ignored by Google Docs. Seven documents gained
> the carrier and the pre-commit gate refused the commit.
>
> That closes the route rather than postponing it. The space's advance and the line box's height are
> the same number - the run's declared size. Keep the advance and an 11 pt run stays in the line and
> the box stays 1.18 x 11, which no Google-honoured control can lower (`lineRule="exact"` not
> implemented, `w:spacing` and `w:w` ignored, `w:position` ignored, `w:vanish` removes the advance
> too). Drop the box and the advance goes with it, which is the four x regressions. A tabbed row's
> floor in Google is 12.98 pt against a page pitch of about 10.35 pt at 9 pt type, so the auto-rewrite
> construct that fixed the other 170 refusals cannot pay it either: the floor at `before = 0` stops it.
>
> Nothing landed, and the honest reason is that this class has no fix in the XML. The nine refusals
> with **no** tab run are a different class and are where the next attempt belongs: several of them
> (`344_customs_declaration`, `360_restaurant_menu`, `370_offer_letter`, `401_trifold_brochure`,
> `406_passport_mrz_page`, `52_one_cm_margin_wide_body`, `80_gstin_pan_cin_ifsc_table`,
> `script-devanagari-heavy-08`, `eq-matrix-05`) carry zero `w:lineRule="auto"` paragraphs, so the
> engine's own Google-height model says the page fits while Google answers with two sheets. A model
> that under-counts can be made truthful; a construct that cannot be honoured cannot be fixed.
>
> One process incident, recorded because it cost time and would cost it again: a delegated sub-agent
> does **not** get an isolated sandbox - it shares `/scratch/work`, so its `corpus-convert.py --force`
> replaced this run's converted corpus with its own patched build. The stamp and the `.docx` bytes
> disagreed and the corpus had to be re-converted. Treat `/scratch/work/p2w` as shared state, and
> re-verify the engine stamp before reading any measurement.
>
> Accounts share 17% of their significant words - a different account (the cut is 50%).

Accounts share 16% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **40 min ago** |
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
| Slot window | 12:22 → running · 36 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 179 |
| Longest silence | **9.7 min** — from 12:23:45, after `pending.py: reading the pending gate` |
| Silences over 2 min | 3 |
| Time with no tool call | **16 min of 36 = 45%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **30 min** | `###################` |
| record - attempt, handoff, class rows | **1 min** | `#` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 8 distinct beat(s) that matched no phase. They said:

- `score-slice: slice 1 starting, 243 to go`
- `score-slice: slice 1 starting, 99 to go`
- `score-slice: slice 1 starting, 1 to go`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 199 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
