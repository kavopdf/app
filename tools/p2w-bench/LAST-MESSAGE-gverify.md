# gverify - stage `classify`

`stage.py` reads **classify**. Corpus 244, measured 244 through Google (231 scored, 13 refused), 218
documents failing at least one check. The LibreOffice half is already full - 244 of 244 on
`514ec5c664d0e998` - so no `--lo` work was owed and I did not run any.

## What this run did

Regenerated the capability table I own, `benchmarks/GOOGLE-VS-LIBREOFFICE.md`, from `gverify.py
--matrix`. It came out byte-identical to the committed copy: LibreOffice passes 66 of 231, Google
passes 13 of 231, and both halves are on the engine in the tree. The table is current, so there was
nothing in it to correct.

## The capability table, top of the gap

| check | LibreOffice fails | Google fails |
|---|---:|---:|
| `18_displacement` | 129 | 205 |
| `23_line_pitch` | 14 | 109 |
| `59_shape_anchor` | 47 | 75 |
| `04_chars_missing` | 6 | 55 |
| `60_text_column_right_edge` | 25 | 49 |
| `17_matched_runs` | 12 | 46 |
| `13_text_colours` | 9 | 41 |
| `45_char_accuracy` | 1 | 40 |
| `47_margins` | 29 | 38 |
| `44_header_footer` | 9 | 27 |

## Why the stage is still classify

The gate is `benchmarks/DEFECT-CLASSES-GOOGLE.md`, and it is older than the results it summarises -
newest commit under `benchmarks/gverify/` is 06:10:01 UTC, the class table is 05:13:43 UTC. It is also
stale in its own text: its header says 0 of the 231 Google results were measured on the engine in the
tree, while `--report` prints google 244 of 244 and libreoffice 244 of 244 on `514ec5c664d0e998`.

That file is `classify_google.py`'s build product and the classifier cron's to write, and its own
header forbids editing it by hand, so I did not regenerate it. Recorded in `BLOCKERS.md` with the
evidence and what would overturn it. Nothing for the fixer to take from this run.
