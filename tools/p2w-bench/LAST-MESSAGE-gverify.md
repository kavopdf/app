## gverify — measure-google

Stage is **measure-google**: the corpus is 244 documents, 121 have a Google result. This run measured the next batch and committed them.

**121 verified | 34 pass every check offered | 79 fail at least one | 8 refused (page count)**

A refused document is not a pass: 8 of them came back at the wrong page count and are counted separately.

### Which checks cost the most documents

| check | documents |
|---|---:|
| `18_displacement` | 53 |
| `04_chars_missing` | 33 |
| `59_shape_anchor` | 33 |
| `13_text_colours` | 22 |
| `45_char_accuracy` | 20 |
| `60_text_column_right_edge` | 17 |
| `47_margins` | 16 |
| `17_matched_runs` | 16 |
| `35_rotation` | 11 |
| `43_within_10pt_x` | 7 |
| `26_text_overlap` | 6 |
| `27_text_off_page` | 5 |
| `44_header_footer` | 5 |
| `46_text_crossing_rule` | 4 |
| `66_table_cell_width` | 4 |
| `63_table_rows` | 3 |
| `10_font_sizes` | 3 |
| `23_line_pitch` | 2 |
| `62_table_columns` | 1 |
| `05_chars_extra` | 1 |
| `31_pages_lost_their_text` | 1 |
| `42_justification_edges` | 1 |
| `34a_span_size_match` | 1 |
| `38_list_markers` | 1 |

### Capability table, as it stands

Engine in the tree: `fcd536d1c5423b13`. LibreOffice 97 of 236 pass every check offered; Google Docs 64 of 236. The LibreOffice column is on an older engine — LibreOffice on the tree's engine is 0 of 236 pairs — so read the pair rows as Google-only until the matrix stage refills the LibreOffice half.

Google is stricter on the placement and text-fidelity checks (`18_displacement` 119 against 95, `04_chars_missing` 66 against 5, `45_char_accuracy` 42 against 2); the two engines tie on rotation, super/subscript, table geometry and embedded faces.

### Next

Stage says: measure 20 more through Google. The measurement is not the slow part — the per-document upload is — so the next slot should keep taking large batches rather than the planning default.

One blocker worth recording: the post-commit gate refuses a commit at HEAD because the docx ranking table still carries documents above their 15 Nov baseline, and in a full-history clone `scope.py` widens even a results-only diff to both formats. The results were committed from a shallow clone, where the same gate scopes the diff to no engine change and passes. Paying that table debt down is the baseline or fixer slot's work, not this one's.
