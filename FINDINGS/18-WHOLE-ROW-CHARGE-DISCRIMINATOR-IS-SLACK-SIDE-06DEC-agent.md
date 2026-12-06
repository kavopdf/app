# 18_displacement — the discriminator is the SIDE of the row's slack, and the branch can already read it

**06 Dec 2026 · read-only (clone + code + findings; no build, no compile, no corpus) · tree unmodified**

## What the code downstream of the hunk actually does — two proofs

1. **Row geometry is invariant.** In both arms of the patched branch the cell's content sums to the row
   exactly: pre-patch `before = rowHeightTw − cellBoxTw`, so `before + n·box = R + (n−1)box`; post-patch
   `before = B`, `tail = R − B − box`, so `B + n·box + (R − B − box) = R + (n−1)box`. Same for every
   cell, every `n`. LibreOffice charges `before + 0.8·box` and honours an exact box 1:1
   (`18_dB-01-...-EXACT-LINEBOX...md` §1), so the trailing paragraph is absorbed. **No row grows, nothing
   reflows. The patch has exactly one degree of freedom: the cell's baseline moves UP by `deficitTw`**
   (`deficitTw = rowHeightTw − cellBeforeTw − cellBoxTw`, DocxWriter.java:7201).
2. **`lastRowContentTw` cannot move either** — the same algebra: pre `(R−box)+n·box`, post
   `B+n·box+(R−B−box)`, identical for all `n`, and the else-arm keeps the old value. So the flow anchor
   `rowBottomPt` (DocxWriter.java:7429–7440, the `t.bottom + max(0, lastRowHeightTw − lastRowContentTw)`
   fallback) is bit-identical. The relay's "only untested candidate" (#3) is closed by algebra, not by
   measurement — the +4.31 on `68_journal` cannot come from it.

## Why `68_journal` differs from `price-list` — the mechanism

The patch asserts a *direction*: the page's shortfall is **below** the text, so pay it there. That is a
statement about which side of the baseline the row's slack lies on. Where the slack is below the text
(dense price/timetable rows: the row is barely one line tall and the ink is drawn at its top) the move is
right and the tail only fills empty space — `price-list` 27.89 → 2.69. Where the slack is **above** the
text (single-line cells drawn at the FOOT of a tall row) the same move lifts the ink `deficitTw` off its
own line and puts nothing in its place — `68_journal` 5.29 → 9.60, on 7 rows of 19.0 pt declaring
`lo_per_row_growth 0.49` pt/row (DISP-TABLE.csv), a page already carrying a 32–37 pt flow offset
(`med_dy −32.6/−36.8`). The same defect, with the same six documents and the same magnitudes, was already
measured for the `w:after` variant, whose own note says it: "there, the row-foot position the raise used
to write was CLOSER to the page than the computed baseline, by 3.7 pt" (18-DISPLACEMENT-CELL-RAISE-...
03DEC-fixer.md). Two different constructs, identical six breakers ⇒ the damage is the baseline move, not
the construct.

**Why every census so far was flat, and could not have been otherwise.** The placement the branch trusts
is degenerate on non-ruled tables: `rowTopPagePt` is *constructed* at DocxWriter.java:6850–6854
(`edgePt -= LINE_BASE * pitchHere`), so `wantPt ≡ 0.8·pitch` for every cell. Reconstructing the fixer's
table confirms it: `before/R + 0.8·(box/R) = 0.798–0.801` for 68, marksheet and price-list, with
`max ≈ median`. A *ruled* population would show the writer's own documented spread (page fractions
0.0–0.9, quartiles 0.53/0.576/0.67, line 7046). A population where every fire sits at exactly 0.800·R is
the writer's own `LINE_BASE` identity wearing a measurement's clothes. **`deficit/rowH` and `before/rowH`
are constants in that regime, so the two refutation censuses measured a constant.**

## The single proposed discriminator

Not a threshold on the shortfall — a comparison of the two sides of it, using the two independent page
quantities already in scope: the cell's measured baseline (`cellBaseY`, line 7060) and the row's own bottom
edge (`rowEdge[r+1]`, in scope from line 6395, valid because `exactRows` guarantees `rowEdge.length ==
rows+1`).

**Location: DocxWriter.java:7201–7212**, in the patched hunk's inner test:

```java
int deficitTw = rowHeightTw - cellBeforeTw - cellBoxTw;
float belowPt = (!Float.isNaN(cellBaseY) && exactRows && rowEdge != null
        && r + 1 < rowEdge.length) ? rowEdge[r + 1] - cellBaseY : Float.NaN;
boolean slackBelow = !Float.isNaN(belowPt)
        && Math.round(belowPt * TWIPS_PER_PT) > deficitTw;   // more room below the ink than the shortfall
if (vspan <= 1 && !cell.isEmpty() && rowTwHere > 0 && cellBoxTw > 0
        && !rungToPitch && deficitTw > 0 && deficitTw * 4 <= rowHeightTw) {
    if (cellPlaced && slackBelow && t.parasAt(r, c).size() < 2) {
        cellTailTw = deficitTw;
    } else {
        cellBeforeTw = rowHeightTw - cellBoxTw;              // unchanged = pre-patch behaviour
    }
}
```

`belowPt` is "how much of the row the page left under this cell's baseline"; `deficitTw` is "how much it
left over it". Firing only when the page left more room below than the shortfall is the only form of the
guard that is a statement about the *page* rather than about the writer's own assumption.

## Why it might separate the six from the 42

`68_journal`'s single-line cells sit at the foot of their 19 pt rows, so `belowPt` is the font's descent
plus padding, ~2–4 pt, against `deficitTw ≈ 0.195 × 19 = 3.7 pt` — the two are nearly equal, which is
exactly the 3.7 pt the `w:after` variant measured. `price-list`'s rows are 16.4 pt with the ink at the top,
so `belowPt ≈ 13 pt` against `deficitTw ≈ 3.1 pt` — a 4× margin, not a knife edge. The guard is also
**safe by construction**: when it declines, the else-arm reproduces HEAD byte-for-byte, so it can only
remove fires, never add one.

## How to test it cheaply — no corpus pass, no scoring, no Google

1. One instrumented build (~50 s javac), 14 conversions (~1 min each, no `measure_doc`, no render). On the
   existing fire line print `docName, r, deficitTw, rowHeightTw, (rowEdge[r+1]−cellBaseY)*20, t.ruled,
   exactRows` for the 8 winners and the 6 losers.
2. Pass = `belowPt/deficitTw` median ≥ 1 on the winners and < 1 on `68_journal` and `marksheet`. The
   `t.ruled`/`exactRows` columns also settle the degeneracy claim above in the same run.
3. Apply the guard and convert only the six losers; `diff word/document.xml` against HEAD's output. Where
   the diff is empty the document's share5 is *provably* unchanged, so `regress.py --check` can only
   see a win; only the winners then need a real measurement.

## What would falsify it

If the guard does not separate (the winners also show `belowPt < deficitTw`, i.e. their ink is at the row
foot too, and the 27-point gain came from somewhere else), then the only remaining variable at that point
that the censuses have not touched is `t.ruled` — the placement is evidence only where the row top is a
drawn rule, and on the whitespace pass the tail is paid against a number the writer invented. That is the
next candidate, and step 1's columns test both in the same run.

## Open questions:

- Whether `price-list`/`bus-timetable` tables are ruled (`t.ruled`) is not stated in the repo and could not
  be read without the corpus PDFs; step 1 answers it.
- The 42-vs-8 population: the findings publish 8 winners on 243 documents while the brief cites 42 fixed /
  6 regressed. The six breakers are the same in both accounts; the guard's effect on the larger winner set
  is unmeasured here and needs step 3.
