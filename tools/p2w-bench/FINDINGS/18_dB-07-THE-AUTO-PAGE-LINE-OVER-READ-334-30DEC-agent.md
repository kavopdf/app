# 18_dB-07 — the auto-page line over-read: where 334_patent_document's ~80 pt of phantom page height comes from

Sub-agent B, 30 Dec 2026. Read-only in the repo; instrumented a COPY of DocxWriter.java in its own
clone. Measured attempt 74 in the parent run (reverted).

**Question.** Where does the ~80 pt page-ledger over-charge above the paragraph `Dated this 18th day
of March 2024.` in 334_patent_document come from?

**Answer.** Not `flowTw` vs `flowY` and not `fitPage`: the ledger is self-consistent (the measuring
pass tracks flowY to the twip). The over-charge is in the writer's own page sum (`spacingTw`): it
reads `w:line="240"` as 240 twips whatever `lineRule` says, but under `lineRule="auto"` the reader
lays the face's own line box. Every line on this page is 6-8 pt, so the model charges 240 twips for
a box of 146-207.

Numbers, page 1 of 334_patent_document at HEAD `f8b09a5`:

```
BUDGET   written=15647 flow=15647 extra=4937 pinned=0 cellGrow=0 budget=16836
AUTOPAGE exact=15647 google=20584 extra=4937 budget=16836 auto=17268
FLOW     page=1 flowTw=15209 budgetTw=16836 overTw=-1627 needTw=15647 writtenTw=16436 overheadTw=0 f=0.97146136
```

- The rewrite fires at `DocxWriter.java:3200` and writes `w:line="240" w:lineRule="auto"`
  (`spacing()` :734/:741, `AUTO_LINE_EM` = 1.15 at :322).
- `int autoTw = spacingTw(pg)` (:3238; `spacingTw` :1115, charge :1140) measures the rewritten page
  1621 twips (81.05 pt) taller than the exact page: 15647 -> 17268.
- 17268 exceeds the 16836 budget by 432 twips (21.6 pt), so the squeeze ladder (:3722, `f` :3750)
  re-lays the sheet at f = 0.97146136.
- At the paragraph: flowBefore 499.53 -> 485.68 and the gap 5644 -> 5483; flowAfter 760.35 against
  y = 781.89; Google measured -25.93 pt.

The per-line over-read is exactly `240 - round(1.15*size*20)` (8 pt->56, 7 pt->79, 6 pt->102 twips);
above that paragraph it is 1542 twips = 77.1 pt.

**General?** As a defect yes (any auto-rewritten page with type below ~10.4 pt; the engine already
computes this charge in `loAutoDeficitOfParagraph` :1329 but clamps it positive at :1375). As a
cause, rarely: of the 50 solo-18 documents 46 are auto-rewritten, 15 carry a positive over-read, and
only 2 have it large enough to trip the ladder — 334_patent_document (f=0.97146) and
report-2col-table-spanning-both-columns (f=0.98606, worst_dy 5.09 pt).

**The patch measured in the parent run (attempt 74, reverted).** `pageSpacingTw(pg, ctx.autoPage)` =
`spacingTw(pg) - autoLineOverTw(pg)` at the ten `spacingTw(pg)` call sites; `autoLineOverTw` sums
`max(0, line - round(line/240*em*size*20))` per top-level auto paragraph with a measured face.
35 of 244 documents moved. Google: 3 NEW page-count refusals (300_prescription_rx, 332_bom_on_drawing,
52_one_cm_margin_wide_body), 334 lost 59_shape_anchor, 382 lost 59_shape_anchor; gains on 350,
academic-paper-ieee-2col-abstract, journal-2col-with-footnotes, table-inside-two-column-page. 0 CLEAN.
The margin scope on the corrected sum does not separate the refusals (300 94.5% vs 334 94.5%).
