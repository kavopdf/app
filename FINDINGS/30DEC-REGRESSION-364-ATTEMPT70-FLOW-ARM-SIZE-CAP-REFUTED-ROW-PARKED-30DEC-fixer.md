# regression:364_event_ticket attempt 70 — the 9.5 pt ceiling on the FLOW arm fixes LibreOffice and breaks Google; REVERTED, row parked at 5/5 — Stage B snapshot CLEAR

**30 Dec 2026 · fixer slot 02:02 IST · Stage B · attempt 70 REVERTED** · engine back at
`748d29186d4dd1ee` · Google clean 38 of 244 · LO clean 77 · refused 0/0

## What attempt 69 left, and what sub-agent B measured

Attempt 69 landed the hairline-cell arm (size <= 9.5 pt) and took 364's LibreOffice share@5
2.23 -> 1.99 against the 15 Nov baseline 0.25. Sub-agent B found the residual is not a new
construct: it is the LibreOffice baseline cost of the box-exact line box, `0.2*(r_g*size -
lineTw)`, and **96 % of the beyond-5px ink is ONE paragraph — the 20 pt heading "WAREHOUSE SUMMIT
2024", dy -4.70 pt** (the 11 pt ticket number is -2.50 pt; every 6.5-8.5 pt cell/flow line moves
1.5-2.0 pt, inside the 5 px radius). Reproduced with soffice: share@5 1.92 % against RANKING.csv
1.99. Its candidate: the same 9.5 pt ceiling on the FLOW arm `boxExactExactEm()`.

## Attempt 70 — the cap on `boxExactExactEm()`

One line: `if (size > CELLBOX_MAX_PT) return 0f;` in `boxExactExactEm` (the constant already
exists for the cell arm). Engine `a5d9ed91d2a573e6`, 244/244 converted, **13 of 244
`word/document.xml` moved**.

| | |
|---|---|
| LibreOffice (`measure-moved`, all 13) | **WORSE 0, BETTER 4** — 364 1.99→**0.00** (under the 0.25 baseline), 404 0.74→0.00, 311 1.30→0.91, 317 1.21→0.65; SAME 9 |
| Google (`gcheck` release `p2w-att70-flowcap-30dec`, suffix `att70flowcap_30dec`, all 13) | **8 documents LOST checks** — 304 42→41 (`18_displacement`), 317 42→40 (`18_displacement`, `23_line_pitch`), 322 40→38 (`25_invisible_text`, `59_shape_anchor`), 324 45→44 (`25_invisible_text`), 335 46→44 (`25_invisible_text`, `59_shape_anchor`), 392 41→40 (`18_displacement`), 404 45→44 (`47_margins`); 364 itself 38→38 |

**Reverted.** The cap is right for LibreOffice and wrong for Google: the large-type flow
paragraphs are where the box-exact arm buys Google its advance (304 and 317 were made CLEAN by
attempt 65 at 5.8-9.0 pt and lose checks when their larger paragraphs fall out of the arm). A
LibreOffice gain is not a reason to keep a change that loses Google checks (OWNERSHIP 4t).

## Result

Engine back at `748d29186d4dd1ee`, stores and the corpus restored to the attempt-69 state.
`regression:364_event_ticket` reached **5 of 5 attempts** and is PARKED — the last frozen row of
the 07 Dec snapshot. `snapshot.py`: **68 frozen, 0 still open, CLEAR** — Stage B is done and
Stage C (the deferred 112 rows) is open.

The row does not close by a fix: its LibreOffice share@5 is 1.99 against a 0.25 baseline and the
one measured lever that fixes it costs 8 documents a Google check.
