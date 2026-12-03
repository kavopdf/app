# Google verification — capability table regenerated, stage is `classify`

**Stage: `classify`.** The Google side is complete — 244 measured, 236 scored, 8 refused on page count.
54 pass every check offered, 182 fail at least one. This run cleared the stale LibreOffice backlog, wrote
the capability table to `benchmarks/GOOGLE-VS-LIBREOFFICE.md`, and committed and pushed it. Measuring is
finished for this cron; the classifier cron takes the 182 failing documents from here.

## Both halves on one engine

The LibreOffice column was behind the engine in the tree when the run started. Five stale sweeps brought
it to 235 of 236 pairs on `e2e92d44fae74de4`; Google is 236 of 236. One document still has no LibreOffice
result on the current engine, so read its row as Google-only.

| renderer | pass every check offered |
|---|---:|
| LibreOffice | 94 of 236 |
| Google Docs | 54 of 236 |

## Where the two renderers disagree

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 95 | 122 |
| `04_chars_missing` | 7 | 67 |
| `60_text_column_right_edge` | 23 | 58 |
| `59_shape_anchor` | 41 | 54 |
| `45_char_accuracy` | 10 | 48 |
| `17_matched_runs` | 7 | 41 |
| `47_margins` | 28 | 41 |
| `13_text_colours` | 1 | 32 |
| `26_text_overlap` | 10 | 27 |
| `43_within_10pt_x` | 16 | 23 |
| `44_header_footer` | 1 | 22 |
| `27_text_off_page` | 2 | 19 |

The four constructs Google drops and LibreOffice keeps outright: `32_stroke_lines` (4 documents),
`61_blank_not_filled` (2), `31_pages_lost_their_text` (1). Google honours one LibreOffice does not:
`14_filled_shapes` (4). Thirteen checks fail the same count in both renderers and belong to neither
renderer's column.

No engine code was touched. The table is the deliverable; the fixer acts on it.
