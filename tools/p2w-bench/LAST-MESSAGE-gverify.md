**gverify 17 Dec 17:23 IST - stage was `classify`, and the tables are committed**

The evidence on disk said `classify`, so this run regenerated the two tables and stopped there. `stage.py` now reads `fix`.

| | value |
|---|---:|
| corpus | 244 documents |
| measured through Google | 244 |
| scored | 237 |
| refused on page count | 7 |
| pass every check offered | 13 |
| fail at least one check | 224 |

**Both renderers, same 237 documents**

| renderer | pass every check offered |
|---|---:|
| LibreOffice | 76 of 237 |
| Google Docs | 13 of 237 |

**The checks that separate them** - Google fails, LibreOffice passes, so the construct is one LibreOffice honours and Google drops:

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 133 | 211 |
| `59_shape_anchor` | 47 | 74 |
| `23_line_pitch` | 14 | 60 |
| `04_chars_missing` | 6 | 55 |
| `60_text_column_right_edge` | 25 | 50 |
| `17_matched_runs` | 11 | 47 |
| `13_text_colours` | 1 | 41 |
| `45_char_accuracy` | 1 | 40 |
| `47_margins` | 29 | 36 |
| `44_header_footer` | 9 | 27 |

Four checks Google fails and LibreOffice never does: `28_clipped_at_edge` (8 documents), `51_field_values` (2), `31_pages_lost_their_text` (1), `34b_span_colour_match` (1). Two go the other way, `14_filled_shapes` (4) and `34a_span_size_match` (2).

**Committed** `6746f554d`: `benchmarks/DEFECT-CLASSES-GOOGLE.md` (a row for every failing document), `benchmarks/DOCS-RANKING-GOOGLE.md`, and `benchmarks/GOOGLE-VS-LIBREOFFICE.md` regenerated from `gverify.py --matrix`. The LibreOffice column reads higher than in the last committed copy of that table, so the capability table was stale, not just old.

**Two things the fixer needs to know.** The capability table's own header still prints `MOVED: this table is stale` because the header names the most common engine stamp among the rows (7cef7b3b4a2da27c) while the tree holds cc26032089ec6e51; `--report` says all 244 results are current against the tree engine because their document.xml is the hash this build emits. That banner is a known tool defect, already in `BLOCKERS.md`, and no engine commit landed this run to fix it.

A refused document is not a pass: the 7 page-count refusals are counted separately in both tables, not folded into the pass count.

**Next**: `fix` - one class at a time, starting where the gap is widest, `18_displacement` at 211 documents.
