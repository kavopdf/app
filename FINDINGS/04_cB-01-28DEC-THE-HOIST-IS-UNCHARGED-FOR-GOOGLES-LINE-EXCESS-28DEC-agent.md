# 04_cB-01 - what charge does the hoist page-fit rule not see?

**28 Dec 2026 · sub-agent 04_cB-01 · read-only, from DocxWriter.java writePage**

1. **Charges the rule (`writtenTw + ctx.googleExtraTw > pageBudgetTw`) does not see:**
   `cellGrowPinnedTw` (decl :2248; tested :2789-2790, :2904, :3188-3229), `cellGrowTw` (:2236;
   :2932, :3031), `pageInkBottomPt` (:2269; :9563, :3189), `pageRuledRowCount` (:2293; :9561,
   15 tw/row), `fitReserveTw` (:3460, default 96, tested :3531), the auto rewrite (:2837) and the
   squeeze ladder (:3360).
2. **No criterion in the file separates the three.** 331_pid_diagram: 11532+300 = 11832 of 11904
   (72 tw slack - only the 96-tw reserve refuses it). eq-matrix-05: 15777 of 16836 (1059 slack -
   only the pinned term crosses, and that same term also crosses on 323_credit_card, killing the
   one gain). `GOOGLE_UNDERCOUNT_TW` 1531 fires on all three. What would settle it: the number of
   hoisted lines per page x `googleLineExcessTw`.
3. **The gap: a hoisted line is never charged Google's line excess.** `flowFromBox` (:7198) never
   calls `googleLineExcessTw`; the only two charge sites are `flowRow` (:6507) and the field row
   (:7553), and `flowRow` with one column delegates to `flowFromBox` (:6278-6280). A hoisted line
   enters `writtenTw` via `spacingTw` and adds **zero** to `googleExtraTw` - at 10 pt that is
   (11.8 - 0.6485) x 20 = 223 twips a line, three times 331's slack.

**Measured after this answer (fixer, v3):** `if (!ctx.autoPage && ctx.inHoist)
ctx.googleExtraTw += googleLineExcessTw(b.size)` was added; the two refusals disappeared
(331_pid_diagram and eq-matrix-05 no longer move at all), and the gain on 323 survived
(36/47 -> 42/47). Confirmed.
