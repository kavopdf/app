# Agent: regression bisect on `52_one_cm_margin_wide_body` (22 Dec, fixer slot 12:24)

Deployed by the relay as the first of two Explore agents, before the run touched the engine.

**The culprit is `4ea28cc4c`** (11 Dec), `DocxWriter.java` +59/−6, which added `cellUnpaidTw` to the
page-over test. Four independent pieces of evidence: the `RANKING.csv` row steps at that commit and
at no other commit in the 15 Nov → HEAD window; the Google verdict flips at the same commit (refused
→ 40/42, pages 2 → 1); the commit body names the document; and `DEBT-JUSTIFIED.json` records it.

Mechanism: on this page the flow alone fits and flow + unpaid pinned table growth does not, so the
page enters the `autoPage` rewrite, which re-expresses every paragraph as
`w:line="240" w:lineRule="auto"` with `AUTO_LINE_EM * size` removed from `w:before`.

Fix locations it named: `DocxWriter.java:2699` (the term's scope), `:400-401` (the page-first
correction), and `boxTw` at `:371-417`.

**What this run then measured about those three:**
* `boxTw = 240` — fixes the row, breaks 145 documents. Reverted. (Attempt 3.)
* `-Dp2w.autoFirst=0` — identical numbers on the row. Ruled out. (Attempt 4.)
* drop `cellUnpaidTw` — fixes the row, `370_offer_letter` 6.14 → 8.58. A trade, not a fix.
  (Attempt 5, recorded as a lead.)

Also established: `59_shape_anchor` was already failing before `4ea28cc4c`, so that commit accounts
for `18_displacement` only.
