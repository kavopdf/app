# Google verify - run report

**The classify stage is done; the stage is now `fix`.**

All 214 documents in the corpus have a Google result on the engine in the tree (2d7332b40254490c): 206 scored, 8 refused on page count. 52 pass every check they were offered, 154 fail at least one.

I regenerated the Google defect class table from the committed results (35 rows), committed it, and pushed. The capability table already matched the current matrix exactly, so it needed no change.

## Where the two renderers disagree

LibreOffice passes 88 of the 206 it scored; Google passes 52. The gap is the construct list a fixer works from.

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18_displacement` | 107 | 89 |
| `04_chars_missing` | 54 | 2 |
| `59_shape_anchor` | 49 | 39 |
| `60_text_column_right_edge` | 48 | 15 |
| `13_text_colours` | 32 | 1 |
| `45_char_accuracy` | 32 | 1 |
| `17_matched_runs` | 26 | 2 |
| `47_margins` | 26 | 14 |
| `44_header_footer` | 19 | 0 |
| `26_text_overlap` | 19 | 3 |
| `27_text_off_page` | 17 | 2 |

Constructs LibreOffice honours and Google drops: `44_header_footer` (19), `46_text_crossing_rule` (11), `10_font_sizes` (6), `23_line_pitch` (4), `32_stroke_lines` (4), `31_pages_lost_their_text` (1), `42_justification_edges` (1). The other direction is `14_filled_shapes`, which Google passes on 3 documents LibreOffice fails.

## Next

The fixer takes one class at a time. 154 documents still fail a check.
