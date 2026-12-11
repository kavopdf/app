# P2W Fixer - Run Report

**11 Dec 2026 · slot 10:53 → running IST · 1h 12m**


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **13** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **33** documents - one class fix finishes each outright |
| 2 checks from clean | 35 documents |
| 3 or more | 135 documents |

## Progress

| Check-instances passing | **8623** of 9393 (91.8%) on 216 documents |
| Check-instances still failing | **770** |
| Kept attempts vs documents clean | **12** classes with a kept attempt, **13** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **0** of those 13 were scored on the full 47-check set; the other 13 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| Self-check | **every field agrees with its second source** |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **41** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-119.75%** — mean 6.71 → 14.75 |
| Regressions | **134** (a rise over 0.05 on share5) — legal-indian-court-03, newsletter-3col-header-footer, newspaper-2col-fullwidth-headline |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **13** of the **216** re-measured on this engine - **0** of the 216 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 11 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **28** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 11:12 | **reverted** | 0/244 | net-of-slack cell growth + a page-count trigger, measured on both legs. ARM A (net charge + trigger): 370_offer_letter 8.58->6.14 (best drop), script-devanagari-heavy-08 1.69 unchanged (charge 1729->0), 324_loan_amortisation_schedule 0.00 unchanged; but 76_devanagari_table 12.47->58.83 (+46.36) and  |

## Why nothing moved, in this run's own words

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

### The run before this one said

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

Accounts share 17% of their significant words - a different account (the cut is 50%).

## What landed, and what did not

| | |
|:--|:--|
| **Patches in hand** | **1** - `tools/p2w-bench/probe-lo.py`, landed in `d640660d5` |
| **Engine patches landed** | **0** - the arm was refuted on both legs and reverted |
| Refusals cleared | **0** - Google **28**, LibreOffice **8**, both unchanged |
| Rows closed | **0** - `page-count:360_restaurant_menu` attempted, not closed |
| Attempts | **1**, on `page-count:360_restaurant_menu`, outcome **reverted** |
| Documents clean in Google | **13** of the 216 scored - the same 13 the run started with |

**What landed.** `probe-lo.py` scores a NAMED set of documents on the LibreOffice leg with
`p2w.py`'s own `measure_doc()`, so a ten-document question costs about two minutes instead of the
full score, and a probe number cannot disagree with `RANKING.csv`. It reproduced the four numbers the
previous run recorded exactly - `370_offer_letter` 8.58, `76_devanagari_table` 12.47,
`script-devanagari-heavy-08` 1.69, `360_restaurant_menu` 43.78. Both arms below were measured inside
this run because of it; the last three arms in the record were refuted on the corpus by a later run.

**What did not land.** The arm charged a table row's Google cell growth net of the row's own
`w:trHeight` slack, and let that term trigger the page-count rewrite. It is the right arithmetic -
it spared `script-devanagari-heavy-08` (1.69 unchanged, charge 1729->0) and
`324_loan_amortisation_schedule` (0.00 unchanged), and it moved `370_offer_letter` 8.58 -> 6.14 on the
LibreOffice leg, which no arm in this record has done before. It was refuted by
`76_devanagari_table` 12.47 -> 58.83 (+46.36) and `360_restaurant_menu` 43.78 -> 52.24. Measured a
second time with the trigger removed, the charge alone still changes the bytes of 37 of 244 documents
and worsens 10, because `ctx.cellGrowTw` is also the reserve that keeps an already-rewritten page
from overrunning. Full detail: `FINDINGS/11DEC-NET-OF-SLACK-IS-RIGHT-AND-IT-IS-NOT-THE-LEVER-fixer.md`.

**What remains, and the next measurement.** `76_devanagari_table` reads 406 twips over the page
budget and `370_offer_letter` reads 434 over the same budget - the same overrun to within 28 twips,
opposite truths in Google. No threshold on that sum separates them. The next arm must find a term
present in one and absent in the other; the candidate the record already holds is WHERE the surplus
sheet's content comes from (footer only on 76, real body text on 370), which is the opposite of the
scoping that matches the measurement and has to be measured before it is believed.


## The txt

| | |
|:--|:--|
| Measured | **45 min ago** |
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
| Slot window | 10:53 → running · 1h 12m |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 46 |
| Longest silence | **52.0 min** — from 10:57:00, after `stage A confirmed: google 28 refused, LO 8 refused; corpus warm on 1dd` |
| Silences over 2 min | 2 |
| Time with no tool call | **64 min of 71 = 91%** - every minute outside a tool call; a run that is working calls tools |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **3 min** | `#` |
| build - compiling the engine | **1 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **1h 06m** | `####################` |
| other - not attributed to a tool | **1 min** | `#` |

The unattributed row is 3 distinct beat(s) that matched no phase. They said:

- `stage A confirmed: google 28 refused, LO 8 refused; corpus warm on 1ddd512a; verifying XML evidence`
- `measuring baseline LO share5 on the 14 at-risk documents before the net-growth patch`
- `arms refuted and recorded; writing the report`
## Best results this round

| Document | Before | After | Change | Google, every applicable check |
|:--|--:|--:|--:|:--|
| `415_inline_images` | 89.04 | 0.00 | -89.04 | 41/42, failing 18_displacement |
| `checkbox-acroform-08` | 59.75 | 0.32 | -59.43 | 40/42, failing 18_displacement, 51_field_values |
| `600_reviewed_invoice_with_annotations` | 63.08 | 8.22 | -54.86 | 40/44, failing 18_displacement, 23_line_pitch |
| `601_fillable_admission_form` | 52.39 | 0.00 | -52.39 | 39/42, failing 18_displacement, 23_line_pitch |
| `one-page-rotated-180-degrees` | 81.64 | 43.32 | -38.32 | 42/47, failing 18_displacement, 43_within_10pt_x |

## Next run

READ FIRST: FINDINGS/11DEC-NET-OF-SLACK-IS-RIGHT-AND-IT-IS-NOT-THE-LEVER-fixer.md (this run: both arms, every number, and the one candidate that has not been tried) and FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 249 item(s) you can close - run pending.py and take them in its order before the class below. GATE IS OPEN (06 Dec 04:24 run): google_safe.py now records the engine in GOOGLE-SAFE-MARK.json and the mark is re-stamped to this tree with its reason on the record; the docx table was re-measured 243/243 on ebbffd9f and measure_gate says READY. regress.py --check PASSES. So an engine change can be committed again for the first time since 04 Dec - convert, measure, commit. Do NOT re-measure the docx corpus unless the engine moves. The 84 regressions against 15 Nov are confirmed real at this engine (worst: table-with-no-header-row +45.97) and are the first item in pending.py.

> **1 item(s) parked** — each carries what was tried and what would re-open it; see the top of `HANDOFF.md`.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*
