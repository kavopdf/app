# Google Docs vs LibreOffice - the 42 checks, 54 documents

Same source PDF, same instrument. Only the renderer differs.

    LibreOffice : 25 of 54 pass every check offered
    Google Docs : 0 of 54 pass every check offered

## Which engine each half was measured on

    measured on        : 8ed6314ca0c29f8c
    tree now           : 8ed6314ca0c29f8c
    Google on the tree engine      : 54 of 54 pairs
    LibreOffice on the tree engine : 54 of 54 pairs

## Where they disagree

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `18_displacement` | 6 | 45 | **Google** |
| `23_line_pitch` | 0 | 33 | **Google** |
| `04_chars_missing` | 1 | 20 | **Google** |
| `17_matched_runs` | 2 | 19 | **Google** |
| `45_char_accuracy` | 1 | 16 | **Google** |
| `44_header_footer` | 1 | 14 | **Google** |
| `60_text_column_right_edge` | 4 | 15 | **Google** |
| `13_text_colours` | 8 | 18 | **Google** |
| `59_shape_anchor` | 3 | 11 | **Google** |
| `25_invisible_text` | 0 | 8 | **Google** |
| `10_font_sizes` | 0 | 6 | **Google** |
| `47_margins` | 9 | 14 | **Google** |
| `05_chars_extra` | 11 | 13 | **Google** |
| `43_within_10pt_x` | 6 | 8 | **Google** |
| `31_pages_lost_their_text` | 0 | 1 | **Google** |
| `38_list_markers` | 0 | 1 | **Google** |
| `61_blank_not_filled` | 0 | 1 | **Google** |
| `28_clipped_at_edge` | 8 | 8 | same |
| `51_field_values` | 2 | 2 | same |
| `66_table_cell_width` | 2 | 2 | same |
| `34c_span_weight_match` | 1 | 1 | same |
| `35_rotation` | 1 | 1 | same |
| `36_underline_rules` | 1 | 1 | same |
| `37_super_subscript` | 1 | 1 | same |
| `42_justification_edges` | 1 | 1 | same |
| `50_annotation_text` | 1 | 1 | same |
| `52_outline` | 1 | 1 | same |
| `62_table_columns` | 1 | 1 | same |
| `26_text_overlap` | 1 | 0 | LibreOffice |
| `27_text_off_page` | 1 | 0 | LibreOffice |
| `34a_span_size_match` | 1 | 0 | LibreOffice |
| `14_filled_shapes` | 3 | 0 | LibreOffice |

## Constructs LibreOffice honours and Google does not

* `23_line_pitch` - 33 documents
* `25_invisible_text` - 8 documents
* `10_font_sizes` - 6 documents
* `31_pages_lost_their_text` - 1 documents
* `38_list_markers` - 1 documents
* `61_blank_not_filled` - 1 documents

## Constructs Google honours and LibreOffice does not

* `14_filled_shapes` - 3 documents
* `26_text_overlap` - 1 documents
* `27_text_off_page` - 1 documents
* `34a_span_size_match` - 1 documents

