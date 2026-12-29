# regression:364_event_ticket attempt 68 — the hairline scope works (46→17 documents, 7→2 LO worse, 10 Google gains); two documents lose 59_shape_anchor

**30 Dec 2026 · fixer slot 00:52 IST · Stage B · attempt 68 REVERTED** · engine back at
`f3f2ab4802b352ad` · Google clean 38 of 244 · LO 77 · refused 0/0

## What attempt 67 proved wrong

Attempt 67 (box-exact exact construct at both table-cell call sites, unscoped) moved 46 documents:
Google gained `23_line_pitch` on 4 of 10 probed, LibreOffice share@5 got worse on 7. Four of the
seven (326, 340, 365, 370) were 0.05 pt nudges on cells whose `w:line` was already within 5 tw of
`r_g*size`, and gained nothing in Google; two (311, 322) gained a check.

## Attempt 68 — HAIRLINE scope + pitch cap

`boxExactCellEm(face, size, beforeTw, lineTw)`:

* fires only where `w:line <= 0.5 * r_g*size` — the pitch-in-`w:before` hairline cells
  (`190/10` on 364, `227/10` on 311, `201/11` on 322);
* where the pitch is SMALLER than the box (364's last row: `188+12 = 200` tw against 8.5 pt
  DejaVuSans 206.8 tw) the box IS the pitch, `before' = 0`, so the advance grows by the 0.34 pt
  the page never had instead of the 9.75 pt Google was charging.

Engine `f0184efe5deb3cae`, 244/244 converted, **17 of 244 `word/document.xml` moved** (was 46).

| | |
|---|---|
| Google (`gcheck`, release `p2w-att68-hairline-30dec`, suffix `att68hair30dec`, all 17) | **10 documents gain `23_line_pitch`** — 306 45→46, 311 42→43, 322 38→40 (+`59_shape_anchor`), 324 44→45, 360 38→39, 364 37→38, 372 44→45, 383 41→42, 393 45→46, 401 36→37; 364 med_dy 46.9→**13.3**, 324 98.8→23.4, 383 73.4→36.7 |
| | **2 LOST `59_shape_anchor`** — `402_calendar_month_grid` 46/47→45/47, `404_sudoku_grid` 45/47→44/47 |
| LibreOffice (`measure-moved`, all 17) | WORSE 2 (311 0.88→1.30, 322 0.00→1.69), BETTER 3 (360 52.24→50.94, 364 2.23→1.99, 374 5.47→4.08), SAME 12 |

## Why it is reverted

A document that fails MORE of Google's checks is a regression whatever LibreOffice says, and 402 and
404 each lost `59_shape_anchor`. The two LibreOffice regressions (311, 322) would have been ALLOWED
by the gate — Google improved on both (42→43 and 38→40) — so the only blocker left is the
`59_shape_anchor` loss on 402/404.

Both are documents with many page-anchored shapes (402: 48 anchors, 404: 81, 364: 44, 322: 77) all
`relativeFrom="page"`, so the loss is not the anchor moving with its paragraph — the text under the
shapes moved (402 med_dy 9.1→7.1, 404 71.9→27.6) and the check's shape-to-text pairing changed.

Reverted to `f3f2ab4802b352ad`: 244/244 reconverted, 0 of 244 bytes differ from HEAD, the 17 Google
and LO records restored, `gverify.py --report` 38 clean / 0 refused.

## What the row has left

Attempt 3 of 5. Attempt 68 is the closest the row has been: the hairline scope cuts the blast
radius to 17 documents and the LibreOffice cost to 2 documents the gate would allow, and 10
documents gain a check. The one thing between it and a landing is `59_shape_anchor` on
`402_calendar_month_grid` and `404_sudoku_grid` — the next attempt should read what that check
compares (shape anchor vs the text run it was drawn beside) before re-trying the scope.
