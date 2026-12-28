# The textbox hoist with the three fixes its regressions named: the LO leg is fixed, and the merge-indent guard turns `eq-matrix-05` into a page-count refusal

**28 Dec 2026 · fixer slot 16:57 IST · 04_chars_missing · REVERTED**

## What was built (on top of `FINDINGS/TXBX-HOIST-V3-28DEC.patch`, which is HEAD of this arm)

Two sub-agents read the two LO regressions of the v3 arm and named the mechanisms; both were built.

1. **`anchorBox` width clamp for a hoisted line** (`DocxWriter.java`, `anchorBox`).
   `hoistTxbx` sets `b.right = b.x + chars * size * 0.5` - an estimate - and `anchorBox` pads it
   by `1.12 + 1.5 em`. On `policy-2col-spanning-section-heading` the right-column line at
   x = 307.6 measured 315.9 pt wide, its right edge would be 623.5 on a 595.28 pt sheet, and
   `anchor()`'s page clamp pulled the box left to 279.4: **18 of 59 lines moved 7.9-58.3 pt
   left**. Fix: `if (ctx.inHoist) wPt = Math.max(4f, Math.min(wPt, ctx.pageWidthPt - b.x));`

2. **a hoisted line anchored at its own y does not move the flow** (`flowFromBox`, the
   zero-gap anchor branch). The box is anchored to the page and its carrier paragraph is
   `w:line="1"` exact, so no renderer advances the flow for it - but the writer set
   `ctx.flowY = b.y`. Measured with `-Dp2w.traceLines` on policy-2col: after the anchored hoist
   boxes the model read `flowY 228.38` while LibreOffice was still at 149.8, and "Earned leave
   accrues..." was written at **161.9 instead of 226.5**. Fix: when `ctx.inHoist`, restore
   `flowY`, `lastBaseline`, `lastLinePt` after `anchorBox` and return.

3. **`merge-baseline-paragraphs.py` refuses to merge a fragment whose `w:ind/@w:left` differs
   from the head's.** The merge appends the later paragraphs' runs and DISCARDS their pPr, so
   runs at 4745/8948/9323 twips are re-laid at the head's 1440, the paragraph wraps, and each
   extra wrapped line costs the group's whole height (`w:line` is the group total). On
   `eq-inline-01` that is a 56.8 pt drift and every hoisted flow line below it lands 57 pt low.

## Measured (LO = `p2w.measure_doc`, share@5px, lower is better; baseline = HEAD)

| document | HEAD | hoist v3 | + fix 1+2 | + fix 3 |
|---|---:|---:|---:|---:|
| eq-inline-01 | 33.09 | 47.57 | 47.74 | **19.37** |
| policy-2col-spanning-section-heading | 6.38 | 13.80 | **6.38** (bytes = HEAD) | 6.38 |

(19.37 with all three: the flow-preservation leaves the first hoisted line 10 pt low on
eq-inline-01. 6.43 was measured for the same document with fixes 1+3 and no fix 2.)

**And the merge-indent guard breaks a document that was page-count clean.**

| Google, measured through gcheck (release `p2w-hoistv4-28dec`, suffix `hoistv4`) | before | after |
|---|---:|---:|
| eq-matrix-05 | 32/42 ok, 1 page | **page_count_refused** |
| 323_credit_card_statement | 36/47 | **42/47** |
| eq-inline-01 | 33/42 | 34/42 |

`eq-matrix-05` is the document the baseline merge was built for (18 Dec, 2 pages -> 1). Its two
merged groups are `[5671, 5786, 0, 6280, 6395, 5216, 5786, 0, 6280, 6395]` and
`[1440, 4984, 5057, 5666, 4190, 4984, 5057, 5172]`: the guard stops both (2 merges -> 0, 204 ->
188 paragraphs) and the page count goes back to 2. A page-count refusal reopens Stage A, so the
guard cannot land as written.

## What the next run knows

* Fix 1 and fix 2 are measured, narrow and Google-neutral (fix 2 makes policy-2col's bytes equal
  HEAD exactly, so it adds no Google gain either). They are worth landing **if** the merge guard
  is narrowed.
* The merge guard needs a condition that does not stop the merge on `eq-matrix-05`: its groups
  mix a 0-twip fragment with 5-6 k ones and its runs are short equation pieces. The wrap, not
  the indent difference, is the defect: a guard on "the merged line would wrap" is the shape
  that would keep eq-matrix-05 (measured: no merge at all -> refusal).
* Without the merge guard the hoist still fails the gate on eq-inline-01 alone (47.74 vs 33.09).
* Nothing was landed. Engine reverted to `2adf93eb9e144e04`, corpus reconverted 244/244, 0
  documents moved, `regress.py --check` PASS, the gverify / gverify-lo records restored from
  HEAD.
