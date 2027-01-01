# 18_displacement — 334_patent_document: the residue is the SQUEEZE, and no construct reaches it

**01 Jan 2027, fixer slot 19:55, sub-agent `18_d334-residual-01`.** Read-only: nothing was modified.

334_patent_document — the residue is the SQUEEZE, and no construct reaches it

After attempt 111's phantom-shave correction the document sits at dy **-6.23 pt** against a
2.45 pt tolerance (clause 3 fails while |dy| > 4.90). That 6.23 pt decomposes exactly:

    solve beforeTw            5644 tw
    squeeze f = 0.97146136 -> 5483 tw      loss 161 tw = 8.05 pt
    spacing() auto: 5332 = 5483 + 10 - 161 (boxTw = 1.15 em at 7 pt)
    Google lays 1.215 em (170.1 tw)         gain 9.1 tw = 0.455 pt
    net shortfall 152.2 tw = 7.61 pt, plus +1.38 pt page drift = -6.23 pt

So the residual is the **squeeze** (161 tw), not the auto box and not the shave.
No construct in the tree changes those 161 tw without changing the page-sum model:
`boxExactAutoEm` has a `size < 9.5` guard and this paragraph is 7 pt; attempt 110's different
site (charge the laid advance in `spacingTw`) gives 0 refusals but loses 59_shape_anchor on 334;
removing squeeze and shave together clears the arithmetic and re-reads the page ledger at
17268 tw against a 16836 budget (attempt 74's model, 3 refusals, 0 clean).

The 041122 page-count refusal **is** avoidable by a docx-visible scope (source-sheet count == 1,
or shave magnitude `over <= ~1000 tw`) — and it buys nothing, because 334 stays at -6.23 pt.
