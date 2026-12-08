# Google Docs vs LibreOffice - the 42 checks, 102 documents

Same source PDF, same instrument. Only the renderer differs.

    LibreOffice : 50 of 102 pass every check offered
    Google Docs : 10 of 102 pass every check offered

## Which engine each half was measured on

    measured on        : 8f71d2d3e9039904
    tree now           : 8f71d2d3e9039904
    Google on the tree engine      : 102 of 102 pairs
    LibreOffice on the tree engine : 102 of 102 pairs

## Where they disagree

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `18_displacement` | 22 | 81 | **Google** |
| `23_line_pitch` | 1 | 38 | **Google** |
| `04_chars_missing` | 1 | 30 | **Google** |
| `17_matched_runs` | 3 | 28 | **Google** |
| `45_char_accuracy` | 1 | 25 | **Google** |
| `13_text_colours` | 8 | 27 | **Google** |
| `44_header_footer` | 1 | 16 | **Google** |
| `60_text_column_right_edge` | 7 | 21 | **Google** |
| `59_shape_anchor` | 9 | 20 | **Google** |
| `25_invisible_text` | 1 | 9 | **Google** |
| `47_margins` | 10 | 17 | **Google** |
| `10_font_sizes` | 0 | 6 | **Google** |
| `43_within_10pt_x` | 7 | 12 | **Google** |
| `05_chars_extra` | 11 | 13 | **Google** |
| `34c_span_weight_match` | 1 | 3 | **Google** |
| `34b_span_colour_match` | 0 | 2 | **Google** |
| `36_underline_rules` | 1 | 2 | **Google** |
| `31_pages_lost_their_text` | 0 | 1 | **Google** |
| `38_list_markers` | 0 | 1 | **Google** |
| `46_text_crossing_rule` | 0 | 1 | **Google** |
| `28_clipped_at_edge` | 8 | 8 | same |
| `35_rotation` | 4 | 4 | same |
| `51_field_values` | 2 | 2 | same |
| `66_table_cell_width` | 2 | 2 | same |
| `37_super_subscript` | 1 | 1 | same |
| `40_link_targets` | 1 | 1 | same |
| `42_justification_edges` | 1 | 1 | same |
| `50_annotation_text` | 1 | 1 | same |
| `52_outline` | 1 | 1 | same |
| `62_table_columns` | 1 | 1 | same |
| `26_text_overlap` | 1 | 0 | LibreOffice |
| `27_text_off_page` | 1 | 0 | LibreOffice |
| `34a_span_size_match` | 1 | 0 | LibreOffice |
| `14_filled_shapes` | 3 | 0 | LibreOffice |

## Constructs LibreOffice honours and Google does not

* `10_font_sizes` - 6 documents
* `34b_span_colour_match` - 2 documents
* `31_pages_lost_their_text` - 1 documents
* `38_list_markers` - 1 documents
* `46_text_crossing_rule` - 1 documents

## Constructs Google honours and LibreOffice does not

* `14_filled_shapes` - 3 documents
* `26_text_overlap` - 1 documents
* `27_text_off_page` - 1 documents
* `34a_span_size_match` - 1 documents

