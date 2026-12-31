# 18_displacement, attempt 103 (31 Dec 2026) — the pitch-exact face box under a document scope: 61 CLEAN, but two documents lose Google fidelity and the gate refuses

**One line.** Attempt 102 (21:22 run) gated the attempt-95 face box on pitch-exactness and read
`61_two_col_abstract_spanning` CLEAN, `70_magazine_drop_cap_photo_caption` LOST CLEAN,
`balance-sheet-and-profit-loss` 46/47 -> 45/47. This run added the document scope attempt 102's
finding named (`tallest written w:sz <= 18 pt`, the `WIDE_MAX_PT` cap, plus auto-dominance), moved
19 of 244 documents, measured all 19 in Google: **61 becomes CLEAN (Google clean 45 -> 46), no
check lost** — and `regress.py --check` still REFUSES on **two documents that lose Google fidelity
without gaining a check**. Reverted.

## The change (reverted)

`DocxWriter.java`, all in the auto branch's `autoBoxFaceEm` argument (the `ctx.inColumn` call is
untouched — it is the landed attempt-95 construct):

```java
// write(): read off the first-pass bytes
autoBoxFaceDocOk = tallestWrittenPt(documentXml) <= WIDE_MAX_PT   // 18 pt
        && autoDominant(documentXml);                             // count(auto) > count(exact)

// both spacing() call sites
ctx.inColumn ? autoBoxFaceEm(p, size)
        : ((autoBoxFaceDocOk && pitch > 0f
                && Math.abs((long) beforeTw + lineTw
                        - Math.round(pitch * TWIPS_PER_PT)) <= 2L)
                ? autoBoxFaceEm(p, size) : 0f)
```

`tallestWrittenPt` scans `<w:sz w:val="N"/>`; `autoDominant` counts `w:lineRule="auto"` against
`w:lineRule="exact"`. Both losers of attempt 102 fall outside the scope and the gain stays inside:

| document | tallest w:sz | auto / exact | in scope? |
|---|---:|---:|---|
| `61_two_col_abstract_spanning` | 13.0 pt | 37 / 1 | **yes** |
| `70_magazine_drop_cap_photo_caption` | 34.0 pt (drop cap) | 22 / 1 | no (size) |
| `balance-sheet-and-profit-loss` | 12.0 pt | 17 / 191 | no (exact-dominant) |

## Measurement

Engine `cacb6e0542bea60e`, 244/244 converted, **19 of 244 `word/document.xml` moved** (attempt 102
moved 70), all 19 measured in Google (release `p2w-att103-facescope-31dec`, suffix
`att103facescope`, `gcheck.py`, one call).

| | before | after |
|---|---:|---:|
| Google clean, every check | 45 | **46** |
| `61_two_col_abstract_spanning` | 41/42 (`18_displacement`) | **42/42 CLEAN** |
| checks lost | — | **0** |
| Google page-count refused | 0 | 0 |

The other 18 moved documents keep their exact check sets: 12 stay clean, 6 stay failing the same
checks (`21_form_labels`, `28_value_overflows_cell`, `39_small_caps`, `55_sidebar_box`, `checkbox-ticked-06`,
`journal-2col-with-footnotes`, `question-paper-marks-right-margin`, `table-of-contents-dot-leaders`).

## Why it is refused — the gate is right and it is not the check count

`regress.py --check` (the fidelity clause, not the check count):

```
docx: 2 document(s) lose Google fidelity without gaining a check:
  55_sidebar_box_beside_body     runs out 36 -> 37, worst 10.20 -> 10.60 pt
  table-of-contents-dot-leaders  runs out 17 -> 61, worst 5.80 -> 172.70 pt
```

* `55_sidebar_box_beside_body` shifts uniformly **0.35 pt** (its out-runs go 10.24 -> 10.59,
  9.99 -> 10.33, ...): one floor-bitten paragraph at the top of the page carries the whole page.
  It is already failing 18_displacement and 59_shape_anchor, so the shift buys nothing.
* `table-of-contents-dot-leaders` reflows: two runs (`Unless otherwise stated, all figures in `
  at 7 pt and the page number `2`) jump to **-172.74 pt**, and out-runs go 17 -> 61 of 76.
  A per-paragraph change of at most 0.35 pt cannot move a line 172 pt — the page is re-laid.

So the construct is still correct where it is right (61's 26 out-runs at a constant -3.36 pt go to
0) and still unsafe on the two documents whose pitch the page does not own line by line.

## What the next run should try (a different scope, not a different dose)

* the face box is safe on a page whose flow the engine solved and whose baseline it can state.
  `table-of-contents-dot-leaders` is the document where a 0.35 pt per-paragraph change moves the
  page by 172 pt — a page-fit boundary. A **room guard** (the same idea as the spacer's
  `slackTw`/`roomTw` test: do not spend the correction on a page whose ink is within that much of
  the bottom) is the natural next scope; this run did not build it.
* `55_sidebar_box_beside_body` is a uniform shift of a page that already fails 18 by 7.2 pt; no
  check is reachable by moving it 0.35 pt further. A per-document total-shift cap (sum of the
  corrections in twips) would exclude both.

## Numbers left

Google clean **45 of 244** (restored), LibreOffice **79 of 244**, refused **0 / 0**, .txt 243 of 244.
Engine `7e2fef3ec862abd5`, corpus 244/244 reconverted, both stores restored,
`regress.py --check` PASS. Attempt recorded on `18_displacement` as **reverted**, 19 of 244 moved,
1 completed (clean), 1 lost (fidelity, 2 documents).
