# 374_org_chart — the cell-box repair, with the row-growth half its guard refuses, is REFUTED

Run: fixer, 22 Dec 2026. Row: `open:374_org_chart` (attempt 3 of 3). Engine `bd92cc904b0c3beb`,
unchanged — this arm is a postpass on the built bytes, measured in both renderers.

## What the page shows, and what the check says (two different things)

`benchmarks/p2w.py --diagnose`-style render of page 1, both sides at 150 DPI: our bottom row
(`INBOUND` / `OUTBOUND` / `MAINTENANCE`) has its second line — `P. NAIR`, `S. BOSE`, `T. RAO` —
sitting ON the bold title above it. In the source the same line is 11.38 pt below the title; in our
render it is 5.64 pt below. That is a visible collision, and it is the thing a reader sees.

The instrument says something else. `gverify` stores 18_displacement's own numbers, and on the
shipped build they are:

    worst_dy 68.3 pt   n_out 16 of 21 matched runs   med_dy 8.6
    worst offenders: "Vacancies: 2 (Inbound supervisor, Transp" 68.34
                     "Total headcount: 68 permanent, 112 contr" 67.88
                     "24 staff" 67.79, "P. NAIR" 61.3, "INBOUND" 50.49
    the least displaced: "NETWORK PLANNING" 2.64, "Reports to MD" 3.2

The 5.28 in `CENSUS.csv` is share@5, not this check. The check's own worst run is 68.3 pt and it is
the page's FOOT, not the chart: the drift accumulates down the page — 2.6 pt at the top row, 50 pt at
the bottom row, 68 pt at the foot — which is the signature of the table growing taller in Google than
the height we declared for it, not of a line box in the wrong place.

## The arm

`postpass-cellbox-natural.py` floors a cell paragraph's exact line box at the run's natural box and
takes 0.8 of the increase back out of `w:before`, so LibreOffice's baseline does not move. Its
row-slack guard refuses a row whose content would then exceed its own `w:trHeight`, and on this
document it refuses all three rows — which is why the dry run printed `0 paragraph(s) would change`:

    row 0  "INBOUND"    before 147  line  73 exact   sz 14 (7 pt)    trHeight 220
    row 1  "P. NAIR"    before  91  line   9 exact   sz 13 (6.5 pt)  trHeight 100   <- box is 9 tw
    row 2  "24 staff"   before  92  line   8 exact   sz 11 (5.5 pt)  trHeight 100

A 6.5 pt run in a 0.45 pt line box inside a 5 pt row: the renderer has no reason to grow the row, so
the glyphs overflow upward into the row above. That is the collision.

The arm: do the repair anyway and grow the row by exactly the increase
(`trHeight' = trHeight + Σ0.2·(natural − line)`), so the row still declares exactly what it holds.
Script: `/scratch/work/cellbox-grow.py` (this run's tool; the proven `postpass-cellbox-natural.py`
is untouched).

## Measured, both renderers

| | shipped build | with the row-growth repair |
|:--|:--|:--|
| LibreOffice, page count | 1 | **1** |
| LO baselines: title → name | 5.64 pt (collision) | **10.8 pt** (source: 11.38) |
| LO render, visually | name overlaps the title | **clean, no overlap** |
| Google export, page count | 1 | 1 |
| Google checks | 40/42, fail 18_displacement, 59_shape_anchor | **40/42, same two** |
| Google 18_displacement, worst_dy | 68.3 pt | 64.8 pt |
| Google 18_displacement, runs out of tolerance | **16** of 21 | **20** of 21 |
| Google 18_displacement, med_dy | 8.6 | 12.3 |
| LO checks | 40/42, same two | 40/42, same two |

**REFUTED.** The repair removes a visible collision — the render is unambiguously better to look at —
and it makes the check worse: four more runs fall outside tolerance, because growing three rows grows
the table Google already grows, and the drift down the page gets larger. `med_dy` 8.6 → 12.3.

This is the case the brief warns about from the other side: not "a number that moved up while the page
got worse", but a page that got better while the number got worse. Neither is a fix. The number the
user's file is graded on is the renderer's, so the arm does not land.

## What this leaves behind, and the next arm

The collision and the 68 pt foot are two different defects and this arm only ever addressed the
first:

* the collision is a cell line box floored too low — real, visible, and **not** what 18_displacement
  measures;
* the 68 pt foot is the table being TALLER IN GOOGLE than the `w:trHeight` we declare, accumulating
  2.6 → 50 → 68 pt down the page. A repair that grows the rows makes it worse, which is the
  measurement above.

The next arm should be the opposite sign: make the declared row height the one Google honours, so the
table does not grow — not grow the rows to match the text. The discriminating probe is a build where
the three rows carry `w:trHeight` exactly equal to `Σ(before + natural)` and nothing else changes: if
Google's foot dy falls from 68 to near the top row's 2.6, the growth is the declared height; if it
does not move, the growth is Google's own row padding and no declared height can close it.
