**not my stage - fix**

# gverify — 22 Dec

Stage moved from measure-google to **fix** in this run: the corpus is measured. 244 of 244 documents now carry a Google result, 0 refused on page count. 21 pass every check offered, 223 fail at least one. Both halves sit on the tree engine `bd92cc904b0c3beb` (google 244 of 244, libreoffice 244 of 244), so nothing is left to re-measure on either side.

## The capability table

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `18_displacement` | 147 | 217 | Google |
| `59_shape_anchor` | 50 | 78 | Google |
| `04_chars_missing` | 9 | 61 | Google |
| `23_line_pitch` | 17 | 60 | Google |
| `60_text_column_right_edge` | 36 | 56 | Google |
| `17_matched_runs` | 18 | 53 | Google |
| `47_margins` | 40 | 46 | Google |
| `45_char_accuracy` | 2 | 45 | Google |
| `13_text_colours` | 1 | 33 | Google |
| `43_within_10pt_x` | 25 | 32 | Google |
| `44_header_footer` | 12 | 30 | Google |

On the engine in the tree, LibreOffice passes 70 of 244 pairs and Google Docs passes 21 of 244.

## What the fixer picks up

`18_displacement` alone costs 217 documents — it is the class, not the document. `59_shape_anchor` and `04_chars_missing` follow at 78 and 61.
