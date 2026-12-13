# Agent: Band-gap branch brief (id: Band-gap branch brief)

**13 Dec 2026, relay slot.** Deployed as one of the two required agents.

The band-gap arm the brief still lists as "not landed" (`origin/fixer/page-count-band-gap-13dec`,
commit `385942a7d`) **is already on `main`** as `shaveBandGap` — `cb833d054`, `DocxWriter.java` line
1097, guarded at line 2303 by `autoTw <= pageBudgetTw && ctx.cellGrowPinnedTw * 4 >= cellGrowTw`,
plus "not a replacement" (`if (gaveTw == 0) gaveTw = shaveLastGap(...)`). It is what took Google
refusals 20 → 16. The branch form (largest of the last three `w:before`, `bestVal >= wantTw`) differs
from the landed form (first top-level `w:before` after the last `</w:tbl>`); the landed one is the one
that cleared `320`, `341`, `360`, `390` to 1 page and left `25_signature_block_underscores_txtpos`
and `301_lab_report_panel` byte-identical.

Consequence for the next run: **do not re-open the band-gap arm.** It landed. The remaining two
(`bus-timetable-station-left-times-right` gap 414 vs debt 6303, `price-list-right-aligned-amounts`
1898 vs 7448) cannot pay by construction.
