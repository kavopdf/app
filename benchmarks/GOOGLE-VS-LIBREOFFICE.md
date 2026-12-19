# Google Docs vs LibreOffice - the 42 checks, 243 documents

Same source PDF, same instrument. Only the renderer differs.

    LibreOffice : 62 of 243 pass every check offered
    Google Docs : 13 of 243 pass every check offered

## Which engine each half was measured on

    measured on        : the bytes this tree builds - both halves, 243 of 243 pairs
    tree now           : 76ea28c21e01ef34
    Google on the tree engine      : 243 of 243 pairs
    LibreOffice on the tree engine : 243 of 243 pairs

## Where they disagree

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `18_displacement` | 146 | 216 | **Google** |
| `04_chars_missing` | 8 | 60 | **Google** |
| `23_line_pitch` | 17 | 61 | **Google** |
| `45_char_accuracy` | 2 | 44 | **Google** |
| `17_matched_runs` | 17 | 52 | **Google** |
| `13_text_colours` | 9 | 41 | **Google** |
| `59_shape_anchor` | 49 | 77 | **Google** |
| `60_text_column_right_edge` | 35 | 56 | **Google** |
| `44_header_footer` | 11 | 30 | **Google** |
| `25_invisible_text` | 5 | 15 | **Google** |
| `43_within_10pt_x` | 24 | 31 | **Google** |
| `47_margins` | 39 | 45 | **Google** |
| `10_font_sizes` | 4 | 10 | **Google** |
| `38_list_markers` | 2 | 6 | **Google** |
| `05_chars_extra` | 17 | 19 | **Google** |
| `32_stroke_lines` | 1 | 3 | **Google** |
| `51_field_values` | 1 | 3 | **Google** |
| `34c_span_weight_match` | 6 | 7 | **Google** |
| `46_text_crossing_rule` | 1 | 2 | **Google** |
| `31_pages_lost_their_text` | 0 | 1 | **Google** |
| `34b_span_colour_match` | 0 | 1 | **Google** |
| `35_rotation` | 12 | 12 | same |
| `28_clipped_at_edge` | 8 | 8 | same |
| `37_super_subscript` | 8 | 8 | same |
| `66_table_cell_width` | 8 | 8 | same |
| `63_table_rows` | 6 | 6 | same |
| `62_table_columns` | 5 | 5 | same |
| `53_embedded_faces` | 4 | 4 | same |
| `65_table_span_down` | 3 | 3 | same |
| `40_link_targets` | 1 | 1 | same |
| `50_annotation_text` | 1 | 1 | same |
| `52_outline` | 1 | 1 | same |
| `64_table_span_across` | 1 | 1 | same |
| `26_text_overlap` | 13 | 12 | LibreOffice |
| `36_underline_rules` | 4 | 3 | LibreOffice |
| `27_text_off_page` | 2 | 1 | LibreOffice |
| `14_filled_shapes` | 4 | 2 | LibreOffice |
| `34a_span_size_match` | 4 | 2 | LibreOffice |
| `42_justification_edges` | 6 | 3 | LibreOffice |

## Constructs LibreOffice honours and Google does not

* `31_pages_lost_their_text` - 1 documents
* `34b_span_colour_match` - 1 documents

