# Google Docs vs LibreOffice - the 42 checks, 244 documents

Same source PDF, same instrument. Only the renderer differs.

    on the engine in the tree        <- the only number that can be acted on
      LibreOffice : 74 of 244 current pairs pass every check offered
      Google Docs : 28 of 244 current pairs pass every check offered
    across all engines               <- the honest total, including rows not re-measured
      LibreOffice : 74 of 244 pairs pass every check offered
      Google Docs : 28 of 244 pairs pass every check offered

## Which engine each half was measured on

    measured on        : the bytes this tree builds - both halves, 244 of 244 pairs
    tree now           : f909929be1cbc03c
    Google on the tree engine      : 244 of 244 pairs
    LibreOffice on the tree engine : 244 of 244 pairs

## Where they disagree

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `18_displacement` | 148 | 208 | **Google** |
| `04_chars_missing` | 9 | 61 | **Google** |
| `45_char_accuracy` | 2 | 45 | **Google** |
| `17_matched_runs` | 18 | 57 | **Google** |
| `23_line_pitch` | 17 | 53 | **Google** |
| `13_text_colours` | 1 | 34 | **Google** |
| `59_shape_anchor` | 51 | 74 | **Google** |
| `60_text_column_right_edge` | 36 | 55 | **Google** |
| `44_header_footer` | 12 | 30 | **Google** |
| `25_invisible_text` | 6 | 15 | **Google** |
| `43_within_10pt_x` | 26 | 33 | **Google** |
| `10_font_sizes` | 5 | 10 | **Google** |
| `38_list_markers` | 2 | 7 | **Google** |
| `47_margins` | 40 | 44 | **Google** |
| `26_text_overlap` | 13 | 15 | **Google** |
| `05_chars_extra` | 10 | 12 | **Google** |
| `32_stroke_lines` | 2 | 4 | **Google** |
| `51_field_values` | 1 | 3 | **Google** |
| `34c_span_weight_match` | 6 | 7 | **Google** |
| `46_text_crossing_rule` | 1 | 2 | **Google** |
| `31_pages_lost_their_text` | 0 | 1 | **Google** |
| `34b_span_colour_match` | 0 | 1 | **Google** |
| `37_super_subscript` | 9 | 9 | same |
| `66_table_cell_width` | 8 | 8 | same |
| `63_table_rows` | 6 | 6 | same |
| `53_embedded_faces` | 5 | 5 | same |
| `62_table_columns` | 5 | 5 | same |
| `65_table_span_down` | 3 | 3 | same |
| `35_rotation` | 2 | 2 | same |
| `52_outline` | 2 | 2 | same |
| `64_table_span_across` | 1 | 1 | same |
| `27_text_off_page` | 2 | 1 | LibreOffice |
| `40_link_targets` | 1 | 0 | LibreOffice |
| `34a_span_size_match` | 4 | 2 | LibreOffice |
| `36_underline_rules` | 4 | 2 | LibreOffice |
| `42_justification_edges` | 7 | 4 | LibreOffice |
| `14_filled_shapes` | 5 | 2 | LibreOffice |

## Constructs LibreOffice honours and Google does not

* `31_pages_lost_their_text` - 1 documents
* `34b_span_colour_match` - 1 documents

## Constructs Google honours and LibreOffice does not

* `40_link_targets` - 1 documents

