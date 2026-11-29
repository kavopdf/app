## gverify — classify done, the stage has moved to fix

`stage.py` now reads **fix**, and the table it was waiting for is committed.

    corpus  : 214 documents
    measured: 214 through Google (206 scored, 8 refused)
    failing : 158 documents

`gverify.py --report`: 214 verified, 48 pass every check offered, 158 fail at least one, 8 refused on
page count.

### What this run did

`classify_google.py` regenerated `benchmarks/DEFECT-CLASSES-GOOGLE.md` from `benchmarks/gverify/` and
`benchmarks/gverify-lo/` and it is committed and pushed. The counts did not move; only the
table's regeneration stamp was behind `benchmarks/gverify/`, which had moved when the relay refreshed one
verdict. The old table was accurate, its clock was not, and that is exactly what `stage.py` reads.

The capability table in `benchmarks/GOOGLE-VS-LIBREOFFICE.md` still matches `gverify.py --matrix` line
for line: LibreOffice 112 of 206 pass, Google 48 of 206, both halves on engine f4ce54f257d15f1c.

### The gap, by check

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 51 | 111 |
| `04_chars_missing` | 2 | 54 |
| `59_shape_anchor` | 16 | 51 |
| `60_text_column_right_edge` | 15 | 48 |
| `45_char_accuracy` | 2 | 33 |
| `13_text_colours` | 1 | 32 |
| `47_margins` | 15 | 27 |
| `17_matched_runs` | 2 | 26 |
| `44_header_footer` | 0 | 19 |
| `26_text_overlap` | 3 | 18 |

Constructs LibreOffice honours and Google does not, in full: `44_header_footer` 19 documents,
`10_font_sizes` 6, `32_stroke_lines` 4, `23_line_pitch` 3, `46_text_crossing_rule` 3,
`31_pages_lost_their_text` 1, `42_justification_edges` 1.

### Next

Fix one class at a time, 158 documents still failing. Not this cron's stage — nothing was measured
here, no engine code was touched.
