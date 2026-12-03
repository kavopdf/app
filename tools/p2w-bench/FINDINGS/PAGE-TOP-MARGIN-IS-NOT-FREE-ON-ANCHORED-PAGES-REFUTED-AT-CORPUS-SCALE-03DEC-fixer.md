# PAGE-TOP-MARGIN-03DEC is refuted at corpus scale: a section top margin displaces every page-relative anchor

**Run** 03 Dec 2026, fixer slot 10:24 IST. **Engine measured** `08267f4d1c2afade` (HEAD `0c4c3cb` + the patch).
**Instrument** `RANKING.csv` (share5, `p2w.py`), the same one the commit gate reads.
**Verdict** not landable as written. It fixes two documents in Google and worsens 131 of 243 in the table
the gate checks. It is **not** a class-specific objection - it is one construct with one measured reach.

## What the patch does

`PATCHES/PAGE-TOP-MARGIN-03DEC.patch` moves the page's own top gap out of a `w:before` on the first
paragraph of every page and into `w:pgMar w:top`, and subtracts the same twips from `budgetTw`:

    ctx.pageTopTw  = pageTopGapTw(page);
    ctx.budgetTw   = ph*20 - PAGE_ROUNDING_TW - ctx.pageTopTw;
    <w:pgMar w:top="{pageTopTw}" .../>

The premise is measured and true: Google drops a `w:before` at a page top after a hard break, 1:1
(416_many_tiny_pages lost 87.25 pt on 299 breaks; 412_page_labels_roman lost 61.0). Both renderers honour
`w:pgMar`. That part stands.

## What it measured, on the whole corpus

243 documents converted and scored on the patched engine, and the same 243 on the previous table:

| | documents |
|:--|--:|
| share5 **worse** by more than 0.5 | **131** |
| share5 unchanged (within 0.5) | 109 |
| share5 **better** by more than 0.5 | **3** |

The three that improved, and they are small:

| Document | before | after |
|:--|--:|--:|
| eq-fraction-03 | 31.73 | 25.82 |
| price-list-2col-dense-right-aligned | 27.89 | 22.85 |
| 390_wide_data_appendix | 3.23 | 1.26 |

The twelve worst:

| Document | share5 | median_pt | page-relative anchors | `w:pgMar top` |
|:--|--:|--:|--:|--:|
| 41_coloured_headings_white_bg | 2.16 → 96.30 | 1.44 → 16.80 | 2 | 1230 |
| script-mixed-indian-07 | 2.80 → 93.19 | - | 10 | 1316 |
| script-tamil-01 | 4.04 → 85.96 | - | 10 | 1360 |
| 12_stamp_across_page_break | 0.04 → 79.83 | 0.96 → 20.64 | 10 | 68 |
| 39_small_caps_letter_spacing | 0.70 → 78.51 | - | 2 | 1319 |
| 57_centred_title_page_left_body_pages | 0.00 → 76.54 | 0.96 → 26.40 | 3 | 1390 |
| 27_two_column_left_short_txtpos | 1.62 → 66.46 | - | 3 | 1150 |
| 67_two_col_with_sidebar | 0.80 → 64.19 | - | 4 | 1190 |
| 66_two_col_footnotes_bottom | 2.92 → 65.82 | - | 12 | 1190 |
| 76_devanagari_table | 6.25 → 68.73 | 0.96 → 11.04 | **0** | 1322 |
| 20_numbered_list_separate_column_txtpos | 0.02 → 62.48 | - | 9 | 1190 |
| 78_mixed_english_devanagari_line | 1.73 → 63.32 | - | **0** | 1322 |

## The mechanism, and it is one mechanism

Split the 243 by whether the page carries a `wp:positionV relativeFrom="page"` anchor:

| | worse | unchanged | better |
|:--|--:|--:|--:|
| `pgMar top > 0` **and** page-relative anchor | **128** | 48 | 3 |
| `pgMar top > 0` and **no** page-relative anchor | 3 | 9 | 0 |
| `pgMar top = 0` (patch does not reach the document) | 0 | 52 | 0 |

**A page-relative anchor is positioned from the page edge by the writer and from the text area by the
renderer.** Give the section a top margin of 1230 tw and every one of those boxes moves down by up to that
margin - 128 documents, one cause. The patch reaches 191 documents (191 carry `pgMar top > 0`); it is
invisible on the 52 where the page's own top gap is zero.

Two facts that make this a gate problem as well as an engine problem:

* **The two documents the patch was written for do not move in the table at all.** 412_page_labels_roman
  reads share5 0.00 before and 0.00 after; 416_many_tiny_pages is not scored (300 pages, exempt). So the
  gain the patch buys in Google is **invisible to `RANKING.csv`** while the loss is loud. The gate can only
  ever see the loss, which is correct behaviour for the gate and a blind spot in the table.
* **Three documents without a page-relative anchor also got worse** - 76_devanagari_table and
  78_mixed_english_devanagari_line, both `pgMar top = 1322`, median 0.96 → 11.04 pt. Their first paragraph
  does carry `w:before="0"` (the suppression fires), so the gap is not double-counted in the body; they are
  written at `w:line="13"` exact (0.65 pt) and the renderer clamps that, so the flow's height, not its
  start, is what moved. **Not explained. Do not assume it is the same cause.**

## What is now true

1. A section top margin is **not free** on this corpus: 128 of 131 regressions carry page-relative anchors.
2. The patch's two target documents are geometrically perfect in the local table already (share5 0.00), so
   the local instrument cannot certify this patch in either direction. **The Google verdict (40/42 → 42/42)
   is the only evidence for it, and it is real - this finding does not refute the Google measurement.**
3. Therefore the patch may not be committed: `regress.py --check` refuses 131 regressions, and that refusal
   is correct under the "no document gets worse" rule.

## What would make it landable, in the order worth trying

1. **Compensate the anchors.** The writer emits the `positionV` offset itself; when `pageTopTw > 0`, subtract
   `pageTopTw` from the offset of every `relativeFrom="page"` anchor on that page. Then the margin moves the
   flow and the anchors stay where the page drew them. This is one rule, applied once, not a document case.
   Predict: the 128 anchor regressions return to their before values and the flow documents keep the gain.
2. **Explain the three no-anchor regressions** before landing anything - 76_devanagari_table is the case:
   `pgMar top 1322`, first paragraph `before=0`, `w:line="13"` exact, median 0.96 → 11.04 pt. If the cause is
   the clamped exact line height interacting with a shorter text area, the same rule will hit other
   table-shaped documents and the patch needs a second guard.
3. Re-measure with `corpus-convert.py --force`, `score-slice.py` to DONE, `rank.py`, `regress.py --stamp
   --only docx`, `regress.py --check` - 4 min to convert, ~25 min to score 243 on this pod at ~4.3 s a
   document.

## How to reproduce, exactly

    git apply PATCHES/PAGE-TOP-MARGIN-03DEC.patch
    bash tools/p2w-bench/build-engine.sh            # engine 08267f4d1c2afade
    python3 tools/p2w-bench/corpus-convert.py --force          # 244 docx, 4 min
    python3 tools/p2w-bench/score-slice.py --budget 250 --outer 280   # x6, to DONE
    python3 tools/p2w-bench/rank.py                  # publishes RANKING.csv
    # compare with the table at HEAD; then: git checkout -- benchmarks/ to put it back

The patched table is kept at `/scratch/work/RANKING-patched.csv` on the pod that measured it; the engine is
back at HEAD in the tree, and `RANKING.csv` is the HEAD table (the patched one is not committed, because a
table that got worse must not be published).
