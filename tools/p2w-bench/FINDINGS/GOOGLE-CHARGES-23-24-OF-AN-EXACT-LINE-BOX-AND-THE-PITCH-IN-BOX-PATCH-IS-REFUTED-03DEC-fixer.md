# Google charges 23/24 of a declared exact line box. The pitch-in-box patch is refuted by it.

**03 Dec 2026, fixer, measured in Google Docs on this pod (the Drive loop works from a fixer run).**

The 18_displacement subagent's finding (FINDINGS/18-DISPLACEMENT-MECHANISM.md) ended on the one question
it could not answer without a Drive credential: *what does Google charge for an exact line box, and is the
recommended patch's sign positive?* It listed three candidate laws - 91-95 %, 21.5 %, flat. The answer is
none of them, and the patch is negative.

## The law, measured twice on a two-line probe

A minimal `.docx` (Arial 10 pt, `w:before=w:after=0`), uploaded, converted to a Google Doc, exported as
PDF, and read with PyMuPDF. Declared `w:line` (lineRule=exact) against the measured baseline-to-baseline
distance in the export:

| declared exact | Google charged | ratio |
|--:|--:|--:|
| 14.4 pt | 13.80 pt | 0.9583 |
| 72 pt   | 68.99 pt | 0.9583 |
| 144 pt  | 137.99 pt| 0.9583 |

23/24 = 0.95833, and 14.4/24 = 0.6, 72/24 = 3.0, 144/24 = 6.0 - the deficit is exactly one twenty-fourth
of the declared box at every scale. **Google charges 0.95833 x the declared exact line height.**

The second probe (three stacks of ten paragraphs, 12.6 pt intended pitch) confirms it and separates the
channels:

| stack | written as | declared pitch | Google charged per row |
|---|---|--:|--:|
| A - the engine's own shape | `w:before=12`, `w:line=0.6` exact | 12.6 | **12.69** |
| B - whole pitch in the box | `w:before=0`, `w:line=12.6` exact | 12.6 | **12.074** (= 12.6 x 23/24) |
| C - the same, corrected | `w:before=0`, `w:line=13.148` exact | 12.6 | **12.601** |

Two things follow.

1. **`w:before` is charged 1:1.** In stack A the 12 pt before arrives intact; the box contributes 0.69 pt.
2. **A sub-floor box is charged a floor, not 23/24 of itself.** A 0.6 pt exact box at 10 pt Arial is
   charged **0.69 pt = 0.069 em**, so the engine's hairline-plus-`w:before` shape over-charges every row by
   0.09 pt at 10 pt. That is a systematic downward drift, and it is the shape of the RAMP stratum: on
   `bus-timetable` 0.09 pt x ~46 rows on page 1 = the 4.2 pt med_dy the store records.

## The patch the mechanism finding recommended, measured in Google, and refuted

The recommendation was "put the whole pitch in the box": `w:line = advance` exact, `w:before = 0`. Stack B
shows that on its own it loses 4.17 % of every row and drifts the *other* way, so it was applied with the
measured correction: `w:before = 0`, `w:line = (before + line) x 24/23`.

`bus-timetable-station-left-times-right` - 41/42 in the store, failing `18_displacement` alone, med_dy 4.2,
worst_dy 5.9, n_out 155/177 - was converted by this engine, transformed by that rule (165 paragraphs,
`before=0`, `line=342` tw from 328 tw), uploaded and exported through Google:

| | store (before) | after the patch |
|---|--:|--:|
| passed | 41/42 | **41/42** |
| med_dy | 4.2 | **6.2** |
| worst_dy | 5.9 | **120.1** |
| n_out of 177 | 155 | **174** |
| worst over tolerance | 2.62 | **51.97** |

**It is worse on every number.** 120 pt is a row that fell to the next page - an exact box larger than the
cell's row height, which is exactly what a table cell cannot absorb. So the correction that is right for a
body paragraph is wrong inside a table cell, and the class needs the box and the row height considered
together, not the pitch moved into the box.

This is a Google measurement, not a LibreOffice one: the numbers above come from the renderer the user
opens, and they are the first Google-side numbers any attempt on this class has produced from a fixer pod.

## The other half: the carrier merge (agent finding, patch not landed)

`FINDINGS/CARRIER-MERGE-KEY-CANNOT-SEE-THE-POST-PROCESSOR-03DEC-agent.md` names why
`65_two_col_full_width_figure_caption` and `69_two_col_legal_numbered_clauses` keep 25 and 36 carrier
paragraphs in a corpus run that merges: the per-document cache key hashes the engine sources but not
`merge-anchor-carriers.py`, the last thing that writes the `.docx`, so an unmerged key is byte-identical
to a merged one and `doc_fresh()` never offers the document to the merge again. `adopt_legacy()` issues
such a key, and `convert_shard()`'s `except` branches return without merging what the JVM already wrote.
The patch is four edits in `corpus-convert.py`; the agent verified it on a poisoned cache and on a full
244-document rebuild (65 and 69 fold 25->1 and 36->1). It is **not landed here** because it invalidates
every per-document key and so needs a full corpus conversion and `regress.py --check`, which this slot did
not have the time to run honestly. The diff is `FINDINGS/carrier-merge-key.patch`.

## What the next run should do with this

1. Do not move table-cell pitch into the line box. Measured: 120 pt.
2. The 0.069 em floor on a sub-floor exact box is a real, per-row, systematic charge. The engine writes a
   0.5-0.65 pt hairline box on every paragraph; at 10 pt that is charged 0.69 pt. Whether the fix is a
   box of exactly the floor, a box of the advance with the row height raised to match, or no exact box at
   all in a cell is now a question a two-line probe can answer in four minutes - the loop is proven.
3. Land the carrier-merge patch first: it is cheap, verified, and it decides whether two open documents
   even draw the right number of pages.
