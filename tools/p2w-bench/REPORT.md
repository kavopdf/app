# Fixer report - 2026-12-01 08:06

```
# P2W Fixer - Run Report

**01 Dec 2026 · slot 08:06 → running IST · 44 min**

> No change was kept this run. The numbers below say what was tried.

## Progress

| Check-instances passing | **8334** of 8833 (94.4%) on 202 documents |
| Check-instances still failing | **499** |
| Kept attempts vs documents clean | **18** classes with a kept attempt, **60** documents clean - a kept attempt is progress inside a class, not a finished document |
| Visual match, Google render | **4** at 99%+ SSIM, **10** at 95%+, median 84.1% over 213 scored |
| | |
|:--|:--|
| **Self-check** | **3 disagreement(s)** - attempts: RUN.json counter 2 vs ATTEMPTS.json history 1; .txt age: measured 9.6 h ago vs nothing re-measures it on a schedule; charter: FIXER-BRIEF says: today       51 clean of 206 scored in Google;  209 clean of 214 in txt vs the stores say: ['today       52 clean of 206 scored in Google;  209 clean of 214 in txt'] - the charter every run reads first is stale; run charter.py --write |
| Document-moves this run | **0** — 2 attempt(s), 0 kept (a sum: a document moved twice counts twice) |
| Documents improved, round total | **43** of the 212 compared (corpus 214) |
| Corpus improvement vs 15 Nov | **-17.93%** — mean 6.15 → 7.25 |
| Regressions | **82** — table-with-no-header-row, boq-tender-bill-of-quantities, very-long-single-column-table |
| Exempt from the LibreOffice comparison | **0** — none |
| **Fixed - Google, every applicable check** | **52** of the **202** re-measured on this engine - **4** of the 206 scored are still on an older engine, and **0** of those were clean on the engine they were measured with |
| Who re-measures them | the **:20 gverify** cron, up to 60 documents a run - about **1** run(s) for the 4 outstanding. Until then "fixed" means fixed on an engine that is not this one |
| Fixed - LibreOffice proxy | 13 of the 212 compared - a renderer the user does not open |
| Not scored - page count did not match | **8** of the 214 gverify saw - a document that drew the wrong number of pages cannot be compared line by line, and it is a defect, not a pass |
| Moved but still open | **30** — improved, not fixed |
| Classes solved | 0 of 36 clear — 36 class(es) still have an OPEN document |
| Working on | `18_displacement` - taken from the pending list (63 still open), not a new class |

## What was tried

| At | Outcome | Moved | What it measured |
|--:|:--|--:|:--|
| 08:50 | **lead** | 0/None | cellPlaced capTw hypothesis REFUTED in Google on all 6 unruled solo-18 documents: 41/42 -> 41/42, displacement identical to 0.1pt across 663 matched runs (72: med_dy -1.0 worst_dy 3.5 both sides). Pat |

## Why nothing moved, in this run's own words

> The class was `18_displacement`, chosen on a number this run found to be false and on a census this run
> measured. `classpick.py --leverage` prices it at 48.8 CLEAN documents. It is `sum(1/len(failed))` with no
> engine filter, so a document failing five checks pays 0.2 and one failing only this pays 1.0 - it is a
> weight, not a count. Recomputed from `benchmarks/gverify/*.json`: 106 documents fail the check at all, 21
> fail it alone, 20 of those on the engine in the tree. The ceiling is ~21, not 48.8.
>
> Those 21 are not one construct. Read from `word/document.xml`: 14 are ruled tables where Google charges the
> full top+bottom border pair against the declared `w:trHeight` and LibreOffice charges half, so rows drift
> 0.75 pt apiece and the tail runs leave tolerance; 6 are unruled tables that pay no pair at all; 1 has no
> table. Two mechanisms, so two fixes.
>
> I took the six unruled ones because it was the only half whose blast radius fits a slot: a one-line cap in
> `cellPlaced`, guarded to `ruleTwHere == 0`, leaving every ruled table byte-identical. The hypothesis was
> that the requested `w:before` was being clipped by a cap of `content - box` instead of the descent
> `content - (1 - LINE_BASE)*box`, holding the baseline at `0.8*box + (content - box)` whatever the PDF drew.
>
> Prediction, written before the run: 72_bank_statement `med_dy -1.0 -> within ±0.3`, `worst_dy 3.5 -> <= 1.0`,
> 42/42. Measured in Google Docs - converted, uploaded, converted to a Doc, exported, scored - on all six:
> every one still 41/42, and the displacement identical to the tenth of a point across 663 matched runs.
> 72 came back `med_dy -1.0, worst_dy 3.5`, the same numbers to the digit.
>
> That is a refutation, not a partial win, and a result that exact means the cap never bound or the branch
> never ran. Either way the cap is not the cause, the patch was reverted, and `regress.py --check` passes on
> the reverted tree. The finding, the census and the refutation are in
> `FINDINGS/18-DISPLACEMENT-IS-TWO-CONSTRUCTS-AND-THE-UNRULED-CAP-IS-REFUTED-01DEC-fixer.md`.
>
> The next run starts from a corrected number (21, and the 14 ruled documents are the prize), a measured
> mechanism split, and one question that costs ten minutes and no patch: for 72's worst page, dump the
> requested `beforeTw`, the applied `capTw` and the resulting baseline per cell, and see which one differs
> from the PDF's own baseline. This run guessed at the third of three candidates instead of measuring which
> one binds - that guess is the reason the slot moved nothing.

### The run before this one said

> Nothing landed, and the reason is arithmetic that this run measured instead of assuming.
>
> The patch was found, built, and proven: on `600_reviewed_invoice_with_annotations`, `verify_txt.py`
> goes from 7 passed / 1 failed to 8 passed / 0 failed, its `.docx` loses the two paragraphs the page
> does not show (67 -> 65), and a census of every annotation on all 214 corpus PDFs says the patch can
> move exactly that one document and no other.
>
> It did not land because the fix is in `PdfToWord.java`, the one file `txt_gate.py` says "moves both"
> formats, and the gate will not accept a `.docx` table that was not measured on the engine in the
> tree. `score-slice.py --status` on this pod reads `scored 0/213, 213 to go`: the measurement store is
> not in git, so a fresh pod pays the whole ~43 minutes, plus a ~7-minute re-conversion, before a single
> document can be committed. That is 50 minutes of a 90-minute slot that also has to claim, prove and
> report. Starting it would have ended in a half-scored corpus and a reverted engine - the failure the
> last four runs recorded - so the slot went to the proof instead.
>
> The choice of class was mine and it was `t12_word_invention`, not the rotation's `18_displacement`.
> The reason: `18_displacement`'s guarded patch is already measured as refused (5 of 6 documents worse
> in LibreOffice, and the carry-over note says DO NOT LAND IT), while the `.txt` half had one document
> one check away with a one-line guard missing from a loop whose neighbour already had it. That was the
> cheapest CLEAN document on the board.

Accounts share 14% of their significant words - a different account (the cut is 50%).

## The txt

| | |
|:--|:--|
| Measured | **9.6 h ago** - nothing re-measures this on a schedule; run `txt_gate.py --score 60` |
| Scored | **214** of 214 |
| Clean - every applicable check passes | **209** (97.7%) |
| Failing at least one check | **5** |
| Moved since the last commit | **none** - nothing changed |
| Most common failure | `t12_word_invention` - 4 documents |

## Subagents

*None deployed this run.*

## Timing

| | |
|:--|:--|
| Slot window | 08:06 → running · 44 min |
| Before the claim | not recorded - no session_start in ROUND.json to measure the gap from; round.py --heartbeat does write a beat before the claim |
| Tool beats | 102 |
| Longest silence | **21.7 min** — from 08:06:15, after `pending.py: reading the pending gate` |
| Silences over 2 min | 1 |
| Obstacles | 0 cleared · 0 parked, with the evidence to re-open them |


### Where the time went

| Phase | Time | |
|:--|--:|:--|
| build - compiling the engine | **10 min** | `#####` |
| measure or build - a conversion, screen or compile writes no beacon | **29 min** | `###############` |
| other - not attributed to a tool | **4 min** | `##` |

The unattributed row is 7 distinct beat(s) that matched no phase. They said:

- `measuring score-slice throughput before choosing the attempt`
- `score-slice: slice 1 starting, 213 to go`
- `score-slice: slice 1 starting, 189 to go`
## Best results this round

| Document | Before | After | Change |
|:--|--:|--:|--:|
| `415_inline_images` | 89.04 | 0.00 | -89.04 |
| `411_nested_xobject_transforms` | 31.05 | 0.00 | -31.05 |
| `itr-computation-with-slab-table` | 68.82 | 38.49 | -30.33 |
| `report-2col-table-spanning-both-columns` | 22.58 | 1.18 | -21.40 |
| `78_mixed_english_devanagari_line` | 13.51 | 1.73 | -11.78 |

## Next run

READ FIRST: FINDINGS/DOCS-ROOT-CAUSES-24NOV.md and FINDINGS/TXT-ROOT-CAUSES-18-AGENTS-24NOV.md - every open class root-caused, with the measurement that proves it. CORPUS: regress.py --check now builds the converted corpus itself (corpus-slice.py, 240 s a slice - a COLD pod needs TWO gate calls, the first fills one slice and ends at the 290 s ceiling, the second finishes and writes the stamp) - do not convert by hand, and do not skip the gate because "no .docx output directory" was ever the reason it could not run. PENDING FIRST: 33 item(s) you can close - run pending.py and take them in its order before the class below. apply PATCHES/ANNOT-CONTENTS-PRINTING-ONLY-01DEC.patch, build, convert --force, then START score-slice.py BY MINUTE 10 - a fresh pod pays 43 min for 213 docs and the store is not in git

---
*Every number read from ROUND.json, RUN.json, ATTEMPTS.json, HANDOFF.json, BLOCKERS.md, TIMELINE.jsonl, benchmarks/RANKING.csv and benchmarks/RANKING-BASELINE.csv. Never remembered, never estimated.*

```

Written by report.py from committed files only. Every number above is read from
ROUND.json, RUN.json, ATTEMPTS.json, benchmarks/DEFECT-CLASSES.md, benchmarks/RANKING.csv
and benchmarks/RANKING-BASELINE.csv - never remembered, never estimated.
