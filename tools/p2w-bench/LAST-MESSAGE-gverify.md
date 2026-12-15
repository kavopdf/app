**gverify - classify stage: class table regenerated, stage now fix**

The stage read `classify` at the start of this run, so this run did the classify work and nothing else.

## What was measured

| | |
|---|---:|
| corpus | 244 |
| measured through Google | 244 |
| scored | 231 |
| refused (page count) | 13 |
| pass every check offered | 13 |
| fail at least one | 218 |

All 244 results carry engine `877bcc93804498a0`, the engine in the tree. LibreOffice and Google are both at 244 of 244 on that engine, so the capability table is a real pair on every document, not a pair on two builds.

## What changed this run

`benchmarks/DEFECT-CLASSES-GOOGLE.md` was older than the results: `classify_google.py --check` reported it stale. Regenerated it - 218 failing, 13 clean, 13 refused - and committed it alone. `benchmarks/DOCS-RANKING-GOOGLE.md` came with it. No engine code touched, no measurement taken, nothing in Drive touched.

`benchmarks/GOOGLE-VS-LIBREOFFICE.md` needed nothing: it was regenerated after the newest results and `gverify.py --matrix` today reproduces it byte for byte.

## The capability table, where the two renderers disagree

| check | LibreOffice fails | Google fails | who is stricter |
|---|---:|---:|---|
| `23_line_pitch` | 12 | 109 | Google |
| `18_displacement` | 126 | 205 | Google |
| `04_chars_missing` | 6 | 55 | Google |
| `45_char_accuracy` | 1 | 40 | Google |
| `17_matched_runs` | 12 | 46 | Google |
| `13_text_colours` | 9 | 41 | Google |
| `59_shape_anchor` | 47 | 75 | Google |
| `60_text_column_right_edge` | 25 | 49 | Google |
| `44_header_footer` | 9 | 27 | Google |
| `25_invisible_text` | 4 | 16 | Google |
| `47_margins` | 28 | 38 | Google |
| `43_within_10pt_x` | 17 | 23 | Google |
| `10_font_sizes` | 1 | 7 | Google |
| `05_chars_extra` | 14 | 16 | Google |
| `34c_span_weight_match` | 5 | 7 | Google |
| `38_list_markers` | 1 | 3 | Google |

LibreOffice passes 68 of 231, Google 13 of 231. The gap is the whole point: a check Google fails and LibreOffice passes names a construct LibreOffice honours and Google drops.

## Stage

`stage.py` now reads `fix` - it changed from `classify`. Next: fix one class at a time; 218 documents still fail a check. That is the fixer's stage, not this cron's, so this run stops here.

Two things the next run should not re-derive: the class table is current as of this commit, and the engine is unchanged, so `gverify.py --matrix` will keep reproducing the table above until a measurement moves.
