# Agent 18_dHalfpair-02 - the half-pair, no-fill-back variant, built and refuted

Deployed 01 Dec 00:31 UTC (06:01 IST) by the 05:29 IST fixer run. general-purpose angle. **Landed.**

Question: build and measure a variant of the row-pitch patch that is correct in BOTH Google and
LibreOffice, and report whether `regress.py --check` passes it.

The full measurement is in
`FINDINGS/18D-ROW-PITCH-NO-DECLARATION-SATISFIES-BOTH-RENDERERS-01DEC.md`. This file exists so the next
run can find that work by the agent's id.

Built: `PATCHES/ROW-BORDER-PAIR-HALFPAIR-01DEC.patch` (104 lines, `DocxWriter.java`, applies clean to
HEAD). Saved, **not applied**. Result: 3 worse, 0 better, 3 unchanged over six documents - 324 0.00 -> 4.81,
341 0.00 -> 6.92, 306 1.11 -> 1.74. On 303 it is 3x better than the 30NOV patch and no better than HEAD.

Why it cannot work: LibreOffice charges half the border pair only when the cell content binds and nothing
when the `w:trHeight` floor binds; Google charges the full pair always. With `M = max(trHeight, content)`
the two differ by at least half a pair per row whatever the engine writes. **No `w:trHeight` value
satisfies both renderers.** The line is closed; the open lead is a borderless row plus a drawn rule.
