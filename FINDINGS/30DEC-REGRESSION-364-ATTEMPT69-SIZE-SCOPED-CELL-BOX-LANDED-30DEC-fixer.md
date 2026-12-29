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

## Two sub-agents deployed this run (and what each found)

**A — the 59_shape_anchor scope discriminator** (question: is there a computable structural
predicate that separates the two documents the arm breaks from the ten it gains?).
Measured all 12 documents (plus the 5 other documents attempt 68 moved) against the source PDFs
with PyMuPDF. **Verdict: NO structural predicate separates them.** "The page drew a rectangle
around the cell text" is true for 402 (10/10) and 404 (30/30) *and* for the gainers (306 72/72,
311 58/60, 322 65/65, 324 1476/1476, 372 63/63, 383 32/32, 393 20/20, 364 12/12). Row height ÷
pitch: 402 4.38 but 404 1.51 against 372 1.53, 311 1.47, 324 1.44. Per-cell rect vs row band: 404
is 81 per-cell rects and 402 is 6 row-band rects, i.e. the two losers are not the same construct
geometrically. Text position inside the box: 402 0.18, 404 0.55, gainers 0.55-0.57. The only
quantities that separate are the type size and its affine images (pitch, Δ = r_g*size - lineTw),
which is what the cap already uses; Δ is affine in size, so the 3.0 pt tolerance cuts at ~10 pt
for DejaVuSans (r_g 1.215) — the measured cut lies between 9.5 pt (safe) and 11 pt (breaks).
Evidence: /scratch/output/59_shape_anchor_cell_measure.csv.

**B — the residual LibreOffice share@5 on 364_event_ticket** (question: what would bring it back
to the 15 Nov baseline 0.25?). The residual is not a new construct: it is the LibreOffice baseline
cost of the box-exact line box, 0.2*(r_g*size - lineTw), and **96 % of the beyond-5px ink is ONE
paragraph — the 20 pt heading "WAREHOUSE SUMMIT 2024" (dy -4.70 pt)**; the 11 pt ticket number is
-2.50 pt and every 6.5-8.5 pt cell/flow line moves only 1.5-2.0 pt (inside the 5 px radius).
Reproduced with soffice: share@5 1.92 % vs RANKING.csv 1.99. Candidate for attempt 70: the same
9.5 pt ceiling on the FLOW arm `boxExactExactEm()` (the cap is already a constant in the file);
measured on this document share@5 1.92 -> 0.00, max 4.80 -> 1.92 pt. All of attempt 65's Google
gains are at 5.8-9.0 pt, so a 9.5 pt cap loses none of them — but the Google leg is unmeasured
(23_line_pitch on 364 must be re-checked: 38/42 must not fall back to 37/42).
