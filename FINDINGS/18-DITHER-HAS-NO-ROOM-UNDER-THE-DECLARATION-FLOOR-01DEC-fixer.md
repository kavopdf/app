# `18_displacement` — the row-pitch dither cannot fire: the declaration floor IS the pitch

**01 Dec 2026 · fixer slot 15:05 IST · engine `4fb03904` (HEAD `7059f34c`) · no file under `app/`
was modified; the corpus was measured in full and the gate passes.**

## What this answers

The 22 Nov finding (`Expl-01-18-DISPLACEMENT-ROW-PITCH-DITHER-25NOV.md`) measured an error-diffused
`w:trHeight` on one document in Google and left "spread the rounding across rows" as the next
attempt, with one row overshooting (target 20, laid 21). The 01 Dec 13:56 run then measured the
ladder itself: `laid = round(declared_pt + 0.875)`, whole points only.

A dither needs to declare **below** the source pitch on some rows — 18.4 pt alternating 18/19 — and
the engine cannot: the declaration floor is the pitch itself.

## The three lines that fix the floor

    DocxWriter.java:6525   int baseLineTw = rowParts > 1 ? naturalLineHere : cellLineHere;
    DocxWriter.java:6531   int rowLineTw = baseLineTw;
    DocxWriter.java:6571   int rowHeightTw = Math.max(rowTwHere, rowLineTw);
    DocxWriter.java:6601   if (pitchBinds && footRoom && rowHeightTw > ROW_RUNG_UNDER_TW) rowHeightTw -= ROW_RUNG_UNDER_TW;

`cellLineHere` is the table's extent divided by its row count — the **average pitch**. For a row the
page drew on one line, `rowParts == 1`, so `rowLineTw` is that average and `rowHeightTw` is
`max(pitch, pitch)`. The only lever left is the flat `ROW_RUNG_UNDER_TW = 10` (0.5 pt) at 6601, and
one constant cannot spread a rounding error.

So a dither would have to lower the **one-line cell's line height** as well, and the engine's own
record says what that costs: `DocxWriter.java:6347-6349` — *"a cell that holds ONE line keeps the
pitch as its line height … changing it moved 42 documents' cell text away from the page."*

That is why the 22 Nov attempt ended with a single row handed a 20 pt target and laid 21: with no
room below, the carried error can only push **up**.

## The measurement this run made (before any change)

Local instrument, `p2w.measure_doc` on the five documents the 25 Nov finding names, on the engine as
it stands at HEAD. `share5` is the share of ink within 5 pt of the source; higher is better.

| document | share5 | problem |
|:--|--:|:--|
| `mobile-bill` | 30.09 | content-present-wholly-displaced |
| `salary-slip-corporate` | 2.45 | content-present-partly-displaced |
| `very-long-single-column-table` | 41.14 | content-present-wholly-displaced |
| `electricity-bill` | 36.78 | content-present-wholly-displaced |
| `324_loan_amortisation_schedule` | 0.00 | none (passes) |

These are the before numbers a dither variant must beat. Nothing was built on top of them this slot.

## What the next attempt should do

Do not start from the dither. Start from the floor: a row may declare below the pitch only if its
text still sits inside the shortened box, and the text position is `cellBeforeTw`/`boxTw` inside the
cell (see `DocxWriter.java:6901-7015`). The change is therefore two-part and must be measured
together: shorten the declaration **and** move the cell's text down by the same amount, so the text
keeps the source baseline while the row's top edge moves up. That is a real change to the cell
placement path, not a constant.

Until that is built, the cheapest honest gain in this class is the other carrier: the spacer
paragraph (`DocxWriter.java:6186-6199`), which the 01 Dec dispatch finding shows is already correct
to 0.02 pt in the ask and therefore cannot be the whole of the error.
