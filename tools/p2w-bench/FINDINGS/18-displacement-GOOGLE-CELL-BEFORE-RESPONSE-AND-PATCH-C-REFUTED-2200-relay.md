# 18_displacement: patch C is refuted in Google, and Google's cell `w:before` response is non-linear

**28 Nov 2026, relay slot 21:23.** Measurement only. No engine change kept, nothing deleted, every
number below is read off a **live Google render**, not a LibreOffice one.

## 0. The answer in one paragraph

A sub-agent proved, in LibreOffice, that replacing the row-fill rule `cellBeforeTw = rowHeightTw - cellBoxTw`
with `cellBeforeTw = 0; cellBoxTw = rowHeightTw` (`DocxWriter.java:7010-7014`) turns `bus-timetable` from
41/42 to **42/42, med_dy +3.2 -> -0.0, worst 3.2 -> 0.5, crossings 0 -> 0**, and that three guard documents
also improved. **In Google it does the opposite.** The same emitted `.docx`, uploaded and exported from
Google Docs, moves the document from **med_dy +3.22 pt to -5.37 pt** - worse in magnitude, and the check
still fails. Patch C is refuted on the renderer the user opens, and it was **not** committed; the engine
tree is byte-identical to `HEAD`.

## 1. The four Google arms on bus-timetable-station-left-times-right

Same source PDF, same HEAD build, same upload/convert/export path. Only the cell's `w:before` / `w:line`
(twips) differ. The **control was re-rendered in this run** rather than read from the store, and it does not
reproduce the store's number: `benchmarks/gverify/` holds **+4.20 pt on engine `a05b20eb05fe0fc8`**, and the
same document on today's engine renders **+3.22 pt**. The store row is stale by 1 pt; the arms below are
comparable to each other and to the control in this table, not to the store.

| arm | `w:before` | `w:line` exact | med_dy | min | max | rms resid | 18_displacement |
|:--|--:|--:|--:|--:|--:|--:|:--|
| **control (as emitted today)** | 317 | 11 | **+3.22** | -1.36 | +5.39 | 0.68 | FAIL |
| interpolated constant | 140 | 11 | **+2.82** | -7.06 | +5.39 | 3.43 | FAIL |
| interpolated constant, lower | 92 | 11 | **+2.82** | -25.86 | +7.04 | 4.69 | FAIL |
| patch C (the LO fix) | 0 | 328 | **-5.37** | -41.27 | +8.13 | 3.52 | FAIL |

Two things in that table. Patch C moves the median from **+3.22 to -5.37** where LibreOffice said
**+3.2 -> -0.0**: the proxy and the truth disagree by 5.4 pt on the same bytes. And lowering `before` does
not lower the median - 317, 140 and 92 all sit at 2.82-3.22 - it only **breaks individual rows**: the
control's worst run is -1.36 pt, and at `before` = 92 one row lands at **-25.86 pt**.

## 2. Google's response to `w:before` inside a cell is not one line

Between the three arms the response is **not linear**:

    0   -> 92  tw :  control +3.22 vs patch C -5.37 = 8.59 pt of dy over 15.85 pt of before (0.54 : 1)
    92  -> 317 tw :  3.22 - 2.82 = 0.40 pt of dy over 11.25 pt of before     (0.036 : 1)

**And the response is quantised, not just non-linear.** `before` = 92 and `before` = 140 give the *same*
median, +2.82 pt, to the digit, while 317 gives +3.22 - the row's text snaps to one rung and stays there. The reachable medians on
this document are -5.37 (below the step) and +2.82 (above it); nothing in between, because the row height
itself is snapped to Google's 0.75 pt ladder. A check with a ~2.2 pt tolerance cannot be met by any value
of this knob.

So a constant cannot zero it: the first 7 pt of `before` buys 8.2 pt of movement and the next 8.9 pt buys
1.4. Whatever Google is doing above ~140 tw is a clamp, and the clamp is where the residual lives. This is
the same conclusion the 18:41 run reached from hand-edited arms (crossings 17/51/1 non-monotonic in the
shrink), now reproduced with three clean Google renders of the same document.

## 3. The ladder: `w:before` grows the row, it does not move the text inside it

A synthetic probe (python-docx, one-column table, `w:trHeight 328 atLeast`, 6.5 pt text, page 595x842)
uploaded to Google and exported. Table A holds `w:line` at 11 tw and steps `w:before` by 40 tw per row;
Table B holds `w:before` at 0 and steps `w:line`.

Table A, baselines from the exported PDF:

    75.20  93.70  112.20  130.70  149.20  167.70  186.20  204.70  223.05
    spacing: 18.50 18.50 18.50 18.50 18.50 18.50 18.50 18.35

**Every row is exactly as far from the next as the `before` it was given.** Google honours `w:before`
1:1 inside a cell, but because the row is `hRule="atLeast"` the row **grows** and the text keeps the same
place inside it. The displacement therefore lands on every row below, not on the row that carries it -
which is why a per-row fill constant cannot cancel it.

Table B (`before` = 0, `line` varying 11 -> 317 tw) spacings: 18.19, 17.53, 17.53, 17.53, 17.53, 16.50,
16.50. Non-monotonic in `line` - the exact-line box is not a usable lever either.

An earlier ladder with `before + line = 328` constant showed the same shape and the known ruled/unruled
+0.75 pt branch: unruled spacings 18.50/18.50/17.67/17.47..., ruled exactly +0.75 above them.

## 4. What this means for the class

- The fill rule at `DocxWriter.java:7010-7014` is not the lever, in either direction. It is measurable in
  LibreOffice and inert in Google.
- The residual on this document is a **clamp in Google's cell layout above ~140 tw of `before`**, on top of
  the 0.75 pt row ladder already recorded in `FINDINGS/18-displacement-SOLO-TAIL-26NOV-onyx-node.md`.
- The next arm worth a slot: vary `w:trHeight` **and** `w:before` independently on the synthetic ladder and
  fit the clamp's position, instead of fitting dy on a real document. The ladder costs one upload and one
  export per table and answers the question in one render.

## 5. Probes left in the verify folder (ids, not names)

Created this run, left in place rather than deleted (a leftover probe costs nothing; a name query can
match somebody else's file):

    1_DLjd9toDAGVtjLEWpIZ2jsroZPSJGuNwlEUU3dTiNY   relay-18d-probe-bustimetable-2124   (patch C render)
    1c689-BZLI3aNvwddoWhiskyW71kkUCOu7teJgt36KaE   relay-ladder-unruled-2140
    1OwKfOEN28PKXMeO_PQqZlohHcRUL2B-4C2WX6rs3Suk   relay-ladder-ruled-2140
    1azagHcy8Lx9clq6LzNh0N0ojfzky-LLZyk-GxFB1_7Y   relay-ladder2-2150
    1WMHFeBVV-Z10Yxl6e30LVLAcuO_ODOpBZwX-4JLLlZ0   relay-bus-b140-2159
