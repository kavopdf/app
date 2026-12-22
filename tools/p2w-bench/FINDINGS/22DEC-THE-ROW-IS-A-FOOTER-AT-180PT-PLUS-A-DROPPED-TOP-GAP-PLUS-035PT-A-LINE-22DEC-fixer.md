# 22 Dec: `balance-sheet-and-profit-loss` is not a pitch or a line-count defect — 173 lines on both sides, the body within ±28 pt, and the whole 18_displacement is the FOOTER at -180 pt

**Run:** fixer, 22 Dec, follow-up diagnosis after the FOOTERGAP refutation · **Row:**
`open:balance-sheet-and-profit-loss`, attempt 2 of 3 · **Cost:** one Drive round trip (`gcheck.py
--tag fix22dec-bsp-diagnose --suffix bspdiag1 --keep`), no engine change.

The handoff asked the next run to say whether this document's residual is **lines or pitch** before
touching another gap. It is neither, and the answer is cheap enough to have.

## The measurement

The Google export of the tree's own build (`/scratch/work/p2w/gverify/gd/balance-sheet-and-profit-loss.pdf`)
against the source PDF, every text line matched by its own string:

| | source | Google |
|---|---|---|
| text lines, whole document | **173** | **173** |
| page 1 | 85 | 85 |
| page 2 | 88 | 88 |
| page 1 dy, first line → last body line | — | **-1.0 → +27.9** |
| page 2 dy, first line → last body line | — | **-39.9 → -11.5** |
| page 1 footer (`Page 1 of 2`, y 811.4) | — | **-175.6** |
| page 2 footer (`Page 2 of 2`, y 811.4) | — | **-181.6** |

**The line count is identical on both pages.** Nothing is gained, nothing is lost, no line wraps
differently. The document is not a flow-length defect in the sense the previous finding assumed.

What the numbers actually say:

1. **The whole of the catastrophic run is the footer.** Every body line is within 28 pt; the foot band
   is 176–182 pt out. `18_displacement` fails on `n_out 168 of 172`, and 168 of those are 10–28 pt
   drifts, not 180 pt drifts. The foot is the only run that reads like a page moved as a block.
2. **Page 1's body is right at the top (-1.0) and 28 pt low at the bottom** — the render's pitch is
   ~0.35 pt per line looser than the source's, over 80 lines. Small, monotonic, and not a line count.
3. **Page 2's body starts 39.9 pt high and recovers to -11.5.** That is the 22 Nov mechanism exactly:
   Google drops `w:before` at a page top, so the continuation page's top gap is free, and the same
   0.35 pt/line looseness then pays 29 pt of it back over the page.

So the row is **two mechanisms plus the shave**, and only one of them is a gap:

* the foot's 180 pt — the FOOTERGAP shave, measured and refuted as a standalone arm on 22 Dec
  (`22DEC-FOOTERGAP-PAYS-A-GROWTH-THAT-IS-NOT-THERE-AND-THE-FOOT-IS-184PT-HIGH-22DEC-fixer.md`);
* the continuation page's 40 pt dropped top gap — the `w:pgMar w:top` construct, whose whole-corpus arm
  was measured on 22 Dec at 8 new Google refusals because the pagination was tuned against that free
  room;
* the 0.35 pt/line pitch — the only one of the three that is neither of those two, and the only one
  nobody has measured on this document before.

## Why that matters for the next attempt

A gap shave cannot fix a page whose pitch is loose: it moves the foot and leaves 168 runs out. That is
why attempt 1 cleared 120 of the 184 pt and still failed the check, and why the page then overran by
64 pt and the AUTO rewrite engaged and cost `23_line_pitch`. The three mechanisms have to be paid in
the order pitch → top gap → foot, and the pitch term is 0.35 pt per line, which is measurable on this
document alone without a corpus arm.

The instrument is in the tree: `-Dp2w.debugFlow` prints the per-page `flowTw` and the squeeze `f`, and
the exported PDF gives the per-line dy the table above is built from. A pitch arm can be measured on
one document in one Drive round trip before any corpus conversion is spent on it.
