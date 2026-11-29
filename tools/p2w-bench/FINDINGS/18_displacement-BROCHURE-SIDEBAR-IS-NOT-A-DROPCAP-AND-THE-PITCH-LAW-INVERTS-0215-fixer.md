# The other near-miss is a different construct — and the row-pitch law runs backwards on it

**30 Nov 2026, 02:15 IST. Fixer run, attempt 2.** `FINDINGS/18_displacement-DROPCAP-RESERVE-MEASURED-42of42-0115-fixer.md`
named `brochure-3col-with-sidebar-box` as the next cheap document, on the assumption that its
0.9/4.1 offset might be the same construct. **It is not, and the test of that assumption refuted a
second idea on the way.**

## Before — measured, 16 s

`probe-docx.sh brochure-3col-with-sidebar-box`, engine `f4ce54f257d15f1c`, Google render:
**40/42**, failing `18_displacement` and `59_shape_anchor` (source 27, render 22 anchored runs).
87 matched upright runs on 1 page, `n_out` 7, med +0.08, min −1.74, max +3.42.

The 3-column body is **clean** — roughly 60 runs sitting at dy −0.26 … +0.18. The failure is in the
sidebar, and it is a **gradient, not a step**:

| row | y | dy (pt) |
|---|---:|---:|
| Turnover / Rs 124 cr | 223.14 | +2.92 |
| Employees / 340 | 206.14 | +2.61 |
| Exports to / 9 countries | 189.14 | +2.31 |
| Trade partners / 612 | 172.14 | +2.00 |
| Warranty rate / 0.4% | 155.14 | +1.69 |
| Mills audited / 2 | 138.14 | +1.39 |
| Warranty / 10 years | 121.14 | +1.08 |
| Material / SS 304 | 104.14 | +0.78 |
| Range / 140 items | 87.14 | +0.47 |
| Founded / 1994, Pune | 70.14 | +0.17 |

**+0.306 pt per row, ten rows, a perfect arithmetic progression** — every row 17.00 pt apart in the
source, 16.70 pt in the render. Two rows (`Prices ex-works` +3.42, the footer +3.31/+3.03) are
separate faults below the sidebar.

## The hypothesis, stated before the test

The sidebar rows are `w:before="330"` + `w:line="10"` (`lineRule="exact"`), i.e. a 17.00 pt pitch of
which only 0.5 pt is declared as a line box. If Google floors an exact line box at
`2.5873 * 0.06 * 20 = 3.10 twips = 0.155 pt`, then each row loses 0.5 − 0.155 = **0.345 pt**, and the
0.306 pt/row measured is that loss. The fix would be the spacer split again: move 6 twips from
`w:line` into `w:before`, total unchanged, so Word and LibreOffice see the identical page.

**Prediction: `before` 330 → 336 and `line` 10 → 4 on the nine `330` rows collapses the gradient to a
flat ~+2.9 and leaves `n_out` unchanged or slightly better.**

## The result: refuted, and inverted

Same engine output, only those nine paragraphs changed. `probe-docx.sh` again:

| | before | after |
|---|---:|---:|
| Google | 40/42 | **40/42** |
| `n_out` of 87 | 7 | **15 — worse** |
| gradient | **+0.306 pt/row** | **+0.606 pt/row — doubled** |
| bottom row (`Founded`, y 70.14) | +0.17 | **+0.17 — did not move** |
| top row (`Turnover`, y 223.14) | +2.92 | **+5.62** |

**The prediction failed in sign and in size.** Adding 0.30 pt to `w:before` per row did not shorten the
loss, it added a second one, and `w:line` 10 → 4 recovered nothing — which says the line box is
already sitting on Google's floor at both 10 and 4 twips, so **the 0.306 pt/row is not a `w:line`
shortfall at all.**

And the geometry says the sidebar flow is **anchored at its bottom**, not its top: the bottom row is
the one row that did not move, and every row above it moved down by its distance from the bottom. On a
top-anchored flow the pushes would accumulate downward and the bottom row would move most. Every
correction to this construct therefore has the opposite sign to the row-pitch law the class already
carries (`FINDINGS/18_displacement-ROW-PITCH-LAW-135800-relay.md`, `…-ROW-GROWTH-075-QUANTUM-LAW`).

## What this changes

1. **The two "cheapest documents in the class" are two different constructs.** `70_magazine` is a
   +1.67 pt step at a drop cap, fixed by 34 twips on one paragraph and measured 41/42 → 42/42. The
   brochure is a 0.306 pt/row gradient in a bottom-anchored sidebar with two further faults below it
   and `59_shape_anchor` besides, so it cannot reach 42/42 from the displacement side at all. **The
   drop-cap curve still has one point on it.**
2. **`w:line` is at the floor and cannot be spent.** 10 twips and 4 twips draw the same 0.155 pt. Any
   future attempt that tries to recover space by shrinking a hairline line box should read this row
   first — the room is not there.
3. **The sidebar is bottom-anchored.** Nothing in the class files says so, and it inverts the sign of
   every displacement correction applied to it. That is the next thing to measure on it.

## Evidence

    bash tools/p2w-bench/probe-docx.sh brochure-3col-with-sidebar-box --json /scratch/work/broch.json
    bash tools/p2w-bench/probe-docx.sh brochure-3col-with-sidebar-box --docx /scratch/work/broch_ab.docx --json /scratch/work/broch_ab.json
    # per-run dy: tools/p2w-bench/dy.py <source.pdf> <google.pdf> --docx <docx>

Both Drive Docs are kept in the verify subfolder under their content hashes
(`__probe-a4c06bc4` and `__probe-a2b8957e`); nothing was deleted.
