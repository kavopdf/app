# Google Docs vs LibreOffice - the 42 checks, 230 documents

Same source PDF, same instrument. Only the renderer differs.

    LibreOffice : 68 of 230 pass every check offered
    Google Docs : 13 of 230 pass every check offered

## Which engine each half was measured on

    measured on        : 1f222952ba07cfbe
    tree now           : 1f222952ba07cfbe
    Google on the tree engine      : 230 of 230 pairs
    LibreOffice on the tree engine : 230 of 230 pairs

## Where they disagree

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `23_line_pitch` | 12 | 109 | **Google** |
| `18_displacement` | 125 | 204 | **Google** |
| `04_chars_missing` | 6 | 54 | **Google** |
| `45_char_accuracy` | 1 | 39 | **Google** |
| `17_matched_runs` | 12 | 46 | **Google** |
| `13_text_colours` | 9 | 41 | **Google** |
| `59_shape_anchor` | 47 | 75 | **Google** |
| `60_text_column_right_edge` | 25 | 49 | **Google** |
| `44_header_footer` | 9 | 27 | **Google** |
| `25_invisible_text` | 4 | 16 | **Google** |
| `47_margins` | 28 | 38 | **Google** |
| `43_within_10pt_x` | 17 | 23 | **Google** |
| `10_font_sizes` | 1 | 7 | **Google** |
| `05_chars_extra` | 14 | 16 | **Google** |
| `34c_span_weight_match` | 5 | 7 | **Google** |
| `38_list_markers` | 1 | 3 | **Google** |
| `34b_span_colour_match` | 0 | 2 | **Google** |
| `51_field_values` | 0 | 2 | **Google** |
| `26_text_overlap` | 11 | 12 | **Google** |
| `31_pages_lost_their_text` | 0 | 1 | **Google** |
| `46_text_crossing_rule` | 0 | 1 | **Google** |
| `35_rotation` | 12 | 12 | same |
| `28_clipped_at_edge` | 8 | 8 | same |
| `37_super_subscript` | 6 | 6 | same |
| `66_table_cell_width` | 6 | 6 | same |
| `63_table_rows` | 4 | 4 | same |
| `53_embedded_faces` | 3 | 3 | same |
| `62_table_columns` | 3 | 3 | same |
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

## Constructs Google honours and LibreOffice does not

* `14_filled_shapes` - 4 documents
* `01_page_count` - 3 documents
* `55_orientation_mix` - 3 documents
* `34a_span_size_match` - 2 documents
* `32_stroke_lines` - 1 documents

