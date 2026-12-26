# defeA-05 (agent, 26 Dec): which of the 9 open frozen rows closes by a measurement already in the stores?

Read-only clone of `kavopdf/app`, nothing modified. Rule used: the `defect-group-big:annotation`
precedent as coded in `findings-group.py::closed_is_measured` - the group's OWN check (a check id
named in the group's own finding files AND carrying the group key, `_`/`-` folded) failing on 0 of
244 in a current store (Google `benchmarks/gverify/*.json` or .txt `tools/p2w-bench/txt/RANKING-TXT.csv`).

Stores checked: Google 244 records all engine 86cd59adce42ed88 = tree; .txt `STATE-TXT.json`
engine 4c73de5c0cf0fcb4 = tree, `restamp_txt.py --report` 244 scored / 0 newly clean / 0 newly
failing, `txt-fresh.py --check` current. Rule validated on `annotation` -> `50_annotation_text`
0/244, matching the precedent's `why`.

| row | own check | fails/applicable/abstained | verdict |
|---|---|---|---|
| chars-missing | 04_chars_missing | 61/244, 244/0 | NOT CLOSED |
| column | 60_text_column_right_edge, 62_table_columns, t13_amount_columns | 55/244, 5/244, 0/244 txt | NOT CLOSED |
| **encoding** | **t06_encoding** | **0/244 txt** | **MEASUREMENT-CLOSED** |
| field | 51_field_values | 3/244 | NOT CLOSED |
| font | 10_font_sizes | 10/244 | NOT CLOSED |
| table | 62,63,64,65,66 | 5,6,1,3,8 /244 | NOT CLOSED |
| image | none (no check id carries "image") | - | NOT CLOSED |
| margin | 47_margins | 43/244 | NOT CLOSED |
| stamp | none (no check id carries "stamp") | - | NOT CLOSED |

**Caveat the caller must weigh before closing `encoding`:** the group's 50 files are largely about
`t12_word_invention` (98 mentions), which still fails on `Prakashan_Print_Fidelity_Handbook`
(1 of 244). t12 does not carry the key `encoding`, so the rule excludes it - the closure would
close the t06 question, not the t12 one.
