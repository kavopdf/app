**gverify — stage `classify`: capability table regenerated and committed**

The Google measurement is complete: 214 verified, 206 scored, 8 refused on page count. 52 pass every check offered, 154 fail at least one. The LibreOffice half is complete too — both renderers sit on 206 of 206 pairs at engine 2d7332b40254490c — so there is no LibreOffice backlog to clear and `--lo-stale` found nothing stale.

The deliverable of this stage is `benchmarks/GOOGLE-VS-LIBREOFFICE.md`, rewritten from the committed JSON and pushed. Where the two renderers disagree:

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 89 | 107 |
| `04_chars_missing` | 2 | 54 |
| `59_shape_anchor` | 39 | 49 |
| `60_text_column_right_edge` | 15 | 48 |
| `13_text_colours` | 1 | 32 |
| `45_char_accuracy` | 1 | 32 |
| `17_matched_runs` | 2 | 26 |
| `47_margins` | 14 | 26 |
| `44_header_footer` | 0 | 19 |
| `26_text_overlap` | 3 | 19 |

LibreOffice passes 88 of 206; Google Docs passes 52 of 206. Seven constructs are honoured by LibreOffice and dropped by Google — `44_header_footer` on 19 documents, `46_text_crossing_rule` on 11, `10_font_sizes` on 6, `23_line_pitch` on 4, `32_stroke_lines` on 4, `31_pages_lost_their_text` on 1, `42_justification_edges` on 1 — and `14_filled_shapes` runs the other way, failing 3 documents in LibreOffice and none in Google.

Top failing checks overall: `18_displacement` 107 documents, `04_chars_missing` 54, `59_shape_anchor` 49, `60_text_column_right_edge` 48, `13_text_colours` 32.

Stage stays `classify`: next is to classify the 154 failing documents. That table belongs to the classifier cron, so this run stops here — no engine code touched.
