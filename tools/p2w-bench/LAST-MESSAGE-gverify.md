# gverify - Google measurement pass

Stage: `measure-google`. **122 of 244** documents carry a Google result on the engine in the tree;
**122 to go**. This run measured a fresh slice and committed every verdict.

| verdict | documents |
|---|---:|
| verified (Google result on the current engine) | 122 |
| pass every check offered | 6 |
| fail at least one check | 60 |
| refused (page count) | 56 |

A refused document is not a pass. The refusals are Google rendering a one-page source onto two pages,
and they are counted separately, exactly as the brief requires.

## Which checks fail, and how many documents

| check | documents failing |
|---|---:|
| `18_displacement` | 57 |
| `23_line_pitch` | 25 |
| `04_chars_missing` | 18 |
| `45_char_accuracy` | 16 |
| `59_shape_anchor` | 16 |
| `17_matched_runs` | 15 |
| `13_text_colours` | 14 |
| `60_text_column_right_edge` | 12 |
| `47_margins` | 10 |
| `25_invisible_text` | 9 |

`18_displacement` and `23_line_pitch` are the two that cost the most documents, and both are the
flow-versus-absolute-position question already recorded in the findings, not a new class.

## What the pair of renderers says

The table still cannot compare pass rates across the two halves: Google is **122 of 122** on the engine
in the tree, LibreOffice is **0 of 244** - every LibreOffice row was measured on an older engine and is
queued for re-measure. The matrix reads 92 pairs, Google passing every check on **6** of them against
LibreOffice on **56**.

## Next

Stage is still `measure-google`: measure more documents through Google. The LibreOffice half of the
pair is the `matrix` stage and belongs to that slot, not to this one.
