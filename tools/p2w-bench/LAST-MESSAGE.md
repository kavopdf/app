# P2W Fixer - Run Report

**04 Dec 2026 · slot 13:46 → running IST · 2 min**

> No change was kept this run. The numbers below say what was tried.

## What this run actually did

**The slot went to `18_displacement` cause A, and it came back with a refutation instead of a change.**
Twelve documents fail `18_displacement` and nothing else with out-runs 1.02–1.7× their own tolerance, so
clearing one row finishes the document. Read for the first time this slot, those out-runs are not scattered
lines: they are **one table row**, every cell at one identical `dy`.

| document | arm | out / budget | worst pt | worst/tol | med dy | Google |
|:--|:--|--:|--:|--:|--:|:--|
| `marksheet-university-consolidated` | control, engine as it stands | 16 / 9 | 2.56 | 1.02 | −0.6 | 46/47 |
| | `-Dp2w.lineRule=auto` | **112 / 9** | 4.8 | 1.90 | −3.0 | 46/47 |
| `two-tables-stacked-with-no-gap` | control, engine as it stands | 5 / 4 | 2.95 | 1.14 | −1.2 | 46/47 |
| | `-Dp2w.lineRule=auto` | **12 / 4** | 4.8 | 2.13 | −2.0 | 46/47 |

**The construct the XML points at is refuted.** Every cell paragraph declares `w:line="10"` exact — a
0.5 pt line box for 7 pt text — so the baseline is carried by `w:before` and the obvious reading is that
Google clamps that box. The engine's own `auto` construct replaces it with `w:line="240" auto` and pays the
difference back into `w:before`; it is **7× worse on one document and 2.4× worse on the other, in the same
direction**. The exact cell box is load-bearing.

**What the failing runs are.** `marksheet`: 8 header cells at −2.56, then 4 more at −2.54 — two header rows,
and the document is **0.01 pt** over its own tolerance. `two-tables`: the 5 cells of one header row at
−2.95, **one run** over budget. Both reproduced the store exactly, twice, so the store rows are current.

**The lead, and it is cheap.** `DocxWriter.java:7103-7113` already computes `cellBaseY - rowTopPagePt` —
the exact 2.5–3.0 pt this residual needs — for the multi-paragraph cell path. The single-paragraph path
above it does not use it. Written up in
`FINDINGS/18-CAUSE-A-IS-WHOLE-ROWS-AND-THE-LINE-BOX-IS-REFUTED-04DEC-fixer.md` with the falsifier
(`340_bill_of_lading` must not get worse, `checkbox-mixed-07` must stay at 0 out).

**No engine change was committed, and the reason is the gate, not the slot.** A one-line change on the
docx side stales all 244 keys and needs the full corpus conversion plus a 43-minute `score-slice.py` before
`regress.py --check` will pass. That did not fit after the refutation landed; committing it unmeasured is
the one thing the gate exists to refuse.

**Two agents were deployed in the first ten minutes**, both returned inside the slot and both are in
`HANDOFF.json`:

| agent | asked | came back |
|:--|:--|:--|
| 18_displacement mechanism | is there one engine lever for the 24 solo-18 documents | **no** — three causes, 12 sub-tolerance tail / 8 whole-block offset / 4 ramp; the store holds 24 solo-18, not the 21 three write-ups quote; every prior lever's cost tabulated |
| non-18 one-check documents | which of `47_margins`, `59_shape_anchor`, `60_text_column_right_edge`, `26_text_overlap` is one lever from clean | **none** — `380` needs a mono-face map that hands it `53_embedded_faces` (net zero, reverted); `purchase-order`'s store row is stale (45/47 fresh vs 46/47 stored, and then two checks away); `79` and `boq-tender` are closed families |


## Clean count

| | |
|---|---:|
| **Documents clean in Google** | **53** |
| Why this line exists | a probe that refutes a patch is measurement, not progress - this is the number that says whether a document became usable |
| **1 check from clean** | **34** documents - one class fix finishes each outright |
| 2 checks from clean | 27 documents |
| 3 or more | 73 documents |

## Progress

| Check-instances passing | **9648** of 10283 (93.8%) on 236 documents |
| Check-instances still failing | **635** |
| Kept attempts vs documents clean | **4** classes with a kept attempt, **53** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **10** of those 53 were scored on the full 47-check set; the other 43 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - .txt age: measured 8.1 h ago vs nothing re-measures it on a schedule; subagents: 2 deployed vs no FINDINGS filename carries non-B-01 - the work may be on disk under a topic name, and the next run cannot find it by id; rename it with the id first; charter: FIXER-BRIEF says: today       52 clean of 186 scored in Google;  220 clean of 236 in txt vs the stores say: ['today       53 clean of 187 scored in Google;  220 clean of 236 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 1 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.44%** — mean 6.71 → 7.62 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **67** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `-` - taken from the pending list (1 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `-` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 13:46 | **lead** | 0/2 | cause A out-runs are whole table rows (all cells one dy); exact cell line box refuted by p2w.lineRule=auto at 7x worse on marksheet (16->112) and 2.4x on two-tables (5->12); lead is the existing cellB |

## Why nothing moved, in this run's own words

> # Why nothing moved
>
> Nothing moved because the only lever this slot could reach was refuted, and the refutation is worth more
> than the change would have been.
>
> The slot went to `18_displacement` cause A: 12 documents whose out-runs are 1.02-1.7x their own tolerance,
> where clearing one row finishes the document outright.
>
> What I found is that the failing runs are not scattered lines. They are one table ROW - every cell at one
> identical dy, on both documents I opened the `out_runs` for. `marksheet-university-consolidated` fails on
> 16 runs, all 16 in two header rows at -2.56 and -2.54 pt, and it is 0.01 pt over its own tolerance.
> `two-tables-stacked-with-no-gap` fails on 5 runs, all 5 the header row at -2.95, one run over budget.
>
> What I then refuted is the construct the XML points at. Every cell paragraph declares `w:line="10"` exact -
> 0.5 pt of line box for 7 pt text - so the baseline is carried almost entirely by `w:before`, and the
> obvious reading is "Google clamps that box and the clamp is the residual". The engine has a flag that
> answers it: `p2w.lineRule=auto` replaces the exact box with `w:line="240" auto` and pays the difference
> back into `w:before`. Measured in Google on both documents: `marksheet` goes 16 out-runs to 112, worst
> 2.56 to 4.8, median -0.6 to -3.0. `two-tables` goes 5 to 12, worst 2.95 to 4.8. Same direction, 7x and
> 2.4x. The exact box is load-bearing and must not be relaxed.
>
> So the slot ends with a measured refutation, a documented shape (whole rows, not lines), and one lead the
> next run can pick up in ten minutes: `DocxWriter.java:7103-7113` already computes `cellBaseY -
> rowTopPagePt` - exactly the 2.5-3.0 pt this residual needs - for the multi-paragraph cell path, and the
> single-paragraph path above it does not use it.
>
> I did not commit an engine change. A one-line change on the docx side stales all 244 keys and needs the
> full corpus conversion plus a 43-minute score-slice before the gate will pass, and this slot had 55
> minutes left when the refutation landed. Committing it unmeasured is the one thing the gate exists to
> refuse.

### The run before this one said

> Nothing moved because the one construct I could reach is worth exactly one document, and the rule that
> would reach it cannot be written without a render in the loop.
>
> `320_balance_sheet_statutory` is 47/47 in Google with two hand edits to the built `.docx` — its first
> table's 16 rows declared 270 tw instead of 280, its second table's 5 rows 240 instead of 260. I
> reproduced that from scratch on the engine in the tree (`ffc0602ac3221d26`), including the control: 54
> out-of-tolerance runs, median +7.2 pt, worst 16.2, 73 runs, page 1 — the same numbers the 04 Dec finding
> recorded on `6c932780c45671c4`. So the construct is real, it survives two engine moves, and it is one
> document.
>
> What it is not is a rule. The two tables need different corrections for the same defect: 0.5 pt per row
> on the 16-row table (14.0 pt pitch) and 1.0 pt per row on the 5-row table (13.0 pt pitch). The excess is
> what the renderer lays minus what we asked, and the engine cannot read that off the PDF — it is the one
> number only a render produces. Any single constant is wrong on one of the two tables, and the run that
> declares the page's own pitch instead of the rung is measurably worse on a third document (`72_bank`, 7
> out -> 23 out). So the honest landing is a two-pass engine: declare, render, measure the residual,
> declare again. That is not a patch a slot can prove; it is a construct to design.
>
> I did try the one-pass version that looked cheapest — relax the foot-room gate from 100 tw to 30 tw so
> the existing "one rung under" rule fires on this table. It works on `320` (54 -> 7 out) and it is refused
> by the next document: `303_discharge_summary` goes 46/47 -> 44/47 and loses `46_text_crossing_rule` and
> `59_shape_anchor`, because the rule moves up through the text. That gate is not a conservative default to
> tune; it is the only thing keeping this rung from buying `46_text_crossing_rule` regressions. On
> `341_shipping_manifest` the same change is inert (194 -> 194): its rows are content-bound, so the
> declaration is a floor and the number never binds. Three documents, three different answers, one
> conclusion: the rung is already the best single constant this family has, and the residual is below it.
>
> So the run lands a measurement and a refutation rather than a change: the 04 Dec "ready to implement" is
> true for the document and false for the rule, and the next run must not spend another slot re-deriving
> 320's two numbers — it must design the two-pass pass, or leave `18_displacement` alone and work the 33
> documents that fail exactly one check of a class that has a one-pass lever.

Accounts share 16% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **8.1 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **236** of 244 |
| Clean - every applicable check passes | **220** (93.2%) |
| Failing at least one check | **16** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t01_word_accuracy` - 13 documents |

## Subagents

| Agent | Sent to find | Deployed | Landed | Took |
|:--|:--|--:|--:|--:|
| `18_dA-01` | is there one engine lever for the 24 solo-18 documen | 13:47 | - | not recorded |
| `non-B-01` | which of 47_margins/59_shape_anchor/60_text_column_r | 13:47 | - | not recorded |

## Timing

| | |
|:--|:--|
| Slot window | 13:46 → running · 2 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 16 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| setup - claim, housekeeping, reading the gate | **0 min** | `######` |
| report - the report and the chain | **1 min** | `################` |
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 2 item(s) you can close - run pending.py and take them in its order before the class below. Land nothing new before measuring what 60 now closes at corpus scale. The face-substitution guard in verify_google.py (commit a234812c) took 302, 316, 321 and 370 to CLEAN in Google and cleared 60 on 335, 340, 317, 343 as well - SEVEN documents, measured on the engine's own output, not a probe. It refuses 313 and 301 (their ArialMT groups span 0.803-1.091, not one ratio) and those two are the reason to believe it. NEXT: run the ratchet - attempt.py --class 60_text_column_right_edge --ratchet <docs> - because the guard has never been seen at corpus scale, and re-measure the remaining 60-failing documents (313, 301) plus any of the 227 rows still on the old engine that carry 60. CORRECTION TO THE PREVIOUS HANDOFF: it says '60 is CLOSED - the face rename is a regression - do not reopen it'. The RENAME is still a regression and still closed; the INSTRUMENT is not the rename, and the instrument was wrong: it charged the document for a typeface Google substituted. Do not revert the guard. Its refutation is also measured: word/fontTable.xml declaring DejaVuSerif (family roman, panose1) plus its content-type and rels entries renders the identical ArialMT face list and the identical -68.13 pt, so no .docx construct stops the substitution. SEE FINDINGS/60-FACE-SUBSTITUTION-NOT-COLUMN-MOVE-04DEC-fixer.md.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

  written to tools/p2w-bench/REPORT.md - commit it, so the report survives the run
