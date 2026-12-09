# Google Docs vs LibreOffice - the 42 checks, 123 documents

Same source PDF, same instrument. Only the renderer differs.

    LibreOffice : 55 of 123 pass every check offered
    Google Docs : 10 of 123 pass every check offered

## Which engine each half was measured on

    measured on        : 0ef903d28c9bf6dd
    tree now           : 0ef903d28c9bf6dd
    Google on the tree engine      : 123 of 123 pairs
    LibreOffice on the tree engine : 123 of 123 pairs

## Where they disagree

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `18_displacement` | 35 | 102 | **Google** |
| `23_line_pitch` | 7 | 42 | **Google** |
| `04_chars_missing` | 4 | 34 | **Google** |
| `45_char_accuracy` | 1 | 28 | **Google** |
| `17_matched_runs` | 10 | 34 | **Google** |
| `13_text_colours` | 8 | 27 | **Google** |
| `60_text_column_right_edge` | 14 | 28 | **Google** |
| `44_header_footer` | 3 | 17 | **Google** |
| `59_shape_anchor` | 12 | 25 | **Google** |
| `25_invisible_text` | 2 | 9 | **Google** |
| `10_font_sizes` | 1 | 7 | **Google** |
| `47_margins` | 19 | 24 | **Google** |
| `43_within_10pt_x` | 13 | 17 | **Google** |
| `34c_span_weight_match` | 5 | 7 | **Google** |
| `34b_span_colour_match` | 0 | 2 | **Google** |
| `38_list_markers` | 0 | 2 | **Google** |
| `51_field_values` | 0 | 2 | **Google** |
| `05_chars_extra` | 14 | 15 | **Google** |
| `26_text_overlap` | 4 | 5 | **Google** |
| `31_pages_lost_their_text` | 0 | 1 | **Google** |
| `46_text_crossing_rule` | 0 | 1 | **Google** |
| `28_clipped_at_edge` | 8 | 8 | same |
| `37_super_subscript` | 5 | 5 | same |
| `35_rotation` | 4 | 4 | same |
| `66_table_cell_width` | 2 | 2 | same |
| `40_link_targets` | 1 | 1 | same |
| `50_annotation_text` | 1 | 1 | same |
| `52_outline` | 1 | 1 | same |
| `53_embedded_faces` | 1 | 1 | same |
| `62_table_columns` | 1 | 1 | same |
| `36_underline_rules` | 4 | 3 | LibreOffice |
| `32_stroke_lines` | 1 | 0 | LibreOffice |
| `34a_span_size_match` | 1 | 0 | LibreOffice |
| `27_text_off_page` | 3 | 1 | LibreOffice |
| `14_filled_shapes` | 3 | 0 | LibreOffice |
| `42_justification_edges` | 3 | 0 | LibreOffice |
| `01_page_count` | 4 | 0 | LibreOffice |
| `55_orientation_mix` | 4 | 0 | LibreOffice |

## Constructs LibreOffice honours and Google does not

* `34b_span_colour_match` - 2 documents
* `38_list_markers` - 2 documents
* `51_field_values` - 2 documents
* `31_pages_lost_their_text` - 1 documents
* `46_text_crossing_rule` - 1 documents

## Constructs Google honours and LibreOffice does not

* `01_page_count` - 4 documents
* `55_orientation_mix` - 4 documents
* `14_filled_shapes` - 3 documents
* `42_justification_edges` - 3 documents
* `32_stroke_lines` - 1 documents
* `34a_span_size_match` - 1 documents

