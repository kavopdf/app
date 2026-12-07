# gverify - Google measurement finished, capability table written

**Stage: classify.** All 244 documents now carry a Google result: 236 scored, 8 refused on page count. 172 documents fail at least one check, 64 pass every check offered.

The corpus was cold at the start of this run, so the .docx set was rebuilt first (244 converted in 2.8 min across 8 workers, engine fcd536d1c5423b13), then every remaining document was staged, converted to a Google Doc, exported and scored. Everything is committed and pushed: the results in `benchmarks/gverify/` and the table in `benchmarks/GOOGLE-VS-LIBREOFFICE.md`.

## Where Google fails most - fix the class, not the document

| check | docs failing |
|---|---:|
| `18_displacement` | 119 |
| `04_chars_missing` | 66 |
| `59_shape_anchor` | 55 |
| `60_text_column_right_edge` | 42 |
| `45_char_accuracy` | 42 |
| `17_matched_runs` | 41 |
| `13_text_colours` | 40 |
| `47_margins` | 38 |
| `44_header_footer` | 22 |
| `43_within_10pt_x` | 21 |

## The capability table

LibreOffice passes 97 of 236; Google passes 64 of 236. On the checks where they disagree, Google is stricter on `04_chars_missing` (66 to 5), `45_char_accuracy` (42 to 2), `13_text_colours` (40 to 7) and `17_matched_runs` (41 to 9); LibreOffice is stricter only on `42_justification_edges` (5 to 2) and `14_filled_shapes` (4 to 0).

One caveat the table states in its own header: only 72 of 236 LibreOffice halves were measured on the engine in the tree, so a row is a construct Google drops only for those pairs. The LibreOffice column is the next thing to fill - that is the matrix stage.

## What is next

Stage is classify: the classifier groups these failures into classes in `benchmarks/DEFECT-CLASSES-GOOGLE.md`. The two known carriers are unchanged - `32_stroke_lines` (a rule emitted as a floating drawing, which Google drops and leaves the anchor) and `05_chars_extra` (that anchor counted as a character). No engine code was touched.
