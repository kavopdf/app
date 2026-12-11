# Google Docs vs LibreOffice - the 42 checks, 221 documents

Same source PDF, same instrument. Only the renderer differs.

    LibreOffice : 66 of 221 pass every check offered
    Google Docs : 13 of 221 pass every check offered

## Which engine each half was measured on

    measured on        : fd52b32025558764
    tree now           : fd52b32025558764
    Google on the tree engine      : 221 of 221 pairs
    LibreOffice on the tree engine : 221 of 221 pairs

## Where they disagree

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `23_line_pitch` | 14 | 102 | **Google** |
| `18_displacement` | 119 | 195 | **Google** |
| `04_chars_missing` | 6 | 53 | **Google** |
| `45_char_accuracy` | 1 | 38 | **Google** |
| `17_matched_runs` | 11 | 43 | **Google** |
| `13_text_colours` | 9 | 41 | **Google** |
| `59_shape_anchor` | 45 | 72 | **Google** |
| `60_text_column_right_edge` | 24 | 46 | **Google** |
| `44_header_footer` | 9 | 27 | **Google** |
| `25_invisible_text` | 4 | 18 | **Google** |
| `47_margins` | 27 | 36 | **Google** |
| `10_font_sizes` | 1 | 7 | **Google** |
| `43_within_10pt_x` | 16 | 21 | **Google** |
| `05_chars_extra` | 14 | 16 | **Google** |
| `34c_span_weight_match` | 5 | 7 | **Google** |
| `38_list_markers` | 1 | 3 | **Google** |
| `34b_span_colour_match` | 0 | 2 | **Google** |
| `51_field_values` | 0 | 2 | **Google** |
| `31_pages_lost_their_text` | 0 | 1 | **Google** |
| `46_text_crossing_rule` | 0 | 1 | **Google** |
| `61_blank_not_filled` | 0 | 1 | **Google** |
| `35_rotation` | 12 | 12 | same |
| `26_text_overlap` | 9 | 9 | same |
| `28_clipped_at_edge` | 8 | 8 | same |
| `37_super_subscript` | 6 | 6 | same |
| `66_table_cell_width` | 5 | 5 | same |
| `63_table_rows` | 4 | 4 | same |
| `62_table_columns` | 3 | 3 | same |
| `53_embedded_faces` | 2 | 2 | same |
| `40_link_targets` | 1 | 1 | same |
| `50_annotation_text` | 1 | 1 | same |
| `52_outline` | 1 | 1 | same |
| `64_table_span_across` | 1 | 1 | same |
| `65_table_span_down` | 1 | 1 | same |
| `36_underline_rules` | 4 | 3 | LibreOffice |
| `32_stroke_lines` | 1 | 0 | LibreOffice |
| `27_text_off_page` | 3 | 1 | LibreOffice |
| `42_justification_edges` | 3 | 1 | LibreOffice |
| `34a_span_size_match` | 2 | 0 | LibreOffice |
| `01_page_count` | 3 | 0 | LibreOffice |
| `55_orientation_mix` | 3 | 0 | LibreOffice |
| `14_filled_shapes` | 4 | 0 | LibreOffice |

## Constructs LibreOffice honours and Google does not

* `34b_span_colour_match` - 2 documents
* `51_field_values` - 2 documents
* `31_pages_lost_their_text` - 1 documents
* `46_text_crossing_rule` - 1 documents
* `61_blank_not_filled` - 1 documents

## Constructs Google honours and LibreOffice does not

* `14_filled_shapes` - 4 documents
* `01_page_count` - 3 documents
* `55_orientation_mix` - 3 documents
* `34a_span_size_match` - 2 documents
* `32_stroke_lines` - 1 documents

