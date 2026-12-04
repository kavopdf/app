# Bounded cumulative row excess — the change, and the two facts I could not settle
`bounded-row-excess.patch`: 3 hunks, +108/−0, `DocxWriter.java` only. `git apply --check` passes against a clean copy; the patched file parses as Java (`javalang`; no `javac` here). Lines below
are the PATCHED file. Changed: **58–92** constants (`ROW_EXCESS_BOUND_TW` = 30 tw = 1.5 pt, the
finding's threshold; `ROW_EXCESS_MIN_ROWS` = 8; `ROW_EXCESS_LAYOUT_GAIN` = 1.5;
`ROW_EXCESS_BOUNDED` from `-Dp2w.rowbound`, **default off**); **6490–6500** per-table state
(`rowExcessArmed`, `rowExcessTw`, `prevRowHeightTw`); **6691–6752** the charge, after
`rowHeightTw` is final (after the `paraContentTw` floor, 6688) and after the existing rung guard.
The rule is the finding's, not a redesign: accumulate excess over the page's own row edges
(`rowEdge[r+1] − rowEdge[r]`, present at this site); when the row is the TALL member of an
alternating pair and the accumulation has crossed the bound, charge one rung (`ROW_RUNG_UNDER_TW`,
never below that row's own page pitch: 370 → 360, which the finding measures as byte-identical to
the hand arm's 365 — 355/360/365 lay alike, 370 is the rung above).
## Blocking facts (read before believing it)
1. **The writer emits `atLeast` on every content table** (orig. 6685–6689, only when
   `rowTwHere > 0`). The only `exact` emit is 2296–2301, the multi-column layout path (columns
   written as rows), which has no `t.rowEdge`, no per-row declared pitch and no alternating pair.
   **Guard 1 as stated is unsatisfiable at the only site that has the alternation.** I did not
   flip rows to `exact` to satisfy it: `exact` pins the height, and on a row whose content
   exceeds its declaration that clips text (the file warns of this at 6941–6944).
2. **The declaration is a floor for every row the rule could charge.** `rowHeightTw =
   max(rowTwHere, rowLineTw)` (6571) ⇒ declared > own pitch ⇔ content > pitch ⇒ `w:trHeight` is a
   floor the content already exceeds ⇒ lowering it moves nothing in Word or LibreOffice
   (6413, 6563–6565). The hand arm worked because Google lays the declaration: the patch is
   **inert in Word/LO by construction**, its effect Google-only.
3. **The excess is not computable from the declarations.** On the measured document the
   declaration-space excess is NEGATIVE: 16×(350−368) + 10×(370−368) = −268 tw (−13.4 pt), while
   the render's excess over the 10 tall rows is +5.8 pt. The finding's arithmetic does not
   reconcile either (350 tw is 17.50 pt, 0.9 pt under 18.40, not 0.02 pt — 0.02 is the distance
   below its own declaration). So the threshold cannot be calibrated from it:
   `ROW_EXCESS_LAYOUT_GAIN` (1.5, from the file's mobile-bill note, 6557–6561) is a knob, and this
   document implies ~5.8, so with 1.5 the rule fires far later than arm B did. **Off by default.**
## Guards: verified vs assumed
* **Pitch at the emit site** — VERIFIED (`exactRows` 6359, `rowEdge` 6463–6466); it is the row's
  own edge difference, no invented variable. **≥ 8 rows** — VERIFIED: `t.rows.size() >= 8`.
* **vMerge continuation** — VERIFIED: `vMergeContinues(t, r, q)` (5998) is pure in `t`, so it is
  askable before the `w:trHeight` is written; any continuing cell skips the charge.
* **Header rows** — VERIFIED VACUOUS: the writer never emits `w:tblHeader` (grep: no hit), so the
  guard cannot fire; I skip `r == 0` anyway.
* **Height from content, not a declared `trHeight`** — PARTLY VERIFIED: excluded via `t.recut`,
  `paraContentTw > 0`, `rowCapTw >= 0` (row cut at the paper edge), `footRoom` (5 pt clearance;
  shortening a foot-set row cost 46_text_crossing_rule 0→2, measured).
* **`alternates`** — APPROXIMATED: the step from the row above, not the global A,B,A,B pattern
  across 8 rows (that needs a pre-pass). Stated, not hidden.
* **`hRule == exact`** — NOT SATISFIED; substituted by "declared above its own page pitch" — the
  assumption I would most want checked.
## Composition, and the no-op
A row-pitch guard already exists: 6555–6601 (`ROW_RUNG_UNDER_TW`, applied at 6601 when
`pitchBinds && footRoom`) — a **uniform** −10 tw on every pitch-bound row, structurally the arm
this finding refuted (28 → 64). Mine runs AFTER it, is fed the final written height, and requires
`tallRow` (declared > own pitch), the exact complement of `pitchBinds`, so a row the rung guard
charged can never be charged again here; no row takes two rungs and `writtenRowsTw` (6606) is
untouched, so pagination cannot move. `rowExcessArmed = ROW_EXCESS_BOUNDED && exactRows &&
t.rows.size() >= 8`: unset `-Dp2w.rowbound` ⇒ the block is dead, output byte-identical. Enabled it
still cannot fire on a whitespace-pass table (`exactRows` false), < 8 rows, an evenly declared
table (`alternates` false), rows at or under their own pitch (`tallRow` false), a merged/cut row.
## Risk not settleable without a corpus
The gain (fact 3) and hence the firing schedule; whether Google honours a lowered `atLeast`
declaration on these rows (the caveat file says it should not, the measured arm says it did); and
whether a 0.5 pt charge on a content-bound row can clip (`footRoom` certifies only 5 pt). Nothing
here was rendered, so none of it is measured.
