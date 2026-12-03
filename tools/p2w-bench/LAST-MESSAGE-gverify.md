# gverify 03 Dec — the Google measurement is complete: 244 of 244

The corpus no longer has a document without a Google render on the engine in the tree. This run measured
the last two: `68_journal_wide_table_spanning` and `bus-timetable-station-left-times-right`, the second
re-measured because its committed verdict was stamped on the fixer's experimental engine, which was
reverted at 18:24. Committed and pushed.

## Where the evidence now says we are

| | |
|---|---:|
| corpus | 244 documents |
| measured through Google | 244 |
| scored | 236 |
| refused (page count) | 8 |
| pass every check offered | 60 |
| fail at least one check | 176 |

Stage: **classify** — the class table is older than these results. That is the classifier's stage, not
this cron's, so this run stops here.

## Which check fails how many documents

| check | Google fails |
|---|---:|
| `18_displacement` | 122 |
| `04_chars_missing` | 67 |
| `60_text_column_right_edge` | 58 |
| `59_shape_anchor` | 54 |
| `45_char_accuracy` | 42 |
| `47_margins` | 41 |
| `17_matched_runs` | 41 |
| `13_text_colours` | 32 |
| `26_text_overlap` | 27 |
| `43_within_10pt_x` | 23 |
| `44_header_footer` | 22 |
| `27_text_off_page` | 19 |

## The pair, from `--matrix`

Engine in the tree `e2e92d44fae74de4`. Of 236 documents, LibreOffice passes every check on 94 and Google
on 60 — the same gap the flowing-text model was chosen on. Both halves are on this engine for 235 of the
236 pairs, so the table reads as a construct difference, not an engine difference.

## For the next cron

The committed `benchmarks/GOOGLE-VS-LIBREOFFICE.md` still carries the numbers from before these results.
Regenerating it from `gverify.py --matrix` is the classifier's step, not this one.
