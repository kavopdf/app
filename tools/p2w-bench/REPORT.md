# gverify - 18 Dec 2026

**Stage: classify.** The Google side is complete and the capability table is regenerated and committed.

244 documents measured through Google: 241 scored, 3 refused on page count. 13 pass every check offered, 228 fail at least one.

| | LibreOffice | Google Docs |
|---|---:|---:|
| pass every check offered | 68 of 241 | 13 of 241 |

Both halves now sit on the tree engine: Google 241 of 241 pairs, LibreOffice 241 of 241 pairs. The LibreOffice backlog is cleared - the two stale results were re-measured in this run, so the table compares one engine with one engine.

## Which checks cost the most documents

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 137 | 214 |
| `59_shape_anchor` | 47 | 76 |
| `23_line_pitch` | 15 | 61 |
| `04_chars_missing` | 6 | 58 |
| `60_text_column_right_edge` | 26 | 51 |
| `17_matched_runs` | 12 | 49 |
| `45_char_accuracy` | 2 | 42 |
| `13_text_colours` | 9 | 41 |
| `47_margins` | 31 | 39 |

Three constructs Google drops outright and LibreOffice honours: `51_field_values` (2 documents), `31_pages_lost_their_text` (1), `34b_span_colour_match` (1). Two go the other way: `14_filled_shapes` (4) and `34a_span_size_match` (2).

The 3 refusals are page-count, not layout: 041122-Account_Opening_Form and Account_Opening_Form_Fillable_filled each render 12 pages for 9, Prakashan_Print_Fidelity_Handbook renders 11 for 10.

**Next:** classify the 228 failing documents into classes - the classifier cron's stage, not this one.
