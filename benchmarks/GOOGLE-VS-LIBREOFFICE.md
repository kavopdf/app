# Google Docs vs LibreOffice - the 42 checks, 241 documents

Same source PDF, same instrument. Only the renderer differs.

    LibreOffice : 68 of 241 pass every check offered
    Google Docs : 13 of 241 pass every check offered

## Which engine each half was measured on

    measured on        : the bytes this tree builds - both halves, 241 of 241 pairs
    tree now           : 4c4ab5349244b4f2
    Google on the tree engine      : 241 of 241 pairs
    LibreOffice on the tree engine : 241 of 241 pairs

## Where they disagree

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `18_displacement` | 137 | 214 | **Google** |
| `04_chars_missing` | 6 | 58 | **Google** |
| `23_line_pitch` | 15 | 61 | **Google** |
| `45_char_accuracy` | 2 | 42 | **Google** |
| `17_matched_runs` | 12 | 49 | **Google** |
| `13_text_colours` | 9 | 41 | **Google** |
| `59_shape_anchor` | 47 | 76 | **Google** |
| `60_text_column_right_edge` | 26 | 51 | **Google** |
| `44_header_footer` | 9 | 28 | **Google** |
| `25_invisible_text` | 4 | 14 | **Google** |
| `47_margins` | 31 | 39 | **Google** |
| `10_font_sizes` | 2 | 8 | **Google** |
| `43_within_10pt_x` | 18 | 23 | **Google** |
| `05_chars_extra` | 15 | 17 | **Google** |
| `38_list_markers` | 2 | 4 | **Google** |
| `51_field_values` | 0 | 2 | **Google** |
| `34c_span_weight_match` | 6 | 7 | **Google** |
| `46_text_crossing_rule` | 1 | 2 | **Google** |
| `31_pages_lost_their_text` | 0 | 1 | **Google** |
| `34b_span_colour_match` | 0 | 1 | **Google** |
| `35_rotation` | 12 | 12 | same |
| `28_clipped_at_edge` | 8 | 8 | same |
| `37_super_subscript` | 6 | 6 | same |
| `66_table_cell_width` | 6 | 6 | same |
| `63_table_rows` | 5 | 5 | same |
| `53_embedded_faces` | 4 | 4 | same |
| `62_table_columns` | 3 | 3 | same |
| `32_stroke_lines` | 1 | 1 | same |
| `40_link_targets` | 1 | 1 | same |
| `50_annotation_text` | 1 | 1 | same |
| `52_outline` | 1 | 1 | same |
| `64_table_span_across` | 1 | 1 | same |
| `65_table_span_down` | 1 | 1 | same |
| `26_text_overlap` | 13 | 12 | LibreOffice |
| `36_underline_rules` | 4 | 3 | LibreOffice |
| `27_text_off_page` | 2 | 1 | LibreOffice |
| `34a_span_size_match` | 2 | 0 | LibreOffice |
| `42_justification_edges` | 4 | 1 | LibreOffice |
| `14_filled_shapes` | 4 | 0 | LibreOffice |

## Constructs LibreOffice honours and Google does not

* `51_field_values` - 2 documents
* `31_pages_lost_their_text` - 1 documents
* `34b_span_colour_match` - 1 documents

## Constructs Google honours and LibreOffice does not

* `14_filled_shapes` - 4 documents
* `34a_span_size_match` - 2 documents

