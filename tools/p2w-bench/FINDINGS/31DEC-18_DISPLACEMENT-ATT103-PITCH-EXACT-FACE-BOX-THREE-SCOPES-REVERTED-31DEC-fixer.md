# 18_displacement, attempt 103 (31 Dec 2026) — the pitch-exact face box, three document scopes: Google clean 45 -> 46, reverted on one LibreOffice pixel row

**One line.** Attempt 102's pitch-exact face box, scoped by (1) tallest source run <= 18 pt, (2) no
page shaved to fit, (3) at most one table row, reaches **Google clean 45 -> 46** with no Google check
or fidelity loss anywhere - and is refused by `regress.py --check` on one LibreOffice pixel row:
`39_small_caps_letter_spacing` share5 57.37 -> 59.03. Reverted.

## The change (reverted)

`DocxWriter.flowFromBox`, after `beforeTw = fit[0]; lineTw = fit[1];`:

```java
final boolean pitchExact = pitch > 0f
        && Math.abs((long) beforeTw + lineTw - Math.round(pitch * TWIPS_PER_PT)) <= 2L;
```
and the spacing call passes the face box where `ctx.inColumn || (pitchExact && facePitchDocOk)`.

Document scope (`write()`), all three conditions:

1. `tallestRunPt(result) <= WIDE_MAX_PT` (18 pt) - 70_magazine_drop_cap_photo_caption is 34 pt,
   61_two_col_abstract_spanning is 13 pt.
2. `ctx.shaveTw == 0` on the HEAD pass and on the arm pass (new `Ctx.shaveTw`, counted at
   `shaveToFit`, `shaveEvenly`, `shaveLastGap`/`shaveFootRow`) - the arm must not push a page into
   the shave-to-fit.
3. `tableRowCount(result) <= 1` - 1 is a single-row layout band; more is a ruled table.

## Measurement, one scope at a time (244/244 converted each time; every moved document in Google)

| scope | moved | outcome | gate |
|---|---:|---|---|
| 1 (18 pt) | 62 | 61 CLEAN 41/42 -> 42/42; 70 stays 42/42; balance-sheet-and-profit-loss 46/47 -> 45/47 (`44_header_footer`: its page-1 foot row `w:before` 530 -> 3353 tw through the shave) | REFUSED |
| 1+2 (no shave) | 19 | balance-sheet back to 46/47; 68_journal_wide_table_spanning loses fidelity (runs out 59 -> 60, worst 55.90 -> 56.30 pt) | REFUSED |
| 1+2+3 (<= 1 table row) | 11 | 61 CLEAN, no Google check or fidelity loss, **Google clean 45 -> 46**; LO table re-scored 243/243 on engine 3bd8fc3cd7889061: 39_small_caps_letter_spacing DEEPENED 57.37 -> 59.03 | REFUSED |

Engines: 8e44974314156f5a (scope 1), 483451500456c883 (scope 2), 3bd8fc3cd7889061 (scope 3).
Releases: p2w-att103-pitchexact18-31dec, p2w-att103c-shavescope-31dec, p2w-att103d-tablescope-31dec.

## What it proves

* The 18 pt document cap does what attempt 102's finding predicted: 70 (34 pt drop cap) is excluded,
  61 (13 pt) is kept, and 61 becomes CLEAN.
* A document whose page is shaved to fit is not this arm's subject: balance-sheet-and-profit-loss
  loses `44_header_footer` only through its shave (530 -> 3353 tw on the foot row).
* A ruled table (more than one row) is not this arm's subject: 68_journal_wide_table_spanning loses
  fidelity (59 -> 60 runs out, worst 55.90 -> 56.30 pt).
* What is left is one LibreOffice pixel row: 39_small_caps_letter_spacing (max w:sz 15.0, tr=1, no
  shave) against 61 (13.0, tr=1, no shave). No principled docx-visible feature separates them; do
  not fit a fourth threshold to one document.

## Numbers left

Google clean **45 of 244**, LibreOffice **79 of 244**, refused **0 / 0**, .txt 243 of 244; engine
back at 7e2fef3ec862abd5; `regress.py --check` PASS.
