**classify - done. Stage is now fix.**

The defect-class table was regenerated from the Google results and committed; stage.py now reads `fix`.

| | |
|---|---:|
| documents measured through Google | 244 |
| pass every check offered | 0 |
| fail at least one check | 54 |
| refused (page count) | 190 |

Google and LibreOffice halves are both complete on the tree engine: 244 of 244 each. In the paired capability table, LibreOffice passes 27 of 54 and Google passes 0 of 54.

Failures by check, worst first - fix the class, not the document:

| check | docs |
|---|---:|
| `18_displacement` | 45 |
| `23_line_pitch` | 32 |
| `04_chars_missing` | 20 |
| `17_matched_runs` | 19 |
| `13_text_colours` | 18 |
| `45_char_accuracy` | 16 |
| `60_text_column_right_edge` | 15 |
| `44_header_footer` | 14 |
| `47_margins` | 13 |
| `59_shape_anchor` | 11 |
| `05_chars_extra` | 11 |
| `25_invisible_text` | 8 |
| `43_within_10pt_x` | 8 |
| `28_clipped_at_edge` | 8 |
| `10_font_sizes` | 6 |

The remaining checks cost 2 or 1 documents each: `66_table_cell_width`, `51_field_values`, `31_pages_lost_their_text`, `35_rotation`, `50_annotation_text`, `62_table_columns`, `52_outline`, `38_list_markers`, `34c_span_weight_match`, `36_underline_rules`, `37_super_subscript`.

Next: the fixer takes one class at a time; 54 documents still fail a check.
