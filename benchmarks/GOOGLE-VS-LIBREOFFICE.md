# Google Docs vs LibreOffice - the 42 checks, 236 documents

Same source PDF, same instrument. Only the renderer differs.

    LibreOffice : 94 of 236 pass every check offered
    Google Docs : 60 of 236 pass every check offered

## Which engine each half was measured on

    engine in the tree : e2e92d44fae74de4
    Google on it       : 236 of 236 pairs
    LibreOffice on it  : 235 of 236 pairs

A pair whose two halves were measured on two engines is not a pair: the LibreOffice
column describes the .docx an older engine wrote. Read a row as a construct Google
drops only for the 235 pairs where both halves are on the engine above.

## Where they disagree

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `04_chars_missing` | 7 | 67 | **Google** |
| `60_text_column_right_edge` | 23 | 58 | **Google** |
| `17_matched_runs` | 7 | 41 | **Google** |
| `45_char_accuracy` | 10 | 42 | **Google** |
| `13_text_colours` | 1 | 32 | **Google** |
| `18_displacement` | 95 | 122 | **Google** |
| `44_header_footer` | 1 | 22 | **Google** |
| `26_text_overlap` | 10 | 27 | **Google** |
| `27_text_off_page` | 2 | 19 | **Google** |
| `59_shape_anchor` | 41 | 54 | **Google** |
| `47_margins` | 28 | 41 | **Google** |
| `46_text_crossing_rule` | 1 | 13 | **Google** |
| `43_within_10pt_x` | 16 | 23 | **Google** |
| `10_font_sizes` | 2 | 8 | **Google** |
| `05_chars_extra` | 8 | 13 | **Google** |
| `23_line_pitch` | 1 | 6 | **Google** |
| `32_stroke_lines` | 0 | 4 | **Google** |
| `25_invisible_text` | 1 | 4 | **Google** |
| `38_list_markers` | 2 | 4 | **Google** |
| `61_blank_not_filled` | 0 | 2 | **Google** |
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
* `61_blank_not_filled` - 2 documents
* `31_pages_lost_their_text` - 1 documents

## Constructs Google honours and LibreOffice does not

* `14_filled_shapes` - 4 documents

