# txt-structure attempt 2: the furniture/straddle rule clears t16 with rows intact, and the edge relaxation it needs reorders nine documents

**24 Dec 2026 · fixer slot 18:50 IST · engine `f909929be1cbc03c` (HEAD, unchanged) · Stage B ·
frozen row `defect-group:txt-structure`, attempt 2 of 6**

## What attempt 1 left

`FINDINGS/23DEC-T16-PROSE-EDGE-CLEARS-TWO-BREAKS-THREE-ROWS-23DEC-fixer.md`: lowering the modal-edge
fraction 0.8 → 0.5 when the right side is prose cleared `t16_columns` on
`315_gazette_notification` and `magazine-2col-pullquote-spanning`, but the .txt gate refused it -
rows 12/21 → 8/21, 28/31 → 26/31, 29/35 → 27/35 - and named the next angle: the rows it broke are
running heads, foot lines and stamp lines, i.e. furniture.

## The change (built, measured, then reverted)

`TxtWriter.pageOrderByColumn`:

* `colEdge` = the modal right-column left edge (`bestEdge`, already computed). A right-side line
  whose x is not within 2 pt of it is **furniture** (`hasFurniture`).
* a paragraph with lines on BOTH sides of the gutter is one row (`straddlesGutter`) and is emitted
  whole (`out.add(p)`) instead of as a left Piece and a right Piece - `appendPara` welds those lines
  into one .txt line at HEAD, and splitting the paragraph is what tore the row apart.
* the 0.8 modal-edge guard counts `colParas` (column paragraphs only) instead of `rightParas`.
* an alternation gate: reorder only when the natural order alternates ≥ 8 consecutive lines.

Built with `build-engine.sh` ("engine built"), corpus converted 244/244.

## Measured, same tree

| document | t16 before | t16 after | rows intact | t08 |
|:--|:--|:--|:--|:--|
| `315_gazette_notification` | FAIL (17) | **PASS (2)** | 12/21 = baseline | 26 pass |
| `magazine-2col-pullquote-spanning` | FAIL (11) | **PASS (3)** | 29/35 = baseline | 38 pass |
| `62_two_col_newsletter_pull_quote` | PASS (3) | PASS (3) | 28/31 = baseline | 30 pass |

`62_two_col_newsletter_pull_quote` is where the alternation gate (≥ 8) was needed: without it the
same change reordered that page (ALT 5) and its `t08_line_order` fell 30 → 29, pass → fail.

## Full-corpus .txt gate: FAILED, 9 documents regressed

`bash tools/p2w-bench/txt-gate/regress-txt-gate.sh --jobs 4` → **GATE FAILED**, 9 REGRESSED, all on
`t08_line_order`:

    27_two_column_left_short_txtpos            33 -> 28 fail   (ALT 10, col 9/12)
    54_two_column_body_full_width_header_footer  29 -> 26 fail
    55_sidebar_box_beside_body                  41 -> 37 fail
    61_two_col_abstract_spanning                39 -> 36 fail   (ALT 13)
    66_two_col_footnotes_bottom                 31 -> 26 fail   (ALT 19)
    67_two_col_with_sidebar                     47 -> 39        (ALT 5)
    annual-review-2col-uneven-columns           44 -> 40
    journal-2col-with-footnotes                 68 -> 66
    newspaper-2col-fullwidth-headline           62 -> 58
    IMPROVED: 400_comic_page_speech_bubbles    rows 14 -> 15

No threshold separates them from the two documents this row wants: `66_two_col_footnotes_bottom`
has ALT 19 and `61` has 13, both above magazine's 12; `67` has ALT 5 and is still reordered because
it passes the edge guard on its own (`col 18/21`).

## Verdict: REFUTED as written

The furniture/straddle rule is not what breaks the nine. The `colParas` relaxation is: it admits
pages the 0.8 guard blocks today, and a reorder on those pages breaks `t08_line_order`. The engine
is reverted to HEAD (`git checkout -- TxtWriter.java`), rebuilt and the corpus reconverted at
`f909929be1cbc03c`.

**Next angle named by this measurement:** keep the original `0.8 * rightParas` guard untouched (so
exactly the pages that reorder today still reorder) and apply only the straddle/furniture whole-para
rule to those; that cannot reach 315/magazine (11/16 and 6/10 fail 0.8), so a separate discriminator
for the edge test that does not admit these nine is still needed. The nine are named above so the
next run does not have to find them again.

## Recorded

`skip.py --attempt defect-group:txt-structure` → attempt 2 of 6, outcome `reverted`, with the
numbers above in `ATTEMPTS.json`. Row stays open.
