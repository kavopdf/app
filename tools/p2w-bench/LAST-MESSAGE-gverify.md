# Google verify - run report

**Stage: classify, and it is now `fix`.** The capability table was stale against the store, so this run
regenerated it, fixed the counting defect it exposed, committed and pushed. Stage advanced on the
evidence, and `fix` is the fixer's, not this cron's.

## Where the corpus stands

| | |
|:--|--:|
| corpus | 244 documents |
| measured through Google | 244 |
| scored | 236 |
| refused (page count) | 8 |
| pass every check offered | 68 |
| fail at least one | 168 |

Every result carries the engine in the tree, `ffc0602ac3221d26`, on both halves: 236 of 236 pairs for
Google and 236 of 236 for LibreOffice. Nothing here is a stale result.

## What was wrong with the table

`classify_google.py` counted a document as clean only when its record said `status: ok`. The store is
written by two writer shapes, and the older one stamps no `status` key at all while still carrying a
full verdict - `passed`, `total`, `failed`, `engine`. Every record of that shape with an empty `failed`
list was dropped from the clean count, so the table's header disagreed with `gverify.py --report` over
the same store. The LibreOffice line directly below the Google one already accepted a missing `status`,
so the two halves of one table disagreed about what a record is.

Fixed in the counting line only, no engine code touched, and the table now prints the report's number:
68 of 244 in Google, 102 of 244 in LibreOffice. Every class row is still OPEN, ranked by gap.

**Not fixed, and recorded in `BLOCKERS.md`:** `docs-rank.py` makes the same assumption twice - it keeps
only `status: ok` records and only records with a `name` key, while those older records carry
`document` instead. Its table therefore describes a smaller store than the one on disk. Repairing it
moves the population, the tally and `--verify` together, so it is recorded rather than done in a
measuring slot.

## The pair that names a construct

Both halves on the same engine, so a row where LibreOffice fails none and Google fails many names
something Google drops. The top of that list:

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 95 | 119 |
| `04_chars_missing` | 7 | 67 |
| `59_shape_anchor` | 41 | 54 |
| `60_text_column_right_edge` | 23 | 42 |
| `47_margins` | 28 | 41 |
| `17_matched_runs` | 7 | 41 |
| `45_char_accuracy` | 2 | 40 |
| `13_text_colours` | 1 | 32 |
| `26_text_overlap` | 10 | 25 |
| `44_header_footer` | 1 | 22 |
| `32_stroke_lines` | 0 | 4 |
| `61_blank_not_filled` | 0 | 3 |
| `31_pages_lost_their_text` | 0 | 1 |

The last three are the pure cases: LibreOffice honours every one, Google honours none. They are the
constructs already named in `FINDINGS/` as anchored drawings, and they are not this cron's to change.

## Next

`fix` - one class at a time, smallest first, 168 documents still failing a check. This cron measures
again the moment the engine moves; a result on a different engine is not a result.
