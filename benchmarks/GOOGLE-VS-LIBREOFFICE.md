# Google Docs vs LibreOffice - the 42 checks, 236 documents

Same source PDF, same instrument. Only the renderer differs.

    LibreOffice : 97 of 236 pass every check offered
    Google Docs : 64 of 236 pass every check offered

## Which engine each half was measured on

    engine in the tree : fcd536d1c5423b13
    Google on it       : 236 of 236 pairs
    LibreOffice on it  : 72 of 236 pairs

A pair whose two halves were measured on two engines is not a pair: the LibreOffice
column describes the .docx an older engine wrote. Read a row as a construct Google
drops only for the 72 pairs where both halves are on the engine above.

## Where they disagree

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `04_chars_missing` | 5 | 66 | **Google** |
| `45_char_accuracy` | 2 | 42 | **Google** |
| `13_text_colours` | 7 | 40 | **Google** |
| `17_matched_runs` | 9 | 41 | **Google** |
| `18_displacement` | 95 | 119 | **Google** |
| `44_header_footer` | 1 | 22 | **Google** |
| `59_shape_anchor` | 36 | 55 | **Google** |
| `60_text_column_right_edge` | 23 | 42 | **Google** |
| `27_text_off_page` | 2 | 19 | **Google** |
| `47_margins` | 28 | 38 | **Google** |
| `05_chars_extra` | 13 | 20 | **Google** |
| `26_text_overlap` | 9 | 16 | **Google** |
| `10_font_sizes` | 2 | 8 | **Google** |
| `23_line_pitch` | 1 | 6 | **Google** |
| `46_text_crossing_rule` | 1 | 6 | **Google** |
| `43_within_10pt_x` | 17 | 21 | **Google** |
| `28_clipped_at_edge` | 5 | 8 | **Google** |
| `25_invisible_text` | 1 | 4 | **Google** |
| `38_list_markers` | 2 | 4 | **Google** |
| `31_pages_lost_their_text` | 0 | 1 | **Google** |
| `35_rotation` | 12 | 12 | same |
| `34c_span_weight_match` | 6 | 6 | same |
| `37_super_subscript` | 6 | 6 | same |
| `66_table_cell_width` | 6 | 6 | same |
| `53_embedded_faces` | 4 | 4 | same |
| `63_table_rows` | 4 | 4 | same |
| `34a_span_size_match` | 3 | 3 | same |
| `62_table_columns` | 3 | 3 | same |
| `51_field_values` | 2 | 2 | same |
| `36_underline_rules` | 1 | 1 | same |
| `40_link_targets` | 1 | 1 | same |
| `50_annotation_text` | 1 | 1 | same |
| `52_outline` | 1 | 1 | same |
| `64_table_span_across` | 1 | 1 | same |
| `65_table_span_down` | 1 | 1 | same |
| `42_justification_edges` | 5 | 2 | LibreOffice |
| `14_filled_shapes` | 4 | 0 | LibreOffice |

## Constructs LibreOffice honours and Google does not

* `31_pages_lost_their_text` - 1 documents

## Constructs Google honours and LibreOffice does not

* `14_filled_shapes` - 4 documents

## The two carriers already named - do not re-derive

* `32_stroke_lines` - a rule is emitted as a floating `<w:drawing>`; Google drops the shape and keeps
  the anchor. See `FINDINGS/RULES-ARE-DRAWINGS-GOOGLE-DROPS-THEM.md`.
* `05_chars_extra` - the same anchor, counted as a character.

Engine code is not changed by this pass. Four fixes were tried against Google and all four were
worse or neutral (`FINDINGS/GOOGLE-LAYOUT-THREE-FIXES-TRIED.md`); this table is what makes the next
attempt an informed one.
