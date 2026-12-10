# Google Docs vs LibreOffice - the 42 checks, 187 documents

Same source PDF, same instrument. Only the renderer differs.

    LibreOffice : 50 of 187 pass every check offered
    Google Docs : 10 of 187 pass every check offered

## Which engine each half was measured on

    measured on        : 6e8d25367905235e
    tree now           : 6e8d25367905235e
    Google on the tree engine      : 187 of 187 pairs
    LibreOffice on the tree engine : 187 of 187 pairs

## Where they disagree

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `18_displacement` | 104 | 166 | **Google** |
| `23_line_pitch` | 13 | 75 | **Google** |
| `04_chars_missing` | 4 | 44 | **Google** |
| `45_char_accuracy` | 1 | 31 | **Google** |
| `17_matched_runs` | 11 | 38 | **Google** |
| `13_text_colours` | 9 | 36 | **Google** |
| `60_text_column_right_edge` | 20 | 39 | **Google** |
| `59_shape_anchor` | 37 | 54 | **Google** |
| `44_header_footer` | 10 | 26 | **Google** |
| `25_invisible_text` | 3 | 16 | **Google** |
| `47_margins` | 22 | 30 | **Google** |
| `10_font_sizes` | 1 | 7 | **Google** |
| `43_within_10pt_x` | 14 | 18 | **Google** |
| `26_text_overlap` | 7 | 9 | **Google** |
| `34c_span_weight_match` | 5 | 7 | **Google** |
| `38_list_markers` | 1 | 3 | **Google** |
| `34b_span_colour_match` | 0 | 2 | **Google** |
| `51_field_values` | 0 | 2 | **Google** |
| `05_chars_extra` | 14 | 15 | **Google** |
| `31_pages_lost_their_text` | 0 | 1 | **Google** |
| `46_text_crossing_rule` | 0 | 1 | **Google** |
| `35_rotation` | 10 | 10 | same |
| `28_clipped_at_edge` | 8 | 8 | same |
| `37_super_subscript` | 6 | 6 | same |
| `63_table_rows` | 4 | 4 | same |
| `66_table_cell_width` | 4 | 4 | same |
| `62_table_columns` | 3 | 3 | same |
| `53_embedded_faces` | 2 | 2 | same |
| `40_link_targets` | 1 | 1 | same |
| `50_annotation_text` | 1 | 1 | same |
| `52_outline` | 1 | 1 | same |
| `64_table_span_across` | 1 | 1 | same |
| `65_table_span_down` | 1 | 1 | same |
| `36_underline_rules` | 4 | 3 | LibreOffice |
| `32_stroke_lines` | 1 | 0 | LibreOffice |
| `34a_span_size_match` | 1 | 0 | LibreOffice |
| `27_text_off_page` | 3 | 1 | LibreOffice |
| `42_justification_edges` | 3 | 1 | LibreOffice |
| `14_filled_shapes` | 3 | 0 | LibreOffice |
| `01_page_count` | 4 | 0 | LibreOffice |
| `55_orientation_mix` | 4 | 0 | LibreOffice |

## Constructs LibreOffice honours and Google does not

* `34b_span_colour_match` - 2 documents
* `51_field_values` - 2 documents
* `31_pages_lost_their_text` - 1 documents
* `46_text_crossing_rule` - 1 documents

## Constructs Google honours and LibreOffice does not

* `01_page_count` - 4 documents
* `55_orientation_mix` - 4 documents
* `14_filled_shapes` - 3 documents
* `32_stroke_lines` - 1 documents
* `34a_span_size_match` - 1 documents

