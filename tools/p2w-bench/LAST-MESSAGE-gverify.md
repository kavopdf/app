**gverify - 61 of 244 measured through Google**

Stage `measure-google`. Corpus 244 documents; 61 carry a Google result on the engine in the tree (`fcd536d1c5423b13`). Next: measure 20 more.

Of the 61: **18** pass every check offered, **35** fail at least one, **8** refused on page count. A refused document is not a pass.

| check | documents failing |
|---|---:|
| `18_displacement` | 22 |
| `04_chars_missing` | 20 |
| `13_text_colours` | 17 |
| `59_shape_anchor` | 15 |
| `45_char_accuracy` | 12 |
| `35_rotation` | 11 |
| `17_matched_runs` | 10 |
| `60_text_column_right_edge` | 9 |
| `43_within_10pt_x` | 4 |
| `63_table_rows` | 3 |
| `47_margins` | 3 |
| `44_header_footer` | 3 |

Everything below that is 2 documents or fewer: `46_text_crossing_rule`, `26_text_overlap`, `27_text_off_page`, and five checks at 1 each.

**The engine moved mid-run, and the measurement was restarted on it.** A fixer commit landed while this slot was cloning, so the corpus was re-converted to `fcd536d1c5423b13` and every result measured before that re-conversion was re-measured. That is why the stage still reads `measure-google` with 244 documents behind it rather than finishing.

**The cross-renderer table cannot name a construct yet.** `--matrix` puts Google at 64 of 236 passing every check offered and LibreOffice at 97 of 236, but LibreOffice on this engine is 0 of 236 pairs, so the two halves describe different .docx. Only the Google column is a measurement of the engine in the tree; the disagreement rows are not evidence until the LibreOffice half is re-measured on it.

Results are committed and pushed; `benchmarks/gverify/` carries all 61.
