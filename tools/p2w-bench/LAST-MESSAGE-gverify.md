# Google verification — capability table written, stage still `classify`

**Stage: classify.** 244 documents in the corpus, 244 measured through Google, 240 scored, 227 fail
at least one check, 4 refused on page count.

The LibreOffice half is no longer behind. Both halves now read **240 of 240 pairs on the tree engine
`d68eac4fcd2fedff`**, so every row of the table is a real pair and not a comparison across engines.

| pass every check offered | LibreOffice | Google Docs |
|---|---:|---:|
| of 240 scored | 68 | 13 |

## Which check fails how many documents (Google)

| check | docs |
|---|---:|
| `18_displacement` | 214 |
| `59_shape_anchor` | 76 |
| `23_line_pitch` | 61 |
| `04_chars_missing` | 57 |
| `60_text_column_right_edge` | 50 |
| `17_matched_runs` | 48 |
| `13_text_colours` | 41 |
| `45_char_accuracy` | 41 |
| `47_margins` | 38 |
| `44_header_footer` | 27 |
| `43_within_10pt_x` | 22 |
| `05_chars_extra` | 16 |
| `25_invisible_text` | 13 |
| `35_rotation` | 12 |
| `26_text_overlap` | 12 |

The remaining checks each fail between 6 and 1 documents. `18_displacement` alone costs 214 of the 227
failing documents, and Google is the stricter renderer on it (LibreOffice fails 136).

## Refused, and what that blocks

4 documents are refused by Google on page count: `041122-Account_Opening_Form` and
`Account_Opening_Form_Fillable_filled` render 12 pages for a source of 9,
`Prakashan_Print_Fidelity_Handbook` renders 12 for 10, and `eq-matrix-05` renders 2 for 1. LibreOffice
refuses none. A refusal is not a pass, and both gates must read 0 before any other row may be taken.

## Next

`stage.py` still says **classify 227 failing documents - the table is older than the results**. That
label is the classifier's own file (`benchmarks/DEFECT-CLASSES-GOOGLE.md`), not this capability table,
so it is the classifier cron's slot to take. This run's deliverable is committed: the capability table
and both result stores, 240 of 240 on each side.
