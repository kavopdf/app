**gverify — classify done, stage is now `fix`**

The stage was `classify` when this run started. I regenerated the Google class table from the committed measurements and committed it; `stage.py` now reads `fix`, which is not mine, so this run stops here.

**Measurement state** (from `stage.py` and `gverify.py --report`)

    corpus     214 documents
    measured   214 through Google (206 scored, 8 refused)
    failing    156 documents

Of the 206 the instrument can score, 50 pass every check offered and 156 fail at least one. The 8 refused are page-count refusals, counted separately and not as passes.

**The renderer pair** (from `gverify.py --matrix`, 206 documents with both renders)

| renderer | passes every check offered |
|---|---:|
| LibreOffice | 86 of 206 |
| Google Docs | 50 of 206 |

Both halves are on engine `a05b20eb05fe0fc8`: 206 of 206 pairs for each renderer.

**Which check fails how many documents in Google**

| check | Google fails | LibreOffice fails |
|---|---:|---:|
| `18_displacement` | 108 | 89 |
| `60_text_column_right_edge` | 59 | 18 |
| `04_chars_missing` | 54 | 2 |
| `59_shape_anchor` | 50 | 39 |
| `45_char_accuracy` | 33 | 2 |
| `13_text_colours` | 32 | 1 |
| `17_matched_runs` | 29 | 5 |
| `47_margins` | 27 | 15 |
| `26_text_overlap` | 19 | 3 |
| `44_header_footer` | 19 | 0 |
| `27_text_off_page` | 17 | 2 |
| `43_within_10pt_x` | 13 | 7 |

**Constructs LibreOffice honours and Google does not**: `44_header_footer` 19 documents, `10_font_sizes` 6, `46_text_crossing_rule` 6, `23_line_pitch` 4, `32_stroke_lines` 4, `31_pages_lost_their_text` 1, `42_justification_edges` 1. The reverse, Google honours and LibreOffice does not: `14_filled_shapes` 3 documents.

**What moved this run.** The class table was behind the measurement: it carried `17_matched_runs` and `32_stroke_lines` at a higher document count than the committed results support, and its Google pass count was lower than the measurement's 50 — the engine commits made after the last regeneration had landed without the table being rebuilt. Regenerated from `benchmarks/gverify/` and `benchmarks/gverify-lo/`, it now agrees with `gverify.py --report`. The matrix file `benchmarks/GOOGLE-VS-LIBREOFFICE.md` already matched `gverify.py --matrix` exactly, so it was left untouched.

**Next**: the fixer takes one class at a time — `18_displacement` is the largest in Google and is not a Google-only gap, while `60_text_column_right_edge` and `04_chars_missing` are the widest gaps between the two renderers.
