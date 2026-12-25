# 25 Dec — textB-01 (sub-agent B): what is the one next unrefuted arm for `defect-group-big:text-position`?

Read-only, HEAD `216cbd458`. Answer: the per-face auto line box WITH the page-sum term — the
prerequisite attempt 6 named and no attempt has built.

* The 8 recorded attempts: (1) mixed laying rungs on a content-bound table row; (2) reading only,
  1.1328 em on Courier New; (3) declaration dither on a trHeight grid; (4) `-Dp2w.noautopage`;
  (5) global `autoEm 1.20` (clears 310/313/321, loses 20 clean); (6) per-face table at all four
  spacing() sites (`DejaVuSerif=1.20`: 3 gained, 1 lost, 5 refusals); (7) downward `autoEm 1.12`
  (28 -> 13 clean); (8) per-face table at the flow sites only (0 of 244 moved).
* The live item is the 20 Dec reading (`20DEC-THE-PER-LINE-PITCH-ERROR-IS-THE-FACES-OWN-TYPO-BOX`):
  the box is the face's typo box — DejaVu Serif 1.2002, Courier New 1.1328, Arial 1.1499 (the
  tree's 1.15).
* Attempt 6's own note says what is missing: "the rewrite abandons because its own page sum is taken
  from `AUTO_LINE_EM`; the sum has to be taken with the same per-face constant it was written with".
  `autoTw = spacingTw(pg)` at `DocxWriter.java:2787`; the abandon test is at `:2948`.
* Refuted and not to re-spend: a global constant; a per-paragraph guard; the pitch in `w:before`;
  `SPACER_SPEND_FRAC`; `w:after` row height; the staircase/dither rungs; the per-face table at the
  flow sites; the auto rewrite as the drift's cause.

Acted on this run as `defect-group-big:text-position` attempt 9 (built, measured in Google on all
30 moved documents, 3 gained and 1 lost clean, reverted).
