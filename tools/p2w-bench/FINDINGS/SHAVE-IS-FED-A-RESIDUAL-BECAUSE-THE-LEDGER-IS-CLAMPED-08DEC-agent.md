# The shave is fed a residual because the ledger is clamped at the budget

08 Dec 2026 · agent · code-verified, matches the Google measurements

## The bug, in one line

`DocxWriter.fitPage`, path 2, line 768:

```java
if (room >= ascent) {
    ctx.flowTw = ctx.budgetTw;   // <-- the ledger is CLAMPED here
    ctx.fitted++;
    return new int[]{0, room};
}
```

`ctx.flowTw` is the running total the page has spent. When a line does not fit, this path
**sets the ledger equal to the budget** instead of recording what the line actually needed.
Everything downstream then believes the page ended exactly on the paper.

## Why that matters for the fix

The shave is fed `over = seenTw - seenLimit`, where `seenTw = max(writtenTw, ctx.flowTw)`.
With the ledger clamped, `ctx.flowTw` can never exceed `budgetTw`, so `over` can only ever be
the small residue the squeeze could not give up — not the real overflow.

Measured on `16_right_aligned_amounts_txtpos` with `-Dp2w.debugFlow=1`:

```
FLOW page=1 flowTw=16836 budgetTw=16836 overTw=0 needTw=16836 writtenTw=15159
SHAVE over=96 left=0
```

`overTw=0` and `over=96` twips (4.8 pt). The same page in Google is over by roughly
**838 twips (41.9 pt)** — Google's page 1 ends at 563.46 while the footer, needing 320.25 pt
of `w:before`, cannot fit in the 278 pt that is left. The shave was handed 4.8 pt to
recover and the page needed 42 pt, so it recovered almost nothing and Google broke the page
exactly as before.

The same clamp is why `overTw` reads 0 on every document: a capped ledger reports "exactly
full", which is indistinguishable from "fits" for everything downstream.

## The correction this implies

Path 2 must record the true cost of the line it could not fit, not the budget:

- `ctx.flowTw` should be advanced by the full `beforeTw + chargeLine` for a line that had to
  be shortened, so the page's ledger reports how far past the paper it really is; the line's
  *written* height is still `room`, so nothing about the output changes.
- `overTw` then becomes the real overflow, the shave is handed the real number, and
  `shaveToFit` has enough to recover.

This is the difference between a fix that detects and a fix that corrects. Commit
`1893242da` detects — it makes the ledger the reader's — but the clamp discards the size of
the error before the shave can act on it.

## Verified context

- `19_hanging_indent_txtpos` and `315_gazette_notification` do come out correct in Google
  with the current build: 1 page each, real Drive round-trip.
- `16_right_aligned_amounts_txtpos` and `17_three_column_widths_txtpos` are still 2 pages,
  and both put only the footer on page 2 (79 and 88 characters).
- On 16 the drift is +106.72 pt by "Closing balance" and +124.62 pt by "Prepared by"; the
  table above them declares 13 rows of 19.0 pt each.
- On 17 there are no tables, so the table is not the only residue.

Refuted, do not retry: font-size inflation. The sizes match exactly in both renderers and
the 11.0 pt spans in Google's export are the zero-width spaces written for `w:tab`.
