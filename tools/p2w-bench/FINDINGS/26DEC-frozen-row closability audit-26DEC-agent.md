# 26 DEC — frozen-row closability audit (sub-agent read, Explore)

Read-only audit of the 9 open frozen rows of GATE-SNAPSHOT.json on the pushed state (before this
run's `defect-group:colour` skip closed the tenth). Repo /scratch/work/CS, HEAD 24aebf799, engine
in the tree 86cd59adce42ed88.

| frozen row | attempts/limit | own check(s) | of 244 Google records failing |
|---|---|---|---:|
| defect-group-big:chars-missing | 6/10 | 04_chars_missing | 61 |
| defect-group-big:column | 3/10 | 60_text_column_right_edge, 62_table_columns | 56 |
| defect-group-big:encoding | 2/10 | none - vacuous | 0 |
| defect-group-big:field | 3/10 | 51_field_values | 3 |
| defect-group-big:font | 3/10 | 10_font_sizes | 10 |
| defect-group-big:table | 5/10 | 62..66 | 15 |
| defect-group:image | 2/6 | none - vacuous | 0 |
| defect-group-big:margin | 6/10 | 47_margins | 43 |
| defect-group-big:stamp | 1/10 | none - vacuous | 0 |

* No row is at a measurement-closure: no row's own check is at 0 of 244 where a check exists.
* encoding, image and stamp own NO Google check (the check registry carries no id with those keys),
  so their zero is vacuity - they can only leave by their attempt limit.
* Cheapest next row: defect-group-big:field (3 of 244 failing, 7 attempts left); then font (10, 7
  left); then table (15, 5 left). margin 43 / 4 left, column 56 / 7 left, chars-missing 61 / 4 left.
* The four gate tools agree with each other: snapshot.py, classpick.py, pending.py and skip.py
  --status all read the same open count and the same attempt tallies (classpick prints only the
  first three names of the open set - a print limit, not a disagreement).
