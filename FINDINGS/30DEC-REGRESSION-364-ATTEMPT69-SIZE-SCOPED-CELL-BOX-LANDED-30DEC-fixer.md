# regression:364_event_ticket attempt 69 — the hairline cell box arm, scoped to cells <= 9.5 pt: LANDED

**30 Dec 2026 · fixer slot 02:02 IST · Stage B · attempt 69 KEPT** · engine `748d29186d4dd1ee`
(was `f3f2ab4802b352ad`) · Google clean 38 of 244 · LO clean 77 · refused 0/0 · regress.py --check PASS

## What attempt 68 left

Attempt 68 (hairline cell box-exact arm + pitch cap) moved 17 of 244 `word/document.xml`, gained
`23_line_pitch` on 10 documents in Google and lost a check on none — except TWO documents LOST
`59_shape_anchor`: `402_calendar_month_grid` 46/47 -> 45/47 and `404_sudoku_grid` 45/47 -> 44/47.
Both are grids whose every cell is a drawn rectangle holding one label; 59 compares the text's
offset INSIDE that rectangle and the construct moves the first line up by `r_g*size - lineTw`
(12.7 pt at 402's 11 pt, 21.2 pt at 404's 18 pt), past the check's 3.0 pt `ANCHOR_TOL_PT`.

## Attempt 69 — the same arm, size-scoped

`boxExactCellEm(face, size, beforeTw, lineTw)` in `DocxWriter` adds one guard to the attempt 68
rule (`w:line <= 0.5*r_g*size`, pitch cap where pitch < box): **size <= 9.5 pt** (`CELLBOX_MAX_PT`).
Nothing in the docx model says "this cell is a drawn shape", and the type size is the one
structural quantity that separates the two documents 59 breaks (11 pt, 18 pt) from the ten that
gain (5.5-9.5 pt). It is an empirical scope and is recorded as one — the next run should look for
the real discriminator.

Engine `748d29186d4dd1ee`, 244/244 converted, **15 of 244 `word/document.xml` moved**
(402 and 404 untouched; 300/302/335/363 are moved but gain nothing).

| | |
|---|---|
| Google (`gcheck`, release `p2w-att69-size9-30dec`, suffix `att69size9_30dec`, all 15) | **0 lost, 10 gain `23_line_pitch`** — 306 45→46, 311 42→43, 322 38→40 (+`59_shape_anchor`), 324 44→45, 360 38→39, 364 37→38, 372 44→45, 383 41→42, 393 45→46, 401 36→37 |
| LibreOffice (`measure-moved`, all 15) | WORSE 2 (311 0.88→1.30, 322 0.00→1.69 — 322 is already frozen at 7.04), BETTER 3 (360 52.24→50.94, 364 2.23→1.99, 374 5.47→4.08), SAME 10 |

## Landing

* `corpus-changed.py --record` → 15 changed
* `grestamp.py --prove` (HEAD out rebuilt) → 229 unchanged / 15 changed; both stores restamped
  (gverify-lo 229 + 15 already there; gverify 23 rows carried, no verdict changed)
* table re-measured on the tree engine: `measure-parallel.py -j3` × 3 passes, 243 of 243,
  `rank.py` + `gate.py` published RANKING.csv / STATE.json / CENSUS
* `DEBT-JUSTIFIED.json`: `311_fir_police_form` 0.88 → 1.30 justified (Google improved on it:
  42→43, `23_line_pitch` PASS); `--freeze-debt` froze 174, unchanged count
* `regress.py --check` PASS ("1 LibreOffice regression allowed — Google improved on the same
  document": 322), `txt-gate/regress-txt-gate.sh` PASS, `selfcheck.py` 221 tools, 0 broken

## What this does NOT close

`regression:364_event_ticket` is still in the live queue (Google 37→38 of 42; LibreOffice share@5
2.23→1.99 against the 15 Nov 0.25). The row has one attempt left (4 of 5 used). Google clean count
is unchanged at 38 of 244 — this lands 10 check gains, not a new clean document.

