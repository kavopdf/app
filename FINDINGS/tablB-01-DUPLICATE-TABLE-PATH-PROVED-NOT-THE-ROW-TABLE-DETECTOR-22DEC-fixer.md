# tablB-01 - THE PAGE-10 SECOND TABLE CANNOT COME FROM THE ROW-TABLE DETECTOR

Sub-agent B, 22 Dec, given a 712-line excerpt of `PdfToWord`'s table detector and the measured shape of
the two tables (8x2 correct + 6 rows of the same right-hand column as label-over-value cells).

Ruled out, with the code:
* `buildRowTable` **cannot return a one-column table**: `if (columns.size() < 2 || columns.size() > 24) return null;`
* `keyValuePanels` is a pass-through at two columns: `if (cols < 4 || t.colX.length != cols + 1) return t;`
* the run loop consumes rows monotonically - `i = Math.max(j, i + 1)` with `j >= i + 1` means
  `Math.max` is always `j`, so one run cannot emit two tables over overlapping ranges.
* a cell cannot hold two baselines' text on two lines: rows group within `Math.abs(cell.y - baseY) <= 3f`,
  and two cells in one column are joined with `" "`, not `"\n"`.

The one hole left in the detector: its input filter consults `ruled` but **never the `claimed` glyphs
it records itself** at the emission point (`t.claimed.addAll(cl.glyphs)`), and `claimed` is local to
`rowTables` rather than per-page. That is the guard the next run should hoist.

Caveat recorded by the agent and worth keeping: table B's builder is outside that excerpt, so the
guard above is aimed at a real hole but is not proven to be the path that emits table B.

**And this was already built once** - see section 6 of
`FINDINGS/22DEC-PAGE-10-EMITS-ONE-RECORD-BLOCK-AS-TWO-TABLES-22DEC-fixer.md`: the 18 Dec arm removed
the duplicate and was reverted for four extra hairline anchors, not for the duplicate.
