# Fixer report - 2026-12-04 13:32

```
# P2W Fixer - Run Report

**04 Dec 2026 · slot 13:32 → running IST · 3 min**

> **1 document(s)** improved this run, but the run did not commit benchmarks/RANKING.csv, so the report cannot name them.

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
| Kept attempts vs documents clean | **7** classes with a kept attempt, **53** documents clean - a kept attempt is progress inside a class, not a finished document |
| **Clean against the full current set** | **10** of those 53 were scored on the full 47-check set; the other 43 carry a verdict from an older, smaller set |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **4 disagreement(s)** - attempts: RUN.json counter 3 vs ATTEMPTS.json history 2; .txt age: measured 7.9 h ago vs nothing re-measures it on a schedule; run window: RUN.json says this run began at 13:32 vs TIMELINE.jsonl records the claim at 13:00, so the window was reset and the duration is short |
| Document-moves this run | **1** — 3 attempt(s), 1 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 243 compared (corpus 244) |
| Corpus improvement vs 15 Nov | **-13.44%** — mean 6.71 → 7.62 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **1** — 416_many_tiny_pages |
| **Fixed - Google, every applicable check** | **67** of the **236** re-measured on this engine - **0** of the 236 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Fixed - LibreOffice proxy | 13 of the 243 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 244 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 37 clear — 37 class(es) still have an OPEN document |
| Working on | `32_stroke_lines` - taken from the pending list (1 still open), not a new class |
| The rotation says | `18_displacement` - the run chose `32_stroke_lines` by hand instead |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 13:32 | **kept** | 2/None | A fill that IS the page is not a fill OVER the page. Google's PDF export puts one white 596x842 pt rectangle on every page (coverage 0.999, measured on two clean documents); 61 only convicts when the |
| 13:35 | **kept** | 1/None | A rule inside a rasterised shape is not a band. Google exports the two card boxes of 407 as 320x201 px images at (39.5,69.5)-(280.25,220.25) and (39.5,249.5)-(280.25,400.25); the pixmap is dark 21/255 |

## Why nothing moved, in this run's own words

*(not written. This run did not put its reasoning in `/tmp/why-nothing-moved.md`, so the only answer to "why did nothing move" is the table above - and a table of attempts is not a diagnosis. That absence is itself the finding.)*

### The run before this one said

>
>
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

## The txt

| | |
|:--|:--|
| Measured | **7.9 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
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
| Slot window | 13:32 → running · 3 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 13 |
| Silences over 2 min | 0 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| record - attempt, handoff, class rows | **1 min** | `######` |
| other - not attributed to a tool | **2 min** | `################` |

The unattributed row is 5 distinct beat(s) that matched no phase. They said:

- `61_blank_not_filled -> kept`
- `probing 407 stroke_lines and 79 shape_anchor`
- `measuring 32 pixel fallback on 407`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.48 | -30.34 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `600_reviewed_invoice_with_annotations` | 63.08 | 51.25 | -11.83 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 1 item(s) you can close - run pending.py and take them in its order before the class below. Land nothing new before measuring what 60 now closes at corpus scale. The face-substitution guard in verify_google.py (commit a234812c) took 302, 316, 321 and 370 to CLEAN in Google and cleared 60 on 335, 340, 317, 343 as well - SEVEN documents, measured on the engine's own output, not a probe. It refuses 313 and 301 (their ArialMT groups span 0.803-1.091, not one ratio) and those two are the reason to believe it. NEXT: run the ratchet - attempt.py --class 60_text_column_right_edge --ratchet <docs> - because the guard has never been seen at corpus scale, and re-measure the remaining 60-failing documents (313, 301) plus any of the 227 rows still on the old engine that carry 60. CORRECTION TO THE PREVIOUS HANDOFF: it says '60 is CLOSED - the face rename is a regression - do not reopen it'. The RENAME is still a regression and still closed; the INSTRUMENT is not the rename, and the instrument was wrong: it charged the document for a typeface Google substituted. Do not revert the guard. Its refutation is also measured: word/fontTable.xml declaring DejaVuSerif (family roman, panose1) plus its content-type and rels entries renders the identical ArialMT face list and the identical -68.13 pt, so no .docx construct stops the substitution. SEE FINDINGS/60-FACE-SUBSTITUTION-NOT-COLUMN-MOVE-04DEC-fixer.md.

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
