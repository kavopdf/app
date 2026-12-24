# txt-structure attempt 3: the alternation-gated relaxation lands - t16 clears on two documents, the full .txt gate passes

**24 Dec 2026 · fixer slot 18:50 IST · engine `f909929be1cbc03c` (docx unchanged, txt stamp
`482daeb44865cb91`) · Stage B · frozen row `defect-group:txt-structure`, attempt 3 of 6**

## Where the row stood

Attempt 1 (23 Dec): the modal-edge fraction 0.8 → 0.5 when the right side is prose cleared
`t16_columns` on two documents but the .txt gate refused it (rows 12/21 → 8/21, 28/31 → 26/31,
29/35 → 27/35); its finding named furniture as the next angle.

Attempt 2 (this run, reverted): the furniture + straddle rule with the edge guard counting
`colParas` cleared t16 with rows intact on both documents (12/21 and 29/35 = baseline) but the full
.txt gate FAILED - 9 documents regressed on `t08_line_order`. Attempt 2's own numbers said why: the
relaxed guard admits pages the 0.8 test blocks, and 62_two_col_newsletter_pull_quote has the same
col/right ratio (5/9 = 0.56) as 315 (9/16 = 0.56) and a natural alternation of 5 against 315's 22.
A global alternation gate was also wrong: 67_two_col_with_sidebar (ALT 5) and journal-2col already
reorder at HEAD.

## This change (landed)

`app/src/main/java/com/kavopdf/app/engine/TxtWriter.java`, `pageOrderByColumn`:

1. the ORIGINAL guard `bestCount >= 0.8 * rightParas` is untouched. A page it admits reorders exactly
   as it does at HEAD - no straddle rule, no furniture rule, no alternation gate on it.
2. only when that guard FAILS is a second branch tried:
   `colParas >= 3 && bestCount >= 0.8 * colParas && naturalAlternation >= 8`, where `colParas`
   excludes straddling paragraphs and furniture lines and `colEdge` is the modal right-column left
   edge (`bestEdge`, already computed).
3. on that relaxed branch only: a paragraph whose lines sit on BOTH sides of the gutter
   (`straddlesGutter`) is emitted whole, and a right-side line whose x is not within 2 pt of `colEdge`
   (`hasFurniture`) is emitted whole at its natural position instead of being moved to the end of the
   right column.

## Measured

| | before | after |
|:--|--:|--:|
| txt-structure.py --corpus, documents failing ≥ 1 of t15–t18 | 28 | **26** |
| `315_gazette_notification` t16_columns | FAIL (alternation 17) | **PASS (2)** |
| `magazine-2col-pullquote-spanning` t16_columns | FAIL (11) | **PASS (3)** |
| `315_gazette_notification` rows intact | 12/21 | 12/21 |
| `magazine-2col-pullquote-spanning` rows intact | 29/35 | 29/35 |
| `62_two_col_newsletter_pull_quote` t08 | 30 pass | 30 pass (not reordered, ALT 5) |
| .txt clean (RANKING-TXT, re-scored on the new txt engine) | 240 of 244 | 240 of 244 |
| .txt gate (regress-txt-gate.sh, 244 docs) | - | **GATE PASSED** |

`bash tools/p2w-bench/txt-gate/regress-txt-gate.sh --jobs 4` → GATE: PASS, 244 documents compared
against 244, no document got worse on rows, t02, t13, t08 or pushed cells; 1 improved
(`400_comic_page_speech_bubbles` rows 14 → 15).

`regress.py --check` → PASS ("nothing got worse in the .txt only, and the table matches this
engine"); scope.py scoped the change to `txt`, so the docx table is out of scope and unchanged.
The .txt table was re-scored on the new txt engine (`restamp_txt.py --run --force --apply`,
244 scored in 13 s) and stamped (`regress.py --stamp --only txt`).

## Not closed by this

The row stays open: 26 documents still fail at least one of t15–t18 (t16 still fails on
`65_two_col_full_width_figure_caption`, `68_journal_wide_table_spanning`,
`report-2col-table-spanning-both-columns`, `eq-mixed-06`, `Prakashan_Print_Fidelity_Handbook`;
t15_page_width on 20 more). The next angle is the same furniture/alternation machinery on those
pages, and the nine documents attempt 2 named are in this finding's sibling so they need not be
found again.
