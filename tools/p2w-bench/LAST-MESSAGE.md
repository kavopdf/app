```
# P2W Fixer - Run Report

**28 Nov 2026 · slot 19:15 → running IST · 45 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8480** of 9011 (94.1%) on 213 documents |
| Check-instances still failing | **531** |
| Kept attempts vs documents clean | **17** classes with a kept attempt, **56** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 6.2 h ago vs nothing re-measures it on a schedule; subagents: 2 deployed vs no FINDINGS filename carries ag-a18_displacem, ag-g18_displacem - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **48** of the **206** re-measured on this engine - **0** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 35 clear — 35 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (64 still open), not a new class |
| Findings vs landing | **79** finding(s) on this class and **0** documents moved - writing is cheaper than landing, and nothing else says so |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 20:00 | **lead** | 0/1 | rowTopPt is one pitch not 0.8 of one: proved on emitted XML (spacer 127->61 tw = 3.30 pt up, matching the 18:55 run's +4.2 pt Google dy in sign and size); patch saved, gate needs a full measure to sta |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

> Nothing was kept because the change was measured in Google and it did not finish the job, and the
> measurement is worth more than a kept change would have been.
>
> The run's hypothesis was Term B of 18_displacement: the emitted table places every row's content at the
> row's foot (DocxWriter.java:7010-7013 rewrites w:before to rowHeight minus the line box) instead of at the
> page's baseline, and on an unruled table the row top it measures against is invented - PdfToWord.java:9502
> uses 0.8 * rowPitch as the ascent. That predicts a uniform, per-row displacement, which is the shape
> bus-timetable shows at +4.2 pt.
>
> Four renders in Google, engine untouched, only the emitted .docx edited. The control reproduced the
> committed store to the digit (+4.2 pt, worst 5.9), so the deltas are the edit and not the renderer. Arm 1,
> lifting the baseline 2.75 pt inside a row kept 328 tw, bought 2.8 pt: 1:1, exactly as the hypothesis said,
> and cost 17 new text-crossing-rule crossings because the text rose inside a row whose rule did not move.
> Arm 2 moved the row with the text (328 to 262 tw) and went to -1.1 pt, worst 2.7, one crossing. Arm 3, half
> of arm 2, landed at -0.3 pt but with 51 crossings.
>
> So Term B is real and it is worth 2.8 of the 4.2 pt, and the last 1.1 pt cannot be trimmed by any constant:
> the crossing count is not monotonic in the shrink (17, 51, 1 across 0, 52, 66 tw). That is the same shape as
> the 17:41 run's refutation of a constant row rung, and it says the fix belongs where the baseline is
> computed - replace the 0.8 * lastPitch guess with the face's ascent - not in a constant. The document is
> still 41/42, so nothing is kept and the engine is untouched: git diff against the engine is empty.
>
> Two side results this slot: the 12:15 blocker that said a fixer run cannot render a patched .docx in Google
> inside its own slot is wrong and is closed - four renders, all four probe Docs deleted after scoring; and
> subagent B root-caused 60_text_column_right_edge to DocxWriter.java:4450, where the paragraph right indent
> is hard 0 for a left-aligned body line, so the PDF's measured right edge never reaches the file.
>
>
>
>
> **Because the thing I set out to prove turned out not to be provable with the probe I built, and I found
> that out before recording a number rather than after.** That is the run.
>
> The lead was `ARCHITECTURAL-GAPS-font-embedding-numbering-footnotes-0923-agent.md`: no document in the
> corpus embeds a face, Effra is on no phone, and embedding is the one route that could satisfy both
> `60_text_column_right_edge` and `53_embedded_faces` at once - the rename route is already refuted
> (28 Nov: five documents gained `60`, eight including three clean controls lost `53`).
>
> **Measured, on one document, in both directions:**
>
> | renderer of the SAME `.docx` | face drawn | widest line x1 | 60 |
> |:--|:--|--:|:--|
> | LibreOffice | `DejaVuSerif` | 539.85 pt | 42/42 PASS |
> | Google Docs | `Calibri`, `ArialMT` | 477.66 pt | 41/42 FAIL |
> | source PDF | `DejaVuSerif` 10 pt | 538.57-538.63 pt | - |
>
> `313_power_of_attorney` has **no geometry left to fix**: its `.docx` is a 42/42 document that Google
> scores 41/42 because Google does not have the face and sets it 12 % narrower. A census run in this slot
> agrees on the population - 59 stored documents fail `60`, 48 of the 59 pass under LibreOffice on the same
> `.docx`, and all five documents whose only failure is `60` pass there.
>
> **Then the probe that was supposed to settle it did not.** I post-processed the engine's `.docx` into an
> OOXML-embedded one and sent it through a live Google round trip. Google drew it in `Calibri` at
> 480.14 pt - the same substitution. **I did not record that as "Google ignores embedded fonts",** because
> I then renamed the embedded family to `ProbeFaceX` - a name on no box here - and LibreOffice drew it in
> `NotoSans` too, in both key orders and after moving the relationship to `fontTable.xml`'s own rels part.
> **My embed was never decodable, so the Google result measures Google ignoring a malformed embed.** The
> question is open, and the next run's first job is the local decoder check, not a Drive round trip.
>
> One mechanism nailed down both ways, one lead correctly refused, one commit, and a stated first test.
> **No engine change, so nothing moved, and nothing was made worse.**
>
>
> The run's one hypothesis was refuted in Google rather than in a proxy, and the refutation is worth more
> than a kept change would have been: it kills a change that a local measurement had already half-approved.
>
> The 18_displacement subagent grouped the class into four shapes and named shape B (five documents, a
> constant per-row ramp) as the one with an arithmetic cause: the engine declares a row 0.50 pt under the
> source pitch, and the ramp equals the shortfall to the twip. The proposed change was to fire the 10-twip
> pitch rung only where the declaration exceeds the source pitch.
>
> Tested in Google on the document the hypothesis was built from - 306_clinical_protocol_synopsis - by
> setting ROW_RUNG_UNDER_TW to 0: it goes 41/42 -> 40/42, med_dy -0.4 -> +6.3, worst_dy 6.6 -> 56.3. The
> rung is load-bearing. Reverted.
>
> The two points that refutation produced are the finding. 10 twips of declaration is worth 4.6 pt of page
> on eway-bill and 6.7 pt on 306, because the rung is applied per ruled row and Google lays ~0.75 pt of row
> per 10 twips. The correction each document needs is +1.9 pt and +6.3 pt - different amounts. So no
> constant rung, and no row-count-scaled rung either, can zero both: the rung is a 9x-13x amplifier being
> used as a fine trim. The residual belongs at the row's declaration, where one twip buys one twip, and
> that is the next run's first test, stated so it can fail.
>
> Nothing was committed to the engine. What was committed is the measurement, the two findings those runs wrote, and
> the proof that a fixer run CAN measure an engine change in Google inside its own slot - the blocker that
> said it could not is wrong, and six renders this run are the evidence.
>
> Accounts share 16% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **6.2 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `ag-a18_displacement-01` | where the ascent comes from | 19:35 | - | - |
| `ag-g18_displacement-01` | Google line-rule import behaviour | 19:37 | - | - |

## Timing

| | |
|:--|:--|
| Slot window | 19:15 → running · 45 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 86 |
| Longest silence | **5.3 min** — from 19:15:18, after `pending.py: reading the pending gate` |
| Silences over 2 min | 11 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **7 min** | `####` |
| build - compiling the engine | **10 min** | `#####` |
| fix - diagnose and change the engine | **2 min** | `#` |
| measure or build - a conversion, screen or compile writes no beacon | **21 min** | `##########` |
| other - not attributed to a tool | **2 min** | `#` |

The unattributed row is 4 distinct beat(s) that matched no phase. They said:

- `deployed 2 agents, working 18_displacement ascent`
- `attempt 1: rowTopPt 0.8*lastPitch -> lastPitch, measuring`
- `attempt 1: running the gate on the rowtop change`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 36 item(s) you can close - run pending.py and take them in its order before the class below.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
```

## Why nothing was kept, in this run's own words

> The 18:55 run measured Term B in Google and said the fix belongs where the baseline is computed, not in
> a constant. It named `PdfToWord.java:9502`, `t.rowTopPt = rowEdge[0] - 0.8f * lastPitch`, and left the
> ascent unnamed. This run found that the guess is not an ascent in any units: `lastPitch` is the row
> PITCH, and the writer it is paired with places every single-line cell's baseline at `rowTop + rowHeight`
> (`DocxWriter.java:7010-7013`, `cellBeforeTw = rowHeightTw - cellBoxTw`), where `rowHeight == pitch` for
> the row where the pitch binds. The two models differ by exactly `0.2 * pitch`.
>
> Measured on `bus-timetable-station-left-times-right`, both readings from one compile behind a
> `p2w.rowtop` property: first row `w:trHeight` 328 tw, cell `w:before + w:line` 317 + 11 = 328 tw (the
> baseline IS at the foot), and the spacer paragraph above the table 127 tw at 0.8 against 61 tw at 1.0.
> The `.docx` diff is nine lines and one paragraph. 66 tw is 3.30 pt, and 0.2 x 328 = 65.6 tw.
>
> It is a lead and not a keep because the gate refused it for the one reason a gate should: the engine had
> moved and `benchmarks/RANKING.csv` is still the table measured on `a05b20eb05fe0fc8`, and `--stamp`
> will not write a claim no measurement supports. The diff leg of the same check had already answered
> "docx: no document got worse, and no new one joined the debt". The full 214-document re-measure did not
> fit after a cold pod and two corpus conversions, so the patch is saved and the engine reverted rather
> than shipped unmeasured.

## Two agents, both landed

| Agent | Class | Question | Outcome |
|:--|:--|:--|:--|
| `ag-ascent-01` | 18_displacement | Which engine code knows a face's real ascent at the rowTopPt call site? | Failed: a subagent gets its own sandbox and the repo was not in it. 87 s, nothing returned. |
| `ag-google-line-01` | 18_displacement | Does Google rewrite `w:line` exact to a multiple of natural pitch? | Landed. Claim refuted by this repo's own Google numbers; the surviving half corroborates `w:before` as the only 1:1 control. |

Both are in `HANDOFF.json`. The first is a measured cost, not a guess: one delegated agent with a repo
question and no files attached returns nothing, because the clone is not visible to it.

## The gates, checked as the brief asks

    regress.py --check      REFUSED, and only on the unmeasured-engine line; docx "no document got worse",
                            txt "no document worse than baseline", google-safe "no construct spread"
    measure_gate.py         the table matches this engine, because the engine is reverted

A correctly blocked pipeline and a dead one look identical from outside. This one is blocked by a measure
that takes four slices, not by a fault.

## What the next run should do

1. Apply `FINDINGS/18-displacement-ROWTOP-IS-ONE-PITCH-28NOV-relay.patch` (19 lines, one expression).
2. Re-measure the corpus on it, `regress.py --stamp`, then `--check`. The diff leg already says nothing
   got worse.
3. Confirm `buildRowTable` is the unruled path and that a RULED table is untouched, on the emitted XML,
   before believing the scope.
4. Re-render `bus-timetable` in Google. Prediction: +4.2 pt becomes ~+0.9 pt. A 3.3 pt move proves it; a
   0.0 pt move falsifies the table-origin model and Term B is not the table top.
```
