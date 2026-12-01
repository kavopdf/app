# gverify 01 Dec — the Google measurement is complete

**214 of 214 documents now have a Google result.** The four that were missing had no `.docx` at all: the corpus cache on this engine was short, so `corpus-convert.py --ensure` built the rest (2.4 min, 6 workers) and the four were measured. None of them refused.

| | |
|---|---:|
| verified | 214 |
| scored | 206 |
| refused (page count) | 8 |
| pass every check offered | 52 |
| fail at least one | 154 |

## Which check fails how many documents

| check | documents |
|---|---:|
| `18_displacement` | 107 |
| `04_chars_missing` | 54 |
| `59_shape_anchor` | 48 |
| `60_text_column_right_edge` | 48 |
| `45_char_accuracy` | 33 |
| `13_text_colours` | 32 |
| `47_margins` | 27 |
| `17_matched_runs` | 26 |
| `26_text_overlap` | 19 |
| `44_header_footer` | 19 |
| `27_text_off_page` | 17 |
| `43_within_10pt_x` | 13 |
| `35_rotation` | 12 |
| `46_text_crossing_rule` | 11 |
| `10_font_sizes` | 6 |
| `66_table_cell_width` | 6 |

## The pair, which is what names a construct

`benchmarks/GOOGLE-VS-LIBREOFFICE.md` is regenerated from `--matrix` on engine `a05b20eb05fe0fc8`, with 206 of 206 pairs carrying both halves on that engine.

| renderer | pass every check offered |
|---|---:|
| LibreOffice | 88 of 206 |
| Google Docs | 52 of 206 |

The constructs LibreOffice honours and Google does not, from the same table: `44_header_footer` 19 documents, `46_text_crossing_rule` 11, `10_font_sizes` 6, `23_line_pitch` 4, `32_stroke_lines` 4, `31_pages_lost_their_text` 1, `42_justification_edges` 1. Google honours `14_filled_shapes` on 3 documents LibreOffice does not.

## Stage

**stage: `classify`** — the measurement stage is finished, so this cron stops here. Next: classify 154 failing documents, which belongs to the classifier cron. No engine code was touched.
