# Google Docs vs LibreOffice - the 42 checks, 222 documents

Same source PDF, same instrument. Only the renderer differs.

    LibreOffice : 64 of 222 pass every check offered
    Google Docs : 13 of 222 pass every check offered

## Which engine each half was measured on

    measured on        : 077d6e8750ab51e4
    tree now           : 077d6e8750ab51e4
    Google on the tree engine      : 222 of 222 pairs
    LibreOffice on the tree engine : 222 of 222 pairs

## Where they disagree

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `23_line_pitch` | 18 | 104 | **Google** |
| `18_displacement` | 122 | 196 | **Google** |
| `04_chars_missing` | 8 | 57 | **Google** |
| `45_char_accuracy` | 4 | 43 | **Google** |
| `17_matched_runs` | 16 | 49 | **Google** |
| `13_text_colours` | 9 | 39 | **Google** |
| `59_shape_anchor` | 46 | 71 | **Google** |
| `60_text_column_right_edge` | 27 | 49 | **Google** |
| `44_header_footer` | 12 | 30 | **Google** |
| `25_invisible_text` | 7 | 19 | **Google** |
| `47_margins` | 30 | 39 | **Google** |
| `10_font_sizes` | 4 | 10 | **Google** |
| `38_list_markers` | 2 | 7 | **Google** |
| `43_within_10pt_x` | 20 | 24 | **Google** |
| `05_chars_extra` | 19 | 21 | **Google** |
| `34c_span_weight_match` | 6 | 8 | **Google** |
| `32_stroke_lines` | 3 | 5 | **Google** |
| `51_field_values` | 1 | 3 | **Google** |
| `31_pages_lost_their_text` | 0 | 2 | **Google** |
| `34b_span_colour_match` | 0 | 2 | **Google** |
| `39_image_position` | 1 | 2 | **Google** |
| `46_text_crossing_rule` | 0 | 1 | **Google** |
| `35_rotation` | 11 | 11 | same |
| `37_super_subscript` | 9 | 9 | same |
| `28_clipped_at_edge` | 8 | 8 | same |
| `01_page_count` | 7 | 7 | same |
| `55_orientation_mix` | 7 | 7 | same |
| `66_table_cell_width` | 7 | 7 | same |
| `62_table_columns` | 5 | 5 | same |
| `63_table_rows` | 5 | 5 | same |
| `53_embedded_faces` | 3 | 3 | same |
| `65_table_span_down` | 3 | 3 | same |
| `52_outline` | 2 | 2 | same |
| `40_link_targets` | 1 | 1 | same |
| `50_annotation_text` | 1 | 1 | same |
| `64_table_span_across` | 1 | 1 | same |
| `36_underline_rules` | 4 | 3 | LibreOffice |
| `26_text_overlap` | 11 | 9 | LibreOffice |
| `34a_span_size_match` | 4 | 2 | LibreOffice |
| `27_text_off_page` | 3 | 1 | LibreOffice |
| `14_filled_shapes` | 7 | 2 | LibreOffice |
| `42_justification_edges` | 7 | 1 | LibreOffice |

## Constructs LibreOffice honours and Google does not

* `31_pages_lost_their_text` - 2 documents
* `34b_span_colour_match` - 2 documents
* `46_text_crossing_rule` - 1 documents

