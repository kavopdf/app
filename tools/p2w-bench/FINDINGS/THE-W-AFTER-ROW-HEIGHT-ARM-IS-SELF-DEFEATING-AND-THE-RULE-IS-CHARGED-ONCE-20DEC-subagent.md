# The `w:after` row-height arm is self-defeating against the file's own measurement — priced, not built

**20 Dec 2026 · sub-agent B of the fixer run that claimed 03:02 IST · engine in tree `76ea28c21e01ef34`**

Read-only: `DocxWriter.java` (11,343 lines) and
`FINDINGS/GOOGLE-CHARGES-0.75PT-PER-RULED-TABLE-ROW-AND-IGNORES-EVERY-ROW-HEIGHT-KNOB-20DEC-fixer.md`.

## The correction it produced, which outranks its own proposal

The finding this run wrote says the engine writes the row "a rule short, **in both** `w:trHeight` and
the cell's `w:line`". **That is stale, and the file says so itself.** The live code is:

```java
9576|            int contentTwHere = rowTwHere > 0 && ruleTwHere > 0
9577|                    ? Math.max(1, rowTwHere - ruleTwHere) : rowTwHere;
9676|            boolean pitchBinds = rowLineTw <= rowTwHere;
9677|            int rowHeightTw = Math.max(rowTwHere, rowLineTw);
```

`ruleTwHere` is subtracted from the **cell's line only**. `rowHeightTw` is `max(rowTwHere,
rowLineTw)` — the pitch, un-reduced. The comment at 9390-9392 is superseded by 9563-9574, which
states the opposite ("Subtracting from `w:trHeight` instead was measured and is wrong").

So the engine charges the rule **once**, in `w:line`, and declares `w:trHeight` as the full pitch.
LibreOffice then lays `max(pitch, content)` = pitch = the source's row pitch. Google lays pitch + 0.75
because the row carries a rule. The asymmetry is real; the sentence describing it was not.

## Why the arm cannot land

The proposal was to carry the pitch in the cell paragraph's `w:after` so LibreOffice's content equals
the pitch. The file has already measured that:

```java
9372|//   trHeight 880 + cell line 880 + sz 16 (2 pt)   -> 46.0 pt rows  (the engine's form)
9373|//   trHeight 840 + cell line 840 + sz 16          -> 44.0 pt rows
```

If content equals the pitch, the renderer lays `max(trHeight, content + rule) = pitch + rule` — 46.0 pt
again, on every ruled row, in LibreOffice, which is exactly the defect 9354-9388 exists to prevent.
Only today's form (`trHeight = pitch`, `content = pitch − rule`) lands 44.0.

A second blocker: the auto branch also hardcodes `w:after="0"` (374-375), so the property would be
silently inert under `LINE_MODE == 2`.

## What a change there would disturb

* `int roomTwHere = rowHeightTw;` (10152) and `capTw` (10166-10168) — a reduced `rowHeightTw` lowers
  the clamp, so cells that were clamped now clamp harder and move up, breaking "the baseline stays put".
* `lastRowHeightTw = rowHeightTw;` (10571) → `rowBottomPt` (10652-10653) → `ctx.flowY` (10685-10686) —
  the flow after the table moves up one rule per table.
* `writtenRowsTw += Math.max(0, Math.max(pitchTwHere, Math.max(rowTwHere, rowLineTw) + ruleTwHere));`
  (9810-9811), charged at 10612-10615 — it reads `rowTwHere`, not `rowHeightTw`, so under the arm the
  page model would under-measure by one rule per row and the fitter would let the page overrun.
* `spacingTw` reads `w:trHeight` (741-743) and `w:before`/`w:line` (735-740) but never `w:after` — the
  written-page height would lose a rule per row and gain nothing.

## Verdict

One file, five hunks, and **self-defeating**. The third shape the finding named is closed by the
file's own earlier measurement, not by a new one. What survives from it is the correction: the engine
does **not** double-charge the rule, so the 0.75 pt Google adds is a charge on top of a correct
LibreOffice model, and no arithmetic inside `DocxWriter` can make one attribute satisfy both.

Whether Google charges `w:after` at all is **not determinable from this file**.
