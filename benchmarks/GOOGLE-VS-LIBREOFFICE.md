# Google Docs vs LibreOffice - the 42 checks, 236 documents

Same source PDF, same instrument. Only the renderer differs.

    LibreOffice : 102 of 236 pass every check offered
    Google Docs : 68 of 236 pass every check offered

## Which engine each half was measured on

    engine in the tree : ffc0602ac3221d26
    Google on it       : 236 of 236 pairs
    LibreOffice on it  : 236 of 236 pairs

## Where they disagree

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `04_chars_missing` | 7 | 67 | **Google** |
| `45_char_accuracy` | 2 | 40 | **Google** |
| `17_matched_runs` | 7 | 41 | **Google** |
| `13_text_colours` | 1 | 32 | **Google** |
| `18_displacement` | 95 | 119 | **Google** |
| `44_header_footer` | 1 | 22 | **Google** |
| `60_text_column_right_edge` | 23 | 42 | **Google** |
| `27_text_off_page` | 2 | 19 | **Google** |
| `26_text_overlap` | 10 | 25 | **Google** |
| `59_shape_anchor` | 41 | 54 | **Google** |
| `47_margins` | 28 | 41 | **Google** |
| `46_text_crossing_rule` | 1 | 12 | **Google** |
| `43_within_10pt_x` | 16 | 23 | **Google** |
| `10_font_sizes` | 2 | 8 | **Google** |
| `05_chars_extra` | 8 | 13 | **Google** |
| `23_line_pitch` | 1 | 6 | **Google** |
| `32_stroke_lines` | 0 | 4 | **Google** |
| `25_invisible_text` | 1 | 4 | **Google** |
| `61_blank_not_filled` | 0 | 3 | **Google** |
| `38_list_markers` | 2 | 4 | **Google** |
| `31_pages_lost_their_text` | 0 | 1 | **Google** |
| `35_rotation` | 12 | 12 | same |
| `34c_span_weight_match` | 6 | 6 | same |
| `37_super_subscript` | 6 | 6 | same |
| `66_table_cell_width` | 6 | 6 | same |
| `53_embedded_faces` | 5 | 5 | same |
| `63_table_rows` | 4 | 4 | same |
| `34a_span_size_match` | 3 | 3 | same |
| `62_table_columns` | 3 | 3 | same |
| `51_field_values` | 2 | 2 | same |
| `40_link_targets` | 1 | 1 | same |
| `50_annotation_text` | 1 | 1 | same |
| `52_outline` | 1 | 1 | same |
| `64_table_span_across` | 1 | 1 | same |
| `65_table_span_down` | 1 | 1 | same |
| `42_justification_edges` | 3 | 1 | LibreOffice |
| `14_filled_shapes` | 4 | 0 | LibreOffice |

## Constructs LibreOffice honours and Google does not

* `32_stroke_lines` - 4 documents
* `61_blank_not_filled` - 3 documents
* `31_pages_lost_their_text` - 1 documents

## Constructs Google honours and LibreOffice does not

* `14_filled_shapes` - 4 documents


## What carries the checks where only LibreOffice is clean

Both halves above are on the same engine, so a row where LibreOffice fails 0 and Google fails more
names a construct Google drops. Three rows qualify:

* `32_stroke_lines` - a rule is emitted as a floating `<w:drawing>`; Google drops the shape and keeps
  the anchor. `FINDINGS/RULES-ARE-DRAWINGS-GOOGLE-DROPS-THEM.md`.
* `61_blank_not_filled` - the same anchored shape, read as an unfilled box once the drawing is gone.
* `31_pages_lost_their_text` - a page whose content is carried by anchored boxes, not by flow.

`05_chars_extra` is the same anchor counted as a character; it now fails on both renderers (LibreOffice
8, Google 13) because the anchor is written as text either way.

Four constructs were tried and measured against Google and all four were worse or neutral:
`FINDINGS/GOOGLE-LAYOUT-THREE-FIXES-TRIED.md`.
